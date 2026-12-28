"""Procesa la cola: guion JSON -> video largo + Shorts + miniatura -> YouTube.

  python -m yt.build                    # toda la cola
  python -m yt.build --channel misterios-es
  python -m yt.build --no-upload        # sólo renderiza (los videos quedan en out/)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time
import traceback
import zlib
from pathlib import Path

from .config import ROOT, QUEUE_DIR, DONE_DIR, WORK_DIR, OUT_DIR, LONG_SIZE, SHORT_SIZE, load_channel
from .render import render
from .miniatura import build_all
from .thumbnail import make_thumbnail
from .upload import client, credentials_for, next_slot, upload_video, window_slot
from .validate import validate_script

CREDITS_HDR = {"es": "Imágenes:", "en": "Image credits:"}
FULL_VIDEO = {"es": "🎬 Video completo:", "en": "🎬 Full video:"}



PAR = {"misterios-es": "misterios-en", "stickman-es": "stickman-en", "futbol-es": "futbol-en"}
PAR.update({v: k for k, v in list(PAR.items())})


def with_loop(sh, engine):
    """Short en loop: agrega al final una frase puente (campo `loop`) que lleva de vuelta a la primera frase,
    con la MISMA escena del arranque y sin cortar la música: al repetirse, el video empalma y se mira dos veces."""
    text = sh.get("loop")
    segs = sh.get("segments") or []
    if engine == "tres" or not segs or segs[-1].get("loop_bridge"):  # en 3D la última línea del guion ya empalma
        return sh
    if not text:  # sin frase puente igual se corta seco (sin fundido) para que el replay arranque con todo
        return {**sh, "loop_music": True}
    first = dict(segs[0])
    for k in ("pop", "cta", "onscreen", "meter", "clock", "thumb", "big", "sfx_text", "chip", "result", "props"):
        first.pop(k, None)
    if engine == "muneco":
        first["fx"] = []
        first["shot"] = segs[0].get("shot", "full") if not isinstance(segs[0].get("shot"), list) else segs[0]["shot"][0]
        first["shot"] = "full" if first["shot"] == "auto" else first["shot"]
    if engine == "stickman":
        first["fx"] = [f for f in first.get("fx", []) if f not in ("flash", "shake")]
        first["cam"] = "wide" if first.get("cam") in ("zoom_in", "zoom_out") else first.get("cam", "close")
    first.update(text=text, loop_bridge=True)
    return {**sh, "segments": segs + [first], "loop_music": True}


def engagement(ch_id, lang, question=None):
    """Bloque fijo de la descripción: pregunta para comentar + like + suscripción + el canal del otro idioma."""
    from .tiktok_variante import YT
    name, handle = YT.get(ch_id, ("", ""))
    other = YT.get(PAR.get(ch_id, ""), ("", ""))
    lines = [f"💬 {question}"] if question else []
    if lang == "es":
        lines += ["👍 Si te sorprendió, dale like y dejá tu opinión en los comentarios: los leemos todos.",
                  "📝 ¿Qué historia querés que contemos? Pedila en los comentarios: las más pedidas las hacemos.",
                  f"🔔 Suscribite a {name}: https://www.youtube.com/{handle}?sub_confirmation=1"]
        if other[1]:
            lines.append(f"🌎 ¿Hablás inglés? Seguinos también en {other[0]}: https://www.youtube.com/{other[1]}")
    else:
        lines += ["👍 If this surprised you, hit like and tell us what you think in the comments: we read them all.",
                  "📝 What story should we tell next? Ask in the comments: we make the most requested ones.",
                  f"🔔 Subscribe to {name}: https://www.youtube.com/{handle}?sub_confirmation=1"]
        if other[1]:
            lines.append(f"🌎 ¿Hablás español? Seguinos en {other[0]}: https://www.youtube.com/{other[1]}")
    return "\n".join(lines) if handle else ""

def log(msg):
    print(msg, flush=True)


def _pause_file(ch_id):
    return QUEUE_DIR / ch_id / ".cuota-agotada"


def _anotar_limite(ch_id, err):
    """Registra cada vez que YouTube corta las subidas (para estimar el límite real del canal)."""
    try:
        f = ROOT / "data" / "limites" / f"{ch_id}.jsonl"
        f.parent.mkdir(parents=True, exist_ok=True)
        tipo = "api" if "quota" in err.lower() and "number of videos" not in err else "canal"
        with f.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "tipo": tipo}) + "\n")
    except Exception:  # noqa: BLE001
        pass


def _pause_channel(ch_id, hours=None):
    """Anota hasta cuándo no conviene renderizar este canal (la cuota de YouTube vuelve a las 08:00 UTC;
    el límite de subidas por canal es una ventana móvil, así que ahí se reintenta a las `hours` horas)."""
    now = time.time()
    if hours:
        _pause_file(ch_id).write_text(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + hours * 3600)) + "\n")
        return
    t = time.gmtime(now)
    nxt = time.mktime((t.tm_year, t.tm_mon, t.tm_mday, 8, 5, 0, 0, 0, 0)) - time.timezone
    if nxt <= now:
        nxt += 86400
    _pause_file(ch_id).write_text(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(nxt)) + "\n")


def _paused(ch_id):
    f = _pause_file(ch_id)
    if not f.exists():
        return False
    until = f.read_text().strip()
    if time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()) < until:
        return until
    f.unlink()
    return False


def _retira(data, ch, nuevo=None):
    """Guion con "reemplaza": {"id": video viejo programado, "archivo": su guion en done}. Sin `nuevo`: dice si el viejo sigue sin publicarse.
    Con `nuevo` (ya subido): deja el viejo privado y sin fecha, así nunca salen los dos. No se borra nada."""
    r = data["reemplaza"]
    yt = client(credentials_for(ch))
    it = yt.videos().list(part="status", id=r["id"]).execute().get("items") or []
    if not nuevo:
        return not it or it[0]["status"]["privacyStatus"] == "private"
    if it and it[0]["status"]["privacyStatus"] != "private":   # se publicó mientras se renderizaba el nuevo: queda ese, y el nuevo no sale
        yt.videos().update(part="status", body={"id": nuevo, "status": {
            "privacyStatus": "private", "embeddable": True, "selfDeclaredMadeForKids": bool(ch["upload"].get("made_for_kids", False))}}).execute()
        log(f"   ⚠ {r['id']} ya se publicó: {nuevo} queda privado y sin fecha")
        return
    if it:
        st = yt.videos().update(part="status", body={"id": r["id"], "status": {
            "privacyStatus": "private", "embeddable": True, "selfDeclaredMadeForKids": bool(ch["upload"].get("made_for_kids", False))}}).execute()["status"]
        log(f"   ↩ {r['id']} retirado: {st['privacyStatus']}, fecha {st.get('publishAt', 'ninguna')}")
    f = ROOT / r["archivo"]
    if f.exists():
        d = json.loads(f.read_text(encoding="utf-8"))
        d["result"]["reemplazado_por"] = nuevo
        f.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def process(path: Path, do_upload: bool) -> bool:
    errs, warns = validate_script(path)
    if errs:
        log(f"✗ {path.name}: guion inválido: {errs}")
        return False
    data = json.loads(path.read_text(encoding="utf-8"))
    ch = load_channel(data["channel"])
    alt = ch.get("voices_alt")  # voces que se alternan por video (p. ej. Jorge y Paloma)
    if alt and not data.get("voice"):
        ch = {**ch, "voice": alt[sum(map(ord, data["id"])) % len(alt)]}
    for k in ("voice", "voice_pitch", "voice_rate_short", "music_volume"):  # el guion puede probar otra voz o volumen
        if data.get(k):
            ch = {**ch, k: data[k]}
    lang = ch.get("language", "es")
    accent = ch.get("style", {}).get("accent", "#FFD400")
    work = WORK_DIR / data["id"]
    out = OUT_DIR / ch["id"] / data["id"]
    out.mkdir(parents=True, exist_ok=True)
    cache = WORK_DIR / "_media"
    t0 = time.time()
    log(f"▶ {ch['id']} / {data['id']}: {data.get('title', '(solo Shorts)')}")
    for w in warns:
        log(f"   ! {w}")

    if data.get("reemplaza") and do_upload and not (data.get("result_partial") or {}).get("short_ids") and not _retira(data, ch):
        log("   el video que iba a reemplazar ya se publicó: no se sube otro igual")
        path.unlink()
        return True

    # Progreso guardado (si una corrida anterior subió algo y se cortó por cuota, se retoma)
    result = data.get("result_partial") or {}
    result.setdefault("short_ids", [])
    has_long = bool(data.get("segments") or data.get("partes"))
    long_mp4 = out / "video.mp4"
    info, thumb = {"duration": 0, "credits": []}, None

    # Video largo (si el guion lo tiene y todavía no se subió)
    if has_long and not result.get("video_id"):
        if data.get("partes"):
            from .tres.largo import miniatura, render_largo
            info = render_largo(data, ch, work / "long", long_mp4, log)
        elif data.get("engine") == "stickman":
            from .stickman.engine import render_short as render_stick
            long_spec = {"segments": data["segments"], "music": data.get("music"), "title": data.get("title", ""),
                         "voice_rate": data.get("voice_rate") or ch.get("voice_rate"),
                         "thumb_segment": data.get("thumb_segment")}
            info = render_stick(long_spec, ch, LONG_SIZE, work / "long", long_mp4, log, hook_title=data.get("hook"))
        elif data.get("engine") == "muneco":
            from .muneco.engine import render_short as render_mun
            long_spec = {"segments": data["segments"], "music": data.get("music"), "title": data.get("title", ""),
                         "voice_rate": data.get("voice_rate") or ch.get("voice_rate"), "bar": data.get("bar")}
            info = render_mun(long_spec, ch, LONG_SIZE, work / "long", long_mp4, log, hook_title=data.get("hook"))
        else:
            info = render(data["segments"], ch, LONG_SIZE, work / "long", long_mp4, cache, log)
        if data.get("partes"):
            thumb = miniatura(data["mini"], out / "thumbnail.jpg", lang)
        else:
            thumb = make_thumbnail(info["clean_frame"], data["thumbnail_text"], out / "thumbnail.jpg", accent)
        if data.get("stick_thumb"):  # miniatura dibujada (stickman)
            from .stickman.thumb import make_stick_thumb
            thumb = make_stick_thumb(data["stick_thumb"], out / "thumbnail.jpg", accent)
        if data.get("thumbnails"):  # miniaturas llamativas: la primera es la que se sube
            variants = build_all(data, ch, info["clean_frame"], log)
            if variants:
                thumb = shutil.copy(variants[0], out / "thumbnail.jpg")
        log(f"   video largo: {info['duration'] / 60:.1f} min")
    long_id = result.get("video_id") or data.get("long_video_id")

    # Shorts (solo los que faltan subir)
    shorts = []
    for j, sh in enumerate(data.get("shorts", []) or []):
        if j < len(result["short_ids"]) and result["short_ids"][j]:
            continue
        sh = with_loop(sh, data.get("engine"))
        sp = out / f"short_{j + 1}.mp4"
        if data.get("engine") == "tres":
            from .tres.corto import render_short as render_tres
            si = render_tres(sh, ch, work / f"short{j}", sp, log)
        elif data.get("engine") == "muneco":
            from .muneco.engine import render_short as render_mun
            si = render_mun(sh, ch, SHORT_SIZE, work / f"short{j}", sp, log, hook_title=sh.get("hook") or sh["title"])
        elif data.get("engine") == "stickman":
            from .stickman.engine import render_short
            si = render_short(sh, ch, SHORT_SIZE, work / f"short{j}", sp, log, hook_title=sh.get("hook") or sh["title"])
        else:
            si = render(sh["segments"], ch, SHORT_SIZE, work / f"short{j}", sp, cache, log,
                        hook_title=sh.get("hook") or sh["title"], loop_music=bool(sh.get("loop_music")))
        shorts.append((j, sh, sp, si))
        log(f"   short {j + 1}: {si['duration']:.0f}s")

    # copia para TikTok: el Short + su texto de publicación
    tk = out / "tiktok"
    tk.mkdir(exist_ok=True)
    for j, sh, sp, _ in shorts:
        name = f"{data['id']}-{j + 1}"
        shutil.copy(sp, tk / f"{name}.mp4")
        extra = " ".join("#" + re.sub(r"\W", "", t.lower()) for t in data.get("tags", [])[:3])
        caption = sh.get("tiktok_caption") or f"{sh['title']} 👀 {sh.get('description', '')}".strip()
        hashtags = " ".join(dict.fromkeys(f"{extra} {ch.get('tiktok_hashtags', '')}".split()))
        (tk / f"{name}.txt").write_text(f"{caption}\n\n{hashtags}".strip()[:2200], encoding="utf-8")

    hs = [h if h.startswith("#") else "#" + h for h in data.get("hashtags", [])]
    description = data.get("description", "").strip()
    eng = engagement(ch["id"], lang, data.get("comment_q"))
    if info.get("capitulos"):
        description += "\n\n" + info["capitulos"]
    if eng:
        description += "\n\n" + eng
    if hs:  # hasta 15 (más de 15 = YouTube ignora todos); los 3 primeros se ven arriba del título
        description += "\n\n" + " ".join(hs[:15])
    if info.get("creditos_texto"):
        description += "\n\n" + info["creditos_texto"]
    credits = sorted(set(info["credits"] + [c for *_, si in shorts for c in si["credits"]]))
    if credits:
        hdr = CREDITS_HDR.get(lang, 'Credits:') if data.get("engine") not in ("stickman", "muneco") else ("Créditos:" if lang == "es" else "Credits:")
        description += f"\n\n{hdr}\n" + "\n".join(f"• {c}" for c in credits[:25])

    result["rendered_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    if info["duration"]:
        result["duration"] = info["duration"]

    def save_partial():
        data["result_partial"] = result
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    cred = credentials_for(ch) if do_upload and not data.get("solo_render") else None  # solo_render: prueba, no se sube
    if cred:
        yt = client(cred)
        sched = ch.get("upload", {}).get("schedule_utc", {}) or {}
        try:
            if has_long and not result.get("video_id"):
                ahora = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 1200))
                slot = data["publish_at"] if (data.get("publish_at") or "") > ahora else next_slot(sched.get("long"))
                result["video_id"] = long_id = upload_video(
                    yt, long_mp4, data["title"], description, data.get("tags", []), ch, thumb, slot, log, ia=bool(info.get("ia")))
                if slot:
                    result.setdefault("publish_at", {})[long_id] = slot
                save_partial()
            times = sched.get("shorts", []) or []
            for j, sh, sp, si in shorts:
                title = sh["title"] if "#shorts" in sh["title"].lower() else f"{sh['title'][:88]} #shorts"
                desc = sh.get("description", "").strip()
                eng = engagement(ch["id"], lang, sh.get("comment_q") or data.get("comment_q"))
                if eng:
                    desc += "\n\n" + eng
                if long_id:
                    desc += f"\n\n{FULL_VIDEO.get(lang)} https://youtu.be/{long_id}"
                _s = sh.get("serie") or data.get("serie")
                if _s:
                    desc = (f"📺 {_s['name']} #{_s.get('n', 1)} — " + ("mirá todos los capítulos en la lista del canal."
                            if lang == "es" else "watch every episode in the channel's playlist.")) + "\n\n" + desc
                if data.get("engine") in ("stickman", "muneco", "tres") and si.get("credits"):
                    desc += "\n\n" + "\n".join(si["credits"])
                if hs:
                    desc += "\n\n" + " ".join(["#shorts"] + [h for h in hs if h.lower() != "#shorts"][:14])
                win = ch.get("upload", {}).get("publish_window_utc")
                fijo = (sh.get("publish_at") or data.get("publish_at") or "")  # hora exacta (UTC) pedida en el guion, si todavía no pasó
                fijo = fijo if fijo > time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 1200)) else None
                slot = fijo or next_slot(times[j] if j < len(times) else None) or window_slot(win, 45 * j if j else 0)
                sid = upload_video(yt, sp, title, desc, data.get("tags", []) + ["shorts"], ch, None, slot, log, ia=bool(si.get("ia")))
                while len(result["short_ids"]) <= j:
                    result["short_ids"].append(None)
                result["short_ids"][j] = sid
                if slot:
                    result.setdefault("publish_at", {})[sid] = slot
                    log(f"   🕒 programado para {slot} (horario del público)")
                serie = sh.get("serie") or data.get("serie")
                if serie:
                    try:
                        from .series import add_to_series
                        add_to_series(yt, ch, serie, sid, log)
                    except Exception as e:  # noqa: BLE001
                        log(f"   (no se pudo agregar a la lista de la serie: {str(e)[:150]})")
                save_partial()
            if data.get("reemplaza") and result.get("short_ids"):   # fuera del bucle: si algo falla acá, al reintentar se retira igual
                _retira(data, ch, result["short_ids"][0])
        except Exception as e:  # noqa: BLE001
            if "quota" in str(e).lower() or "uploadLimitExceeded" in str(e) or "number of videos" in str(e):
                save_partial()
                _pause_channel(ch["id"], 8 if "uploadLimitExceeded" in str(e) or "number of videos" in str(e) else None)
                _anotar_limite(ch["id"], str(e))
                why = "límite de subidas del canal" if ("uploadLimitExceeded" in str(e) or "number of videos" in str(e)) else "cuota de la API"
                log(f"   ⏸ YouTube cortó la subida ({why}): queda en la cola y se reintenta solo "
                    f"más tarde (lo ya subido no se repite) — {str(e)[:200]}")
                shutil.rmtree(work, ignore_errors=True)
                return True
            raise
    else:
        log("   (sin credenciales de YouTube para este canal: queda sólo renderizado, para descargar)")
    if ch.get("tiktok") and do_upload and os.environ.get("TIKTOK_AUTO") == "1":
        from . import tiktok
        tk = result.setdefault("tiktok_ids", [])
        for j, sh, sp, si in shorts:
            if j < len(tk) and tk[j]:
                continue
            try:
                cap = sh["title"] + "\n\n" + " ".join(h for h in (hs or [])[:8] if h.lower() != "#shorts")
                pid = tiktok.publish(ch["id"], sp, cap.strip(), log)
            except Exception as e:  # noqa: BLE001 — TikTok nunca frena lo de YouTube
                log(f"   ! TikTok: {str(e)[:200]}")
                break
            if not pid:
                break
            while len(tk) <= j:
                tk.append(None)
            tk[j] = pid
            save_partial()
    data.pop("result_partial", None)

    # hoja de vista previa (12 cuadros) que queda en el repo para revisar la calidad
    try:
        prev = ROOT / "previews" / ch["id"] / f"{data['id']}.jpg"
        prev.parent.mkdir(parents=True, exist_ok=True)
        if thumb:
            shutil.copy(thumb, prev.with_name(prev.stem + "-miniatura.jpg"))
        if info["duration"]:
            step = max(info["duration"] / 12, 1)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(long_mp4), "-vf",
                            f"fps=1/{step:.2f},scale=640:-2,tile=3x4:padding=6", "-frames:v", "1", "-q:v", "4",
                            str(prev)], check=True)
        if shorts:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(shorts[0][2]), "-vf",
                            "fps=1/6,scale=270:-2,tile=4x2:padding=6", "-frames:v", "1", "-q:v", "4",
                            str(prev.with_name(prev.stem + "-short.jpg"))], check=True)
    except Exception as e:  # noqa: BLE001
        log(f"   ! no se pudo crear la vista previa: {e}")

    # mover a done/ con el resultado
    old = data.get("result") or {}
    if old:  # guion de Shorts extra sobre un tema ya publicado: se suman
        result = {**old, **{k: v for k, v in result.items() if k != "short_ids"},
                  "short_ids": old.get("short_ids", []) + result["short_ids"]}
    data["result"] = result
    dest = DONE_DIR / ch["id"] / path.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    path.unlink()
    shutil.rmtree(work, ignore_errors=True)
    log(f"✓ listo en {time.time() - t0:.0f}s")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--channel")
    ap.add_argument("--no-upload", action="store_true")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args()
    files = [Path(f).resolve() for f in a.files] or sorted((QUEUE_DIR / a.channel if a.channel else QUEUE_DIR).rglob("*.json"))
    if not files:
        log("Cola vacía, nada que hacer.")
        return 0
    # varias máquinas por canal: cada guion le toca siempre a la misma (por su nombre), así nunca se sube dos veces
    parte, partes = (int(x) for x in os.environ.get("PARTE", "0/1").split("/"))
    if not a.files:
        files = [f for f in files if zlib.crc32(f.name.encode()) % partes == parte]
    tope, t0, peor = float(os.environ.get("PRESUPUESTO_MIN", "0")) * 60, time.time(), 0.0
    ok = True
    for f in files:
        t1 = time.time()
        if tope and t1 - t0 + peor * 1.3 > tope:
            log(f"⏱ sin tiempo para {f.name}: queda en la cola para la próxima ejecución")
            continue
        ch_id = f.parent.name if f.parent.parent == QUEUE_DIR else None
        if ch_id and not a.no_upload and _paused(ch_id):
            log(f"⏸ {ch_id}: cuota de YouTube agotada hasta {_paused(ch_id)}; {f.name} espera en la cola sin renderizar.")
            continue
        try:
            ok &= process(f, not a.no_upload)
        except Exception:  # noqa: BLE001
            ok = False
            log(f"✗ falló {f}:\n{traceback.format_exc()}")
        peor = max(peor, time.time() - t1)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

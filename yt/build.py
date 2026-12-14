"""Procesa la cola: guion JSON -> video largo + Shorts + miniatura -> YouTube.

  python -m yt.build                    # toda la cola
  python -m yt.build --channel misterios-es
  python -m yt.build --no-upload        # sólo renderiza (los videos quedan en out/)
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path

from .config import ROOT, QUEUE_DIR, DONE_DIR, WORK_DIR, OUT_DIR, LONG_SIZE, SHORT_SIZE, load_channel
from .render import render
from .miniatura import build_all
from .thumbnail import make_thumbnail
from .upload import client, credentials_for, next_slot, upload_video
from .validate import validate_script

CREDITS_HDR = {"es": "Imágenes:", "en": "Image credits:"}
FULL_VIDEO = {"es": "🎬 Video completo:", "en": "🎬 Full video:"}


def log(msg):
    print(msg, flush=True)


def process(path: Path, do_upload: bool) -> bool:
    errs, warns = validate_script(path)
    if errs:
        log(f"✗ {path.name}: guion inválido: {errs}")
        return False
    data = json.loads(path.read_text(encoding="utf-8"))
    ch = load_channel(data["channel"])
    lang = ch.get("language", "es")
    accent = ch.get("style", {}).get("accent", "#FFD400")
    work = WORK_DIR / data["id"]
    out = OUT_DIR / ch["id"] / data["id"]
    out.mkdir(parents=True, exist_ok=True)
    cache = WORK_DIR / "_media"
    t0 = time.time()
    log(f"▶ {ch['id']} / {data['id']}: {data['title']}")
    for w in warns:
        log(f"   ! {w}")

    # Video largo
    long_mp4 = out / "video.mp4"
    info = render(data["segments"], ch, LONG_SIZE, work / "long", long_mp4, cache, log)
    thumb = make_thumbnail(info["clean_frame"], data["thumbnail_text"], out / "thumbnail.jpg", accent)
    if data.get("thumbnails"):  # miniaturas llamativas: la primera es la que se sube
        variants = build_all(data, ch, info["clean_frame"], log)
        if variants:
            thumb = shutil.copy(variants[0], out / "thumbnail.jpg")
    log(f"   video largo: {info['duration'] / 60:.1f} min")

    # Shorts
    shorts = []
    for j, sh in enumerate(data.get("shorts", []) or []):
        sp = out / f"short_{j + 1}.mp4"
        si = render(sh["segments"], ch, SHORT_SIZE, work / f"short{j}", sp, cache, log,
                    hook_title=sh.get("hook") or sh["title"])
        shorts.append((sh, sp, si))
        log(f"   short {j + 1}: {si['duration']:.0f}s")

    # copia para TikTok: el Short + su texto de publicación
    tk = out / "tiktok"
    tk.mkdir(exist_ok=True)
    for j, (sh, sp, _) in enumerate(shorts):
        name = f"{data['id']}-{j + 1}"
        shutil.copy(sp, tk / f"{name}.mp4")
        extra = " ".join("#" + re.sub(r"\W", "", t.lower()) for t in data.get("tags", [])[:3])
        caption = sh.get("tiktok_caption") or f"{sh['title']} 👀 {sh.get('description', '')}".strip()
        hashtags = " ".join(dict.fromkeys(f"{extra} {ch.get('tiktok_hashtags', '')}".split()))
        (tk / f"{name}.txt").write_text(f"{caption}\n\n{hashtags}".strip()[:2200], encoding="utf-8")

    description = data["description"].strip()
    tags_line = " ".join(h if h.startswith("#") else "#" + h for h in data.get("hashtags", [])[:15])
    if tags_line:  # hasta 15 (más de 15 = YouTube ignora todos); los 3 primeros se ven arriba del título
        description += "\n\n" + tags_line
    credits = sorted(set(info["credits"] + [c for _, _, si in shorts for c in si["credits"]]))
    if credits:
        description += f"\n\n{CREDITS_HDR.get(lang, 'Credits:')}\n" + "\n".join(f"• {c}" for c in credits[:25])

    result = {"rendered_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "duration": info["duration"],
              "files": [str(long_mp4.relative_to(OUT_DIR))] + [str(sp.relative_to(OUT_DIR)) for _, sp, _ in shorts]}

    cred = credentials_for(ch) if do_upload else None
    if cred:
        yt = client(cred)
        sched = ch.get("upload", {}).get("schedule_utc", {}) or {}
        vid = upload_video(yt, long_mp4, data["title"], description, data.get("tags", []), ch, thumb,
                           next_slot(sched.get("long")), log)
        result["video_id"] = vid
        result["short_ids"] = []
        times = sched.get("shorts", []) or []
        for j, (sh, sp, _) in enumerate(shorts):
            title = sh["title"] if "#shorts" in sh["title"].lower() else f"{sh['title'][:90]} #shorts"
            desc = (sh.get("description", "") + f"\n\n{FULL_VIDEO.get(lang)} https://youtu.be/{vid}"
                    + (f"\n\n#shorts " + " ".join(tags_line.split()[:9]) if tags_line else "")).strip()
            sid = upload_video(yt, sp, title, desc, data.get("tags", []), ch, None,
                               next_slot(times[j] if j < len(times) else None), log)
            result["short_ids"].append(sid)
    else:
        log("   (sin credenciales de YouTube para este canal: queda sólo renderizado, para descargar)")

    # hoja de vista previa (12 cuadros) que queda en el repo para revisar la calidad
    try:
        prev = ROOT / "previews" / ch["id"] / f"{data['id']}.jpg"
        prev.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(thumb, prev.with_name(prev.stem + "-miniatura.jpg"))
        step = max(info["duration"] / 12, 1)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(long_mp4), "-vf",
                        f"fps=1/{step:.2f},scale=640:-2,tile=3x4:padding=6", "-frames:v", "1", "-q:v", "4", str(prev)],
                       check=True)
        if shorts:
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(shorts[0][1]), "-vf",
                            "fps=1/6,scale=270:-2,tile=4x2:padding=6", "-frames:v", "1", "-q:v", "4",
                            str(prev.with_name(prev.stem + "-short.jpg"))], check=True)
    except Exception as e:  # noqa: BLE001
        log(f"   ! no se pudo crear la vista previa: {e}")

    # mover a done/ con el resultado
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
    files = [Path(f) for f in a.files] or sorted((QUEUE_DIR / a.channel if a.channel else QUEUE_DIR).rglob("*.json"))
    if not files:
        log("Cola vacía, nada que hacer.")
        return 0
    ok = True
    for f in files:
        try:
            ok &= process(f, not a.no_upload)
        except Exception:  # noqa: BLE001
            ok = False
            log(f"✗ falló {f}:\n{traceback.format_exc()}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

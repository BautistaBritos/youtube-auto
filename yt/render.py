"""Arma un video completo: voz + imágenes/clips animados + transiciones + subtítulos + sonido."""
import math
import random
from pathlib import Path

from .config import FONTS_DIR, MUSIC_DIR, FPS
from .ffmpeg import run, probe_duration
from .media import MediaLibrary
from .subtitles import build_ass
from .tts import synthesize

GRADES = {
    # tono oscuro/cinematográfico + grano de película
    "dark": ",eq=contrast=1.08:brightness=0.01:saturation=0.92,vignette=PI/5.5",
    "neutral": ",eq=contrast=1.04:saturation=1.08",
}
# transiciones entre tomas dentro de un mismo bloque del guion
TRANSITIONS = {
    "dark": ["fade", "dissolve", "fadeblack", "smoothleft", "smoothright", "hblur", "circleopen", "zoomin"],
    "neutral": ["fade", "smoothleft", "smoothright", "smoothup", "slideleft", "wipeleft", "circleopen", "zoomin"],
}
XF = 0.45  # duración de cada transición (s)
MOVES = ["zoom_in", "zoom_out", "pan_left", "pan_right", "zoom_in", "pan_up"]


def _image_vf(dur, size, move):
    """Efecto Ken Burns suave (zoom y paneo) con zoompan sobre imagen agrandada (evita temblor)."""
    W, H = size
    frames = max(2, int(round(dur * FPS)))
    SW, SH = W * 2, H * 2
    z0, z1 = 1.0, 1.16
    if move == "zoom_in":
        z, x, y = f"{z0}+({z1 - z0})*on/{frames}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif move == "zoom_out":
        z, x, y = f"{z1}-({z1 - z0})*on/{frames}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif move == "pan_left":
        z, x, y = f"{z1}", f"(iw-iw/zoom)*(1-on/{frames})", "ih/2-(ih/zoom/2)"
    elif move == "pan_up":
        z, x, y = f"{z1}", "iw/2-(iw/zoom/2)", f"(ih-ih/zoom)*(1-on/{frames})"
    else:  # pan_right
        z, x, y = f"{z1}", f"(iw-iw/zoom)*on/{frames}", "ih/2-(ih/zoom/2)"
    return (f"scale={SW}:{SH}:force_original_aspect_ratio=increase,crop={SW}:{SH},"
            f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={W}x{H}:fps={FPS}"), frames


def _shot(kind, src, dur, size, out: Path, grade: str, move: str):
    W, H = size
    g = GRADES.get(grade, "")
    enc = ["-an", "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out]
    if kind == "video":
        # leve acercamiento continuo para que ningún clip quede "quieto"
        vf = (f"scale={int(W * 1.08) // 2 * 2}:{int(H * 1.08) // 2 * 2}:force_original_aspect_ratio=increase,"
              f"crop={W}:{H}:x='(iw-{W})/2*(1-t/{dur:.3f})':y='(ih-{H})/2',fps={FPS},setsar=1{g},format=yuv420p")
        run(["-stream_loop", "-1", "-i", src, "-t", f"{dur:.3f}", "-vf", vf] + enc)
    elif kind == "image":
        vf, frames = _image_vf(dur, size, move)
        run(["-i", src, "-vf", f"{vf},setsar=1{g},format=yuv420p", "-frames:v", frames] + enc)
    else:
        run(["-f", "lavfi", "-i", f"gradients=s={W}x{H}:c0=0x101018:c1=0x2a2a3a:speed=0.01:r={FPS}",
             "-t", f"{dur:.3f}", "-vf", f"format=yuv420p{g}"] + enc)


def _xfade_join(shots, durs, out: Path, transitions, xf=XF):
    """Une tomas con transiciones animadas. durs incluyen el solapamiento XF (salvo la última)."""
    if len(shots) == 1:
        run(["-i", shots[0], "-c", "copy", out])
        return
    inputs = []
    for s in shots:
        inputs += ["-i", s]
    parts, prev, acc = [], "[0:v]", durs[0]
    for k in range(1, len(shots)):
        tr = random.choice(transitions)
        lbl = f"[x{k}]"
        parts.append(f"{prev}[{k}:v]xfade=transition={tr}:duration={xf}:offset={acc - xf:.3f}{lbl}")
        prev, acc = lbl, acc + durs[k] - xf
    run(inputs + ["-filter_complex", ";".join(parts), "-map", prev, "-r", FPS, "-c:v", "libx264",
                  "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out])


def _concat(files, out: Path, workdir: Path, name: str):
    lst = workdir / f"{name}.txt"
    lst.write_text("".join(f"file '{Path(f).resolve()}'\n" for f in files))
    run(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])


def _pick_music(channel) -> Path | None:
    for d in (MUSIC_DIR / channel.get("niche", ""), MUSIC_DIR):
        files = sorted(p for p in d.glob("*") if p.suffix.lower() in (".mp3", ".m4a", ".wav", ".ogg"))
        if files:
            return random.choice(files)
    return None


SFX_DIR = MUSIC_DIR.parent / "sfx"


def _boom(workdir: Path) -> Path:
    """Golpe 'cinematográfico' sintetizado (tono que cae de ~160 a 45 Hz + chasquido para que se oiga en el
    parlante del celular): para placas de datos y momentos clave."""
    p = workdir / "boom.wav"
    if not p.exists():
        run(["-f", "lavfi", "-i", "aevalsrc='0.8*sin(2*PI*(45*t+(110/7)*(1-exp(-7*t))))*exp(-2.4*t)':s=48000:d=1.6",
             "-f", "lavfi", "-i", "anoisesrc=c=white:r=48000:a=0.5:d=0.15", "-filter_complex",
             "[1:a]highpass=f=900,lowpass=f=3500,afade=t=out:d=0.14:curve=exp[n];"
             "[0:a][n]amix=inputs=2:normalize=0,afade=t=in:d=0.004,volume=0.8", p])
    return p


def _sfx_track(boundaries, total, workdir: Path, ambience: bool, hits=(), loop=False) -> Path:
    """Pista de efectos: 'whoosh' en cada cambio de bloque + golpes/pops puntuales (hits: [(t, wav, vol)])
    + (opcional) ambiente oscuro de fondo."""
    whoosh = workdir / "whoosh.wav"
    run(["-f", "lavfi", "-i", "anoisesrc=d=0.9:c=pink:r=48000:a=0.6",
         "-af", "highpass=f=350,lowpass=f=4200,afade=t=in:d=0.45:curve=exp,afade=t=out:st=0.5:d=0.4,volume=0.55",
         whoosh])
    out = workdir / "sfx.wav"
    inputs, parts, mix = ["-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo:d={total:.2f}"], [], ["[0:a]"]
    events = [(b - 0.5, whoosh, 1.0) for b in boundaries]
    events += [(t, Path(w), v) for t, w, v in hits if Path(w).exists() and 0 <= t < total - 0.2]
    for i, (t0, wav, vol) in enumerate(events):
        inputs += ["-i", wav]
        ms = max(0, int(t0 * 1000))
        parts.append(f"[{i + 1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol:.2f},"
                     f"adelay={ms}|{ms}[w{i}]")
        mix.append(f"[w{i}]")
    if ambience:
        n = len(events) + 1
        inputs += ["-f", "lavfi", "-i", f"sine=f=55:r=48000:d={total:.2f}",
                   "-f", "lavfi", "-i", f"sine=f=82.4:r=48000:d={total:.2f}",
                   "-f", "lavfi", "-i", f"anoisesrc=c=brown:r=48000:a=0.5:d={total:.2f}"]
        parts.append(f"[{n}:a][{n + 1}:a][{n + 2}:a]amix=inputs=3:normalize=0,lowpass=f=260,"
                     f"tremolo=f=0.15:d=0.6,volume=0.07,afade=t=in:d={0.05 if loop else 3},"
                     f"afade=t=out:st={max(total - (0.1 if loop else 4), 0):.2f}:d={0.1 if loop else 4},"
                     f"aformat=channel_layouts=stereo[amb]")
        mix.append("[amb]")
    parts.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first[s]")
    run(inputs + ["-filter_complex", ";".join(parts), "-map", "[s]", "-t", f"{total:.2f}", out])
    return out


def _bump(rate, k):
    """'+18%' -> '+24%'."""
    try:
        return f"{int(str(rate).strip('%')) + k:+d}%"
    except Exception:  # noqa: BLE001
        return rate


CTA_LABEL = {"es": "SUSCRIBITE  +  LIKE", "en": "SUBSCRIBE  +  LIKE"}
CTA_CHIP = {"es": "Y COMENTÁ", "en": "AND COMMENT"}


def render(segments, channel, size, workdir: Path, out: Path, media_cache: Path, log=print, hook_title=None, loop_music=False):
    vertical = size[1] > size[0]
    workdir.mkdir(parents=True, exist_ok=True)
    lib = MediaLibrary(media_cache, vertical, channel.get("style", {}).get("accent", "#FFD400"))
    lib.rescue = True
    gap = 0.06 if vertical else 0.4
    shot_len = 2.2 if vertical else 4.2
    rate = channel.get("voice_rate_short") if vertical else channel.get("voice_rate")
    xf = 0.25 if vertical else XF  # transiciones más rápidas en Shorts
    style = channel.get("style", {})
    grade = style.get("grade", "neutral")
    transitions = TRANSITIONS.get(grade, TRANSITIONS["neutral"])
    rnd = random.Random(str(out))

    # 1) Voz por bloque
    audio_parts, all_words, slots, t = [], [], [], 0.0
    silence = workdir / "gap.wav"
    run(["-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", f"{gap}", silence])
    for i, seg in enumerate(segments):
        mp3 = workdir / f"voice_{i:03d}.mp3"
        # pedido de like/suscripción: voz un poco más rápida y aguda (enfática, sin exagerar)
        v = seg.get("voice") or ({"rate": _bump(rate or channel.get("voice_rate", "+0%"), 6),
                                  "pitch": channel.get("cta_pitch", "+6Hz")} if seg.get("cta") else {})
        _, words = synthesize(seg["text"], channel, mp3, rate=v.get("rate", rate), pitch=v.get("pitch"))
        wav = workdir / f"voice_{i:03d}.wav"
        run(["-i", mp3, "-ar", "24000", "-ac", "1", wav])
        dur = probe_duration(wav)
        audio_parts += [wav, silence]
        all_words += [[a + t, b + t, w] for a, b, w in words]
        slots.append(dur + gap)
        t += dur + gap
        log(f"   voz {i + 1}/{len(segments)}: {dur:.1f}s")
    voice = workdir / "voice.wav"
    _concat(audio_parts, voice, workdir, "audio")
    total = probe_duration(voice)

    # 2) Tomas animadas, unidas con transiciones dentro de cada bloque
    seg_files, k, boundaries, cards, acc, cuts, ctas, hits = [], 0, [], [], 0.0, [], [], []
    for i, (seg, slot) in enumerate(zip(segments, slots)):
        n = max(1, math.ceil(slot / shot_len))
        base = slot / n
        shots, durs = [], []
        for j in range(n):
            kind, path = lib.next_asset(seg["visuals"], j)
            d = base + (xf if j < n - 1 else 0)
            sp = workdir / f"shot_{k:04d}.mp4"
            _shot(kind, path, d, size, sp, grade, rnd.choice(MOVES))
            tb = acc + j * base
            if path and Path(path).name.startswith("card_") and all(abs(tb - h[0]) > 2.5 for h in hits if h[1] == "boom"):
                hits.append((tb, "boom", 0.3))  # placa de dato: golpe grave al aparecer (no más de uno cada 2,5 s)
            shots.append(sp)
            durs.append(d)
            if j > 0:
                cuts.append(acc + j * base)
            k += 1
        sf = workdir / f"seg_{i:03d}.mp4"
        _xfade_join(shots, durs, sf, transitions, xf)
        seg_files.append(sf)
        if i > 0:
            boundaries.append(acc)
        if seg.get("onscreen"):
            cards.append((acc + 0.2, seg["onscreen"]))
        if seg.get("cta"):
            label = seg["cta"] if isinstance(seg["cta"], str) else CTA_LABEL.get(channel.get("language"), "SUBSCRIBE")
            chip = CTA_CHIP.get(channel.get("language")) if not isinstance(seg["cta"], str) else None
            ctas.append((acc + 0.1, acc + max(1.5, slot - 0.1), label, chip))
            hits += [(acc + 0.1, SFX_DIR / "pop.wav", 0.35), (acc + 0.8, SFX_DIR / "pop.wav", 0.25),
                     (acc + 0.45, SFX_DIR / "ding.wav", 0.18)]
        acc += slot
    if hook_title:
        cards.insert(0, (0.0, hook_title))
    for t0, _ in cards:  # textos en pantalla: un "pop" suave al entrar
        hits.append((t0 + 0.02, SFX_DIR / "pop.wav", 0.22))
    log(f"   {k} tomas animadas en {len(seg_files)} bloques")
    visuals = workdir / "visuals.mp4"
    _concat(seg_files, visuals, workdir, "segs")

    # 3) Subtítulos, textos en pantalla, destellos y barra de progreso
    ass = workdir / "subs.ass"
    flashes = boundaries + (cuts[1::3] if vertical else [])
    build_ass(all_words, ass, size, vertical, style.get("accent", "#FFD400"), cards=cards, flashes=flashes, ctas=ctas,
              lang=channel.get("language", "es"))
    vf = f"[0:v]ass={ass}:fontsdir={FONTS_DIR}"
    if vertical:
        acc_hex = style.get("accent", "#FFD400").lstrip("#")
        vf += f",drawbox=x=0:y=ih-14:w='iw*t/{total:.3f}':h=14:color=0x{acc_hex}@0.95:t=fill"
    vf += "[v]"

    # 4) Audio: voz + efectos + música/ambiente
    # en Shorts: "whoosh" cada dos cortes para más ritmo; en videos largos sólo al cambiar de bloque
    whooshes = sorted(boundaries + (cuts[::2] if vertical else []))
    boom = _boom(workdir)
    hits = [(t0, boom if w == "boom" else w, v) for t0, w, v in hits]
    sfx = _sfx_track(whooshes, total, workdir, ambience=(grade == "dark" and style.get("ambience", True)), hits=hits, loop=loop_music)
    music = _pick_music(channel)
    inputs = ["-i", visuals, "-i", voice, "-i", sfx]
    af = "[1:a]aresample=48000,aformat=channel_layouts=stereo[voz];[2:a]aresample=48000[fx]"
    mix = "[voz][fx]"
    if music:
        inputs += ["-stream_loop", "-1", "-i", music]
        fo = 0.1 if loop_music else 3
        af += (f";[3:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.09,"
               f"afade=t=out:st={max(total - fo, 0):.2f}:d={fo}[mus]")
        mix += "[mus]"
    n_in = mix.count("[")
    af += f";{mix}amix=inputs={n_in}:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    run(inputs + ["-filter_complex", f"{vf};{af}", "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
                  "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                  "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
    clean = workdir / "clean_frame.jpg"  # cuadro sin subtítulos para la miniatura
    run(["-ss", f"{total * 0.15:.2f}", "-i", visuals, "-frames:v", "1", clean])
    return {"duration": total, "credits": lib.credits, "shots": k, "clean_frame": clean}

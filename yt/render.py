"""Arma un video completo: voz + imágenes/clips + subtítulos + música."""
import math
import random
from pathlib import Path

from .config import FONTS_DIR, MUSIC_DIR, FPS
from .ffmpeg import run, probe_duration
from .media import MediaLibrary
from .subtitles import build_ass
from .tts import synthesize

GRADES = {
    "dark": ",eq=contrast=1.06:brightness=-0.05:saturation=0.80,vignette=PI/4.5",
    "neutral": ",eq=contrast=1.03:saturation=1.05",
}


def _shot(kind, src, dur, size, out: Path, grade: str, flip: bool):
    W, H = size
    g = GRADES.get(grade, "")
    common = ["-t", f"{dur:.3f}", "-an", "-r", FPS, "-c:v", "libx264", "-preset", "veryfast",
              "-crf", "21", "-pix_fmt", "yuv420p", out]
    if kind == "video":
        vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
              f"fps={FPS},setsar=1{g},format=yuv420p")
        run(["-stream_loop", "-1", "-i", src, "-vf", vf] + common)
    elif kind == "image":
        SW, SH = int(W * 1.18) // 2 * 2, int(H * 1.18) // 2 * 2
        x = f"(iw-{W})*(1-t/{dur:.3f})" if flip else f"(iw-{W})*t/{dur:.3f}"
        y = f"(ih-{H})*t/{dur:.3f}" if flip else f"(ih-{H})/2"
        vf = (f"scale={SW}:{SH}:force_original_aspect_ratio=increase,crop={SW}:{SH},"
              f"fps={FPS},crop={W}:{H}:x='{x}':y='{y}',setsar=1{g},format=yuv420p")
        run(["-loop", "1", "-framerate", FPS, "-i", src, "-vf", vf] + common)
    else:
        run(["-f", "lavfi", "-i", f"gradients=s={W}x{H}:c0=0x101018:c1=0x2a2a3a:speed=0.01:r={FPS}",
             "-vf", "format=yuv420p"] + common)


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


def render(segments, channel, size, workdir: Path, out: Path, media_cache: Path, log=print):
    vertical = size[1] > size[0]
    workdir.mkdir(parents=True, exist_ok=True)
    lib = MediaLibrary(media_cache, vertical)
    gap = 0.15 if vertical else 0.45
    shot_len = 3.2 if vertical else 5.0
    grade = channel.get("style", {}).get("grade", "neutral")

    # 1) Voz por segmento
    audio_parts, all_words, slots, t = [], [], [], 0.0
    silence = workdir / "gap.wav"
    run(["-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", f"{gap}", silence])
    for i, seg in enumerate(segments):
        mp3 = workdir / f"voice_{i:03d}.mp3"
        dur, words = synthesize(seg["text"], channel, mp3)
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

    # 2) Tomas visuales
    shots, k = [], 0
    for i, (seg, slot) in enumerate(zip(segments, slots)):
        n = max(1, math.ceil(slot / shot_len))
        for j in range(n):
            kind, path = lib.next_asset(seg["visuals"], j)
            sp = workdir / f"shot_{k:04d}.mp4"
            _shot(kind, path, slot / n, size, sp, grade, flip=(k % 2 == 1))
            shots.append(sp)
            k += 1
    log(f"   {len(shots)} tomas renderizadas")
    visuals = workdir / "visuals.mp4"
    _concat(shots, visuals, workdir, "shots")

    # 3) Subtítulos + mezcla final
    ass = workdir / "subs.ass"
    build_ass(all_words, ass, size, vertical, channel.get("style", {}).get("accent", "#FFD400"))
    music = _pick_music(channel)
    inputs = ["-i", visuals, "-i", voice]
    vf = f"[0:v]ass={ass}:fontsdir={FONTS_DIR}[v]"
    if music:
        inputs += ["-stream_loop", "-1", "-i", music]
        af = (f"[1:a]aresample=48000[voz];[2:a]aresample=48000,volume=0.09,afade=t=out:st={max(total - 3, 0):.2f}:d=3[mus];"
              f"[voz][mus]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    else:
        af = "[1:a]aresample=48000,loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    run(inputs + ["-filter_complex", f"{vf};{af}", "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
                  "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                  "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
    clean = workdir / "clean_frame.jpg"  # cuadro sin subtítulos para la miniatura
    run(["-ss", f"{total * 0.15:.2f}", "-i", visuals, "-frames:v", "1", clean])
    return {"duration": total, "credits": lib.credits, "shots": len(shots), "clean_frame": clean}

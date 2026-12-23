"""Render de Shorts con muñecos estilo anime (engine: "muneco").

Bloque (segment):
  text      lo que dice la voz
  bg        "rays:orange" | "rays:blue" | "dark:green" | "sea:sunset" | "deck:night" | "battle:red" | "city:purple"
  chars     [{"c": "barbablanca", "x": 0.3, "s": 1.0, "pose": "cross", "face": "angry", "look": 0.3,
              "aura": "#9FE3FF", "enter": "pop"|"left"|"right"|"up", "shadow": True (silueta con ojos rojos)}]
  shot      "full" | "medium" | "close" | "auto" (por defecto: corta a mitad de frase de plano general a primer plano)
  focus     índice del personaje al que mira la cámara (0)
  big       título 3D ("800 AÑOS"); big_at (0..1) cuándo aparece
  sfx_text  onomatopeya ("¡BOOM!"); sfx_at (0..1)
  chip      etiqueta chica arriba ("RONDA 1 · FUERZA")
  props     [{"i": "fruit", "x": 0.5, "y": 0.4, "s": 2.0}]  íconos grandes en escena
  fx        ["flash", "shake", "slash", "quake", "speed", "impact", "dark"]
  round     ronda activa de la barra de arriba; result: color con el que se marca la ronda al terminar el bloque
  cta       llamado a suscribirse (botón animado)
Short: bar = {"icons": ["fist", "fruit", ...]} barra de rondas arriba (la última, "?", es el veredicto).
"""
from __future__ import annotations

import math
import random
import subprocess
from pathlib import Path

import cairo
import numpy as np

from ..config import FPS
from ..numeros import digitos
from ..stickman.engine import CHILL, MUSIC_DIR, MUSIC_TITLES, MUSIC_VOL, SR, TENSE, Mixer, _bump, _load
from ..stickman.gfx import Pen, clamp, ease, ease_back, ease_out
from ..stickman.scenery import draw_cta
from ..tts import synthesize
from . import art
from .chars import POSES, Muneco, blend, col, line, paint, rr
from .text import caption_groups, caption_sprite, sprite, title3d

W, H = 1080, 1920
GY = int(H * 0.87)  # piso en plano general
BAR_Y = 92
SY = 1.0  # escala vertical de la interfaz (1 en Shorts; 0,56 en videos largos 16:9)


def _set_size(size):
    """Shorts 1080x1920 o video largo 1920x1080: el mismo motor, con la interfaz acomodada."""
    global W, H, GY, BAR_Y, SY
    W, H = size or (1080, 1920)
    GY = int(H * 0.87)
    SY = H / 1920
    BAR_Y = int(92 * SY) if W > H else 92


def _shots(seg, D, words):
    """Planos del bloque: [(t0, t1, tipo)]. Por defecto corta a mitad de frase (ritmo de ~1,5-2 s por plano)."""
    shot = seg.get("shot", "auto")
    if isinstance(shot, list):
        n = len(shot)
        return [(D * i / n, D * (i + 1) / n, s) for i, s in enumerate(shot)]
    first = "full" if shot == "auto" else shot
    if shot != "auto" or D < 2.4 or seg.get("cta"):
        return [(0, D, first)]
    cut = D / 2
    if words:  # cortar justo en el arranque de una palabra cerca de la mitad
        cut = min((w[0] for w in words), key=lambda x: abs(x - D / 2))
        cut = clamp(cut, 0.9, D - 0.8)
    n_chars = len(seg.get("chars", []))
    second = "close" if n_chars <= 1 else "medium"
    return [(0, cut, first), (cut, D, second)]


def _char_pos(ch, n, i):
    if "x" in ch:
        return ch["x"]
    return [0.5] if n == 1 else [0.3, 0.72] if n == 2 else [0.2, 0.5, 0.8]


IMPACT_LEN = 0.09  # ~3 cuadros a 30 fps


def render_short(sh, channel, size, workdir: Path, out: Path, log=print, hook_title=None):
    workdir.mkdir(parents=True, exist_ok=True)
    _set_size(size)
    segs = sh["segments"]
    lang = channel.get("language", "es")
    rate = sh.get("voice_rate") or channel.get("voice_rate_short") or channel.get("voice_rate")
    rnd = random.Random(sh.get("title", "x"))

    # 1) voz por bloque
    gap = 0.02
    words, starts, durs, voices, seg_words, t = [], [], [], [], [], 0.0
    for i, seg in enumerate(segs):
        mp3 = workdir / f"v{i:03d}.mp3"
        v = {"rate": _bump(rate, 8), "pitch": channel.get("cta_pitch", "+10Hz")} if seg.get("cta") else {}
        _, w = synthesize(seg["text"], channel, mp3, rate=v.get("rate", rate), pitch=v.get("pitch"))
        arr = _load(mp3)
        if w:
            s0 = max(0.0, w[0][0] - 0.05)
            e0 = min(len(arr) / SR, w[-1][1] + 0.12)
            arr = arr[int(s0 * SR):int(e0 * SR)]
            w = [[a - s0, b - s0, x] for a, b, x in w]
        d = len(arr) / SR + gap
        voices.append(arr)
        seg_words.append(w)
        words += [[a + t, b + t, x] for a, b, x in w]
        starts.append(t)
        durs.append(d)
        t += d
    loop = bool(sh.get("loop_music"))
    total = t + (0.05 if loop else 0.5)
    log(f"   voz: {len(segs)} bloques, {total:.1f}s")

    # 2) planos y estado de cada personaje (continuidad de pose y lugar entre bloques)
    shots = [_shots(seg, durs[i], seg_words[i]) for i, seg in enumerate(segs)]
    figs, prev_pose = {}, {}
    seg_chars = []
    for i, seg in enumerate(segs):
        lst = []
        chars = seg.get("chars", [])
        for j, ch in enumerate(chars):
            key = ch["c"]
            cid = ch.get("id", key)
            fk = (cid, tuple(sorted(ch.get("over", {}).items())))  # transformación (Gear 5, Super Saiyan...) = otro dibujo
            if fk not in figs:
                figs[fk] = Muneco(key, **ch.get("over", {}))
            pose = POSES.get(ch.get("pose", "idle"), POSES["idle"])
            pos = _char_pos(ch, len(chars), j)
            base = 1.0 if len(chars) == 1 else 0.84 if len(chars) == 2 else 0.66
            fg = figs[fk]
            fit = (GY - H * 0.31) / (fg.leg + fg.torso + fg.head_h + 70)  # que la cabeza no quede bajo el título
            lst.append(dict(spec=ch, fig=fg, pose=pose, from_pose=prev_pose.get(cid, pose), x=pos[j] if isinstance(pos, list) else pos,
                            s=min(base, fit) * ch.get("s", 1.0), new=cid not in prev_pose))
            prev_pose[cid] = pose
        seg_chars.append(lst)

    # 3) sonido: voz + música + efectos
    mix = Mixer(total)
    for i, arr in enumerate(voices):
        mix.add_array(arr, starts[i], 1.0)
    music = sh.get("music")
    ok = [c for c in CHILL if (MUSIC_DIR / f"{c}.mp3").exists()]
    if (not music or music in TENSE or not (MUSIC_DIR / f"{music}.mp3").exists()) and ok:
        music = ok[sum(map(ord, str(sh.get("title", "")))) % len(ok)]
    mpath = MUSIC_DIR / f"{music}.mp3"
    credits = []
    if mpath.exists():
        m = _load(mpath, "highpass=f=180,lowpass=f=10000,loudnorm=I=-20:TP=-2")
        n = int(total * SR)
        m = np.tile(m, (int(math.ceil(n / len(m))), 1))[:n]
        f = int((0.06 if loop else 2.0) * SR)
        m[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
        mix.add_array(m, 0, sh.get("music_volume", channel.get("music_volume", MUSIC_VOL * 1.15)))
        credits.append(f"Música: \"{MUSIC_TITLES.get(music, music)}\" Kevin MacLeod (incompetech.com), CC BY 4.0"
                       if lang == "es" else
                       f"Music: \"{MUSIC_TITLES.get(music, music)}\" Kevin MacLeod (incompetech.com), CC BY 4.0")
    for i, seg in enumerate(segs):
        t0, D = starts[i], durs[i]
        fx = seg.get("fx", [])
        for (a, _, _) in shots[i][1:] if i else shots[i][1:]:
            mix.add("whoosh2", t0 + a - 0.05, 0.25)
        if i:
            mix.add("whoosh1", t0 - 0.06, 0.3)
        if seg.get("big"):
            mix.add("pop", t0 + D * seg.get("big_at", 0.0) + 0.02, 0.5)
        if seg.get("sfx_text"):
            mix.add("hit_heavy", t0 + D * seg.get("sfx_at", 0.3), 0.55)
        if "flash" in fx or "impact" in fx:
            mix.add("hit", t0 + 0.02, 0.5)
        if "quake" in fx:
            mix.add("stones", t0 + 0.05, 0.6)
        if "slash" in fx:
            mix.add("whoosh1", t0 + D * 0.2, 0.6)
        if seg.get("result"):
            mix.add("ding", t0 + D - 0.35, 0.45)
    audio = workdir / "mix.wav"
    mix.write(audio, total)

    # 4) barra de rondas: estado por bloque
    bar = sh.get("bar") or {}
    icons = bar.get("icons", [])
    results, state, active = {}, [], None
    for i, seg in enumerate(segs):
        if "round" in seg:
            active = seg["round"]
        state.append((dict(results), active, i >= bar.get("from", 0) and not seg.get("loop_bridge")))
        if seg.get("result"):
            results[seg.get("round", active)] = seg["result"]

    groups = caption_groups(digitos(words, lang))  # números en cifras: "dos mil diecisiete" -> 2017
    accent = channel.get("style", {}).get("accent", "#FF3D6E")
    brand = channel.get("brand", "")

    # 5) cuadros
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", str(audio),
           "-vf", f"drawbox=x=0:y=ih-12:w='iw*t/{total:.3f}':h=12:color=0x{accent.lstrip('#')}@0.95:t=fill",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR),
           "-shortest", "-movflags", "+faststart", str(out)]
    import os
    stills = [float(x) for x in os.environ.get("MUNECO_STILLS", "").split(",") if x.strip()]  # prueba rápida: sólo esos cuadros
    if stills:
        cmd = ["cat"]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL if stills else None)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    clean = workdir / "clean_frame.png"
    nframes = int(total * FPS)
    clean_at = int(nframes * 0.12)
    gi = 0
    try:
        frames = [int(x * FPS) for x in stills if x * FPS < nframes] if stills else range(nframes)
        for fi in frames:
            t = fi / FPS
            gi = 0 if stills else gi
            i = max(0, min(len(segs) - 1, int(np.searchsorted(starts, t, side="right") - 1)))
            seg, D, tl = segs[i], durs[i], t - starts[i]
            fx = seg.get("fx", [])
            # plano actual
            si = 0
            for k, (a, b, _) in enumerate(shots[i]):
                if tl >= a:
                    si = k
            s0, s1, kind = shots[i][si]
            ts = tl - s0
            chars = seg_chars[i]
            # cámara
            focus = chars[min(seg.get("focus", 0), len(chars) - 1)] if chars else None
            z, cx, cy = 1.0, W / 2, H / 2
            if focus and kind in ("medium", "close"):
                fig, sc = focus["fig"], focus["s"]
                fx_, fy_ = focus["x"] * W, GY + fig.head_point(focus["pose"])[1] * sc
                if kind == "close":  # cara + hombros, con aire arriba para el título
                    if W > H:  # video largo: plano más abierto y la cara más abajo, para que no la tape el título
                        z = clamp(210 / (fig.head_w * sc), 1.15, 2.0)
                        cx, cy = fx_, fy_ + H * 0.05 / z  # cara al 45 % de la altura
                    else:
                        z = clamp(330 / (fig.head_w * sc), 1.4, 3.0)
                        cx, cy = fx_, fy_ - H * 0.05 / z
                else:
                    z = clamp(1.55 * (1.0 / max(0.8, sc)), 1.35, 2.1)
                    cx, cy = fx_, fy_ + (H * 0.08 if W > H else 240) / z
            elif chars and len(chars) <= 2 and kind == "full":  # pies fuera de cuadro y cabeza bajo el título (como la referencia)
                z, cy = 1.2, H * 0.477
            z *= 1 + 0.045 * (ts / max(0.5, s1 - s0))  # empuje lento
            punch = 0.07 * (1 - ease_out(clamp(ts / 0.22))) if (si or i) else 0
            z *= 1 + punch
            # golpe con onomatopeya: zoom seco + temblor justo en el impacto (y «impact frame» más abajo)
            hit = tl - D * seg.get("sfx_at", 0.3) if seg.get("sfx_text") else -1
            if 0 <= hit < 0.35:
                z *= 1 + 0.12 * (1 - ease_out(clamp(hit / 0.35)))
            shake = (0, 0)
            if ("shake" in fx or "quake" in fx or "impact" in fx) and tl < 0.5:
                k = (1 - tl / 0.5) * 18
                shake = (math.sin(t * 90) * k, math.cos(t * 77) * k)
            if 0 <= hit < 0.3:
                k = (1 - hit / 0.3) * 22
                shake = (shake[0] + math.sin(t * 95) * k, shake[1] + math.cos(t * 81) * k)
            # mundo
            ctx.identity_matrix()
            art.background(ctx, W, H, GY, seg.get("bg", "rays:orange"), t)
            ctx.save()
            ctx.translate(W / 2 + shake[0], H / 2 + shake[1])
            ctx.scale(z, z)
            ctx.translate(-cx, -cy)
            if "dark" in fx:
                art.glow(ctx, W / 2, H * 0.5, W * 0.9, (0.35, 0.1, 0.55), 0.5)
            for c_ in chars:
                spec, fig = c_["spec"], c_["fig"]
                u = ease(clamp(tl / 0.28))
                pose = blend(c_["from_pose"], c_["pose"], u)
                x, sc = c_["x"] * W, c_["s"]
                dx, dy, k_in = 0, 0, 1.0
                ent = spec.get("enter")
                if ent and tl < 0.35:
                    e = ease_out(clamp(tl / 0.35))
                    dx = {"left": -W * 0.7, "right": W * 0.7}.get(ent, 0) * (1 - e)
                    dy = (H * 0.5 if ent == "up" else 0) * (1 - e)
                    k_in = 0.75 + 0.25 * ease_back(clamp(tl / 0.3)) if ent == "pop" else 1.0
                if spec.get("aura"):
                    _aura(ctx, x + dx, GY + dy, fig, sc, spec["aura"], t)
                # sombra en el piso
                ctx.save()
                ctx.translate(x + dx, GY + dy + 6)
                ctx.scale(1, 0.16)
                art.glow(ctx, 0, 0, 260 * sc * fig.Wf, (0, 0, 0), 0.4)
                ctx.restore()
                ctx.save()
                ctx.translate(x + dx, GY + dy)
                ctx.scale(sc * k_in, sc * k_in)
                blink = (t + hash(spec["c"]) % 7 * 0.37) % 3.4 < 0.11
                talk = 0.0
                if spec.get("shadow"):
                    ctx.push_group()
                    fig.draw(ctx, pose, spec.get("face"), t, spec.get("look", 0.0), blink, talk)
                    pat = ctx.pop_group()
                    ctx.set_source_rgba(0.05, 0.03, 0.06, 0.96)
                    ctx.mask(pat)
                    hx_, hy_ = fig.head_point(pose)
                    for sgn in (-1, 1):
                        art.glow(ctx, sgn * fig.head_w * 0.2, hy_ - 4, 26, (1, 0.1, 0.1), 0.9)
                        ctx.arc(sgn * fig.head_w * 0.2, hy_ - 4, 9, 0, 2 * math.pi)
                        ctx.set_source_rgb(1, 0.2, 0.2)
                        ctx.fill()
                else:
                    fig.draw(ctx, pose, spec.get("face"), t, spec.get("look", 0.0), blink, talk)
                ctx.restore()
            for p in seg.get("props", []):
                pop = ease_back(clamp((tl - D * p.get("at", 0)) / 0.3))
                if pop > 0.01:
                    bob = math.sin(t * 2.2 + p.get("x", 0.5) * 5) * 8
                    art.icon(ctx, p["i"], p.get("x", 0.5) * W, p.get("y", 0.4) * H + bob, p.get("s", 2.0) * pop, t)
            ctx.restore()
            # efectos de pantalla
            if "speed" in fx or "impact" in fx:
                art.speedlines(ctx, W, H, t, alpha=0.35)
            if "slash" in fx:
                art.slash(ctx, W, H, (tl - D * 0.18) / 0.5)
            if "quake" in fx:
                art.cracks(ctx, W, H, tl / D)
            if seg.get("bg", "").startswith("rays") or "sparkle" in fx:
                art.sparkles(ctx, W, H, t)
            art.vignette(ctx, W, H, 0.28)
            # UI: barra de rondas, marca, chip, título, onomatopeya
            res, act, show = state[i]
            if icons and show:
                _bar(ctx, icons, res, act, t)
            if brand:
                s = sprite(brand, 44, "#FFFFFF", "#000000", 0, "title")
                ctx.set_source_surface(s, W / 2 - s.get_width() / 2, (250 if icons else 70) * SY)
                ctx.paint_with_alpha(0.32)
            if seg.get("chip"):
                s = sprite(seg["chip"], 46, "#FFFFFF", "#000000", 0, "cap")
                y = (330 if icons else 150) * SY
                w = s.get_width() + 30
                rr(ctx, W / 2 - w / 2, y, w, s.get_height() - 4, 26)
                ctx.set_source_rgba(0.08, 0.06, 0.1, 0.78)
                ctx.fill()
                ctx.set_source_surface(s, W / 2 - s.get_width() / 2, y - 2)
                ctx.paint()
            if seg.get("big"):
                tb = tl - D * seg.get("big_at", 0.0)
                if tb >= 0:
                    spr = title3d(seg["big"], seg.get("big_size", 150))
                    k = ease_back(clamp(tb / 0.28)) if (i or tb > 0.0) else 1
                    k = max(k, 0.001)
                    y = (470 if icons else 330) * max(SY, 0.72) + math.sin(t * 2.6) * 6
                    _sprite(ctx, spr, W / 2, y, k, -0.02 + math.sin(t * 1.8) * 0.01)
            if 0 <= hit < IMPACT_LEN:  # «impact frame» de anime: colores invertidos + líneas de impacto, 2-3 cuadros
                ctx.identity_matrix()
                ctx.set_operator(cairo.OPERATOR_DIFFERENCE)
                ctx.set_source_rgb(1, 1, 1)
                ctx.paint()
                ctx.set_operator(cairo.OPERATOR_HSL_SATURATION)  # negativo en blanco y negro
                ctx.set_source_rgb(0.5, 0.5, 0.5)
                ctx.paint()
                ctx.set_operator(cairo.OPERATOR_OVERLAY)  # más contraste
                ctx.paint_with_alpha(1.0)
                ctx.set_operator(cairo.OPERATOR_OVER)
                hx, hy = W * seg.get("sfx_x", 0.42), H * seg.get("sfx_y", 0.36)
                rnd = random.Random(int(t * FPS))
                for _ in range(34):
                    a = rnd.uniform(0, 2 * math.pi)
                    r0, w0 = rnd.uniform(0.18, 0.32) * H, rnd.uniform(0.012, 0.03)
                    ctx.move_to(hx + math.cos(a) * r0, hy + math.sin(a) * r0)
                    ctx.line_to(hx + math.cos(a - w0) * H * 1.2, hy + math.sin(a - w0) * H * 1.2)
                    ctx.line_to(hx + math.cos(a + w0) * H * 1.2, hy + math.sin(a + w0) * H * 1.2)
                    ctx.close_path()
                ctx.set_source_rgba(0, 0, 0, 0.85)
                ctx.fill()
            if seg.get("sfx_text"):
                tb = tl - D * seg.get("sfx_at", 0.3)
                if 0 <= tb < 1.3:
                    spr = sprite(seg["sfx_text"], 140, "#FFFFFF", "#141414", 14, "title")
                    k = ease_back(clamp(tb / 0.18)) * (1 + 0.04 * math.sin(tb * 30) * (1 - clamp(tb / 0.4)))
                    a = 1 - clamp((tb - 1.0) / 0.3)
                    _sprite(ctx, spr, W * seg.get("sfx_x", 0.42), H * seg.get("sfx_y", 0.36), k, -0.16, a)
            if seg.get("cta"):
                ctx.save()
                if W > H:  # video largo: el botón (pensado para 1080 de ancho) centrado y más arriba
                    ctx.translate((W - 1080) / 2, -230)
                else:
                    ctx.translate(0, 60)
                draw_cta(Pen(ctx, 0, amp=0), tl, D, lang)
                ctx.restore()
            # subtítulos palabra por palabra
            while gi < len(groups) - 1 and t >= groups[gi + 1][0][0]:
                gi += 1
            g = groups[gi]
            if g[0][0] - 0.05 <= t <= g[-1][1] + 0.35:
                hi = max([k for k, w in enumerate(g) if t >= w[0]] or [0])
                spr = caption_sprite(tuple(w[2] for w in g), hi)
                kpop = 1 + 0.06 * (1 - ease_out(clamp((t - g[0][0]) / 0.12)))
                _sprite(ctx, spr, W / 2, H * (0.86 if W > H else 0.735), kpop * min(1.0, (W - 80) / spr.get_width()))
            if "flash" in fx and tl < 0.14:
                ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - tl / 0.14))
                ctx.paint()
            surf.flush()
            if fi == clean_at:
                surf.write_to_png(str(clean))
            if stills:
                surf.write_to_png(str(out.with_name(f"still_{fi:05d}.png")))
                continue
            proc.stdin.write(surf.get_data())
            if fi % (FPS * 10) == 0:
                log(f"   cuadro {fi}/{nframes}")
    finally:
        proc.stdin.close()
        proc.wait()
    if proc.returncode != 0:
        raise RuntimeError("ffmpeg falló al codificar el video de muñecos")
    return {"duration": total, "credits": credits, "shots": sum(len(s) for s in shots), "clean_frame": clean}


def _sprite(ctx, spr, x, y, k=1.0, rot=0.0, alpha=1.0):
    if k <= 0.01 or alpha <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(k, k)
    ctx.set_source_surface(spr, -spr.get_width() / 2, -spr.get_height() / 2)
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def _bar(ctx, icons, results, active, t):
    n = len(icons)
    size, gap = 118, 18
    x0 = W / 2 - (n * size + (n - 1) * gap) / 2
    for k, ic in enumerate(icons):
        x = x0 + k * (size + gap)
        on = k == active
        done = results.get(k)
        sc = 1.08 + 0.03 * math.sin(t * 6) if on else 1.0
        ctx.save()
        ctx.translate(x + size / 2, BAR_Y + size / 2)
        ctx.scale(sc, sc)
        if on:
            art.glow(ctx, 0, 0, size * 0.95, (1, 0.85, 0.2), 0.55)
        rr(ctx, -size / 2, -size / 2, size, size, 24)
        fill = col(done) if done else ((0.98, 0.78, 0.15) if on else (0.13, 0.11, 0.17))
        paint(ctx, fill, lw=5, grad=0.12, ink=(1, 0.92, 0.5) if on else (0.05, 0.04, 0.06))
        ic_ = "question" if ic == "?" else ic
        art.icon(ctx, ic_, 0, 0, 0.82, t)
        if done:  # tilde de ronda terminada
            line(ctx, [(-size * 0.32, size * 0.32), (size * 0.34, -size * 0.32)], 9, (1, 1, 1), 0.85)
        # número chico arriba a la izquierda
        ctx.arc(-size / 2 + 8, -size / 2 + 8, 19, 0, 2 * math.pi)
        paint(ctx, (1, 0.85, 0.2) if on else (0.25, 0.22, 0.3), lw=3)
        s = sprite(str(k + 1) if ic != "?" else "?", 26, "#141414" if on else "#FFFFFF", "#000000", 0, "cap")
        ctx.set_source_surface(s, -size / 2 + 8 - s.get_width() / 2, -size / 2 + 8 - s.get_height() / 2)
        ctx.paint()
        ctx.restore()


def _aura(ctx, x, gy, fig, sc, color, t):
    """Aura de poder detrás del muñeco: resplandor + llamas que suben."""
    c_ = col(color)
    core = tuple(min(1, v * 0.45 + 0.6) for v in c_)
    hgt = (fig.leg + fig.torso + fig.head_h + 120) * sc
    wid = fig.sh_w * sc
    art.glow(ctx, x, gy - hgt * 0.5, hgt * 0.62, c_, 0.5)
    from .chars import smooth
    for layer, (wk, hk, cc, al) in enumerate(((1.0, 1.0, c_, 0.3), (0.6, 0.8, core, 0.32))):
        for j in range(9):
            ph = t * (2.4 + 0.3 * j) + j * 1.7 + layer
            ax = x + (j - 4) * wid * 0.26 * wk
            h = hgt * hk * (0.6 + 0.4 * (1 - abs(j - 4) / 4)) * (0.9 + 0.12 * math.sin(ph * 1.3))
            w = wid * 0.3 * wk
            sway = math.sin(ph) * 22 * sc
            smooth(ctx, [(ax - w, gy), (ax - w * 0.8 + sway * 0.3, gy - h * 0.35), (ax - w * 0.3 + sway * 0.8, gy - h * 0.75),
                         (ax + sway * 1.4, gy - h), (ax + w * 0.3 + sway * 0.8, gy - h * 0.72), (ax + w * 0.8 + sway * 0.3, gy - h * 0.32),
                         (ax + w, gy)], k=0.2)
            ctx.set_source_rgba(*cc, al)
            ctx.fill()

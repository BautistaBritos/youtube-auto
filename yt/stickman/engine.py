"""Motor 'Stickman vs la Historia': guion por bloques -> Short animado (voz, dibujos, cámara, efectos, música).

Cada bloque del guion (segment) describe: texto narrado, escena, actores con acciones, objetos, efectos,
reloj/medidor de supervivencia y un texto 'pop'. La duración de cada bloque la marca la voz.
"""
import math
import random
import subprocess
from pathlib import Path

import cairo
import numpy as np

from ..config import FONTS_DIR, FPS, ROOT
from ..ffmpeg import run, probe_duration
from ..subtitles import build_ass
from ..tts import synthesize
from .actors import ANIMALS, POSES, Stickman, draw_prop
from .gfx import Pen, clamp, draw_sprite, ease, ease_back, ease_out, lerp, text_sprite
from .scenery import GY, H, W, Scene, bubble_icon, burst, draw_set_prop, dust, fx_overlay, hud, speedlines

SFX_DIR = ROOT / "assets" / "sfx"
MUSIC_DIR = ROOT / "assets" / "music" / "stickman"
SR = 48000
MUSIC_TITLES = {
    "monkeys-spinning-monkeys": "Monkeys Spinning Monkeys", "fluffing-a-duck": "Fluffing a Duck",
    "sneaky-snitch": "Sneaky Snitch", "jaunty-gumption": "Jaunty Gumption",
    "volatile-reaction": "Volatile Reaction", "meatball-parade": "Meatball Parade",
}
CTA_LABEL = {"es": "SUSCRIBITE  +  LIKE", "en": "SUBSCRIBE  +  LIKE"}
DEFAULT_SCALE = {"stickman": 1.0, "trex": 0.85, "longneck": 0.68, "mammoth": 0.72, "sabercat": 0.85, "ptero": 0.8}
HEIGHT = {"stickman": 330, "trex": 560, "longneck": 790, "mammoth": 450, "sabercat": 320, "ptero": 120}
WORLD_SCALE = 1.3  # todo más grande: en el celular se ve mejor
MOVES = {"walk", "run", "flee", "chase", "sneak"}


# ============================================================================ audio
def _load(path: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()


class Mixer:
    def __init__(self, total):
        self.buf = np.zeros((int(total * SR) + SR, 2), dtype=np.float32)
        self.cache = {}

    def add(self, name, t, vol=1.0, dur=None, loop=False, fade=0.3):
        p = SFX_DIR / f"{name}.wav"
        if not p.exists():
            return
        if name not in self.cache:
            self.cache[name] = _load(p)
        clip = self.cache[name]
        if loop and dur:
            n = int(dur * SR)
            reps = int(math.ceil(n / max(1, len(clip))))
            clip = np.tile(clip, (reps, 1))[:n].copy()
            f = min(int(fade * SR), n // 2)
            if f:
                ramp = np.linspace(0, 1, f, dtype=np.float32)[:, None]
                clip[:f] *= ramp
                clip[-f:] *= ramp[::-1]
        elif dur:
            clip = clip[:int(dur * SR)]
        i = int(max(0, t) * SR)
        j = min(len(self.buf), i + len(clip))
        if j > i:
            self.buf[i:j] += clip[:j - i] * vol

    def add_array(self, arr, t, vol=1.0):
        i = int(max(0, t) * SR)
        j = min(len(self.buf), i + len(arr))
        self.buf[i:j] += arr[:j - i] * vol

    def write(self, out: Path, total):
        b = self.buf[:int(total * SR)]
        peak = float(np.abs(b).max() or 1)
        if peak > 0.98:
            b = b * (0.98 / peak)
        pcm = (np.clip(b, -1, 1) * 32767).astype("<i2")
        import wave
        with wave.open(str(out), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(pcm.tobytes())


# ============================================================================ actores en el tiempo
class ActorTrack:
    """Estado de un actor dentro de un bloque: posición, pose, expresión, etc."""

    def __init__(self, spec, prev_x, D, rnd):
        self.s = spec
        self.type = spec.get("type", "stickman")
        self.id = spec.get("id", self.type)
        self.do = spec.get("do", "idle")
        self.D = D
        self.scale = spec.get("scale", DEFAULT_SCALE.get(self.type, 1.0)) * WORLD_SCALE
        x0 = spec.get("x")
        self.x0 = (x0 * W) if x0 is not None else (prev_x if prev_x is not None else W / 2)
        to = spec.get("to")
        self.x1 = to * W if to is not None else self.x0
        self.y = spec.get("y", 0.35)  # altura de vuelo (0 arriba .. 1 piso), sólo pterodáctilo
        self.start = spec.get("start", 0.0)  # fracción del bloque en que arranca la acción
        self.until = spec.get("until", 0.85 if self.do in MOVES else 1.0)
        self.seed = rnd.uniform(0, 3)
        if self.type == "stickman":
            self.fig = Stickman(outfit=spec.get("outfit", "caveman"), band=spec.get("band", "#E53935"),
                                color=spec.get("color", "#FFFFFF"))
        else:
            self.fig = ANIMALS[self.type](**({"color": spec["color"]} if spec.get("color") else {}))
        f = spec.get("facing")
        if f:
            self.facing = 1 if f == "right" else -1
        elif self.x1 != self.x0:
            self.facing = 1 if self.x1 > self.x0 else -1
        else:
            self.facing = 1 if self.x0 < W / 2 else -1
        self.steps = []  # tiempos de pisadas (para sonido)

    def progress(self, tl):
        a = self.start * self.D
        b = max(a + 0.01, self.until * self.D)
        return clamp((tl - a) / (b - a))

    def x_at(self, tl):
        p = self.progress(tl)
        k = p if self.do in ("run", "flee", "chase", "fly") else ease(p)
        return lerp(self.x0, self.x1, k)

    def end_x(self):
        return self.x1

    def head_pos(self, tl):
        x = self.x_at(tl)
        return x, GY - HEIGHT.get(self.type, 300) * self.scale - 70

    def draw(self, pen: Pen, tl, t):
        c = pen.c
        x = self.x_at(tl)
        moving = self.do in MOVES and self.x1 != self.x0 and 0 < self.progress(tl) < 1
        dist = abs(x - self.x0)
        c.save()
        if self.type == "ptero":
            yy = lerp(150, GY - 200, self.y) + math.sin(t * 3 + self.seed) * 25
            c.translate(x, yy)
            c.scale(self.scale * self.facing, self.scale)
            self.fig.draw(pen, t + self.seed)
            c.restore()
            return
        c.translate(x, GY + 4)
        c.scale(self.scale * self.facing, self.scale)
        if self.type == "stickman":
            self._draw_stick(pen, tl, t, moving, dist)
        else:
            run_ = self.do in ("run", "chase", "flee")
            phase = dist / (60 if run_ else 45) / self.scale
            jaw, head_up = 0.0, 0.0
            if self.do == "roar":
                u = self.progress(tl)
                k = clamp((u - 0.1) / 0.15) * (1 - clamp((u - 0.75) / 0.2))
                jaw, head_up = k, k * 0.28
            elif self.do in ("chase", "eat"):
                jaw = 0.35 + 0.35 * math.sin(t * 6)
            elif self.do == "idle" and self.type == "trex":
                jaw = 0.12 + 0.1 * math.sin(t * 1.7)
            kw = dict(phase=phase, walking=moving)
            if self.type in ("trex", "sabercat"):
                kw["jaw"] = jaw
            if self.type == "trex":
                kw["head_up"] = head_up
            if self.type == "longneck":
                kw["chew"] = self.do == "eat"
            self.fig.draw(pen, t + self.seed, **kw)
        c.restore()

    def _draw_stick(self, pen, tl, t, moving, dist):
        s = self.s
        do = self.do
        u = self.progress(tl)
        expr = s.get("face")
        prop = s.get("prop")
        rot, lift, sweat = 0.0, 0.0, False
        pose_name = s.get("pose", "stand")
        pose = dict(POSES.get(pose_name, POSES["stand"]))
        breathe = math.sin(t * 2.4 + self.seed)
        pose["lean"] += breathe * 1.5
        if do in MOVES and moving:
            run_ = do in ("run", "flee", "chase")
            pose = Stickman.gait(dist / (52 if run_ else 40), run=run_)
            if do == "sneak":
                pose = Stickman.blend(pose, POSES["crouch"], 0.4)
            expr = expr or ("scared" if do == "flee" else "normal")
            sweat = do == "flee"
        elif do == "jump":
            hops = s.get("hops", 2)
            ph = (u * hops) % 1
            lift = math.sin(ph * math.pi) * 170
            pose = Stickman.blend(POSES["crouch"], POSES["cheer"], clamp(math.sin(ph * math.pi) * 2))
            expr = expr or "happy"
        elif do in ("fall", "die", "trip"):
            k = ease(clamp((u - 0.15) / 0.2))
            rot = -95 * k
            pose = Stickman.blend(POSES["scared"], POSES["lie"], k)
            expr = expr or ("dead" if do == "die" and k > 0.9 else ("shock" if k < 0.9 else "dead"))
            if do == "trip":
                expr = s.get("face") or ("shock" if k < 0.9 else "sad")
        elif do == "lie" or do == "sleep":
            rot = -92
            pose = dict(POSES["lie"])
            pose["lean"] += breathe * 2
            expr = expr or ("sleep" if do == "sleep" else "sad")
        elif do == "shiver":
            pose = Stickman.blend(POSES["stand"], POSES["think"], 0.5)
            pose["bs"], pose["be"], pose["fs"], pose["fe"] = 40, 100, 45, 110
            c = pen.c
            c.translate(math.sin(t * 60) * 3, 0)
            expr = expr or "cold"
        elif do == "eat":
            pose = dict(POSES["hold"])
            pose["fs"] = 40 + 25 * (0.5 + 0.5 * math.sin(t * 8))
            pose["fe"] = 110 + 20 * (0.5 + 0.5 * math.sin(t * 8))
            expr = expr or "eat"
            prop = prop or "meat"
        elif do == "throw":
            k = clamp((u - 0.25) / 0.2)
            wind = dict(POSES["stand"], fs=-120, fe=-20, lean=-10)
            rel = dict(POSES["point"], lean=12)
            pose = Stickman.blend(wind, rel, ease_out(k)) if u > 0.25 else Stickman.blend(POSES["stand"], wind,
                                                                                            ease(u / 0.25))
            expr = expr or "angry"
            if u > 0.42:
                prop = None
        elif do == "wave":
            pose = dict(POSES["wave"])
            pose["fe"] += math.sin(t * 10) * 28
            expr = expr or "happy"
        elif do == "cheer":
            lift = abs(math.sin(t * 7)) * 40
            pose = dict(POSES["cheer"])
            expr = expr or "happy"
        elif do == "scared":
            pose = dict(POSES["scared"])
            pose["lean"] += math.sin(t * 40) * 2
            expr = expr or "scared"
            sweat = True
        elif do == "think":
            pose = dict(POSES["think"])
            expr = expr or "normal"
        elif do == "dig":
            pose = Stickman.blend(POSES["crouch"], POSES["point"], 0.5 + 0.5 * math.sin(t * 9))
            expr = expr or "angry"
        elif do in POSES:
            pose = dict(POSES[do])
        elif do in MOVES:  # ya llegó
            pose = dict(POSES[s.get("then", "stand")]) if s.get("then") in POSES else pose
        expr = expr or "normal"
        look = 0.0
        self.fig.draw(pen, pose, expr, t=t, rot=rot, lift=lift, prop=prop, sweat=sweat or s.get("sweat", False),
                      look=look, blink_seed=self.seed)


# ============================================================================ cámara
def camera(seg, u, tl, D, focus):
    kind = seg.get("cam", "punch")
    z, cx, cy = 1.0, W / 2, H / 2
    fx, fy = focus if focus else (W / 2, GY - 250)
    if kind == "zoom_in":
        z = lerp(1.0, 1.3, ease(u))
    elif kind == "zoom_out":
        z = lerp(1.35, 1.0, ease(u))
    elif kind == "close":
        z = 1.4 + 0.04 * u
    elif kind == "pan_left":
        cx = lerp(W / 2 + 140, W / 2 - 140, ease(u))
        z = 1.15
    elif kind == "pan_right":
        cx = lerp(W / 2 - 140, W / 2 + 140, ease(u))
        z = 1.15
    elif kind == "wide":
        z = 1.0
    if kind not in ("wide",):  # golpe de zoom al entrar a cada bloque
        z *= 1 + 0.07 * (1 - ease_out(clamp(tl / 0.35)))
    k = clamp((z - 1) * 2.2)
    if kind not in ("pan_left", "pan_right"):
        cx = lerp(W / 2, fx, k)
    cy = lerp(H / 2, fy, k)
    # no mostrar fuera del mundo por arriba/abajo
    half_h = H / 2 / z
    cy = clamp(cy, half_h - 100, H - half_h + 100)
    return z, cx, cy


def apply_cam(ctx, cam, depth, shake):
    z, cx, cy = cam
    zd = 1 + (z - 1) * depth
    ctx.translate(W / 2 + shake[0] * depth, H / 2 + shake[1] * depth)
    ctx.scale(zd, zd)
    ctx.translate(-(W / 2 + (cx - W / 2) * depth), -(H / 2 + (cy - H / 2) * depth))


# ============================================================================ render
def render_short(sh, channel, size, workdir: Path, out: Path, log=print, hook_title=None):
    workdir.mkdir(parents=True, exist_ok=True)
    segs = sh["segments"]
    lang = channel.get("language", "es")
    rate = channel.get("voice_rate_short") or channel.get("voice_rate")
    labels = {"meter": channel.get("meter_label", "SUPERVIVENCIA" if lang == "es" else "SURVIVAL")}
    rnd = random.Random(sh.get("title", "x"))

    # 1) voz por bloque
    gap = 0.05
    words, starts, durs, voices, t = [], [], [], [], 0.0
    for i, seg in enumerate(segs):
        mp3 = workdir / f"v{i:03d}.mp3"
        _, w = synthesize(seg["text"], channel, mp3, rate=rate)
        arr = _load(mp3)
        d = len(arr) / SR + gap
        voices.append(arr)
        words += [[a + t, b + t, x] for a, b, x in w]
        starts.append(t)
        durs.append(d)
        t += d
    total = t + 0.6
    log(f"   voz: {len(segs)} bloques, {total:.1f}s")

    # 2) armar pistas de actores (continuidad de posición entre bloques)
    tracks, last_x, scenes, kinds = [], {}, [], {}
    for i, seg in enumerate(segs):
        trs = []
        for a in seg.get("actors", []):
            aid = a.get("id", a.get("type", "stickman"))
            if "type" not in a and aid in kinds:  # el mismo personaje conserva su tipo y colores
                a = {**{k: v for k, v in kinds[aid].items() if k in ("type", "color", "band", "outfit")}, **a}
            kinds[aid] = {**kinds.get(aid, {}), **a}
            tr = ActorTrack(a, last_x.get(a.get("id", a.get("type"))), durs[i], rnd)
            trs.append(tr)
            last_x[tr.id] = tr.end_x()
        tracks.append(trs)
        scenes.append(Scene(seg.get("scene", scenes[-1].name if scenes else "jungle"), seg.get("time"),
                            seed=hash(seg.get("scene", "j")) % 1000))

    # 3) sonido
    mix = Mixer(total)
    for i, arr in enumerate(voices):
        mix.add_array(arr, starts[i], 1.0)
    music = sh.get("music") or rnd.choice(sorted(MUSIC_TITLES))
    mpath = MUSIC_DIR / f"{music}.mp3"
    credits = []
    if mpath.exists():
        m = _load(mpath)
        n = int(total * SR)
        m = np.tile(m, (int(math.ceil(n / len(m))), 1))[:n]
        f = int(2.5 * SR)
        m[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
        mix.add_array(m, 0, sh.get("music_volume", 0.13))
        credits.append(f"Música: \"{MUSIC_TITLES.get(music, music)}\" Kevin MacLeod (incompetech.com), CC BY 4.0"
                       if lang == "es" else
                       f"Music: \"{MUSIC_TITLES.get(music, music)}\" Kevin MacLeod (incompetech.com), CC BY 4.0")
    meter_prev, clock = None, None
    for i, seg in enumerate(segs):
        t0, D = starts[i], durs[i]
        if i > 0:
            mix.add(rnd.choice(["whoosh1", "whoosh2"]), t0 - 0.12, 0.55)
        if seg.get("pop") or (i == 0 and hook_title):
            mix.add("pop", t0 + 0.05, 0.6)
        if "meter" in seg and meter_prev is not None and seg["meter"] != meter_prev:
            mix.add("fail" if seg["meter"] < meter_prev else "ding", t0 + 0.15, 0.45)
        if "meter" in seg:
            meter_prev = seg["meter"]
        if seg.get("clock") and seg.get("clock") != clock:
            mix.add("tick", t0 + 0.1, 0.5)
            clock = seg["clock"]
        sc = seg.get("scene", "")
        if sc in ("jungle", "plains", "river") and seg.get("time", "day") in ("day", "dawn"):
            mix.add("birds", t0, 0.22, dur=D, loop=True)
        if any(p.get("type") == "fire" for p in seg.get("props", [])):
            mix.add("fire", t0, 0.35, dur=D, loop=True)
        fxs = [f if isinstance(f, str) else f.get("k") for f in seg.get("fx", [])]
        if "lightning" in fxs:
            k = 0.0
            while k < D:
                if (t0 + k) % 2.6 < 1 / FPS * 1.5:
                    mix.add("thunder", t0 + k, 0.6)
                k += 1 / FPS
        for tr in tracks[i]:
            a0 = t0 + tr.start * D
            if tr.do == "roar":
                mix.add("roar", t0 + D * (tr.start + (tr.until - tr.start) * 0.1), 0.9)
            if tr.do in ("jump",):
                for h in range(tr.s.get("hops", 2)):
                    mix.add("bung", a0 + h * D / tr.s.get("hops", 2), 0.5)
            if tr.do in ("fall", "die", "trip"):
                mix.add("slide_down", a0 + D * 0.12, 0.5)
                mix.add("hit", a0 + D * 0.36, 0.7)
            if tr.do == "throw":
                mix.add("whoosh1", a0 + D * 0.4, 0.8)
                mix.add("hit_heavy", a0 + D * 0.7, 0.8)
            if tr.s.get("icon") == "!":
                mix.add("sting", t0 + 0.1, 0.45)
            if tr.do in MOVES and tr.x1 != tr.x0:
                stride = (52 if tr.do in ("run", "flee", "chase") else 40) * math.pi
                if tr.type != "stickman":
                    stride = (60 if tr.do in ("run", "chase") else 45) * tr.scale * math.pi
                dist = abs(tr.x1 - tr.x0)
                n = int(dist / stride)
                a, b = tr.start * D, tr.until * D
                for k in range(1, n + 1):
                    # posición -> tiempo (la carrera es lineal; caminar con suavizado aprox.)
                    tt = a + (b - a) * (k / (n + 1))
                    if tr.type == "trex" or tr.type == "mammoth":
                        mix.add("hit_heavy", t0 + tt, 0.35)
                    elif tr.type == "stickman":
                        mix.add("step1" if k % 2 else "step2", t0 + tt, 0.35)
        for e in seg.get("sfx", []):
            if isinstance(e, str):
                mix.add(e, t0 + 0.1, 0.8)
            else:
                mix.add(e["s"], t0 + D * e.get("at", 0.1), e.get("vol", 0.8))
    audio = workdir / "mix.wav"
    mix.write(audio, total)

    # 4) subtítulos + CTA
    ctas = []
    for i, seg in enumerate(segs):
        if seg.get("cta"):
            label = seg["cta"] if isinstance(seg["cta"], str) else CTA_LABEL.get(lang, "SUBSCRIBE")
            ctas.append((starts[i] + 0.1, starts[i] + max(1.5, durs[i] - 0.1), label))
    ass = workdir / "subs.ass"
    accent = channel.get("style", {}).get("accent", "#FFD400")
    build_ass(words, ass, size, True, accent, flashes=starts[1:], ctas=ctas, margin_v=int(H * 0.215))

    # 5) cuadros -> ffmpeg (video + subtítulos + audio en una pasada)
    vf = f"ass={ass}:fontsdir={FONTS_DIR},drawbox=x=0:y=ih-14:w='iw*t/{total:.3f}':h=14:color=0x{accent.lstrip('#')}@0.95:t=fill"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(audio), "-vf", vf,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR),
           "-shortest", "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    nframes = int(total * FPS)
    clean = workdir / "clean_frame.png"
    clean_at = int(nframes * 0.3)
    meters = []
    mp = None
    for seg in segs:
        m = seg.get("meter", mp)
        meters.append((mp if mp is not None else m, m))
        mp = m
    clocks, ck = [], None
    for seg in segs:
        ck = seg.get("clock", ck)
        clocks.append(ck)
    try:
        for fi in range(nframes):
            t = fi / FPS
            i = max(0, min(len(segs) - 1, int(np.searchsorted(starts, t, side="right") - 1)))
            seg, D, tl = segs[i], durs[i], t - starts[i]
            u = clamp(tl / D)
            pen = Pen(ctx, boil=fi // 4)
            ctx.identity_matrix()
            sc = scenes[i]
            # foco de cámara
            focus = None
            fid = seg.get("focus")
            for tr in tracks[i]:
                if (fid and tr.id == fid) or (not fid and tr.type == "stickman" and focus is None):
                    focus = (tr.x_at(tl), GY - HEIGHT.get(tr.type, 300) * tr.scale * 0.55)
            cam = camera(seg, u, tl, D, focus)
            fxs = [f if isinstance(f, str) else f.get("k") for f in seg.get("fx", [])]
            amp = 0.0
            if "shake" in fxs:
                amp = 16
            for tr in tracks[i]:
                if tr.do == "roar":
                    uu = tr.progress(tl)
                    amp = max(amp, 22 * clamp((uu - 0.12) / 0.1) * (1 - clamp((uu - 0.7) / 0.2)))
                if tr.type in ("trex", "mammoth") and tr.do in MOVES and 0 < tr.progress(tl) < 1:
                    amp = max(amp, 6)
            shake = (math.sin(t * 71) * amp, math.cos(t * 53) * amp)
            # cielo, capas con paralaje
            sc.sky(pen, t)
            for depth, layer in ((0.3, sc.far), (0.6, sc.mid)):
                ctx.save()
                apply_cam(ctx, cam, depth, shake)
                layer(pen, t)
                ctx.restore()
            ctx.save()
            apply_cam(ctx, cam, 1.0, shake)
            sc.ground(pen, t)
            for p in seg.get("props", []):
                draw_set_prop(pen, p["type"], p.get("x", 0.5) * W, t, p.get("scale", 1.0))
            # actores: los grandes atrás
            for tr in sorted(tracks[i], key=lambda r: -HEIGHT.get(r.type, 300) * r.scale):
                if tr.do in MOVES and tr.type == "stickman" and tr.do in ("run", "flee", "chase") \
                        and 0 < tr.progress(tl) < 1:
                    speedlines(pen, tr.x_at(tl), GY - 60, tr.facing, t)
                tr.draw(pen, tl, t)
                if tr.do in ("fall", "die", "trip") and 0.33 < tr.progress(tl) < 0.6:
                    dust(pen, tr.x_at(tl), GY, (tr.progress(tl) - 0.33) / 0.27)
                if tr.do == "throw":
                    _projectile(pen, tr, tl, t)
                icon = tr.s.get("icon") or ("skull" if tr.do == "die" and tr.progress(tl) > 0.5 else None) \
                    or ("zzz" if tr.do == "sleep" else None)
                if icon:
                    hx, hy = tr.head_pos(tl)
                    if tr.do in ("sleep", "lie", "die", "fall"):
                        hx, hy = hx - 120 * tr.facing * tr.scale, GY - 160
                    bubble_icon(pen, icon, hx, hy, t, tl / 1.0)
            for f in seg.get("fx", []):
                if isinstance(f, dict) and f.get("k") == "burst" and tl >= D * f.get("at", 0.3):
                    burst(pen, f.get("x", 0.5) * W, GY - f.get("h", 0.15) * H, (tl - D * f.get("at", 0.3)) / 0.6,
                          f.get("color", "#FFD400"))
            sc.fg(pen, t)
            ctx.restore()
            for f in fxs:
                if f in ("rain", "snow", "ash", "lightning", "night", "vignette", "red", "meteor"):
                    fx_overlay(pen, f, t, u)
            # HUD
            mprev, mval = meters[i]
            hud(pen, clocks[i], mval, mprev if mprev is not None else mval, u, t, labels)
            # texto pop (gancho al inicio)
            pop = seg.get("pop") or (hook_title if i == 0 else None)
            if pop:
                hold = min(D, 2.6 if i else 3.2)
                if tl < hold:
                    k = ease_back(clamp(tl / 0.28))
                    a = 1 - clamp((tl - hold + 0.25) / 0.25)
                    spr = text_sprite(_wrap(pop.upper()), 104 if len(pop) < 18 else 92,
                                      seg.get("pop_color", "#FFD400"), "#141414", 12)
                    sw = spr.get_width()
                    fit = min(1.0, (W - 90) / sw)
                    draw_sprite(ctx, spr, W / 2, 520, k * fit, math.sin(t * 3) * 0.03 - 0.03, a)
            if "flash" in fxs and tl < 0.15:
                ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - tl / 0.15))
                ctx.paint()
            surf.flush()
            if fi == clean_at:
                surf.write_to_png(str(clean))
            proc.stdin.write(surf.get_data())
            if fi % (FPS * 10) == 0:
                log(f"   cuadro {fi}/{nframes}")
    finally:
        proc.stdin.close()
        proc.wait()
    if proc.returncode != 0:
        raise RuntimeError("ffmpeg falló al codificar el stickman")
    return {"duration": total, "credits": credits, "shots": len(segs), "clean_frame": clean}


def _wrap(text, n=14):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return "\n".join(lines[:3])


def _projectile(pen, tr, tl, t):
    u = tr.progress(tl)
    if not 0.42 <= u <= 0.72:
        if 0.72 < u < 0.95:
            tx = tr.s.get("target", (tr.x0 / W) + 0.4 * tr.facing) * W
            burst(pen, tx, GY - 260, (u - 0.72) / 0.23)
        return
    k = (u - 0.42) / 0.3
    sx = tr.x_at(tl) + 60 * tr.facing
    tx = tr.s.get("target", (tr.x0 / W) + 0.4 * tr.facing) * W
    x = lerp(sx, tx, k)
    y = GY - 260 - math.sin(k * math.pi) * 160
    c = pen.c
    c.save()
    c.translate(x, y)
    c.rotate((math.pi / 2) * tr.facing + (k - 0.5) * 0.8 * tr.facing)
    draw_prop(pen, tr.s.get("prop", "spear"), (0, 60), (0, 100), t)
    c.restore()

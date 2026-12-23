"""Motor 'Stickman vs la Historia': guion por bloques -> Short animado (voz, dibujos, cámara, efectos, música).

Cada bloque del guion (segment) describe: texto narrado, escena, actores con acciones, objetos, efectos,
reloj/medidor de supervivencia y un texto 'pop'. La duración de cada bloque la marca la voz.
"""
import math
import os
import random
import subprocess
from pathlib import Path

import cairo
import numpy as np

from ..config import FONTS_DIR, FPS, ROOT
from ..ffmpeg import run, probe_duration
from ..subtitles import build_ass
from ..tts import synthesize
from .actors import ANIMALS, POSES, SHADOW_W, Stickman, draw_prop
from .gfx import Pen, clamp, draw_sprite, ease, ease_back, ease_out, lerp, text_sprite
from .scenery import draw_cta, GY, H, W, Scene, bubble_icon, burst, draw_set_prop, dust, fx_overlay, hud, speedlines

SFX_DIR = ROOT / "assets" / "sfx"
MUSIC_DIR = ROOT / "assets" / "music" / "stickman"
SR = 48000
MUSIC_TITLES = {
    "monkeys-spinning-monkeys": "Monkeys Spinning Monkeys", "fluffing-a-duck": "Fluffing a Duck",
    "sneaky-snitch": "Sneaky Snitch", "jaunty-gumption": "Jaunty Gumption",
    "volatile-reaction": "Volatile Reaction", "meatball-parade": "Meatball Parade",
    # chill / divertidas (las baja el flujo «Música: bajar temas libres»)
    "carefree": "Carefree", "wallpaper": "Wallpaper", "local-forecast-elevator": "Local Forecast - Elevator",
    "life-of-riley": "Life of Riley", "investigations": "Investigations", "hyperfun": "Hyperfun",
    "pixel-peeker-polka-faster": "Pixel Peeker Polka - faster", "easy-lemon": "Easy Lemon", "funky-chunk": "Funky Chunk",
    "bossa-antigua": "Bossa Antigua", "daily-beetle": "Daily Beetle", "cipher": "Cipher",
}
# temas tensos/graves que molestan de fondo: se cambian por uno más alegre o chill
TENSE = {"volatile-reaction"}
CHILL = ["carefree", "wallpaper", "local-forecast-elevator", "life-of-riley", "investigations", "hyperfun",
         "pixel-peeker-polka-faster", "easy-lemon", "funky-chunk", "bossa-antigua", "daily-beetle",
         "fluffing-a-duck", "monkeys-spinning-monkeys", "jaunty-gumption", "sneaky-snitch", "meatball-parade"]
MUSIC_VOL = 0.14  # sobre la música normalizada a -20 LUFS: queda ~20 dB por debajo de la voz
CTA_LABEL = {"es": "SUSCRIBITE  +  LIKE", "en": "SUBSCRIBE  +  LIKE"}
DEFAULT_SCALE = {"dog": 0.5, "stickman": 1.0, "trex": 0.85, "longneck": 0.68, "mammoth": 0.72, "sabercat": 0.85, "lion": 0.85, "ptero": 0.8}
HEIGHT = {"dog": 330, "stickman": 330, "trex": 560, "longneck": 790, "mammoth": 450, "sabercat": 320, "lion": 340, "ptero": 120}
FADE = 0.16  # fundido entre bloques (corto: más ritmo)
# Estilo "limpio" (por defecto): líneas vectoriales sin temblor, luz de cine que sigue al personaje,
# planos cerrados y cámara que se desliza. STICK_STYLE=classic vuelve al look dibujado a mano.
CLEAN = os.environ.get("STICK_STYLE", "clean") != "classic"  # aprobado por el usuario el 21/12
AMP = 0.0 if CLEAN else 1.6
SKY_TOP = [150]  # altura mínima de vuelo (en apaisado se baja para que se vea)
WORLD_SCALE = 1.3  # todo más grande: en el celular se ve mejor
MOVES = {"walk", "run", "flee", "chase", "sneak"}


# ============================================================================ audio
def _load(path: Path, af: str | None = None) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), *(["-af", af] if af else []), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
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

    def __init__(self, spec, prev_x, D, rnd, prev=None):
        self.prev = prev
        self.danger_x = None
        self.last_pose, self.last_rot = None, 0.0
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
            self.fig = Stickman(outfit=spec.get("outfit", "caveman"), band=spec.get("band", "#E53935"), cloth=spec.get("cloth"),
                                color=spec.get("color", "#FFFFFF"),
                                kit={**(spec.get("kit") or {}), **(spec.get("look") or {})})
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
            yy = lerp(SKY_TOP[0], GY - 200, self.y) + math.sin(t * 3 + self.seed) * 25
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
            if self.type in ("trex", "sabercat", "lion"):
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
        elif do == "kick":  # patada con anticipación: lleva la pierna atrás, golpea, sigue el movimiento y vuelve
            t0 = s.get("kick_at", 0.5)
            k1 = ease(clamp((tl - t0) / 0.35))           # carga
            k2 = ease_out(clamp((tl - t0 - 0.35) / 0.12))  # golpe
            k3 = ease(clamp((tl - t0 - 1.3) / 0.5))       # vuelve a pararse
            wind = dict(POSES["stand"], lean=-6, bs=-55, be=20, fs=50, fe=30, bh=-10, bk=0, fh=-38, fk=-75)
            hit = dict(POSES["stand"], lean=-14, bs=-70, be=10, fs=70, fe=20, bh=-8, bk=0, fh=82, fk=-4)
            pose = Stickman.blend(Stickman.blend(Stickman.blend(POSES["stand"], wind, k1), hit, k2), POSES["stand"], k3)
            expr = expr or ("angry" if k2 < 1 else "happy")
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
        if CLEAN and getattr(self, "speaker", False) and do in TALK_DOS and s.get("pose", "stand") in TALK_DOS:
            pose = talk_gesture(pose, do, tl, self.D, self.seed)
        squash = 0.0
        if do == "jump":
            hops = s.get("hops", 2)
            ph = (u * hops) % 1
            # estira en el aire, aplasta al despegar y al caer
            squash = -0.09 * math.sin(ph * math.pi) if 0.08 < ph < 0.92 else 0.07
        elif do in MOVES and moving and tl < 0.25:  # anticipación al arrancar
            pose = Stickman.blend(POSES["crouch"], pose, ease(tl / 0.25))
        # movimiento secundario en las poses quietas: brazos, codos y rodillas se mecen desfasados
        if not (do in MOVES and moving) and do not in ("jump", "fall", "die", "trip", "lie", "sleep", "throw", "shiver", "kick"):
            ph = t * 2.4 + self.seed
            pose = dict(pose)
            pose["bs"] += math.sin(ph + 0.6) * 4
            pose["fs"] += math.sin(ph + 1.4) * 4
            pose["be"] += math.sin(ph * 1.3 + 1.1) * 6
            pose["fe"] += math.sin(ph * 1.3 + 2.0) * 6
            pose["bk"] -= (1 + breathe) * 3
            pose["fk"] -= (1 + breathe) * 3
        # transición suave desde la pose del bloque anterior (con un leve rebote, sin saltos de pose)
        if self.prev is not None and getattr(self.prev, "last_pose", None) and tl < 0.4:
            k = lerp(ease(tl / 0.4), ease_back(tl / 0.4), 0.45)
            pose = Stickman.blend(self.prev.last_pose, pose, k)
            rot = lerp(self.prev.last_rot, rot, k)
        self.last_pose, self.last_rot = dict(pose), rot
        # mira hacia el peligro (otro animal en escena)
        look = 0.0
        if self.danger_x is not None:
            look = 1.0 if (self.danger_x - self.x_at(tl)) * self.facing > 0 else -1.0
        open_hands = do in ("wave", "cheer", "scared", "jump", "shrug", "flee") or s.get("pose") in ("wave", "cheer", "scared", "shrug")
        self.fig.draw(pen, pose, expr, t=t, rot=rot, lift=lift, prop=prop, sweat=sweat or s.get("sweat", False),
                      look=look, blink_seed=self.seed, open_hands=open_hands, squash=squash)
        if do == "kick" and s.get("ball", True):  # la pelota sale disparada después del golpe (con estela)
            from .actors import football
            fly = (tl - s.get("kick_at", 0.5) - 0.42) / 1.0
            if fly < 0:
                football(pen, 78, -28, 26, 0.0)
            elif fly < 1.6:
                for tr in (0.12, 0.06, 0.0):
                    f = max(fly - tr, 0)
                    bx, by = 78 + f * 760, -28 - math.sin(min(f, 1) * math.pi * 0.5) * 340 + max(f - 1, 0) * 300
                    if tr:
                        pen.c.arc(bx, by, 22, 0, 2 * math.pi)
                        pen.c.set_source_rgba(1, 1, 1, 0.35 - tr)
                        pen.c.fill()
                    else:
                        football(pen, bx, by, 26, t * 3, spin=t * 20)


# ============================================================================ cámara
def camera(seg, u, tl, D, focus, zmax=None):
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
    else:  # 'punch' (por defecto): acercamiento lento y constante para que nunca quede quieto
        z = 1.0 + 0.08 * u
    if kind not in ("wide",):  # golpe de zoom al entrar a cada bloque
        z *= 1 + (0.05 if CLEAN else 0.09) * (1 - ease_out(clamp(tl / 0.3)))
    if CLEAN and D > 3.5 and kind not in ("pan_left", "pan_right", "wide") and not zmax:
        z *= 1 + 0.22 * ease(clamp((tl - 0.6) / (D - 0.6)))  # un solo acercamiento lento al personaje
    if not CLEAN and D > 2.6 and kind not in ("pan_left", "pan_right"):  # 'cortes' cada ~2,4 s: reencuadre seco (nunca plano quieto)
        c, tc = cut_index(tl, D)
        cz = CUT_ZOOM_CLEAN if CLEAN else CUT_ZOOM
        prev, cur = cz[(c - 1) % len(cz)] if c else 1.0, cz[c % len(cz)]
        # limpio: la cámara se desliza al nuevo encuadre (fluido); clásico: reencuadre seco
        z *= lerp(prev, cur, ease(clamp(tc / 0.55)) if CLEAN else ease_out(clamp(tc / 0.12)))
    if zmax:
        z = min(z, zmax)
    k = clamp((z - 1) * 2.2)
    if kind not in ("pan_left", "pan_right"):
        cx = lerp(W / 2, fx, k)
    cy = lerp(H / 2, fy, k)
    # no mostrar fuera del mundo por arriba/abajo
    half_h = H / 2 / z
    cy = clamp(cy, half_h - 100, H - half_h + 100)
    return z, cx, cy


# gestos al hablar: en los bloques largos el que narra mueve un brazo cada ~1,7 s (explica, enfatiza, abre las manos),
# así el plano nunca parece una foto quieta. Sólo en poses tranquilas; el brazo que señala o sostiene algo no se toca.
TALK_DOS = ("stand", "idle", "point", "think")
TALK_GEST = (dict(fs=62, fe=58), dict(fs=105, fe=28), dict(bs=-58, be=-62, fs=58, fe=62), dict(fs=35, fe=95))
TALK_BACK = (dict(bs=-100, be=-30), dict(bs=-60, be=-85))  # para «point»: gesticula con el otro brazo


def talk_gesture(pose, do, tl, D, seed):
    if D < 3.2 or tl < 1.0 or tl > D - 0.5:
        return pose
    beat = 1.7
    n, ph = divmod(tl - 1.0, beat)
    w = ease(clamp(ph / 0.28)) * (1 - ease(clamp((ph - 0.95) / 0.4)))
    if w <= 0:
        return pose
    k = int(n + seed * 3)
    g = (TALK_BACK if do == "point" else TALK_GEST)[k % (2 if do == "point" else len(TALK_GEST))]
    out = Stickman.blend(pose, {**pose, **g}, 0.85 * w)
    out["lean"] = out.get("lean", 0) + 2.5 * w * (1 if k % 2 else -1)  # el cuerpo acompaña el gesto
    return out


CUT_EVERY = 2.4
CUT_ZOOM = (1.0, 1.14, 1.05, 1.2)
CUT_ZOOM_CLEAN = (1.0, 1.75, 1.25, 2.05)  # general, primer plano, medio, primerísimo


LYING = ("sleep", "lie", "die", "fall")


def face_point(tr, tl):
    """Punto a encuadrar: la cara del personaje (también si está acostado), un poco por debajo para que entre el cuerpo."""
    hx, hy = tr.head_pos(tl)
    if tr.do in LYING:
        hx, hy = hx - 120 * tr.facing * tr.scale, GY - 160
    return hx, hy + 110 * tr.scale


def cut_index(tl, D):
    """Número de 'corte' de cámara dentro de un bloque largo y tiempo desde ese corte."""
    if D <= 2.6:
        return 0, tl
    n = max(2, round(D / CUT_EVERY))
    L = D / n
    c = min(n - 1, int(tl / L))
    return c, tl - c * L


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
    cta_lang = sh.get("cta_lang") or lang  # "tt-es"/"tt-en": versión TikTok (SEGUINOS + YOUTUBE)
    rate = sh.get("voice_rate") or channel.get("voice_rate_short") or channel.get("voice_rate")
    labels = {"meter": channel.get("meter_label", "SUPERVIVENCIA" if lang == "es" else "SURVIVAL")}
    rnd = random.Random(sh.get("title", "x"))

    # 1) voz por bloque
    gap = 0.02
    words, starts, durs, voices, t = [], [], [], [], 0.0
    for i, seg in enumerate(segs):
        mp3 = workdir / f"v{i:03d}.mp3"
        v = seg.get("voice") or ({"rate": _bump(rate, 8), "pitch": channel.get("cta_pitch", "+12Hz")}
                                 if seg.get("cta") else {})
        _, w = synthesize(seg["text"], channel, mp3, rate=v.get("rate", rate), pitch=v.get("pitch"))
        arr = _load(mp3)
        if w:  # recortar el silencio que el TTS deja al principio y al final de cada frase
            s0 = max(0.0, w[0][0] - 0.05)
            e0 = min(len(arr) / SR, w[-1][1] + 0.14)
            arr = arr[int(s0 * SR):int(e0 * SR)]
            w = [[a - s0, b - s0, x] for a, b, x in w]
        d = len(arr) / SR + gap
        voices.append(arr)
        words += [[a + t, b + t, x] for a, b, x in w]
        starts.append(t)
        durs.append(d)
        t += d
    total = t + 0.6
    log(f"   voz: {len(segs)} bloques, {total:.1f}s")

    # formato: vertical (Shorts) o apaisado 16:9 (videos largos). El mundo se dibuja siempre en las
    # coordenadas verticales (1080 de ancho, piso en GY) y en apaisado se lo mira con una "vista" escalada.
    OW, OH = size
    land = OW > OH
    VS = OW / W if land else 1.0
    SKY_TOP[0] = GY - OH * 0.78 / VS if land else 150
    from . import scenery as _scn
    _scn.WATER_TOP[0] = 85 if land else 150

    def view(c):
        c.identity_matrix()
        if land:
            c.translate(0, OH * 0.86)
            c.scale(VS, VS)
            c.translate(0, -GY)

    # 2) armar pistas de actores (continuidad de posición entre bloques)
    tracks, last_x, scenes, kinds, last_tr = [], {}, [], {}, {}
    for i, seg in enumerate(segs):
        trs = []
        for a in seg.get("actors", []):
            aid = a.get("id", a.get("type", "stickman"))
            if "type" not in a and aid in kinds:  # el mismo personaje conserva su tipo y colores
                a = {**{k: v for k, v in kinds[aid].items() if k in ("type", "color", "band", "outfit", "cloth", "kit")}, **a}
            kinds[aid] = {**kinds.get(aid, {}), **a}
            tr = ActorTrack(a, last_x.get(a.get("id", a.get("type"))), durs[i], rnd, prev=last_tr.get(aid))
            tr.speaker = tr.type == "stickman" and not any(r.type == "stickman" for r in trs) and a.get("talk", True)
            if land:
                tr.scale *= 0.48
            trs.append(tr)
            last_x[tr.id] = tr.end_x()
            last_tr[aid] = tr
        animals = [r for r in trs if r.type != "stickman"]
        for r in trs:
            if r.type == "stickman" and animals:
                r.danger_x = animals[0].x0
        tracks.append(trs)
        scenes.append(Scene(seg.get("scene", scenes[-1].name if scenes else "jungle"), seg.get("time"),
                            seed=hash(seg.get("scene", "j")) % 1000))

    # 2b) fondos realistas (fotos / videos libres) por bloque
    from .photobg import Backgrounds, VideoStream, legibility, paint_bg
    use_real = sh.get("real_bg", channel.get("real_bg", True))
    bgsrc = Backgrounds(log, (OW, OH), ai_default=sh.get("ai_bg", channel.get("ai_bg", False)),
                        ai_style=channel.get("ai_style")) if use_real else None
    bg_info = [bgsrc.resolve(seg) if bgsrc else None for seg in segs]

    # 3) sonido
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
        m = _load(mpath, "highpass=f=220,lowpass=f=9000,loudnorm=I=-20:TP=-2")  # sin graves, volumen parejo
        n = int(total * SR)
        m = np.tile(m, (int(math.ceil(n / len(m))), 1))[:n]
        f = int((0.08 if sh.get("loop_music") else 2.5) * SR)  # en loop la música no se apaga: empalma con el arranque
        m[-f:] *= np.linspace(1, 0, f, dtype=np.float32)[:, None]
        mix.add_array(m, 0, sh.get("music_volume", channel.get("music_volume", MUSIC_VOL)))
        credits.append(f"Música: \"{MUSIC_TITLES.get(music, music)}\" Kevin MacLeod (incompetech.com), CC BY 4.0"
                       if lang == "es" else
                       f"Music: \"{MUSIC_TITLES.get(music, music)}\" Kevin MacLeod (incompetech.com), CC BY 4.0")
    # ambiente continuo (pájaros / fuego): una sola pista por tramo de escenas seguidas, muy baja,
    # para que no "arranque" de nuevo en cada cambio de escena
    def _runs(pred):
        out, cur = [], None
        for i, seg in enumerate(segs):
            if pred(seg):
                cur = [starts[i], starts[i] + durs[i]] if cur is None else [cur[0], starts[i] + durs[i]]
            elif cur:
                out.append(cur)
                cur = None
        if cur:
            out.append(cur)
        return out

    for a, b in _runs(lambda sg: sg.get("scene", "") in ("jungle", "plains", "river")
                      and sg.get("time", "day") in ("day", "dawn")):
        mix.add("birds", a, 0.10, dur=b - a, loop=True, fade=1.2)
    for a, b in _runs(lambda sg: any(p.get("type") == "fire" for p in sg.get("props", []))):
        mix.add("fire", a, 0.25, dur=b - a, loop=True, fade=0.8)
    for i, seg in enumerate(segs):
        t0, D = starts[i], durs[i]
        if i > 0:  # transición: soplido suave, casi imperceptible
            mix.add(rnd.choice(["whoosh1", "whoosh2"]), t0 - 0.15, 0.12)
        if seg.get("pop") or (i == 0 and hook_title):  # el texto entra volando y choca contra la pantalla
            first = i == 0
            mix.add("whoosh2" if first else "whoosh1", t0, 0.3 if first else 0.16)
            mix.add("hit_heavy" if first else "hit", t0 + POP_SLAM[0 if first else 1], 0.5 if first else 0.3)
        if seg.get("cta"):  # botón, clic, like y compartir: sonidos suaves
            tc = min(D * 0.45, 1.6)
            mix.add("pop", t0 + 0.05, 0.3)
            mix.add("bung", t0 + tc, 0.25)
            mix.add("pop", t0 + tc + 0.25, 0.22)
            mix.add("pop", t0 + tc + 0.7, 0.22)
            mix.add("pop", t0 + tc + 0.5, 0.2)  # globo "¡COMENTÁ!"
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
                mix.add("roar", t0 + D * (tr.start + (tr.until - tr.start) * 0.1), 0.6)
            if tr.do in ("jump",):
                for h in range(tr.s.get("hops", 2)):
                    mix.add("bung", a0 + h * D / tr.s.get("hops", 2), 0.3)
            if tr.do in ("fall", "die", "trip"):
                mix.add("slide_down", a0 + D * 0.12, 0.3)
                mix.add("hit", a0 + D * 0.36, 0.7)
            if tr.do == "throw":
                mix.add("whoosh1", a0 + D * 0.4, 0.8)
                mix.add("hit_heavy", a0 + D * 0.7, 0.8)
            if tr.s.get("icon") == "!":
                mix.add("sting", t0 + 0.1, 0.16)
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
                        mix.add("hit_heavy", t0 + tt, 0.28)
                    elif tr.type == "stickman":
                        mix.add("step1" if k % 2 else "step2", t0 + tt, 0.22)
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
    build_ass(words, ass, size, not land, accent, flashes=(), ctas=(), margin_v=int(OH * (0.06 if land else 0.215)),
              lang=lang)

    # 5) cuadros -> ffmpeg (video + subtítulos + audio en una pasada)
    vf = f"ass={ass}:fontsdir={FONTS_DIR},drawbox=x=0:y=ih-14:w='iw*t/{total:.3f}':h=14:color=0x{accent.lstrip('#')}@0.95:t=fill"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
           "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-i", str(audio), "-vf", vf,
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR),
           "-shortest", "-movflags", "+faststart", str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)
    snap = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)  # último cuadro del bloque anterior (fundido)
    grain = _grain_surface(clean=CLEAN)
    mid_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * MID_M, H)
    mid_key = [None, -1]
    last_i = 0
    stream = [None, None]
    ctx = cairo.Context(surf)
    nframes = int(total * FPS)
    clean = workdir / "clean_frame.png"
    ts = sh.get("thumb_segment")
    clean_at = int((starts[ts] + durs[ts] * 0.45) * FPS) if ts is not None and ts < len(segs) else int(nframes * 0.3)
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
            pen = Pen(ctx, boil=fi // 4, amp=AMP)
            view(ctx)
            sc = scenes[i]
            # foco de cámara
            focus = None
            fid = seg.get("focus")
            for tr in tracks[i]:
                if (fid and tr.id == fid) or (not fid and tr.type == "stickman" and focus is None):
                    focus = face_point(tr, tl) if CLEAN else (tr.x_at(tl), GY - HEIGHT.get(tr.type, 300) * tr.scale * 0.55)
            zmax = None
            xs = [tr.x_at(tl) for tr in tracks[i]]
            cut = cut_index(tl, D)[0] if seg.get("cam", "punch") not in ("pan_left", "pan_right", "wide") else 0
            if not fid and focus and len(xs) > 1 and max(xs) - min(xs) > W * 0.3:
                if CLEAN:  # varios personajes: siempre encuadrar a todos, enteros (nada de zooms al vacío)
                    ex = xs + [face_point(tr, tl)[0] for tr in tracks[i]]
                    span = max(ex) - min(ex)
                    focus = ((max(ex) + min(ex)) / 2, focus[1])
                    zmax = max(1.0, W / (span + 560))
                elif cut % 2:  # plano / contraplano: en los cortes impares, primer plano de uno de ellos
                    tr = tracks[i][(cut // 2) % len(tracks[i])]
                    focus = (tr.x_at(tl), GY - HEIGHT.get(tr.type, 300) * tr.scale * 0.55)
                else:  # varios personajes separados: encuadrar a todos, no sólo a Palito
                    span = max(xs) - min(xs)
                    focus = ((max(xs) + min(xs)) / 2, focus[1])
                    zmax = max(1.0, W / (span + 420))
            cam = camera(seg, u, tl, D, focus, zmax)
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
            pop = seg.get("pop") or (hook_title if i == 0 else None)
            if pop:
                amp = max(amp, pop_impact(tl, i == 0))
            shake = (math.sin(t * 71) * amp, math.cos(t * 53) * amp)
            # cielo, capas con paralaje
            if i != last_i:  # nuevo bloque: guardo el cuadro anterior para fundir suave (sin corte seco)
                sc2 = cairo.Context(snap)
                sc2.set_source_surface(surf, 0, 0)
                sc2.paint()
                last_i = i
            bgi = bg_info[i]
            if bgi:
                if bgi[1] == "video":
                    if stream[0] is None or stream[1] != bgi[0]:
                        if stream[0]:
                            stream[0].close()
                        stream[:] = [VideoStream(bgi[2], bgi[0][1], (OW, OH)), bgi[0]]
                    bsurf = stream[0].next()
                else:
                    bsurf = bgsrc.image_surface(bgi[0], bgi[2])
                ctx.identity_matrix()
                if bsurf is not None:
                    paint_bg(ctx, bsurf, cam, shake, size=(OW, OH), vs=VS)
                legibility(ctx, GY, size=(OW, OH))
                view(ctx)
            if not bgi:
                if land:  # el cielo cubre todo el cuadro apaisado
                    ctx.save()
                    ctx.identity_matrix()
                    ctx.scale(VS, VS)
                    sc.sky(pen, t)
                    ctx.restore()
                else:
                    sc.sky(pen, t)
                ctx.save()
                apply_cam(ctx, cam, 0.3, shake)
                if land and sc.cfg.get("far") != "sea":  # montañas más abajo para que entren en el cuadro
                    ctx.translate(0, 260)
                sc.far(pen, t)
                ctx.restore()
            # barcos lejanos: van en la capa del horizonte (misma profundidad que el mar del fondo)
            ships = [p for p in seg.get("props", []) if p["type"] == "ship"]
            if ships:
                ctx.save()
                apply_cam(ctx, cam, 0.3, shake)
                for p in ships:
                    draw_set_prop(pen, "ship", p.get("x", 0.5) * W, t, p.get("scale", 1.0) * (0.7 if land else 1.0),
                                  y=GY + p.get("dy", -300), rot=lerp(p.get("rot0", p.get("rot", 0)), p.get("rot", 0), ease(u)))
                ctx.restore()
            # capa media (árboles): se redibuja cada 4 cuadros (al ritmo del 'temblor') en una superficie
            # del mundo y se pinta con la cámara en cada cuadro: mismo look, mucho más rápido
            if sc.cfg.get("mid") and not bgi:
                if (mid_key[0] is not sc) or mid_key[1] != fi // 4:
                    mc = cairo.Context(mid_surf)
                    mc.set_operator(cairo.OPERATOR_CLEAR)
                    mc.paint()
                    mc.set_operator(cairo.OPERATOR_OVER)
                    mc.translate(MID_M, 0)
                    sc.mid(Pen(mc, boil=fi // 4, amp=AMP), t)
                    mid_surf.flush()
                    mid_key[:] = [sc, fi // 4]
                ctx.save()
                apply_cam(ctx, cam, 0.6, shake)
                ctx.set_source_surface(mid_surf, -MID_M, 0)
                ctx.paint()
                ctx.restore()
            ctx.save()
            apply_cam(ctx, cam, 1.0, shake)
            if bgi and bgi[1] == "ai":  # sobre la ilustración, los personajes pisan más abajo (el piso del dibujo)
                ctx.translate(0, 120)
            if seg.get("tilt"):  # el mundo se inclina (barco hundiéndose)
                a0 = seg.get("tilt0", seg["tilt"] * 0.6)
                ctx.translate(W / 2, GY)
                ctx.rotate(math.radians(lerp(a0, seg["tilt"], ease(u))))
                ctx.translate(-W / 2, -GY)
            if not bgi or (sc.cfg.get("keep") and bgi[1] != "ai"):
                sc.ground(pen, t)
            for p in seg.get("props", []):
                if p["type"] == "ship":
                    continue
                draw_set_prop(pen, p["type"], p.get("x", 0.5) * W, t,
                              p.get("scale", 1.0) * (0.7 if land and p["type"] == "ship" else 1.0), y=GY + p.get("dy", 0),
                              rot=lerp(p.get("rot0", p.get("rot", 0)), p.get("rot", 0), ease(u)))
            # actores: los grandes atrás
            for tr in sorted(tracks[i], key=lambda r: -HEIGHT.get(r.type, 300) * r.scale):
                if tr.do in MOVES and tr.type == "stickman" and tr.do in ("run", "flee", "chase") \
                        and 0 < tr.progress(tl) < 1:
                    speedlines(pen, tr.x_at(tl), GY - 60, tr.facing, t)
                if tr.s.get("aura"):
                    aura(pen, tr, tl, t)
                sw = SHADOW_W.get(tr.type, 0) * tr.scale
                if sw:
                    pen.soft(tr.x_at(tl), GY + 8, sw, sw * 0.16, (0.1, 0.08, 0.05), 0.32)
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
            if not bgi or (sc.cfg.get("keep") and bgi[1] != "ai"):
                sc.fg(pen, t)
            ctx.restore()
            for f in fxs:
                if f in ("rain", "snow", "ash", "lightning", "night", "vignette", "red", "meteor"):
                    if land:
                        ctx.save()
                        ctx.identity_matrix()
                        ctx.scale(VS, VS)  # partículas en todo el cuadro
                        fx_overlay(pen, f, t, u)
                        ctx.restore()
                    else:
                        fx_overlay(pen, f, t, u)
            if CLEAN:
                light_pass(ctx, view, land, cam, focus, sc.cfg.get("sky", "day"), t, VS, OH)
            # HUD
            ctx.identity_matrix()
            if land:
                ctx.translate(10, -84)
                ctx.scale(0.8, 0.8)
            mprev, mval = meters[i]
            hud(pen, clocks[i], mval, mprev if mprev is not None else mval, u, t, labels)
            ctx.identity_matrix()
            # texto pop (gancho al inicio)
            if pop:
                hold = min(D, 2.6 if i else 3.2)
                if tl < hold:
                    first = i == 0
                    k, a = pop_scale(tl, hold, first)
                    big = 175 if first else 125
                    spr = text_sprite(_wrap(pop.upper(), 12), big if len(pop) < 14 else int(big * 0.82),
                                      seg.get("pop_color", "#FFD400"), "#141414", 12)
                    sw, sh_ = spr.get_width(), spr.get_height()
                    fit = min(1.0, (W - 110) / sw, (360 if first else 250) / sh_)
                    py = 330 if first else 410
                    if not land:  # que no tape el reloj / la barra de arriba
                        top = 260 if (meters[i][1] is not None or clocks[i]) else 150
                        py = max(py, top + sh_ * fit * 0.43)
                    if land:
                        fit = min(0.85, OW * 0.7 / sw)
                    plate = seg.get("pop_bg", "#E53935" if first else "#1E1E28")
                    plate = tuple(int(plate.lstrip("#")[j:j + 2], 16) / 255 for j in (0, 2, 4)) if plate else None
                    draw_pop(ctx, spr, OW / 2 + shake[0] * 0.4, (OH * 0.29 if land else py) + shake[1] * 0.4,
                             k * fit, (-0.05 if first else 0.035) + math.sin(t * 3) * 0.012, a, plate)
            if seg.get("cta"):
                if land:
                    ctx.translate(OW * 0.74 - W / 2 * 0.75, -150)
                    ctx.scale(0.75, 0.75)
                draw_cta(pen, tl, D, cta_lang)
                ctx.identity_matrix()
            # textura de papel muy sutil + fundido desde el bloque anterior
            view(ctx)
            if land:
                ctx.identity_matrix()
                ctx.scale(VS, VS)
                ctx.translate(0, -(H - OH / VS) / 2)
            ctx.set_source_surface(sc.overlay(grain), 0, 0)
            ctx.paint()
            ctx.identity_matrix()
            if i > 0 and tl < FADE:
                ctx.set_source_surface(snap, 0, 0)
                ctx.paint_with_alpha(1 - ease(tl / FADE))
            # el destello del gancho va en el choque del título: el primer cuadro queda a todo color
            f0 = POP_SLAM[0] if (i == 0 and pop) else 0.0
            if "flash" in fxs and f0 <= tl < f0 + 0.15:
                ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - (tl - f0) / 0.15))
                ctx.paint()
            surf.flush()
            if fi == clean_at:
                surf.write_to_png(str(clean))
            proc.stdin.write(surf.get_data())
            if fi % (FPS * 10) == 0:
                log(f"   cuadro {fi}/{nframes}")
    finally:
        if stream[0]:
            stream[0].close()
        proc.stdin.close()
        proc.wait()
    if proc.returncode != 0:
        raise RuntimeError("ffmpeg falló al codificar el stickman")
    if bgsrc and bgsrc.lib.credits:
        credits += list(dict.fromkeys(bgsrc.lib.credits))
    return {"duration": total, "credits": credits, "shots": len(segs), "clean_frame": clean}


def aura(pen, tr, tl, t):
    """Aura de poder (anime): resplandor + llamas suaves que suben ondulando, detrás del personaje."""
    from .gfx import hexrgb
    col = hexrgb(tr.s["aura"]) if isinstance(tr.s["aura"], str) else (1.0, 0.83, 0.15)
    core = tuple(min(1, c * 0.45 + 0.6) for c in col)
    x, (hx, hy) = tr.x_at(tl), tr.head_pos(tl)
    k = tr.scale
    top = hy - 70 * k
    hgt = GY - top
    mid = GY - hgt * 0.5
    puls = 1 + 0.04 * math.sin(t * 8)
    pen.soft(x, mid, 175 * k * puls, hgt * 0.66 * puls, col, 0.30)
    for layer, (wk, hk, c_, al) in enumerate(((1.0, 1.0, col, 0.28), (0.55, 0.78, core, 0.30))):
        for j in range(7):  # llamas: cuerpo ancho abajo, punta que se curva y titila
            ph = t * (2.2 + 0.3 * j) + j * 1.7 + layer
            ax = x + (j - 3) * 34 * k * wk
            h = hgt * hk * (0.62 + 0.38 * (1 - abs(j - 3) / 3)) * (0.9 + 0.12 * math.sin(ph * 1.3))
            w = 46 * k * wk
            sway = math.sin(ph) * 16 * k
            base = GY - 6
            pts = [(ax - w, base), (ax - w * 0.85 + sway * 0.3, base - h * 0.35), (ax - w * 0.35 + sway * 0.8, base - h * 0.75),
                   (ax + sway * 1.4, base - h), (ax + w * 0.35 + sway * 0.8, base - h * 0.72),
                   (ax + w * 0.85 + sway * 0.3, base - h * 0.32), (ax + w, base)]
            pen.shape(pts, c_, lw=0, alpha=al)
    for j in range(7):  # chispas que suben
        ph = (t * 0.8 + j * 0.19) % 1
        pen.dot(x + math.sin(j * 4.3 + t * 1.5) * 95 * k, GY - ph * hgt * 1.05, 5 * (1 - ph) + 2, core, alpha=0.85 * (1 - ph))


def _bump(rate, k):
    """'+22%' -> '+30%' (voz más rápida/enérgica para el pedido de suscripción)."""
    try:
        return f"{int(str(rate).strip('%')) + k:+d}%"
    except Exception:  # noqa: BLE001
        return rate


def light_pass(ctx, view, land, cam, focus, sky, t, VS=1.0, OH=0):
    """Luz de cine: un haz cálido sobre el personaje y los bordes en sombra (sigue a la cámara)."""
    z, cx, cy = cam
    fx, fy = focus if focus else (W / 2, GY - 250)
    sx, sy = W / 2 + (fx - cx) * z, H / 2 + (fy - 160 - cy) * z
    dark = {"night": 0.78, "cave": 0.78, "storm": 0.7, "sunset": 0.55, "room": 0.62}.get(sky, 0.42)
    ctx.save()
    view(ctx)
    if land:
        ctx.identity_matrix()
        ctx.scale(VS, VS)
        ctx.translate(0, -(H - OH / VS) / 2)
    r = H * 0.78
    g = cairo.RadialGradient(sx, sy, 0, sx, sy, r)
    g.add_color_stop_rgba(0, 1, 0.93, 0.78, 0.26 + 0.03 * math.sin(t * 1.3))
    g.add_color_stop_rgba(0.45, 1, 0.9, 0.72, 0.0)
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(g)
    ctx.paint()
    ctx.set_operator(cairo.OPERATOR_OVER)
    g = cairo.RadialGradient(sx, sy, r * 0.22, sx, sy, r * 0.95)
    g.add_color_stop_rgba(0, 0.02, 0.02, 0.06, 0)
    g.add_color_stop_rgba(1, 0.02, 0.02, 0.06, dark)
    ctx.set_source(g)
    ctx.paint()
    ctx.restore()


def _grain_surface(clean=False):
    """Grano/papel sutil y viñeta suave (se calcula una sola vez). Limpio: sin grano."""
    rng = np.random.default_rng(7)
    n = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32) * (0 if clean else 1)
    n = np.kron(n, np.ones((2, 2), dtype=np.float32))
    a = (np.clip(np.abs(n), 0, 3) * 6).astype(np.uint8)  # alfa 0..18
    v = np.where(n > 0, 255, 0).astype(np.uint16)
    pm = (v * a // 255).astype(np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    vig = (np.clip(d - 0.55, 0, 1) * 150).astype(np.uint8)
    alpha = np.maximum(a, vig)
    col = np.where(vig > a, 0, pm).astype(np.uint8)
    bgra = np.ascontiguousarray(np.dstack([col, col, col, alpha]))
    buf = bytearray(bgra.tobytes())
    surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W * 4)
    _GRAIN_KEEP.append(buf)
    return surf


_GRAIN_KEEP = []
MID_M = 520  # margen lateral de la capa media cacheada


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


# ============================================================================ textos "pop" (gancho)
POP_SLAM = (0.2, 0.15)  # duración de la entrada (gancho, resto)


def pop_scale(tl, hold, first):
    """Escala/alfa del texto pop: entra desde enorme y 'golpea' la pantalla (con rebote), sale con un pop."""
    slam = POP_SLAM[0] if first else POP_SLAM[1]
    if tl < slam:
        v = tl / slam
        k = lerp(2.6 if first else 1.9, 1.0, v * v)  # acelera hacia la pantalla
    else:
        s = tl - slam
        k = 1 - 0.14 * math.exp(-s * 11) * math.cos(s * 32)  # rebote elástico al chocar
        k *= 1 + 0.025 * math.sin(tl * 5.5)  # late suave mientras está
    a = 1.0 if first else clamp(tl / 0.06)  # el gancho ya se ve en el primer cuadro (el del feed)
    out = clamp((tl - hold + 0.16) / 0.16)
    if out > 0:
        k *= 1 + 0.3 * out
        a *= 1 - out
    return k, a


def pop_impact(tl, first):
    """Sacudida de cámara justo cuando el texto choca (0 si ya pasó)."""
    slam = POP_SLAM[0] if first else POP_SLAM[1]
    s = tl - slam
    if s < 0 or s > 0.4:
        return 0.0
    return (30 if first else 13) * (1 - s / 0.4) ** 2


def draw_pop(ctx, spr, cx, cy, scale, rot, alpha, plate):
    """Texto pop sobre una 'etiqueta' de color con contorno (se lee sobre cualquier fondo)."""
    if scale <= 0.01 or alpha <= 0.005:
        return
    w, h = spr.get_width(), spr.get_height()
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(rot)
    ctx.scale(scale, scale)
    if plate:
        pw, ph, r = w * 0.96 + 20, h * 0.86, 26
        for dx, dy, col, lw in ((10, 12, (0, 0, 0, 0.35 * alpha), 0), (0, 0, None, 9)):
            ctx.new_path()
            x0, y0 = -pw / 2 + dx, -ph / 2 + dy
            ctx.arc(x0 + pw - r, y0 + r, r, -math.pi / 2, 0)
            ctx.arc(x0 + pw - r, y0 + ph - r, r, 0, math.pi / 2)
            ctx.arc(x0 + r, y0 + ph - r, r, math.pi / 2, math.pi)
            ctx.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi)
            ctx.close_path()
            if col:
                ctx.set_source_rgba(*col)
                ctx.fill()
            else:
                pr, pg, pb = plate
                ctx.set_source_rgba(pr, pg, pb, alpha)
                ctx.fill_preserve()
                ctx.set_source_rgba(0.08, 0.08, 0.1, alpha)
                ctx.set_line_width(lw)
                ctx.stroke()
    ctx.set_source_surface(spr, -w / 2, -h / 2 + 4)
    ctx.paint_with_alpha(alpha)
    ctx.restore()

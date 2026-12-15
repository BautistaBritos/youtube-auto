"""Logo (800x800) y banner (2560x1440) de los canales stickman, dibujados con el mismo motor.

  python -m yt.stickman.branding es|en carpeta_salida
"""
import math
import random
import sys
from pathlib import Path

import cairo
from PIL import Image

from .engine import ActorTrack
from .gfx import Pen, draw_sprite, text_sprite
from .scenery import GY, Scene

TXT = {
    "es": ("STICKMAN", "VS LA HISTORIA", "¿Sobrevivirías a la historia? Datos reales en 60 segundos"),
    "en": ("STICKMAN", "VS HISTORY", "Could you survive history? Real facts in 60 seconds"),
}


def _save(surf, out):
    surf.flush()
    w, h = surf.get_width(), surf.get_height()
    im = Image.frombuffer("RGBA", (w, h), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    im.save(out, quality=95)


def _actor(pen, spec, tl=1.0, D=2.0):
    a = ActorTrack(spec, None, D, random.Random(3))
    a.draw(pen, tl, tl)


def _scene(pen, name, time=None):
    sc = Scene(name, time=time, seed=4)
    for layer in (sc.sky, sc.far, sc.mid, sc.ground):
        layer(pen, 0.5)


def banner(lang, out):
    BW, BH = 2560, 1440
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, BW, BH)
    c = cairo.Context(surf)
    pen = Pen(c, 1, 1.2)
    # fondo: la selva al atardecer, escalada para cubrir todo el ancho
    k = BW / 1080
    c.save()
    c.scale(k, k)
    c.translate(0, (BH / 2 + 215) / k - GY)  # el piso queda justo debajo de los personajes
    _scene(pen, "jungle", "sunset")
    c.restore()
    # la franja central (2560x423) es lo que se ve en celular y compu: ahí va todo
    cy = BH / 2
    g = cairo.LinearGradient(0, cy - 300, 0, cy + 300)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(0.5, 0, 0, 0, 0.35)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g)
    c.rectangle(0, cy - 300, BW, 600)
    c.fill()
    # T-rex rugiendo a la derecha, Palito corriendo/festejando a la izquierda
    floor = cy + 205
    c.save()
    c.translate(BW / 2 + 760, floor)
    c.scale(0.7, 0.7)
    c.translate(-540, -GY)
    _actor(pen, {"type": "trex", "x": 0.5, "do": "roar", "facing": "left", "scale": 0.75})
    c.restore()
    c.save()
    c.translate(BW / 2 - 700, floor)
    c.scale(0.85, 0.85)
    c.translate(-540, -GY)
    _actor(pen, {"type": "stickman", "x": 0.5, "do": "cheer", "face": "happy", "prop": "spear"})
    c.restore()
    a, b, tag = TXT[lang]
    draw_sprite(c, text_sprite(a, 150, "#FFFFFF", "#141414", 14), BW / 2, cy - 115)
    draw_sprite(c, text_sprite(b, 128, "#FFD400", "#141414", 14), BW / 2, cy + 25)
    draw_sprite(c, text_sprite(tag, 44, "#FFFFFF", "#141414", 6, kind="body"), BW / 2, cy + 140)
    _save(surf, out)


def logo(out):
    S = 800
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
    c = cairo.Context(surf)
    pen = Pen(c, 1, 1.0)
    g = cairo.RadialGradient(S / 2, S * 0.55, 40, S / 2, S / 2, S * 0.75)
    g.add_color_stop_rgb(0, 1.0, 0.78, 0.25)
    g.add_color_stop_rgb(1, 0.93, 0.33, 0.12)
    c.set_source(g)
    c.paint()
    # rayos de sol
    c.save()
    c.translate(S / 2, S * 0.62)
    for i in range(16):
        c.rotate(math.tau / 16)
        c.move_to(0, 0)
        c.line_to(-60, -S)
        c.line_to(60, -S)
        c.close_path()
        c.set_source_rgba(1, 1, 1, 0.08)
        c.fill()
    c.restore()
    # T-rex asomando atrás, a la derecha
    c.save()
    c.translate(S * 0.98, S * 0.98)
    c.scale(0.9, 0.9)
    c.translate(-540, -GY)
    _actor(pen, {"type": "trex", "x": 0.5, "do": "roar", "facing": "left", "scale": 0.75})
    c.restore()
    # Palito grande, de medio cuerpo, festejando
    c.save()
    c.translate(S * 0.4, S * 1.36)
    c.scale(1.45, 1.45)
    c.translate(-540, -GY)
    _actor(pen, {"type": "stickman", "x": 0.5, "do": "cheer", "face": "happy"})
    c.restore()
    _save(surf, out)


if __name__ == "__main__":
    lang, outdir = sys.argv[1], Path(sys.argv[2])
    outdir.mkdir(parents=True, exist_ok=True)
    banner(lang, outdir / f"stickman-{lang}-banner.jpg")
    logo(outdir / f"stickman-{lang}-logo.jpg")

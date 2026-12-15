"""Logo (800x800) y banner (2560x1440) de los canales de fútbol (Fútbol Oculto / Football Uncovered).

  python -m yt.stickman.branding_futbol carpeta_salida
"""
import math
import sys
from pathlib import Path

import cairo

from .actors import football
from .branding import _actor, _save
from .gfx import Pen, draw_sprite, text_sprite
from .scenery import GY, Scene, draw_set_prop

TXT = {
    "es": ("FÚTBOL", "OCULTO", "Lo que nunca te contaron del fútbol"),
    "en": ("FOOTBALL", "UNCOVERED", "The football stories nobody told you"),
}
GREEN = "#2EE06F"
ARG = {"outfit": "jersey", "band": "none", "cloth": "#75AADB", "kit": {"stripe": "#FFFFFF", "shorts": "#141414", "num": "10"}}
RED = {"outfit": "jersey", "band": "none", "cloth": "#D32F2F", "kit": {"shorts": "#FFFFFF", "num": "7", "numcol": "#FFFFFF"}}


def banner(lang, out):
    BW, BH = 2560, 1440
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, BW, BH)
    c = cairo.Context(surf)
    pen = Pen(c, 1, 1.2)
    c.set_source_rgb(0.08, 0.1, 0.2)
    c.paint()
    k = 1.55
    c.save()
    c.translate(BW / 2, 0)
    c.scale(k, k)
    c.translate(-540, (BH / 2 + 240) / k - GY)
    sc = Scene("stadium", seed=4)
    for layer in (sc.sky, sc.far, sc.ground):
        layer(pen, 0.5)
    c.restore()
    cy = BH / 2
    g = cairo.LinearGradient(0, cy - 320, 0, cy + 320)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(0.5, 0, 0, 0, 0.5)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g)
    c.rectangle(0, cy - 320, BW, 640)
    c.fill()
    floor = cy + 228
    # arco a la derecha, el 10 festejando a la izquierda, el 7 agarrándose la cabeza
    c.save()
    c.translate(BW / 2 + 820, floor)
    c.scale(0.62, 0.62)
    c.translate(-540, -GY)
    draw_set_prop(pen, "goal", 540, 0.5, 1.0, y=GY)
    football(pen, 590, GY - 150, 30, 0.4, spin=0.5)
    c.restore()
    for x, spec in ((-900, {**ARG, "do": "cheer", "face": "happy"}), (620, {**RED, "do": "facepalm", "face": "sad", "facing": "left"})):
        c.save()
        c.translate(BW / 2 + x, floor)
        c.scale(1.0, 1.0)
        c.translate(-540, -GY)
        _actor(pen, {"type": "stickman", "x": 0.5, **spec})
        c.restore()
    a, b, tag = TXT[lang]
    s1 = text_sprite(a, 150, "#FFFFFF", "#141414", 14)
    s2 = text_sprite(b, 150, GREEN, "#141414", 14)
    w1, w2 = s1.get_width() - 40, s2.get_width() - 40
    f = min(1.0, 1150 / (w1 + w2))  # que no tape a los jugadores
    w1, w2 = w1 * f, w2 * f
    x0 = BW / 2 - (w1 + w2) / 2
    draw_sprite(c, s1, x0 + w1 / 2, cy - 70, f)
    draw_sprite(c, s2, x0 + w1 + w2 / 2, cy - 70, f)
    draw_sprite(c, text_sprite(tag, 54, "#FFFFFF", "#141414", 7, kind="body"), BW / 2, cy + 60, 0.9)
    _save(surf, out)


def logo(out):
    S = 800
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S)
    c = cairo.Context(surf)
    pen = Pen(c, 1, 1.0)
    g = cairo.RadialGradient(S / 2, S * 0.45, 30, S / 2, S / 2, S * 0.78)
    g.add_color_stop_rgb(0, 0.12, 0.55, 0.28)
    g.add_color_stop_rgb(1, 0.02, 0.12, 0.07)
    c.set_source(g)
    c.paint()
    c.save()  # haces de luz de estadio
    c.translate(S / 2, S * 1.05)
    for i in range(-4, 5):
        c.save()
        c.rotate(i * 0.2)
        c.move_to(0, 0)
        c.line_to(-38, -S * 1.2)
        c.line_to(38, -S * 1.2)
        c.close_path()
        c.set_source_rgba(1, 1, 1, 0.06)
        c.fill()
        c.restore()
    c.restore()
    # pelota grande y lupa encima ("lo oculto")
    football(pen, S * 0.44, S * 0.46, 230, 0.0, spin=0.3)
    lx, ly, lr = S * 0.6, S * 0.6, 135
    pen.line([(lx + lr * 0.7, ly + lr * 0.7), (lx + lr * 1.55, ly + lr * 1.55)], lw=62, smooth=False)
    pen.line([(lx + lr * 0.75, ly + lr * 0.75), (lx + lr * 1.5, ly + lr * 1.5)], lw=40, color=(0.45, 0.28, 0.15), smooth=False)
    pen.circle(lx, ly, lr + 22, (0.18, 0.88, 0.44), lw=10)
    pen.circle(lx, ly, lr, (0.86, 0.95, 1.0), lw=8)
    c.save()
    c.arc(lx, ly, lr - 4, 0, math.tau)
    c.clip()
    pen.circle(lx, ly, lr, (1, 1, 1), lw=0)
    football(pen, lx - 60, ly - 40, 300, 0.0, spin=0.9)
    c.set_source_rgba(0.75, 0.9, 1, 0.25)
    c.paint()
    c.restore()
    pen.line([(lx - lr * 0.55, ly - lr * 0.35), (lx - lr * 0.25, ly - lr * 0.65)], lw=14, color=(1, 1, 1), alpha=0.8)
    _save(surf, out)


if __name__ == "__main__":
    outdir = Path(sys.argv[1])
    outdir.mkdir(parents=True, exist_ok=True)
    for lang in ("es", "en"):
        banner(lang, outdir / f"futbol-{lang}-banner.jpg")
    logo(outdir / "futbol-logo.jpg")

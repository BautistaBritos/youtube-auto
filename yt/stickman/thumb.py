"""Miniatura dibujada para videos largos stickman (1280x720): escena colorida, personajes grandes y texto enorme.

Guion: "stick_thumb": {"scene": "jungle", "time": null, "text": ["¿DURARÍAS", "1 DÍA?"],
                       "actors": [{"type": "stickman", "x": 0.58, "do": "scared", "face": "shock", "size": 1.0}, ...]}
"x" va de 0 a 1 sobre el ancho de la miniatura; "size" agranda o achica a cada personaje.
"""
import random
from pathlib import Path

import cairo
from PIL import Image, ImageEnhance

from .engine import ActorTrack
from .gfx import Pen, draw_sprite, text_sprite
from .scenery import GY, Scene

TW, TH = 1280, 720
BASE = {"stickman": 1.35, "trex": 0.75, "longneck": 0.45, "mammoth": 0.8, "sabercat": 1.0, "ptero": 1.2}


def make_stick_thumb(spec: dict, out: Path, accent="#FFD400") -> Path:
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW, TH)
    c = cairo.Context(surf)
    pen = Pen(c, 2, 1.0)
    k = TW / 1080
    floor = TH * 0.93
    c.save()
    c.scale(k, k)
    c.translate(0, floor / k - GY)
    sc = Scene(spec.get("scene", "jungle"), spec.get("time"), seed=4)
    for layer in (sc.sky, sc.far, sc.mid, sc.ground):
        layer(pen, 0.5)
    c.restore()
    for a in spec.get("actors", []):
        a = dict(a)
        typ = a.get("type", "stickman")
        size = a.pop("size", 1.0)
        x = a.pop("x", 0.6)
        a.setdefault("id", typ)
        a["x"] = 0.5
        a["scale"] = BASE.get(typ, 1.0) * size / 1.3
        c.save()
        c.translate(x * TW, floor + a.pop("dy", 0))
        c.translate(-540, -GY)
        tr = ActorTrack(a, None, 2.0, random.Random(3))
        tr.draw(pen, 1.0, 1.0)
        c.restore()
    lines = spec.get("text", [])
    y = TH * (0.3 if len(lines) > 1 else 0.4)
    for i, line in enumerate(lines):
        spr = text_sprite(line, 150, "#FFFFFF" if i == 0 else accent, "#141414", 16)
        fit = min(1.0, TW * 0.47 / spr.get_width())
        draw_sprite(c, spr, 40 + spr.get_width() * fit / 2, y, fit, -0.03)
        y += 170
    surf.flush()
    im = Image.frombuffer("RGBA", (TW, TH), bytes(surf.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
    im = ImageEnhance.Color(im).enhance(1.15)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, quality=92)
    return out

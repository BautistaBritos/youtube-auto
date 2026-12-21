"""Textos estilo shorts de anime: títulos 3D amarillos, onomatopeyas tipo sticker y subtítulos palabra por palabra."""
from __future__ import annotations

from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from ..config import FONTS_DIR

TITLE_FONT = FONTS_DIR / "LilitaOne-Regular.ttf"
CAP_FONT = FONTS_DIR / "Montserrat-Var.ttf"


@lru_cache(maxsize=64)
def font(kind, size):
    if kind == "cap":
        f = ImageFont.truetype(str(CAP_FONT), size)
        try:
            f.set_variation_by_name("ExtraBold")
        except Exception:  # noqa: BLE001
            pass
        return f
    return ImageFont.truetype(str(TITLE_FONT), size)


def to_surface(im):
    import cairo
    arr = np.array(im.convert("RGBA"), dtype=np.uint8)
    a = arr[..., 3:4].astype(np.uint16)
    rgb = (arr[..., :3].astype(np.uint16) * a // 255).astype(np.uint8)
    bgra = np.concatenate([rgb[..., ::-1], arr[..., 3:4]], axis=2).copy()
    h, w = bgra.shape[:2]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    stride = surf.get_stride()
    buf = surf.get_data()
    m = np.ndarray(shape=(h, stride // 4, 4), dtype=np.uint8, buffer=buf)
    m[:, :w, :] = bgra
    surf.mark_dirty()
    return surf


@lru_cache(maxsize=256)
def sprite(text, size=120, fill="#FFFFFF", stroke="#141414", sw=10, kind="title"):
    f = font(kind, size)
    b = f.getbbox(text, stroke_width=sw)
    w, h = b[2] - b[0] + 30, b[3] - b[1] + 30
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((15 - b[0], 15 - b[1]), text, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)
    return to_surface(im)


@lru_cache(maxsize=128)
def title3d(text, size=150, top="#FFE95C", bottom="#F5A800", stroke="#2A1400", depth=14, max_w=980):
    """Título amarillo con degradé, borde grueso y extrusión hacia abajo (como '800 AÑOS')."""
    f = font("title", size)
    lines = text.split("\n")
    sw = max(8, size // 14)
    boxes = [f.getbbox(ln, stroke_width=sw) for ln in lines]
    lw = max(b[2] - b[0] for b in boxes)
    if lw > max_w:  # achicar para que entre
        return title3d(text, int(size * max_w / lw), top, bottom, stroke, depth, max_w)
    lh = int(size * 1.02)
    W, H = lw + 60, lh * len(lines) + depth + 60
    mask = Image.new("L", (W, H), 0)
    outline = Image.new("L", (W, H), 0)
    dm, do = ImageDraw.Draw(mask), ImageDraw.Draw(outline)
    y = 24
    for ln, b in zip(lines, boxes):
        x = (W - (b[2] - b[0])) / 2 - b[0]
        do.text((x, y - b[1] * 0.6), ln, font=f, fill=255, stroke_width=sw, stroke_fill=255)
        dm.text((x, y - b[1] * 0.6), ln, font=f, fill=255)
        y += lh
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    st = Image.new("RGBA", (W, H), stroke)
    for k in range(depth, 0, -2):  # extrusión
        im.paste(st, (0, k), outline)
    im.paste(st, (0, 0), outline)
    grad = Image.new("RGBA", (W, H))
    t, bt = Image.new("RGBA", (1, 1), top).getpixel((0, 0)), Image.new("RGBA", (1, 1), bottom).getpixel((0, 0))
    g = np.zeros((H, W, 4), np.uint8)
    for yy in range(H):
        u = min(1, max(0, (yy - 20) / max(1, H - depth - 40)))
        g[yy] = [int(t[i] + (bt[i] - t[i]) * u) for i in range(4)]
    grad = Image.fromarray(g, "RGBA")
    im.paste(grad, (0, 0), mask)
    # brillo arriba
    top_mask = Image.new("L", (W, H), 0)
    top_mask.paste(mask.crop((0, 0, W, int(H * 0.36))), (0, 0))
    hl = Image.new("RGBA", (W, H), (255, 255, 255, 0))
    hl.putalpha(top_mask.point(lambda v: v * 60 // 255))
    im = Image.alpha_composite(im, hl)
    return to_surface(im)


def caption_groups(words, maxw=3):
    """Agrupa palabras de a 2-3 (cortando en puntuación) para subtítulos estilo karaoke."""
    groups, cur = [], []
    for w in words:
        # si con esta palabra la línea queda muy larga (letra chica), cortar antes
        if cur and len(" ".join(x[2] for x in cur + [w])) > 17:
            groups.append(cur)
            cur = []
        cur.append(w)
        if len(cur) >= maxw or w[2].rstrip().endswith((".", ",", "?", "!", ":", ";")):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    return groups


@lru_cache(maxsize=512)
def caption_sprite(words_tuple, hi, size=74):
    """Línea de subtítulo: palabras en blanco y la actual en amarillo, borde negro."""
    f = font("cap", size)
    sw = 9
    parts = [w.upper() for w in words_tuple]
    space = int(size * 0.3)
    widths = [f.getbbox(p, stroke_width=sw)[2] - f.getbbox(p, stroke_width=sw)[0] for p in parts]
    W = sum(widths) + space * (len(parts) - 1) + 40
    H = int(size * 1.5) + 20
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 20
    for i, (p, w) in enumerate(zip(parts, widths)):
        b = f.getbbox(p, stroke_width=sw)
        d.text((x - b[0] + 4, 14 - b[1] + 6), p, font=f, fill=(0, 0, 0, 120), stroke_width=sw, stroke_fill=(0, 0, 0, 120))
        d.text((x - b[0], 14 - b[1]), p, font=f, fill="#FFD400" if i == hi else "#FFFFFF", stroke_width=sw, stroke_fill="#111111")
        x += w + space
    return to_surface(im)

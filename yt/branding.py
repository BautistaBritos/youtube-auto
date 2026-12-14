"""Genera logo (800x800) y banner (2560x1440) de un canal.

  python -m yt.branding "LO QUE OCULTÓ LA HISTORIA" "OCULTÓ" "Misterios, casos sin resolver..." salida_prefijo
"""
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .config import FONT_TITLE, FONT_BODY

ACCENT = (255, 212, 0)


def _bg(w, h, seed=7):
    rnd = random.Random(seed)
    img = Image.new("RGB", (w, h), (14, 13, 18))
    noise = Image.effect_noise((w // 4, h // 4), 40).resize((w, h)).convert("RGB")
    img = Image.blend(img, noise, 0.06)
    glow = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(glow)
    d.ellipse([w * 0.15, h * 0.05, w * 0.85, h * 0.95], fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(min(w, h) * 0.18))
    img = Image.composite(Image.new("RGB", (w, h), (58, 44, 30)), img, glow)
    # polvo / partículas
    d = ImageDraw.Draw(img)
    for _ in range(int(w * h / 9000)):
        x, y, r = rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(0.5, 2.2)
        c = rnd.randint(70, 140)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(c, c - 10, c - 30))
    return img


def _keyhole(d, cx, cy, s, fill):
    r = s * 0.28
    d.ellipse([cx - r, cy - s * 0.42 - r, cx + r, cy - s * 0.42 + r], fill=fill)
    d.polygon([(cx - s * 0.13, cy - s * 0.32), (cx + s * 0.13, cy - s * 0.32),
               (cx + s * 0.24, cy + s * 0.48), (cx - s * 0.24, cy + s * 0.48)], fill=fill)


def logo(out):
    S = 800
    img = _bg(S, S, 3)
    cx, cy, k = S / 2, S / 2 + 60, 560
    mask = Image.new("L", (S, S), 0)
    _keyhole(ImageDraw.Draw(mask), cx, cy, k, 255)
    glow = mask.filter(ImageFilter.GaussianBlur(45)).point(lambda v: int(v * 0.6))
    img = Image.composite(Image.new("RGB", (S, S), ACCENT), img, glow)
    img = Image.composite(Image.new("RGB", (S, S), ACCENT), img, mask)
    d = ImageDraw.Draw(img)
    # ojo dentro de la cabeza de la cerradura
    ex, ey = cx, cy - 0.42 * k
    d.ellipse([ex - 105, ey - 70, ex + 105, ey + 70], fill=(14, 13, 18))
    d.ellipse([ex - 46, ey - 46, ex + 46, ey + 46], fill=ACCENT)
    d.ellipse([ex - 22, ey - 22, ex + 22, ey + 22], fill=(14, 13, 18))
    img.save(out, quality=95)


def banner(title, highlight, tagline, out):
    """Todo el texto dentro de la zona segura central (1546x423) que se ve en todos los dispositivos."""
    W, H = 2560, 1440
    img = _bg(W, H, 11)
    d = ImageDraw.Draw(img)
    size = 200
    font = ImageFont.truetype(str(FONT_TITLE), size)
    while font.getlength(title) > 1450 and size > 80:
        size -= 4
        font = ImageFont.truetype(str(FONT_TITLE), size)
    tsize = 44
    tf = ImageFont.truetype(str(FONT_BODY), tsize)
    while tf.getlength(tagline) > 1350 and tsize > 24:
        tsize -= 2
        tf = ImageFont.truetype(str(FONT_BODY), tsize)
    tb = d.textbbox((0, 0), title, font=font)
    th = tb[3] - tb[1]
    gb = d.textbbox((0, 0), tagline, font=tf)
    gh = gb[3] - gb[1]
    block = th + 40 + 6 + 36 + gh
    y0 = (H - block) / 2
    x = (W - font.getlength(title)) / 2
    for w in title.split():
        col = ACCENT if w.upper() == highlight.upper() else (245, 240, 230)
        d.text((x, y0 - tb[1]), w, font=font, fill=col, stroke_width=4, stroke_fill=(0, 0, 0))
        x += font.getlength(w + " ")
    ly = y0 + th + 40
    d.line([(W / 2 - 220, ly), (W / 2 + 220, ly)], fill=ACCENT, width=6)
    d.text(((W - tf.getlength(tagline)) / 2, ly + 6 + 36 - gb[1]), tagline, font=tf, fill=(200, 192, 178))
    img.save(out, quality=93)


if __name__ == "__main__":
    t, hl, tag, prefix = sys.argv[1:5]
    logo(f"{prefix}-logo.jpg")
    banner(t, hl, tag, f"{prefix}-banner.jpg")

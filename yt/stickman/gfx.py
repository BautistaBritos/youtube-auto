"""Primitivas de dibujo 'hecho a mano' (cairo): contornos gruesos con leve temblor, formas suaves y textos."""
import math
from functools import lru_cache

import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from ..config import FONTS_DIR

INK = (0.09, 0.08, 0.10)
LW = 7.0  # grosor de contorno base


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def mix(c1, c2, u):
    return tuple(a + (b - a) * u for a, b in zip(c1, c2))


def shade(c, k):
    """k<0 oscurece, k>0 aclara."""
    return mix(c, (0, 0, 0), -k) if k < 0 else mix(c, (1, 1, 1), k)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def ease_out(u):
    u = clamp(u)
    return 1 - (1 - u) ** 3


def ease_back(u):
    """Sobrepasa un poco y vuelve: ideal para 'pop'."""
    u = clamp(u)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2


def lerp(a, b, u):
    return a + (b - a) * u


class Pen:
    """Envuelve el contexto cairo y agrega el 'temblor' de dibujo a mano (cambia cada pocos cuadros)."""

    def __init__(self, ctx: cairo.Context, boil: int, amp: float = 1.6):
        self.c = ctx
        self.boil = boil
        self.amp = amp

    def _n(self, x, y, k):
        v = math.sin(x * 12.9898 + y * 78.233 + (self.boil + k) * 37.719) * 43758.5453
        return (v - math.floor(v)) * 2 - 1

    def j(self, p, amp=None):
        a = self.amp if amp is None else amp
        if a <= 0:
            return p
        x, y = p
        return (x + self._n(round(x / 7), round(y / 7), 1) * a, y + self._n(round(x / 7), round(y / 7), 2) * a)

    # --- caminos
    def smooth(self, pts, closed=True, jit=None, tension=1.0):
        c = self.c
        pts = [self.j(p, jit) for p in pts]
        n = len(pts)
        if n < 2:
            return
        c.move_to(*pts[0])
        last = n if closed else n - 1
        for i in range(last):
            p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
            p1, p2 = pts[i], pts[(i + 1) % n]
            p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
            c1 = (p1[0] + (p2[0] - p0[0]) / 6 * tension, p1[1] + (p2[1] - p0[1]) / 6 * tension)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6 * tension, p2[1] - (p3[1] - p1[1]) / 6 * tension)
            c.curve_to(*c1, *c2, *p2)
        if closed:
            c.close_path()

    def poly(self, pts, closed=True, jit=None):
        pts = [self.j(p, jit) for p in pts]
        self.c.move_to(*pts[0])
        for p in pts[1:]:
            self.c.line_to(*p)
        if closed:
            self.c.close_path()

    def fill_stroke(self, fill=None, lw=LW, ink=INK, alpha=1.0, sh=0.0):
        c = self.c
        if fill is not None and sh:
            # volumen: degradé vertical (luz arriba, sombra abajo)
            x1, y1, x2, y2 = c.fill_extents()
            g = cairo.LinearGradient(0, y1, 0, y2)
            g.add_color_stop_rgba(0, *shade(fill, sh * 0.55), alpha)
            g.add_color_stop_rgba(0.45, *fill, alpha)
            g.add_color_stop_rgba(1, *shade(fill, -sh), alpha)
            c.set_source(g)
            if lw > 0:
                c.fill_preserve()
            else:
                c.fill()
                return
        elif fill is not None:
            c.set_source_rgba(*fill, alpha)
            if lw > 0:
                c.fill_preserve()
            else:
                c.fill()
                return
        if lw > 0:
            c.set_source_rgba(*ink, alpha)
            c.set_line_width(lw)
            c.set_line_join(cairo.LINE_JOIN_ROUND)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.stroke()
        else:
            c.new_path()

    # --- formas
    def shape(self, pts, fill, lw=LW, jit=None, smooth=True, alpha=1.0, sh=0.0, ink=INK):
        (self.smooth if smooth else self.poly)(pts, True, jit)
        self.fill_stroke(fill, lw, alpha=alpha, sh=sh, ink=ink)

    def ellipse(self, cx, cy, rx, ry, fill, lw=LW, rot=0.0, n=16, jit=None, alpha=1.0, sh=0.0, ink=INK):
        ca, sa = math.cos(rot), math.sin(rot)
        pts = []
        for i in range(n):
            a = 2 * math.pi * i / n
            x, y = rx * math.cos(a), ry * math.sin(a)
            pts.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
        self.shape(pts, fill, lw, jit, alpha=alpha, sh=sh, ink=ink)

    def circle(self, cx, cy, r, fill, lw=LW, jit=None, alpha=1.0, sh=0.0, ink=INK):
        self.ellipse(cx, cy, r, r, fill, lw, jit=jit, alpha=alpha, sh=sh, ink=ink)

    def soft(self, cx, cy, rx, ry, color, alpha):
        """Mancha difusa (sombras en el piso, brillos, niebla)."""
        c = self.c
        c.save()
        c.translate(cx, cy)
        c.scale(1, ry / max(rx, 1))
        g = cairo.RadialGradient(0, 0, 0, 0, 0, rx)
        g.add_color_stop_rgba(0, *color, alpha)
        g.add_color_stop_rgba(0.6, *color, alpha * 0.6)
        g.add_color_stop_rgba(1, *color, 0)
        c.set_source(g)
        c.arc(0, 0, rx, 0, 2 * math.pi)
        c.fill()
        c.restore()

    def line(self, pts, lw=LW, color=INK, jit=None, alpha=1.0, smooth=True):
        if smooth and len(pts) > 2:
            self.smooth(pts, False, jit)
        else:
            self.poly(pts, False, jit)
        c = self.c
        c.set_source_rgba(*color, alpha)
        c.set_line_width(lw)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.stroke()

    def dot(self, x, y, r, color=INK, alpha=1.0):
        self.c.arc(x, y, r, 0, 2 * math.pi)
        self.c.set_source_rgba(*color, alpha)
        self.c.fill()

    def taper(self, pts, w0, w1, fill, lw=LW, sh=0.0, ink=INK):
        """Forma alargada que se afina (colas, cuellos, hojas): pts es el eje central."""
        left, right = [], []
        n = len(pts)
        for i, (x, y) in enumerate(pts):
            a = pts[min(i + 1, n - 1)]
            b = pts[max(i - 1, 0)]
            dx, dy = a[0] - b[0], a[1] - b[1]
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            w = lerp(w0, w1, i / (n - 1)) / 2
            left.append((x + nx * w, y + ny * w))
            right.append((x - nx * w, y - ny * w))
        self.shape(left + right[::-1], fill, lw, sh=sh, ink=ink)


# ---------------------------------------------------------------- textos (PIL -> superficie cairo)
FONT_FILES = {"title": "Anton-Regular.ttf", "body": "ArchivoBlack-Regular.ttf"}


@lru_cache(maxsize=64)
def _font(kind, size):
    return ImageFont.truetype(str(FONTS_DIR / FONT_FILES[kind]), size)


_KEEP = []


def pil_to_surface(im: Image.Image):
    arr = np.asarray(im.convert("RGBA"), dtype=np.uint16)
    a = arr[..., 3:4]
    pm = (arr[..., :3] * a // 255).astype(np.uint8)
    bgra = np.ascontiguousarray(np.dstack([pm[..., 2], pm[..., 1], pm[..., 0], arr[..., 3].astype(np.uint8)]))
    h, w = bgra.shape[:2]
    buf = bytearray(bgra.tobytes())
    surf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, w, h, w * 4)
    _KEEP.append(buf)  # mantener viva la memoria mientras exista la superficie
    return surf


@lru_cache(maxsize=256)
def text_sprite(text, size=110, fill="#FFD400", stroke="#141414", stroke_w=10, kind="title", shadow=True):
    f = _font(kind, size)
    lines = text.split("\n")
    boxes = [f.getbbox(line) for line in lines]
    w = max(b[2] - b[0] for b in boxes) + stroke_w * 2 + 24
    lh = int(size * 1.08)
    h = lh * len(lines) + stroke_w * 2 + 30
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = stroke_w + 6
    for line, b in zip(lines, boxes):
        x = (w - (b[2] - b[0])) / 2 - b[0]
        if shadow:
            d.text((x + 6, y + 8 - b[1] * 0.5), line, font=f, fill=(0, 0, 0, 110), stroke_width=stroke_w,
                   stroke_fill=(0, 0, 0, 110))
        d.text((x, y - b[1] * 0.5), line, font=f, fill=fill, stroke_width=stroke_w, stroke_fill=stroke)
        y += lh
    return pil_to_surface(im)


def draw_sprite(ctx, surf, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    w, h = surf.get_width(), surf.get_height()
    if scale <= 0.01 or alpha <= 0.005:
        return
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(rot)
    ctx.scale(scale, scale)
    ctx.set_source_surface(surf, -w / 2, -h / 2)
    ctx.paint_with_alpha(alpha)
    ctx.restore()

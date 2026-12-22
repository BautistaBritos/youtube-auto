"""Fondos (rayos de color, mar, campo de batalla...), íconos (fruta, temblor, oscuridad, haki...) y efectos."""
from __future__ import annotations

import math

import cairo

from .chars import INK, col, line, paint, poly, rr, shade, smooth

RAYS = {  # (claro, oscuro)
    "orange": ("#F9A825", "#EF7C12"), "blue": ("#2F73E0", "#1F55BE"), "red": ("#D93A2E", "#A8231B"),
    "green": ("#1E9A55", "#11683A"), "purple": ("#7A45D8", "#4C2A9A"), "gold": ("#FFC83D", "#F29A1A"),
    "teal": ("#1FA3A3", "#127272"), "pink": ("#E8508C", "#B42E66"), "dark": ("#2A2238", "#16121F"),
}


def rays(c, W, H, kind="orange", t=0.0, cx=None, cy=None, n=18):
    a, b = (col(x) for x in RAYS.get(kind, RAYS["orange"]))
    cx, cy = cx if cx is not None else W / 2, cy if cy is not None else H * 0.42
    c.set_source_rgb(*b)
    c.paint()
    R = math.hypot(W, H)
    rot = t * 0.06
    for i in range(n):
        a0 = rot + i * 2 * math.pi / n
        c.move_to(cx, cy)
        c.line_to(cx + math.cos(a0) * R, cy + math.sin(a0) * R)
        c.line_to(cx + math.cos(a0 + math.pi / n) * R, cy + math.sin(a0 + math.pi / n) * R)
        c.close_path()
        c.set_source_rgb(*a)
        c.fill()
    glow(c, cx, cy, W * 0.55, shade(a, 0.45), 0.55)
    vignette(c, W, H, 0.55)


def glow(c, x, y, r, color, alpha):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *color, alpha)
    g.add_color_stop_rgba(0.5, *color, alpha * 0.4)
    g.add_color_stop_rgba(1, *color, 0)
    c.set_source(g)
    c.arc(x, y, r, 0, 2 * math.pi)
    c.fill()


def vignette(c, W, H, k=0.5):
    g = cairo.RadialGradient(W / 2, H * 0.45, H * 0.28, W / 2, H * 0.45, H * 0.78)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, k)
    c.set_source(g)
    c.paint()


def dark_glow(c, W, H, color="#1E9A55", t=0.0):
    c.set_source_rgb(0.04, 0.04, 0.06)
    c.paint()
    glow(c, W / 2, H * 0.45, W * 0.8 * (1 + 0.03 * math.sin(t * 2)), col(color), 0.45)


def sky(c, W, H, top, bot, horizon):
    g = cairo.LinearGradient(0, 0, 0, horizon)
    g.add_color_stop_rgb(0, *col(top))
    g.add_color_stop_rgb(1, *col(bot))
    c.set_source(g)
    c.rectangle(0, 0, W, horizon + 2)
    c.fill()


def sea(c, W, H, t=0.0, mood="day"):
    hz = H * 0.58
    pal = {"day": ("#3FA0F0", "#BFE6FF", "#2A7CC8", "#1F5FA0"), "sunset": ("#F06A3A", "#FFD27A", "#C8563A", "#7A2F3A"),
           "night": ("#0E1638", "#2E447F", "#14244A", "#0A1530"), "storm": ("#2E3440", "#6B7484", "#2F3A48", "#1C232E")}[mood]
    sky(c, W, H, pal[0], pal[1], hz)
    if mood == "sunset":
        c.arc(W * 0.5, hz, 140, math.pi, 2 * math.pi)
        c.set_source_rgb(*col("#FFE9A8"))
        c.fill()
    if mood == "night":
        c.arc(W * 0.78, H * 0.16, 60, 0, 2 * math.pi)
        c.set_source_rgb(*col("#F4F0DC"))
        c.fill()
        for k in range(40):
            c.arc((k * 197.3) % W, (k * 89.7) % (hz * 0.9), 2 + k % 3, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.7)
            c.fill()
    g = cairo.LinearGradient(0, hz, 0, H)
    g.add_color_stop_rgb(0, *col(pal[2]))
    g.add_color_stop_rgb(1, *col(pal[3]))
    c.set_source(g)
    c.rectangle(0, hz, W, H - hz)
    c.fill()
    for k in range(9):  # olas
        y = hz + 30 + k * 70
        x0 = (t * 40 * (1 + k * 0.2) + k * 130) % 260 - 260
        while x0 < W:
            line(c, [(x0, y), (x0 + 60, y)], 6, shade(col(pal[2]), 0.35), 0.6)
            x0 += 260


def ground(c, W, H, gy, color="#8A6A48", top=None):
    c.rectangle(0, gy - 40, W, H - gy + 40)
    g = cairo.LinearGradient(0, gy - 40, 0, H)
    g.add_color_stop_rgb(0, *shade(col(color), 0.1))
    g.add_color_stop_rgb(1, *shade(col(color), -0.4))
    c.set_source(g)
    c.fill()


def battlefield(c, W, H, gy, t=0.0, kind="red"):
    rays(c, W, H, kind, t, cy=gy - 400)
    ground(c, W, H, gy, "#6B5440")
    for (x0, x1) in ((0.1, 0.35), (0.55, 0.9)):  # grietas
        line(c, [(W * x0, gy + 20), (W * (x0 + 0.08), gy + 60), (W * (x0 + 0.05), gy + 110), (W * x1, gy + 150)], 6, "#2A1E14", 0.8)


def deck(c, W, H, gy, t=0.0, mood="day"):
    sea(c, W, H, t, mood)
    c.rectangle(0, gy - 210, W, 26)
    paint(c, "#7A4A28", lw=4)
    for k in range(11):
        c.rectangle(k * W / 10 - 9, gy - 200, 18, 170)
        paint(c, "#8A5A30", lw=3.5)
    c.rectangle(0, gy - 40, W, H)
    paint(c, "#A86E3C", lw=4)
    for k in range(8):
        line(c, [(0, gy + k * 70), (W, gy + k * 70)], 3, "#7A4A28", 0.7)


def city(c, W, H, gy, t=0.0, kind="dark"):
    rays(c, W, H, kind, t)
    for k in range(9):
        x = k * W / 8 - 60
        h = 300 + (k * 137) % 360
        c.rectangle(x, gy - h, 150, h + 400)
        c.set_source_rgba(0.08, 0.06, 0.1, 0.9)
        c.fill()
        for j in range(int(h / 70)):
            c.rectangle(x + 30, gy - h + 30 + j * 70, 26, 30)
            c.rectangle(x + 90, gy - h + 30 + j * 70, 26, 30)
            c.set_source_rgba(1, 0.85, 0.4, 0.5 if (j + k) % 3 else 0.1)
            c.fill()


def forest(c, W, H, gy, t=0.0, mood="day"):
    """Bosque en capas: cielo, árboles lejanos y cercanos que se mecen, pasto con luz."""
    top, bot = {"day": ("#8FD3F0", "#D8F1E0"), "night": ("#1B2448", "#3A4A6E"), "sunset": ("#F7A35C", "#FBE0A8")}.get(mood, ("#8FD3F0", "#D8F1E0"))
    g = cairo.LinearGradient(0, 0, 0, gy)
    g.add_color_stop_rgb(0, *col(top))
    g.add_color_stop_rgb(1, *col(bot))
    c.rectangle(0, 0, W, H)
    c.set_source(g)
    c.fill()
    dk = 0.55 if mood == "night" else 0.0
    for layer, (n, base, hgt, tone) in enumerate(((7, gy - 120, 560, "#4F9A5A"), (5, gy - 40, 820, "#2F7A3E"))):
        for k in range(n):
            x = (k + 0.5) * W / n + ((k * 97 + layer * 53) % 120) - 60
            sway = math.sin(t * 1.1 + k * 1.7 + layer) * (6 + layer * 6)
            tw = W / n * 0.16
            c.rectangle(x - tw / 2, base - hgt * 0.45, tw, hgt * 0.45 + 60)
            paint(c, shade(col("#7A5232"), -0.2 * layer - dk), lw=3)
            for j, (dx, dy, r) in enumerate(((0, -0.62, 0.34), (-0.22, -0.48, 0.26), (0.22, -0.5, 0.27), (0, -0.82, 0.24))):
                c.arc(x + dx * hgt * 0.5 + sway * (1 + j * 0.3), base + dy * hgt, r * hgt * 0.5, 0, 2 * math.pi)
                paint(c, shade(col(tone), 0.08 * (j % 2) - dk + (0.22 if layer == 0 else 0)), lw=3.5 - layer * 0 if layer else 2.5, grad=0.18)
    ground(c, W, H, gy, "#5E9E48" if mood != "night" else "#2E4A30")
    for k in range(14):  # rayos de luz entre las hojas
        if mood == "night":
            break
        a = 0.06 + 0.04 * math.sin(t * 0.8 + k)
        x = (k * 173) % W
        poly(c, [(x, 0), (x + 60, 0), (x + 260, gy), (x + 180, gy)])
        c.set_source_rgba(1, 1, 0.85, a)
        c.fill()


def background(c, W, H, gy, spec, t):
    """spec: "rays:orange", "dark:green", "sea:sunset", "deck:night", "battle:red", "city:purple"."""
    kind, _, arg = (spec or "rays:orange").partition(":")
    if kind == "rays":
        rays(c, W, H, arg or "orange", t)
    elif kind == "dark":
        dark_glow(c, W, H, {"green": "#1E9A55", "red": "#C62828", "purple": "#6A3FC8", "blue": "#2F73E0",
                            "gold": "#E8A21A"}.get(arg, "#6A3FC8"), t)
    elif kind == "sea":
        sea(c, W, H, t, arg or "day")
    elif kind == "deck":
        deck(c, W, H, gy, t, arg or "day")
    elif kind == "battle":
        battlefield(c, W, H, gy, t, arg or "red")
    elif kind == "city":
        city(c, W, H, gy, t, arg or "dark")
    elif kind == "forest":
        forest(c, W, H, gy, t, arg or "day")
    else:
        rays(c, W, H, "orange", t)


def sparkles(c, W, H, t, color=(1, 0.95, 0.75), n=22, seed=0):
    for k in range(n):
        ph = (t * (0.08 + (k % 5) * 0.02) + k * 0.137 + seed) % 1
        x = (k * 211.7 + seed * 97) % W + math.sin(t + k) * 20
        y = H * (1.05 - ph * 1.1)
        r = 4 + (k % 4) * 3
        a = 0.75 * math.sin(math.pi * ph)
        c.arc(x, y, r, 0, 2 * math.pi)
        c.set_source_rgba(*color, a)
        c.fill()


# ---------------------------------------------------------------- íconos
def icon(c, kind, x, y, s=1.0, t=0.0):
    """Ícono centrado en (x, y); s=1 → ~100 px."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    f = ICONS.get(kind)
    if f:
        f(c, t)
    c.restore()


def _fruit(c, t, color="#7B3FC8"):
    smooth(c, [(-40, -10), (-30, -38), (0, -44), (30, -38), (42, -8), (34, 30), (0, 44), (-34, 30)], k=0.2)
    paint(c, color, grad=0.2)
    for p in ((-16, -12), (16, 6), (-6, 26)):  # espirales
        c.arc(p[0], p[1], 9, 0, 1.6 * math.pi)
        c.set_source_rgba(*shade(col(color), -0.45), 1)
        c.set_line_width(4)
        c.stroke()
    line(c, [(0, -44), (6, -62)], 6, "#4A2A14")
    smooth(c, [(6, -60), (30, -72), (40, -56), (16, -52)], k=0.2)
    paint(c, "#3FA45B", lw=3.5)


def _quake(c, t):
    c.arc(0, 0, 44, 0, 2 * math.pi)
    paint(c, "#EAF6FF", grad=0.1)
    for a in range(0, 360, 60):
        r = math.radians(a + 15)
        line(c, [(0, 0), (math.cos(r) * 20, math.sin(r) * 18), (math.cos(r + 0.3) * 42, math.sin(r + 0.3) * 42)], 4)


def _dark(c, t):
    c.arc(0, 0, 44, 0, 2 * math.pi)
    paint(c, "#1A1024", grad=0.2)
    for k in range(3):
        c.arc(0, 0, 12 + k * 10, t * 2 + k, t * 2 + k + 4)
        c.set_source_rgba(0.6, 0.35, 0.95, 0.9)
        c.set_line_width(4)
        c.stroke()


def _haki(c, t):
    poly(c, [(-8, -46), (22, -46), (4, -8), (24, -8), (-14, 48), (-4, 6), (-24, 6)])
    paint(c, "#FFD400", grad=0.15)


def _fist(c, t):
    rr(c, -38, -30, 76, 64, 18)
    paint(c, "#F3C9A0", grad=0.1)
    for k in range(3):
        line(c, [(-30 + k * 22, -30), (-30 + k * 22, -6)], 4)


def _crown(c, t):
    poly(c, [(-46, 30), (-46, -24), (-24, 4), (0, -36), (24, 4), (46, -24), (46, 30)])
    paint(c, "#F2C230", grad=0.2)
    for k, cc in enumerate(("#D8322E", "#2F73E0", "#1E9A55")):
        c.arc(-24 + k * 24, 16, 7, 0, 2 * math.pi)
        paint(c, cc, lw=3)


def _skull(c, t):
    smooth(c, [(-36, -6), (-30, -38), (0, -46), (30, -38), (36, -6), (22, 14), (20, 36), (-20, 36), (-22, 14)], k=0.18)
    paint(c, "#F4F0E4", grad=0.1)
    for s in (-1, 1):
        c.arc(s * 14, -8, 10, 0, 2 * math.pi)
        c.set_source_rgb(*INK)
        c.fill()


def _flame(c, t):
    for k, (s, cc) in enumerate(((1.0, "#E8501A"), (0.62, "#FFB020"), (0.32, "#FFF0A0"))):
        w = 1 + 0.04 * math.sin(t * 9 + k)
        smooth(c, [(-34 * s * w, 34 * s + 8), (-30 * s, -6 * s), (-6 * s, -40 * s), (2 * s, -60 * s), (12 * s, -26 * s),
                   (32 * s * w, -2 * s), (34 * s * w, 34 * s + 8)], k=0.2)
        paint(c, cc, lw=3.5 if k == 0 else 0, grad=0.1)


def _sword(c, t):
    line(c, [(-40, 40), (34, -34)], 12, "#E8EEF4")
    line(c, [(-40, 40), (34, -34)], 3, INK, 0.5)
    line(c, [(-30, 18), (-16, 30)], 10, "#2A2622")
    line(c, [(-40, 40), (-26, 26)], 12, "#5A2A1A")


def _question(c, t):
    from .text import sprite
    s = sprite("?", 96, "#FF4D4D", "#1A0A0A", 8)
    c.set_source_surface(s, -s.get_width() / 2, -s.get_height() / 2)
    c.paint()


def _hourglass(c, t):
    poly(c, [(-30, -44), (30, -44), (4, 0), (30, 44), (-30, 44), (-4, 0)])
    paint(c, "#F4E7C4", grad=0.1)
    poly(c, [(-14, 40), (14, 40), (0, 22)])
    paint(c, "#E8A21A", lw=0)


def _star(c, t):
    pts = []
    for k in range(10):
        r = 46 if k % 2 == 0 else 20
        a = math.radians(-90 + k * 36)
        pts.append((math.cos(a) * r, math.sin(a) * r))
    poly(c, pts)
    paint(c, "#FFD400", grad=0.15)


def _spiral(c, t):  # esfera de energía azul que gira
    for r, a in ((56, 0.25), (44, 0.55), (32, 0.9)):
        c.arc(0, 0, r, 0, 2 * math.pi)
        c.set_source_rgba(0.45, 0.75, 1, a)
        c.fill()
    for k in range(4):
        a0 = t * 9 + k * math.pi / 2
        pts = [(math.cos(a0 + i * 0.35) * (8 + i * 6), math.sin(a0 + i * 0.35) * (8 + i * 6)) for i in range(8)]
        line(c, pts, 4, "#FFFFFF", 0.85)
    c.arc(0, 0, 56, 0, 2 * math.pi)
    c.set_source_rgba(0.1, 0.2, 0.4, 1)
    c.set_line_width(3)
    c.stroke()


def _kunai(c, t):
    c.rotate(math.radians(-35))
    poly(c, [(0, -62), (16, -16), (0, -8), (-16, -16)])
    paint(c, "#C9CED6", grad=0.35)
    rr(c, -6, -10, 12, 46, 3)
    paint(c, "#2A2A30", lw=3)
    c.arc(0, 46, 11, 0, 2 * math.pi)
    paint(c, "#2A2A30", lw=3)


def _eye_red(c, t):
    smooth(c, [(-62, 0), (0, -30), (62, 0), (0, 30)], k=0.22)
    paint(c, "#FFFFFF", lw=4)
    c.arc(0, 0, 26, 0, 2 * math.pi)
    paint(c, "#D3222A", lw=3)
    c.arc(0, 0, 8, 0, 2 * math.pi)
    c.set_source_rgb(0.05, 0.05, 0.05)
    c.fill()
    for k in range(3):
        a = t * 2 + k * 2 * math.pi / 3
        c.arc(math.cos(a) * 16, math.sin(a) * 16, 4.5, 0, 2 * math.pi)
        c.fill()


def _shield(c, t):
    smooth(c, [(-38, -40), (38, -40), (36, 6), (0, 46), (-36, 6)], k=0.12)
    paint(c, "#7FA8D8", grad=0.15)


def _coins(c, t):
    for k, (x, y) in enumerate(((-24, 14), (18, 18), (-2, -4), (26, -10), (-30, -14))):
        c.save()
        c.translate(x, y)
        c.scale(1, 0.62)
        c.arc(0, 0, 24, 0, 2 * math.pi)
        c.restore()
        paint(c, "#F2C230", lw=3.5, grad=0.2)


ICONS = {"fruit": _fruit, "quake": _quake, "dark": _dark, "haki": _haki, "fist": _fist, "crown": _crown, "skull": _skull,
         "flame": _flame, "sword": _sword, "question": _question, "hourglass": _hourglass, "star": _star, "shield": _shield,
         "coins": _coins, "fruit_dark": lambda c, t: _fruit(c, t, "#3A2A5A"), "fruit_quake": lambda c, t: _fruit(c, t, "#E8E2C8"),
         "fruit_fire": lambda c, t: _fruit(c, t, "#F07A1A"), "spiral": _spiral, "kunai": _kunai, "eye_red": _eye_red}


# ---------------------------------------------------------------- efectos
def burst(c, x, y, r, color="#FFD400", n=14, alpha=1.0):
    pts = []
    for k in range(n * 2):
        rr_ = r if k % 2 == 0 else r * 0.55
        a = math.radians(k * 180 / n)
        pts.append((x + math.cos(a) * rr_, y + math.sin(a) * rr_))
    poly(c, pts)
    paint(c, color, lw=5, alpha=alpha, grad=0.1)


def speedlines(c, W, H, t, color=(1, 1, 1), alpha=0.5):
    cx, cy = W / 2, H * 0.45
    for k in range(40):
        a = k * 0.157 + (k % 3) * 0.05
        r0 = H * (0.32 + ((k * 37 + t * 900) % 100) / 400)
        c.move_to(cx + math.cos(a) * r0, cy + math.sin(a) * r0)
        c.line_to(cx + math.cos(a) * H, cy + math.sin(a) * H)
        c.set_source_rgba(*color, alpha)
        c.set_line_width(3 + k % 4 * 2)
        c.stroke()


def slash(c, W, H, u, color=(0.85, 1, 0.9)):
    """Tajo diagonal que cruza la pantalla y se desvanece (u: 0..1)."""
    if u <= 0 or u >= 1:
        return
    k = min(1, u / 0.35)
    a = 1 - max(0, (u - 0.5) / 0.5)
    x0, y0, x1, y1 = -100, H * 0.62, W + 100, H * 0.32
    xe, ye = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
    for w, al in ((46, 0.25), (24, 0.5), (9, 1.0)):
        c.move_to(x0, y0)
        c.line_to(xe, ye)
        c.set_source_rgba(*(color if w > 9 else (1, 1, 1)), al * a)
        c.set_line_width(w)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.stroke()


def cracks(c, W, H, u, seed=3):
    a = min(1, u * 3)
    for k in range(7):
        ang = seed + k * 0.9
        x, y = W / 2, H * 0.5
        pts = [(x, y)]
        for j in range(5):
            x += math.cos(ang + math.sin(j * 3 + k) * 0.5) * 90 * a
            y += math.sin(ang + math.sin(j * 3 + k) * 0.5) * 90 * a
            pts.append((x, y))
        line(c, pts, 7, (1, 1, 1), 0.85)
        line(c, pts, 3, INK, 0.9)

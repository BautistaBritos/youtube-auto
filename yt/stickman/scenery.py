"""Fondos animados (cielo, volcán, selva, cueva, hielo...), objetos del escenario, efectos y HUD."""
import math
import random

import cairo

from .actors import flame
from .gfx import INK, Pen, clamp, draw_sprite, ease_back, hexrgb, lerp, mix, shade, text_sprite

W, H = 1080, 1920
GY = 1240  # línea del piso

SKIES = {
    "dawn": ("#FFB38A", "#FFE3B3"),
    "day": ("#56C2FF", "#CFF1FF"),
    "sunset": ("#7B4BC9", "#FF9A5A"),
    "night": ("#0A1238", "#2B3D7E"),
    "storm": ("#36404F", "#77808F"),
    "lava": ("#5A1A1A", "#FF7043"),
    "ice": ("#7FC8F8", "#EAF7FF"),
}
# preset de escena -> (cielo, suelo, capas)
SCENES = {
    "jungle": dict(sky="day", ground="#7CC24A", dirt="#B07A45", far="volcano", mid="palms", fg="ferns"),
    "plains": dict(sky="day", ground="#A5D65A", dirt="#C7955A", far="mountains", mid="bushes", fg="grass"),
    "river": dict(sky="day", ground="#7CC24A", dirt="#B07A45", far="mountains", mid="palms", fg="ferns", water=True),
    "sunset": dict(sky="sunset", ground="#6E9F3D", dirt="#8A5A33", far="volcano", mid="palms", fg="ferns"),
    "night": dict(sky="night", ground="#2F5A3A", dirt="#4A3527", far="mountains", mid="palms", fg="ferns"),
    "cave": dict(sky="cave", ground="#6B4F3A", dirt="#4A3527", far="cave", mid=None, fg="rocks"),
    "volcano": dict(sky="lava", ground="#5B4A3F", dirt="#3E2F27", far="eruption", mid="deadtrees", fg="rocks"),
    "ice": dict(sky="ice", ground="#F4FAFF", dirt="#CFE3F2", far="icepeaks", mid="pines", fg="snowdrift"),
    "storm": dict(sky="storm", ground="#4F7A3A", dirt="#5E4330", far="mountains", mid="palms", fg="ferns"),
}


def _grad(c, y0, y1, c0, c1):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *hexrgb(c0))
    g.add_color_stop_rgb(1, *hexrgb(c1))
    c.set_source(g)


class Scene:
    def __init__(self, name="jungle", time=None, seed=1):
        cfg = dict(SCENES.get(name, SCENES["jungle"]))
        if time:
            cfg["sky"] = time
            if time == "night":
                cfg["ground"], cfg["dirt"] = "#2F5A3A", "#4A3527"
        self.name, self.cfg = name, cfg
        rnd = random.Random(seed)
        self.stars = [(rnd.uniform(0, W), rnd.uniform(0, 900), rnd.uniform(1.5, 4), rnd.uniform(0, 6)) for _ in range(90)]
        self.clouds = [(rnd.uniform(-200, W + 200), rnd.uniform(150, 650), rnd.uniform(0.7, 1.4), rnd.uniform(8, 22))
                       for _ in range(5)]
        self.trees = sorted([rnd.uniform(-300, W + 300) for _ in range(7)])
        self.ferns = [rnd.uniform(-200, W + 200) for _ in range(9)]
        self.rocks = [(rnd.uniform(-100, W + 100), rnd.uniform(GY + 60, H - 80), rnd.uniform(14, 34)) for _ in range(10)]
        self.tufts = [(rnd.uniform(-100, W + 100), rnd.uniform(GY + 20, H - 40)) for _ in range(26)]
        self.puffs = [rnd.uniform(0, 1) for _ in range(6)]

    # ------------------------------------------------------------------ cielo (sin cámara)
    def sky(self, pen: Pen, t):
        c = pen.c
        sk = self.cfg["sky"]
        if sk == "cave":
            _grad(c, 0, H, "#2A1E16", "#4A3527")
            c.paint()
            return
        top, bot = SKIES.get(sk, SKIES["day"])
        _grad(c, 0, GY, top, bot)
        c.paint()
        if sk == "night":
            for x, y, r, ph in self.stars:
                a = 0.5 + 0.5 * math.sin(t * 2 + ph)
                pen.dot(x, y, r * (0.7 + 0.3 * a), (1, 1, 0.9), alpha=0.4 + 0.6 * a)
            pen.circle(820, 300, 80, hexrgb("#FFF6D5"), lw=6)
            pen.circle(790, 280, 14, hexrgb("#E9DDB5"), lw=0)
            pen.circle(845, 330, 10, hexrgb("#E9DDB5"), lw=0)
        elif sk in ("day", "dawn", "sunset", "ice"):
            sx, sy = (820, 330) if sk != "sunset" else (540, 980)
            col = hexrgb("#FFE04D") if sk != "sunset" else hexrgb("#FFB347")
            c.save()
            c.translate(sx, sy)
            c.rotate(t * 0.25)
            for k in range(12):
                c.rotate(math.pi / 6)
                pen.shape([(-14, -120), (0, -175), (14, -120)], col, lw=5, smooth=False)
            c.restore()
            pen.circle(sx, sy, 100, col, lw=7)
        if sk in ("day", "dawn", "ice", "sunset", "storm"):
            for x, y, s, sp in self.clouds:
                xx = (x + t * sp) % (W + 500) - 250
                self.cloud(pen, xx, y, s, dark=(sk == "storm"))

    def cloud(self, pen, x, y, s, dark=False):
        col = hexrgb("#9AA3AE") if dark else (1, 1, 1)
        pts = []
        for k in range(14):
            a = 2 * math.pi * k / 14
            r = 1 + 0.25 * math.sin(a * 3.0)
            pts.append((x + math.cos(a) * 130 * s * r, y + math.sin(a) * 52 * s * r))
        pen.shape(pts, col, lw=6)

    # ------------------------------------------------------------------ capa lejana
    def far(self, pen: Pen, t):
        kind = self.cfg["far"]
        if kind in ("volcano", "eruption"):
            self.mountains(pen, "#8FA6C8" if kind == "volcano" else "#5A3A3A")
            vx, vy = 300, GY - 120
            col = hexrgb("#8A6A5A") if kind == "volcano" else hexrgb("#4A2E2A")
            pen.shape([(vx - 330, vy + 120), (vx - 70, vy - 360), (vx + 70, vy - 360), (vx + 330, vy + 120)], col,
                      smooth=False)
            lava = hexrgb("#FF5722")
            pen.shape([(vx - 70, vy - 360), (vx + 70, vy - 360), (vx + 40, vy - 300), (vx + 10, vy - 330),
                       (vx - 30, vy - 280)], lava, lw=5, smooth=False)
            for k, ph in enumerate(self.puffs):
                u = (t * 0.12 + ph) % 1
                r = 30 + u * 90
                cx = vx + math.sin(u * 6 + k) * 40 + u * 60
                cy = vy - 380 - u * 520
                g = 0.78 if kind == "volcano" else 0.35
                pen.circle(cx, cy, r, (g, g, g + 0.03), lw=0, alpha=(1 - u) * 0.75)
            if kind == "eruption":
                for k in range(7):
                    u = (t * 0.6 + k / 7) % 1
                    bx = vx + (k - 3) * 60 * u * 3
                    by = vy - 380 - math.sin(u * math.pi) * 420
                    pen.circle(bx, by, 14, hexrgb("#FFB300"), lw=4)
        elif kind == "mountains":
            self.mountains(pen, "#8FA6C8")
        elif kind == "icepeaks":
            self.mountains(pen, "#BFD9F2", snow=True)
        elif kind == "cave":
            c = pen.c
            # boca de la cueva: arco con luz de afuera
            _grad(c, 300, GY, "#FFE9B0", "#FFC46B")
            pen.smooth([(380, GY), (360, 760), (540, 560), (720, 760), (700, GY)], True)
            c.fill()
            for k, (x, y) in enumerate(((150, 700), (900, 820), (120, 1050), (930, 1080))):
                self.cave_painting(pen, x, y, k)

    def mountains(self, pen, color, snow=False):
        col = hexrgb(color)
        pts = [(-100, GY), (-60, 700), (160, 520), (330, 760), (520, 470), (760, 720), (930, 540), (1180, 760),
               (1180, GY)]
        pen.shape(pts, col, lw=6, smooth=False)
        if snow:
            for px, py in ((160, 520), (520, 470), (930, 540)):
                pen.shape([(px - 60, py + 70), (px, py), (px + 60, py + 70), (px + 20, py + 55), (px - 20, py + 75)],
                          (1, 1, 1), lw=5, smooth=False)
        pen.shape([(-100, GY), (-100, 900), (200, 840), (480, 920), (760, 850), (1180, 930), (1180, GY)],
                  shade(col, 0.25), lw=6)

    def cave_painting(self, pen, x, y, k):
        col = hexrgb("#E8A05A")
        if k % 2 == 0:  # mamut pintado
            pen.ellipse(x, y, 60, 36, None, lw=5)
            pen.line([(x + 55, y - 10), (x + 80, y + 30)], lw=5, color=col)
            for d in (-35, -10, 15, 40):
                pen.line([(x + d, y + 30), (x + d, y + 60)], lw=5, color=col)
        else:  # cazador con lanza
            pen.circle(x, y - 40, 10, None, lw=5)
            pen.line([(x, y - 30), (x, y + 10), (x - 12, y + 40)], lw=5, color=col, smooth=False)
            pen.line([(x, y + 10), (x + 12, y + 40)], lw=5, color=col, smooth=False)
            pen.line([(x - 30, y - 20), (x + 40, y - 40)], lw=5, color=col, smooth=False)

    # ------------------------------------------------------------------ capa media
    def mid(self, pen: Pen, t):
        kind = self.cfg["mid"]
        if not kind:
            return
        for i, x in enumerate(self.trees):
            sway = math.sin(t * 1.4 + i) * 0.05
            y = GY + 10
            if kind == "palms":
                self.palm(pen, x, y, 0.8 + (i % 3) * 0.15, sway)
            elif kind == "bushes":
                self.bush(pen, x, y - 10, 0.9 + (i % 2) * 0.3)
            elif kind == "pines":
                self.pine(pen, x, y, 0.8 + (i % 3) * 0.2)
            elif kind == "deadtrees":
                self.deadtree(pen, x, y, 0.8 + (i % 2) * 0.3)

    def palm(self, pen, x, y, s, sway):
        c = pen.c
        trunk = hexrgb("#8D6E4E")
        top = (x + 40 * s, y - 420 * s)
        pen.taper([(x, y), (x + 20 * s, y - 200 * s), top], 46 * s, 30 * s, trunk, lw=6)
        for k in range(5):
            yy = y - 80 * s * (k + 1)
            pen.line([(x + 6 * s * k / 2 - 14 * s, yy), (x + 6 * s * k / 2 + 22 * s, yy - 8 * s)], lw=4,
                     color=shade(trunk, -0.3))
        c.save()
        c.translate(*top)
        c.rotate(sway)
        leaf = hexrgb("#3FA34D")
        for k, ang in enumerate((-2.7, -2.0, -1.2, -0.4, 0.3)):
            L = 230 * s
            ex, ey = math.cos(ang) * L, math.sin(ang) * L * 0.55 + 60 * s
            mx, my = math.cos(ang) * L * 0.5, math.sin(ang) * L * 0.5 - 40 * s
            pen.taper([(0, 0), (mx, my), (ex, ey)], 60 * s, 6 * s, shade(leaf, -0.12 * (k % 2)), lw=5)
        pen.circle(0, 10 * s, 22 * s, hexrgb("#6D4C2F"), lw=4)
        c.restore()

    def bush(self, pen, x, y, s, berries=False):
        col = hexrgb("#4CAF50")
        pts = []
        for k in range(12):
            a = math.pi + math.pi * k / 11
            r = 1 + 0.18 * math.sin(k * 2.3)
            pts.append((x + math.cos(a) * 110 * s * r, y + math.sin(a) * 80 * s * r))
        pen.shape(pts, col, lw=6)
        if berries:
            for dx, dy in ((-40, -40), (10, -60), (50, -30), (-10, -20)):
                pen.circle(x + dx * s, y + dy * s, 10 * s, hexrgb("#D81B60"), lw=3.5)

    def pine(self, pen, x, y, s):
        pen.taper([(x, y), (x, y - 80 * s)], 26 * s, 20 * s, hexrgb("#6D4C2F"), lw=5)
        for k in range(3):
            w, yy = (150 - k * 35) * s, y - (70 + k * 95) * s
            pen.shape([(x - w, yy), (x, yy - 170 * s), (x + w, yy)], hexrgb("#2E7D5B"), lw=6, smooth=False)
            pen.shape([(x - w * 0.6, yy - 50 * s), (x, yy - 170 * s), (x + w * 0.6, yy - 50 * s)], (1, 1, 1), lw=0,
                      smooth=False)

    def deadtree(self, pen, x, y, s):
        col = hexrgb("#3A2A22")
        pen.taper([(x, y), (x + 10 * s, y - 220 * s), (x - 20 * s, y - 330 * s)], 34 * s, 10 * s, col, lw=5)
        pen.line([(x + 6 * s, y - 180 * s), (x + 80 * s, y - 260 * s)], lw=10 * s, color=col)
        pen.line([(x, y - 120 * s), (x - 70 * s, y - 190 * s)], lw=9 * s, color=col)

    # ------------------------------------------------------------------ piso
    def ground(self, pen: Pen, t):
        c = pen.c
        g, d = hexrgb(self.cfg["ground"]), hexrgb(self.cfg["dirt"])
        c.save()
        pen.smooth([(-400, GY + 8), (200, GY - 6), (600, GY + 6), (1000, GY - 4), (W + 400, GY + 6),
                    (W + 400, H + 400), (-400, H + 400)], True, jit=0)
        g2 = cairo.LinearGradient(0, GY, 0, H)
        g2.add_color_stop_rgb(0, *g)
        g2.add_color_stop_rgb(0.18, *g)
        g2.add_color_stop_rgb(0.2, *d)
        g2.add_color_stop_rgb(1, *shade(d, -0.45))
        c.set_source(g2)
        c.fill_preserve()
        c.set_source_rgb(*INK)
        c.set_line_width(7)
        c.stroke()
        c.restore()
        if self.cfg.get("water"):
            _grad(c, GY + 120, GY + 330, "#3BA7E0", "#1F78B4")
            c.rectangle(-400, GY + 120, W + 800, 210)
            c.fill()
            for k in range(9):
                xx = ((k * 150 + t * 70) % (W + 300)) - 150
                pen.line([(xx, GY + 170 + (k % 3) * 45), (xx + 70, GY + 166 + (k % 3) * 45)], lw=6,
                         color=(1, 1, 1), alpha=0.75)
        for x, y, r in self.rocks:
            if self.cfg.get("water") and GY + 110 < y < GY + 340:
                continue
            pen.ellipse(x, y, r * 1.4, r, shade(d, -0.25), lw=4)
        for x, y in self.tufts:
            if self.cfg.get("water") and GY + 110 < y < GY + 340:
                continue
            if y < GY + 130:
                gg = shade(g, -0.25)
                pen.line([(x - 12, y), (x - 16, y - 22)], lw=4, color=gg)
                pen.line([(x, y), (x + 1, y - 28)], lw=4, color=gg)
                pen.line([(x + 12, y), (x + 17, y - 20)], lw=4, color=gg)

    # ------------------------------------------------------------------ primer plano (sobre los actores)
    def fg(self, pen: Pen, t):
        kind = self.cfg["fg"]
        if kind == "ferns":
            for i, x in enumerate(self.ferns[::3]):
                self.fern(pen, x, H - 330, 1.1, math.sin(t * 1.6 + i) * 0.06)
        elif kind == "snowdrift":
            pen.shape([(-200, H - 260), (300, H - 330), (700, H - 280), (W + 200, H - 340), (W + 200, H + 50),
                       (-200, H + 50)], (1, 1, 1), lw=6)
        elif kind == "rocks":
            pen.ellipse(-20, H - 290, 170, 110, hexrgb("#5E5048"), lw=7)
            pen.ellipse(W + 30, H - 270, 190, 120, hexrgb("#54473F"), lw=7)

    def fern(self, pen, x, y, s, sway):
        c = pen.c
        c.save()
        c.translate(x, y)
        c.rotate(sway)
        leaf = hexrgb("#2E8B3E")
        for k, ang in enumerate((-2.3, -1.9, -1.5, -1.15, -0.8)):
            L = 260 * s
            pen.taper([(0, 0), (math.cos(ang) * L * 0.5, math.sin(ang) * L * 0.6),
                       (math.cos(ang) * L, math.sin(ang) * L * 0.75 + 40)], 46 * s, 6, shade(leaf, -0.1 * (k % 2)),
                      lw=5)
        c.restore()


# ---------------------------------------------------------------------------- objetos del escenario
def draw_set_prop(pen: Pen, kind, x, t, scale=1.0, y=GY):
    c = pen.c
    c.save()
    c.translate(x, y)
    c.scale(scale, scale)
    if kind == "fire":
        g = cairo.RadialGradient(0, -60, 10, 0, -60, 380)
        g.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.45 + 0.08 * math.sin(t * 11))
        g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
        c.set_source(g)
        c.arc(0, -60, 380, 0, 2 * math.pi)
        c.fill()
        wood = hexrgb("#7A4B2A")
        pen.taper([(-80, -10), (80, -40)], 30, 26, wood, lw=6)
        pen.taper([(-80, -40), (80, -8)], 30, 26, shade(wood, -0.15), lw=6)
        flame(pen, 0, -40, 1.25, t)
        for k in range(5):  # chispas
            u = (t * 0.9 + k / 5) % 1
            pen.dot(math.sin(k * 7 + u * 5) * 50, -120 - u * 260, 5 * (1 - u), hexrgb("#FFD54F"), alpha=1 - u)
        for dx in (-60, -20, 20, 60):
            pen.ellipse(dx, 0, 26, 14, hexrgb("#8A8F96"), lw=4)
    elif kind == "rock":
        pen.shape([(-90, 0), (-70, -70), (-10, -100), (60, -80), (95, 0)], hexrgb("#9AA0A6"), lw=7)
    elif kind == "bigrock":
        pen.shape([(-200, 0), (-160, -180), (-40, -250), (110, -210), (200, 0)], hexrgb("#8C9096"), lw=7)
    elif kind == "bush":
        Scene().bush(pen, 0, 0, 1.0, berries=True)
    elif kind == "berries":
        Scene().bush(pen, 0, 0, 0.9, berries=True)
    elif kind == "hut":  # refugio de ramas
        wood = hexrgb("#8D6E4E")
        pen.shape([(-170, 0), (0, -260), (170, 0)], hexrgb("#A1887F"), lw=7, smooth=False)
        for k in range(-4, 5):
            pen.line([(k * 36, 0), (0, -270)], lw=8, color=wood, smooth=False)
        pen.shape([(-45, 0), (0, -110), (45, 0)], hexrgb("#3E2A20"), lw=6, smooth=False)
    elif kind == "cave":
        pen.shape([(-330, 0), (-300, -330), (-100, -470), (150, -450), (320, -300), (340, 0)], hexrgb("#7D7268"), lw=7)
        pen.smooth([(-130, 0), (-130, -170), (0, -260), (130, -170), (130, 0)], True)
        c.set_source_rgb(0.12, 0.09, 0.08)
        c.fill()
    elif kind == "nest":
        pen.ellipse(0, -30, 120, 40, hexrgb("#A07850"), lw=6)
        for dx in (-50, 0, 50):
            pen.ellipse(dx, -70, 30, 40, hexrgb("#F2E8D5"), lw=5)
            pen.dot(dx - 8, -80, 5, hexrgb("#9CCC65"))
        pen.ellipse(0, -20, 130, 30, hexrgb("#8A6440"), lw=6)
    elif kind == "bones":
        bone = (0.98, 0.96, 0.88)
        pen.taper([(-80, -14), (80, -24)], 18, 18, bone, lw=5)
        pen.ellipse(-60, -50, 50, 36, bone, lw=5)
        pen.ellipse(-72, -54, 10, 10, INK, lw=0)
    elif kind == "meat":
        pen.ellipse(0, -40, 70, 50, hexrgb("#C0582B"), lw=6)
        pen.taper([(50, -40), (120, -70)], 22, 18, (0.98, 0.96, 0.88), lw=5)
    elif kind == "spear":
        pen.line([(0, 0), (30, -300)], lw=15, smooth=False)
        pen.line([(0, 0), (30, -300)], lw=8, color=hexrgb("#9C6B3C"), smooth=False)
        pen.shape([(15, -290), (36, -360), (48, -288)], hexrgb("#9AA5B1"), lw=5, smooth=False)
    elif kind == "egg":
        pen.ellipse(0, -60, 50, 64, hexrgb("#F2E8D5"), lw=6)
        pen.dot(-14, -80, 8, hexrgb("#9CCC65"))
        pen.dot(16, -50, 6, hexrgb("#9CCC65"))
    c.restore()


# ---------------------------------------------------------------------------- efectos
def fx_overlay(pen: Pen, kind, t, u, rnd_seed=0):
    """Efectos que cubren la pantalla (en coordenadas de pantalla)."""
    c = pen.c
    if kind == "rain":
        for k in range(110):
            x = (k * 97.3 + t * 300) % (W + 200) - 100
            y = (k * 233.7 + t * 1500) % (H + 200) - 100
            pen.line([(x, y), (x - 14, y + 46)], lw=3, color=(0.75, 0.85, 1), alpha=0.7, smooth=False)
    elif kind == "snow":
        for k in range(90):
            x = (k * 97.3 + math.sin(t + k) * 30 + t * 40) % (W + 100) - 50
            y = (k * 233.7 + t * 160) % (H + 100) - 50
            pen.dot(x, y, 5 + (k % 4) * 2, (1, 1, 1), alpha=0.9)
    elif kind == "ash":
        for k in range(70):
            x = (k * 97.3 + math.sin(t + k) * 30) % W
            y = (k * 233.7 + t * 120) % H
            pen.dot(x, y, 4 + (k % 3) * 2, hexrgb("#FF8A50") if k % 5 == 0 else (0.35, 0.33, 0.33), alpha=0.85)
    elif kind == "lightning":
        ph = (t % 2.6)
        if ph < 0.12:
            c.set_source_rgba(1, 1, 1, 0.75 * (1 - ph / 0.12))
            c.paint()
            x0 = 300 + (int(t / 2.6) * 337) % 500
            pts, y = [(x0, 0)], 0
            r = random.Random(int(t / 2.6))
            while y < GY - 200:
                y += r.uniform(80, 140)
                pts.append((pts[-1][0] + r.uniform(-70, 70), y))
            pen.line(pts, lw=12, color=(1, 0.95, 0.5), smooth=False)
    elif kind == "meteor":
        k = clamp(u * 1.3)
        x, y = lerp(W + 150, W * 0.35, k), lerp(-150, 620, k)
        for j in range(14):  # estela de fuego
            q = j / 14
            pen.circle(x + q * 260, y - q * 330, (70 - j * 4) * (1 + 0.1 * math.sin(t * 30 + j)),
                       mix(hexrgb("#FFF176"), hexrgb("#FF3D00"), q), lw=0, alpha=1 - q * 0.8)
        pen.circle(x, y, 62, hexrgb("#6D4C41"), lw=7)
        pen.circle(x - 16, y - 10, 14, hexrgb("#4E342E"), lw=0)
        pen.circle(x + 18, y + 16, 10, hexrgb("#4E342E"), lw=0)
        c.set_source_rgba(1, 0.6, 0.2, 0.25 * k)
        c.paint()
    elif kind == "night":
        c.set_source_rgba(0.05, 0.07, 0.25, 0.35)
        c.paint()
    elif kind == "vignette":
        g = cairo.RadialGradient(W / 2, H / 2, 400, W / 2, H / 2, 1200)
        g.add_color_stop_rgba(0, 0, 0, 0, 0)
        g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
        c.set_source(g)
        c.paint()
    elif kind == "red":
        c.set_source_rgba(0.9, 0.1, 0.05, 0.22 + 0.12 * math.sin(t * 10))
        c.paint()


def bubble_icon(pen: Pen, kind, x, y, t, u):
    """Iconos sobre la cabeza: '!', '?', 'zzz', corazón, calavera, idea."""
    s = max(0.02, ease_back(min(1, u * 4)))
    c = pen.c
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if kind == "!":
        draw_sprite(c, text_sprite("!", 130, "#FF3B30", "#141414", 10), 0, -10)
    elif kind == "?":
        draw_sprite(c, text_sprite("?", 120, "#FFD400", "#141414", 10), 0, math.sin(t * 5) * 6)
    elif kind == "zzz":
        for k in range(3):
            ph = (t * 0.8 + k / 3) % 1
            draw_sprite(c, text_sprite("Z", 50 + k * 12, "#FFFFFF", "#141414", 6), 30 * ph + k * 18,
                        -ph * 90 - k * 20, alpha=1 - ph * 0.7)
    elif kind == "heart":
        pen.shape([(0, 30), (-50, -10), (-40, -45), (0, -30), (40, -45), (50, -10)], hexrgb("#FF4D6D"), lw=6)
    elif kind == "skull":
        pen.ellipse(0, -10, 46, 42, (1, 1, 1), lw=6)
        pen.shape([(-24, 20), (24, 20), (20, 44), (-20, 44)], (1, 1, 1), lw=5, smooth=False)
        pen.dot(-17, -10, 11)
        pen.dot(17, -10, 11)
    elif kind == "idea":
        pen.circle(0, -20, 44, hexrgb("#FFE04D"), lw=6)
        pen.shape([(-20, 22), (20, 22), (16, 50), (-16, 50)], hexrgb("#B0BEC5"), lw=5, smooth=False)
        for k in range(8):
            a = k * math.pi / 4 + t
            pen.line([(math.cos(a) * 62, -20 + math.sin(a) * 62), (math.cos(a) * 82, -20 + math.sin(a) * 82)], lw=6,
                     color=hexrgb("#FFB300"))
    elif kind == "sweat":
        for k in range(3):
            pen.shape([(k * 26 - 26, -20), (k * 26 - 34, 6), (k * 26 - 18, 6)], (0.55, 0.82, 1.0), lw=4)
    c.restore()


def burst(pen: Pen, x, y, u, color="#FFD400", n=10, r0=60, r1=170):
    """Estallido tipo cómic (impacto)."""
    if u > 1:
        return
    s = max(0.02, ease_back(min(1, u * 3)))
    pts = []
    for k in range(n * 2):
        a = math.pi * k / n
        r = (r1 if k % 2 == 0 else r0) * s
        pts.append((x + math.cos(a) * r, y + math.sin(a) * r))
    pen.shape(pts, hexrgb(color), lw=7, smooth=False, alpha=1 - clamp((u - 0.6) / 0.4))


def dust(pen: Pen, x, y, u):
    for k in range(5):
        a = math.pi + k * math.pi / 4
        d = 30 + u * 90
        pen.circle(x + math.cos(a) * d, y - abs(math.sin(a)) * d * 0.5, 22 * (1 - u) + 4, (0.9, 0.85, 0.75), lw=4,
                   alpha=1 - u)


def speedlines(pen: Pen, x, y, direction, t):
    for k in range(5):
        yy = y - 40 - k * 45
        L = 90 + (k % 2) * 60
        off = ((t * 900 + k * 70) % 120)
        x0 = x - direction * (60 + off)
        pen.line([(x0, yy), (x0 - direction * L, yy)], lw=6, color=(1, 1, 1), alpha=0.8, smooth=False)


# ---------------------------------------------------------------------------- HUD
def hud(pen: Pen, clock, meter, meter_prev, u, t, labels):
    c = pen.c
    if clock:
        # reloj tipo píldora arriba a la izquierda
        pen.shape([(40, 150), (360, 150), (380, 205), (360, 260), (40, 260), (20, 205)], hexrgb("#141414"), lw=0,
                  alpha=0.8)
        cx, cy = 92, 205
        pen.circle(cx, cy, 38, (1, 1, 1), lw=5)
        a1 = t * 2.4
        pen.line([(cx, cy), (cx + math.sin(a1) * 26, cy - math.cos(a1) * 26)], lw=5, smooth=False)
        pen.line([(cx, cy), (cx + math.sin(a1 / 12) * 17, cy - math.cos(a1 / 12) * 17)], lw=6, smooth=False)
        draw_sprite(c, text_sprite(clock, 76, "#FFFFFF", "#141414", 2, shadow=False), 240, 205)
    if meter is not None:
        v = meter_prev + (meter - meter_prev) * clamp(u * 2.2)
        x0, y0, w, h = 430, 168, 600, 74
        draw_sprite(c, text_sprite(labels.get("meter", "SUPERVIVENCIA"), 40, "#FFFFFF", "#141414", 6, kind="body",
                                   shadow=False), x0 + w / 2, y0 - 30)
        pen.shape([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], hexrgb("#141414"), lw=0, alpha=0.8,
                  smooth=False)
        col = mix(hexrgb("#E53935"), hexrgb("#43A047"), clamp(v / 100)) if v < 50 else \
            mix(hexrgb("#FDD835"), hexrgb("#43A047"), clamp((v - 50) / 50))
        fw = max(0, (w - 16) * clamp(v / 100))
        if fw > 2:
            pen.shape([(x0 + 8, y0 + 8), (x0 + 8 + fw, y0 + 8), (x0 + 8 + fw, y0 + h - 8), (x0 + 8, y0 + h - 8)], col,
                      lw=0, smooth=False)
        c.set_source_rgb(*INK)
        c.set_line_width(7)
        c.rectangle(x0, y0, w, h)
        c.stroke()
        draw_sprite(c, text_sprite(f"{int(round(v))}%", 60, "#FFFFFF", "#141414", 7, shadow=False), x0 + w / 2,
                    y0 + h / 2 + 2)
        diff = meter - meter_prev
        if diff and u < 0.6:
            uu = u / 0.6
            txt = f"{'+' if diff > 0 else ''}{int(diff)}%"
            draw_sprite(c, text_sprite(txt, 90, "#43A047" if diff > 0 else "#FF3B30", "#141414", 9),
                        x0 + w - 170, y0 + h + 60 + uu * 40, scale=ease_back(min(1, uu * 3)), alpha=1 - uu ** 3)

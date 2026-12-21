"""Fondos animados (cielo, volcán, selva, cueva, hielo...), objetos del escenario, efectos y HUD.

Estilo ilustración: capas con perspectiva atmosférica (lo lejano más claro y azulado, sin contorno),
luz cálida del sol, nubes suaves, vegetación en varias capas y tonos; lo cercano con contorno negro.
"""
import math
import random

import cairo

from .actors import flame
from .gfx import INK, Pen, clamp, draw_sprite, ease, ease_back, hexrgb, lerp, mix, shade, text_sprite

W, H = 1080, 1920
GY = 1240  # línea del piso
WATER_TOP = [150]  # altura del agua delantera (en apaisado los personajes son más chicos)

# cielo: arriba, medio, horizonte
SKIES = {
    "dawn": ("#6C7FD8", "#FFB38A", "#FFE3B3"),
    "day": ("#2E9BEA", "#7FD0FF", "#E3F6FF"),
    "sunset": ("#3A2A7A", "#C2508A", "#FFB06A"),
    "night": ("#060B26", "#14205A", "#2E447F"),
    "storm": ("#232A35", "#465060", "#7B8492"),
    "lava": ("#2A0A0A", "#8A2416", "#FF7A3D"),
    "ice": ("#4FA7E8", "#9ED6FA", "#F1FAFF"),
}
SUN = {"day": (820, 330), "dawn": (760, 760), "ice": (800, 360), "sunset": (540, 1000)}
# preset de escena -> (cielo, suelo, capas)
SCENES = {
    "jungle": dict(sky="day", ground="#74C043", dirt="#A9733F", far="volcano", mid="palms", fg="ferns"),
    "plains": dict(sky="day", ground="#9BD158", dirt="#C08E55", far="mountains", mid="bushes", fg="grass"),
    "river": dict(sky="day", ground="#74C043", dirt="#A9733F", far="mountains", mid="palms", fg="ferns", water=True),
    "sunset": dict(sky="sunset", ground="#5E8F38", dirt="#7E5230", far="volcano", mid="palms", fg="ferns"),
    "night": dict(sky="night", ground="#24493A", dirt="#3C2C22", far="mountains", mid="palms", fg="ferns"),
    "cave": dict(sky="cave", ground="#6B4F3A", dirt="#4A3527", far="cave", mid=None, fg="rocks"),
    "volcano": dict(sky="lava", ground="#584638", dirt="#3A2B23", far="eruption", mid="deadtrees", fg="rocks"),
    "ice": dict(sky="ice", ground="#F1F8FF", dirt="#C9DEEF", far="icepeaks", mid="pines", fg="snowdrift"),
    "roman": dict(sky="day", ground="#C9B48A", dirt="#9C7E55", far="volcano", mid="bushes", fg="grass"),
    "stadium": dict(sky="night", ground="#3E9B4A", dirt="#2C6E36", far="stadium", mid=None, fg=None, pitch=True, keep=True),
    "pitch": dict(sky="day", ground="#4FAF57", dirt="#2F7A3A", far="stadium", mid=None, fg=None, pitch=True, keep=True),
    "rome": dict(sky="day", ground="#C9B48A", dirt="#9C7E55", far="mountains", mid="bushes", fg="grass"),
    "ashfall": dict(sky="storm", ground="#8C8478", dirt="#5E574E", far="eruption", mid="deadtrees", fg="rocks"),
    "coast": dict(sky="day", ground="#D8C38E", dirt="#A88B5A", far="mountains", mid="palms", fg="grass", water=True),
    "arena": dict(sky="day", ground="#E2C48C", dirt="#C49A5C", far="arena", mid=None, fg=None),
    "deck": dict(sky="night", ground="#B07A48", dirt="#7A4F2C", far="sea", mid=None, fg=None, deck=True, keep=True),
    "iceberg": dict(sky="night", ground="#B07A48", dirt="#7A4F2C", far="sea", mid=None, fg=None, deck=True, keep=True,
                    iceberg=True),
    "sea": dict(sky="night", ground="#0E2440", dirt="#081628", far="sea", mid=None, fg="waterfront", sea=True, keep=True),
    "moon": dict(sky="night", ground="#9EA3AA", dirt="#6F747B", far="none", mid=None, fg="rocks"),
    # interiores (hoteles, casas, galas, museos): pared, ventana, lámpara colgante y piso de madera
    "room": dict(sky="room", ground="#8A5A36", dirt="#6B4428", far="room", mid=None, fg=None, floor=True, keep=True,
                 wall=("#3E5B54", "#2C443F"), lamp=True),
    "gala": dict(sky="room", ground="#5A2E22", dirt="#3E1E16", far="room", mid=None, fg=None, floor=True, keep=True,
                 wall=("#6E1E2A", "#4A1219"), lamp=True, chandelier=True),
    "museum": dict(sky="room", ground="#B08A62", dirt="#8A6A48", far="room", mid=None, fg=None, floor=True, keep=True,
                   wall=("#E8DCC6", "#CDBFA6"), frames=True),
    "storm": dict(sky="storm", ground="#4A7338", dirt="#5A402E", far="mountains", mid="palms", fg="ferns"),
    # anime / ciencia ficción (fondos propios, genéricos: nada de escenarios de una serie)
    "wasteland": dict(sky="storm", ground="#8C7A62", dirt="#5E5040", far="mountains", mid="deadtrees", fg="rocks"),
    "space": dict(sky="night", ground="#7E8794", dirt="#565D68", far="none", mid=None, fg="rocks"),
    "dojo": dict(sky="room", ground="#A8783E", dirt="#7A5428", far="room", mid=None, fg=None, floor=True, keep=True,
                 wall=("#D9C49A", "#B89E70"), lamp=True),
    "city": dict(sky="sunset", ground="#5A5E66", dirt="#3E4148", far="mountains", mid=None, fg=None),
}


_CACHE = {}  # superficies estáticas reutilizadas entre cuadros


def _grad(c, y0, y1, *cols):
    g = cairo.LinearGradient(0, y0, 0, y1)
    n = len(cols)
    for i, col in enumerate(cols):
        rgb = hexrgb(col) if isinstance(col, str) else col
        g.add_color_stop_rgb(i / (n - 1), *rgb)
    c.set_source(g)


class Scene:
    def __init__(self, name="jungle", time=None, seed=1):
        cfg = dict(SCENES.get(name, SCENES["jungle"]))
        if time:
            cfg["sky"] = time
            if time == "night":
                cfg["ground"], cfg["dirt"] = "#24493A", "#3C2C22"
        self.name, self.cfg = name, cfg
        rnd = random.Random(seed)
        self.stars = [(rnd.uniform(0, W), rnd.uniform(0, 900), rnd.uniform(1.5, 4), rnd.uniform(0, 6)) for _ in range(110)]
        self.clouds = [(rnd.uniform(-200, W + 200), rnd.uniform(130, 640), rnd.uniform(0.7, 1.3), rnd.uniform(8, 20),
                        rnd.randint(0, 999)) for _ in range(5)]
        self.trees = sorted([rnd.uniform(-300, W + 300) for _ in range(7)])
        self.treeline = [(rnd.uniform(-200, W + 200), rnd.uniform(60, 120)) for _ in range(16)]
        self.ferns = [rnd.uniform(-200, W + 200) for _ in range(9)]
        self.rocks = [(rnd.uniform(-100, W + 100), rnd.uniform(GY + 70, H - 80), rnd.uniform(12, 30)) for _ in range(10)]
        self.tufts = [(rnd.uniform(-150, W + 150), rnd.uniform(GY + 10, GY + 120)) for _ in range(46)]
        self.flowers = [(rnd.uniform(-100, W + 100), rnd.uniform(GY + 20, GY + 110), rnd.choice(
            ["#FF5C8A", "#FFD54F", "#FFFFFF", "#B388FF"])) for _ in range(14)]
        self.puffs = [rnd.uniform(0, 1) for _ in range(7)]
        top, mid, hor = SKIES.get(cfg["sky"], SKIES["day"]) if cfg["sky"] != "cave" else ("#2A1E16",) * 3
        self.haze = hexrgb(hor)

    def _hazy(self, col, k):
        """Perspectiva atmosférica: mezcla el color con el del horizonte."""
        return mix(hexrgb(col) if isinstance(col, str) else col, self.haze, k)

    # ------------------------------------------------------------------ cielo (sin cámara)
    def sky(self, pen: Pen, t):
        c = pen.c
        sk = self.cfg["sky"]
        if sk == "cave":
            _grad(c, 0, H, "#1E140E", "#3A2A1F", "#4A3527")
            c.paint()
            return
        if sk == "room":
            w1, w2 = self.cfg.get("wall", ("#3E5B54", "#2C443F"))
            _grad(c, 0, GY, w1, w2)
            c.paint()
            return
        # fondo estático (degradado + resplandor del sol): se dibuja una vez por escena y se reutiliza
        key = ("skybase", sk)
        base = _CACHE.get(key)
        if base is None:
            base = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            bc = cairo.Context(base)
            top, mid, hor = SKIES.get(sk, SKIES["day"])
            _grad(bc, 0, GY, top, mid, hor)
            bc.paint()
            if sk in SUN:
                sx, sy = SUN[sk]
                warm = (1, 0.92, 0.6) if sk != "sunset" else (1, 0.7, 0.35)
                bp = Pen(bc, 0)
                bp.soft(sx, sy, 520, 520, warm, 0.45)
                bp.soft(sx, sy, 220, 220, (1, 1, 0.9), 0.6)
            elif sk == "night":
                Pen(bc, 0).soft(820, 300, 260, 260, (0.85, 0.9, 1), 0.25)
            _CACHE[key] = base
        c.set_source_surface(base, 0, 0)
        c.paint()
        if sk == "night":
            for x, y, r, ph in self.stars:
                a = 0.5 + 0.5 * math.sin(t * 2 + ph)
                pen.dot(x, y, r * (0.7 + 0.3 * a), (1, 1, 0.9), alpha=0.35 + 0.65 * a)
            pen.circle(820, 300, 80, hexrgb("#FFF6D5"), lw=0, sh=0.15)
            pen.circle(790, 280, 14, hexrgb("#E9DDB5"), lw=0)
            pen.circle(845, 330, 10, hexrgb("#E9DDB5"), lw=0)
        elif sk in SUN:
            sx, sy = SUN[sk]
            col = hexrgb("#FFE869") if sk != "sunset" else hexrgb("#FFC56B")
            c.save()
            c.translate(sx, sy)
            c.rotate(t * 0.15)
            for k in range(12):
                c.rotate(math.pi / 6)
                pen.shape([(-12, -118), (0, -160 - 8 * math.sin(t * 2 + k)), (12, -118)], col, lw=0, smooth=False,
                          alpha=0.7)
            c.restore()
            pen.circle(sx, sy, 98, col, lw=0, sh=0.12)
        if sk in ("day", "dawn", "ice", "sunset", "storm"):
            for x, y, s, sp, seed in self.clouds:
                xx = (x + t * sp) % (W + 500) - 250
                key = ("cloud", seed, s, sk)
                spr = _CACHE.get(key)
                if spr is None:  # cada nube se dibuja una vez y después solo se desplaza
                    spr = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(500 * s), int(300 * s))
                    cc = cairo.Context(spr)
                    self.cloud(Pen(cc, 0), 250 * s, 160 * s, s, seed, sk)
                    _CACHE[key] = spr
                c.set_source_surface(spr, xx - 250 * s, y - 160 * s)
                c.paint()

    def cloud(self, pen, x, y, s, seed, sk):
        """Nube suave: varios círculos superpuestos, base con sombra, sin contorno duro."""
        rnd = random.Random(seed)
        if sk == "storm":
            base, top = (0.42, 0.46, 0.52), (0.62, 0.66, 0.72)
        elif sk == "sunset":
            base, top = (0.85, 0.5, 0.6), (1, 0.85, 0.75)
        else:
            base, top = (0.82, 0.88, 0.96), (1, 1, 1)
        blobs = [(rnd.uniform(-110, 110) * s, rnd.uniform(-40, 10) * s, rnd.uniform(45, 75) * s) for _ in range(7)]
        for bx, by, r in blobs:  # sombra inferior
            pen.circle(x + bx, y + by + 14 * s, r, base, lw=0, alpha=0.95)
        for bx, by, r in blobs:
            pen.circle(x + bx - 6 * s, y + by, r * 0.88, top, lw=0, alpha=0.97)

    # ------------------------------------------------------------------ capa lejana
    def far(self, pen: Pen, t):
        kind = self.cfg["far"]
        if kind in ("volcano", "eruption"):
            self.mountains(pen, "#7F96C2" if kind == "volcano" else "#5A3434")
            vx, vy = 300, GY - 120
            col = self._hazy("#8A6452" if kind == "volcano" else "#4A2A26", 0.25)
            pen.shape([(vx - 340, vy + 130), (vx - 80, vy - 350), (vx - 40, vy - 368), (vx + 40, vy - 368),
                       (vx + 80, vy - 350), (vx + 340, vy + 130)], col, lw=3, smooth=False, sh=0.25,
                      ink=shade(col, -0.5))
            for k in range(4):  # surcos
                x0 = vx - 50 + k * 34
                pen.line([(x0, vy - 340), (x0 - 40 + k * 26, vy + 80)], lw=3, color=shade(col, -0.18), alpha=0.7)
            glow = 0.5 + 0.2 * math.sin(t * 3)
            pen.soft(vx, vy - 365, 150, 60, (1, 0.45, 0.1), glow)
            pen.shape([(vx - 40, vy - 366), (vx + 40, vy - 366), (vx + 26, vy - 310), (vx + 6, vy - 340),
                       (vx - 18, vy - 290)], hexrgb("#FF6A2A"), lw=0, smooth=False)
            for k, ph in enumerate(self.puffs):
                u = (t * 0.1 + ph) % 1
                r = 40 + u * 120
                cx = vx + math.sin(u * 5 + k) * 50 + u * 90
                cy = vy - 400 - u * 560
                g = 0.8 if kind == "volcano" else 0.32
                pen.soft(cx, cy, r, r, (g, g, g + 0.03), (1 - u) * 0.9)
            if kind == "eruption":
                for k in range(8):
                    u = (t * 0.6 + k / 8) % 1
                    bx = vx + (k - 3.5) * 55 * u * 3
                    by = vy - 380 - math.sin(u * math.pi) * 430
                    pen.soft(bx, by, 40, 40, (1, 0.6, 0.1), 0.6)
                    pen.circle(bx, by, 13, hexrgb("#FFB300"), lw=3)
        elif kind == "room":
            self.room(pen, t)
        elif kind == "stadium":  # tribunas de fútbol con público, torres de luz y carteles
            night = self.cfg["sky"] in ("night", "storm")
            top, bot = GY - 560, GY - 60
            stand = hexrgb("#2B3246" if night else "#5B6478")
            pen.shape([(-400, bot), (-400, top + 70), (W / 2, top), (W + 400, top + 70), (W + 400, bot)], stand, lw=6,
                      smooth=True)
            rnd = random.Random(8)
            cols = [hexrgb(c) for c in ("#E53935", "#FDD835", "#1E88E5", "#FFFFFF", "#75AADB", "#43A047", "#FB8C00")]
            for k in range(420):
                x = rnd.uniform(-380, W + 380)
                y = rnd.uniform(top + 70, bot - 30)
                jump = max(0.0, math.sin(t * 7 + k * 1.7)) * 6 * (k % 4 == 0)
                pen.dot(x, y - jump, 9, cols[k % len(cols)], alpha=0.85)
            pen.line([(-400, top + 190), (W + 400, top + 190)], lw=5, color=shade(stand, -0.4), alpha=0.7)
            # carteles de publicidad a ras del piso (sin marcas)
            for i, x in enumerate(range(-400, W + 400, 260)):
                col = hexrgb(("#1565C0", "#F9A825", "#C62828", "#00897B")[i % 4])
                pen.shape([(x, bot), (x + 250, bot), (x + 250, bot + 52), (x, bot + 52)], col, lw=4, smooth=False)
                pen.line([(x + 40, bot + 26), (x + 210, bot + 26)], lw=8, color=(1, 1, 1), alpha=0.75, smooth=False)
            # torres de iluminación
            for tx in (90, W - 90):
                pen.line([(tx, top + 80), (tx, top - 260)], lw=12, color=hexrgb("#3A3F4B"), smooth=False)
                pen.shape([(tx - 70, top - 330), (tx + 70, top - 330), (tx + 70, top - 260), (tx - 70, top - 260)],
                          hexrgb("#F5F5F0"), lw=5, smooth=False)
                if night:
                    pen.soft(tx, top - 295, 260, 180, (1, 1, 0.85), 0.45)
        elif kind == "arena":  # gradas del Coliseo: tres pisos de arcos y público
            stone = self._hazy("#D9B98A", 0.15)
            top, bot = GY - 640, GY - 40
            pen.shape([(-400, bot), (-400, top + 40), (W / 2, top), (W + 400, top + 40), (W + 400, bot)], stone, lw=6,
                      smooth=True, sh=0.2)
            rows = 3
            for r in range(rows):
                y0 = top + 60 + r * 170
                pen.line([(-400, y0 - 14), (W + 400, y0 - 14)], lw=5, color=shade(stone, -0.3), alpha=0.8)
                for x in range(-380 + (r % 2) * 50, W + 400, 100):
                    ax, ah = x, 110
                    pen.shape([(ax - 32, y0 + ah), (ax - 32, y0 + 30), (ax, y0 + 4), (ax + 32, y0 + 30),
                               (ax + 32, y0 + ah)], shade(stone, -0.45), lw=0, smooth=True)
            rnd = random.Random(5)  # público en la parte de arriba
            cols = [hexrgb(c) for c in ("#E53935", "#FDD835", "#1E88E5", "#FFFFFF", "#8E24AA", "#43A047")]
            for k in range(140):
                x = rnd.uniform(-380, W + 380)
                y = top + 10 + rnd.uniform(-20, 40) + math.sin(t * 6 + k) * 3 * (k % 3 == 0)
                pen.dot(x, y - 18, 9, INK)
                pen.dot(x, y, 11, cols[k % len(cols)])
        elif kind == "sea":
            c = pen.c
            hy = GY - 280
            night = self.cfg["sky"] in ("night", "storm")
            _grad(c, hy, GY + 60, *(("#1D3557", "#12243F", "#0A1628") if night else ("#3A86C8", "#2468A6", "#174C80")))
            c.rectangle(-600, hy, W + 1200, GY + 400 - hy)
            c.fill()
            for k in range(14):
                xx = ((k * 157 + t * 25) % (W + 400)) - 200
                yy = hy + 20 + (k % 5) * 50
                pen.line([(xx, yy), (xx + 26, yy - 4), (xx + 60, yy)], lw=3, color=(0.75, 0.85, 1), alpha=0.35)
            if self.cfg.get("iceberg"):
                ice = hexrgb("#DCEEFF")
                pts = [(560, hy + 14), (620, hy - 120), (680, hy - 90), (750, hy - 250), (800, hy - 200),
                       (860, hy - 300), (930, hy - 150), (1010, hy + 14)]
                pen.shape(pts, ice, lw=5, smooth=False)
                pen.shape([(750, hy - 250), (800, hy - 200), (780, hy + 10), (700, hy + 10)], shade(ice, -0.18), lw=0,
                          smooth=False, alpha=0.8)
                pen.soft(800, hy - 120, 260, 180, (0.8, 0.9, 1), 0.18)
        elif kind == "mountains":
            self.mountains(pen, "#7F96C2")
        elif kind == "icepeaks":
            self.mountains(pen, "#A9C9EC", snow=True)
        elif kind == "cave":
            c = pen.c
            pen.soft(540, 900, 600, 700, (1, 0.8, 0.45), 0.35)
            _grad(c, 520, GY, "#FFF1C4", "#FFD083", "#F4A85A")
            pen.smooth([(380, GY), (350, 780), (440, 620), (540, 560), (640, 620), (730, 780), (700, GY)], True)
            c.fill()
            for k, (x, y) in enumerate(((150, 700), (900, 820), (120, 1050), (930, 1080))):
                self.cave_painting(pen, x, y, k)
        # neblina del horizonte (da profundidad)
        c = pen.c
        g = cairo.LinearGradient(0, GY - 420, 0, GY + 20)
        g.add_color_stop_rgba(0, *self.haze, 0)
        g.add_color_stop_rgba(1, *self.haze, 0.55 if self.cfg["sky"] not in ("night", "cave") else 0.3)
        c.set_source(g)
        c.rectangle(-600, GY - 420, W + 1200, 440)
        c.fill()

    def mountains(self, pen, color, snow=False):
        back = self._hazy(color, 0.55)
        pts = [(-200, GY), (-120, 640), (40, 560), (220, 700), (420, 520), (600, 640), (800, 500), (1000, 640),
               (1260, 560), (1300, GY)]
        pen.shape(pts, back, lw=0, smooth=False, sh=0.12)
        front = self._hazy(color, 0.25)
        pts = [(-200, GY), (-60, 760), (160, 620), (330, 800), (520, 600), (760, 780), (930, 640), (1180, 800),
               (1300, GY)]
        pen.shape(pts, front, lw=3, smooth=False, sh=0.22, ink=shade(front, -0.45))
        for px, py in ((160, 620), (520, 600), (930, 640)):  # caras en sombra
            pen.shape([(px, py), (px + 120, py + 170), (px + 40, py + 260), (px + 10, py + 120)], shade(front, -0.12),
                      lw=0, smooth=False, alpha=0.8)
        if snow:
            for px, py in ((160, 620), (520, 600), (930, 640), (40, 560), (800, 500)):
                pen.shape([(px - 55, py + 64), (px, py), (px + 55, py + 64), (px + 22, py + 50), (px, py + 72),
                           (px - 22, py + 52)], (1, 1, 1), lw=0, smooth=False, alpha=0.95)
        hill = self._hazy(self.cfg["ground"], 0.35)
        pen.shape([(-200, GY), (-200, 960), (150, 890), (480, 960), (760, 900), (1300, 970), (1300, GY)], hill, lw=3,
                  sh=0.18, ink=shade(hill, -0.45))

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
    def room(self, pen: Pen, t):
        """Interior: zócalo, ventana, cuadros y lámpara colgante con su halo de luz."""
        cfg = self.cfg
        w1, w2 = (hexrgb(x) for x in cfg.get("wall", ("#3E5B54", "#2C443F")))
        light = sum(w1) > 2.0
        # zócalo de madera con paneles
        top = GY - 330
        pen.shape([(-400, top), (W + 400, top), (W + 400, GY), (-400, GY)], shade(w2, -0.25), lw=0, smooth=False)
        pen.line([(-400, top), (W + 400, top)], lw=8, color=shade(w2, -0.5), smooth=False)
        for x in range(-380, W + 400, 250):
            pen.shape([(x + 25, top + 40), (x + 225, top + 40), (x + 225, GY - 40), (x + 25, GY - 40)],
                      shade(w2, -0.18), lw=4, smooth=False, ink=shade(w2, -0.55))
        if cfg.get("frames"):  # museo: cuadros con marco dorado
            for i, x in enumerate((90, 420, 750)):
                y0 = GY - 860 + (i % 2) * 60
                pen.shape([(x, y0), (x + 240, y0), (x + 240, y0 + 300), (x, y0 + 300)], hexrgb("#C9A24A"), lw=5, smooth=False)
                pen.shape([(x + 22, y0 + 22), (x + 218, y0 + 22), (x + 218, y0 + 278), (x + 22, y0 + 278)],
                          hexrgb(("#5C7FA3", "#A35C5C", "#6E8F4E")[i]), lw=3, smooth=False)
                pen.soft(x + 120, y0 - 40, 200, 90, (1, 0.96, 0.85), 0.35)
        else:  # ventana con cortinas y un cuadro redondo
            wx, wy, ww, wh = 600, GY - 1000, 330, 430
            sky_col = hexrgb("#1B2A4A") if not light else hexrgb("#9FD0F5")
            pen.shape([(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)], sky_col, lw=8, smooth=False)
            pen.line([(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], lw=8, smooth=False)
            pen.line([(wx, wy + wh / 2), (wx + ww, wy + wh / 2)], lw=8, smooth=False)
            for k in range(12):
                pen.dot(wx + 30 + (k * 53) % (ww - 60), wy + 30 + (k * 37) % (wh / 2 - 40), 3, (1, 1, 0.9), alpha=0.8)
            cur = hexrgb("#8E2B2B") if not cfg.get("chandelier") else hexrgb("#C9A24A")
            pen.shape([(wx - 70, wy - 40), (wx + 10, wy - 40), (wx - 10, wy + wh + 40), (wx - 90, wy + wh + 40)], cur, lw=6)
            pen.shape([(wx + ww - 10, wy - 40), (wx + ww + 70, wy - 40), (wx + ww + 90, wy + wh + 40), (wx + ww + 10, wy + wh + 40)], cur, lw=6)
            pen.ellipse(230, GY - 760, 80, 100, hexrgb("#7A4A2A"), lw=6)
            pen.ellipse(230, GY - 760, 58, 76, shade(w1, 0.25), lw=4)
        if cfg.get("lamp") or cfg.get("chandelier"):  # lámpara colgante: el foco de luz de la escena
            lx = W * 0.42
            pen.line([(lx, -400), (lx, GY - 1180)], lw=4, color=INK, smooth=False)
            flick = 0.04 * math.sin(t * 9) * math.sin(t * 2.3)
            if cfg.get("chandelier"):
                for k in range(-2, 3):
                    pen.line([(lx, GY - 1180), (lx + k * 55, GY - 1120)], lw=4, color=hexrgb("#C9A24A"), smooth=False)
                    pen.circle(lx + k * 55, GY - 1110, 14, hexrgb("#FFF3C4"), lw=3)
            else:
                pen.shape([(lx - 70, GY - 1120), (lx + 70, GY - 1120), (lx + 30, GY - 1185), (lx - 30, GY - 1185)],
                          hexrgb("#2F3B36"), lw=5, smooth=False)
                pen.circle(lx, GY - 1110, 20, hexrgb("#FFF6D0"), lw=3)
            pen.soft(lx, GY - 1100, 420, 420, (1, 0.93, 0.7), 0.38 + flick)
            # cono de luz hacia el piso
            c = pen.c
            g = cairo.LinearGradient(0, GY - 1110, 0, GY + 80)
            g.add_color_stop_rgba(0, 1, 0.94, 0.75, 0.22 + flick)
            g.add_color_stop_rgba(1, 1, 0.94, 0.75, 0.0)
            c.move_to(lx - 60, GY - 1110)
            c.line_to(lx + 60, GY - 1110)
            c.line_to(lx + 420, GY + 80)
            c.line_to(lx - 420, GY + 80)
            c.close_path()
            c.set_source(g)
            c.fill()

    def mid(self, pen: Pen, t):
        kind = self.cfg["mid"]
        if not kind:
            return
        if kind in ("palms", "bushes"):  # línea de árboles lejana, brumosa
            tl = self._hazy("#3E8E45", 0.45)
            for x, r in self.treeline:
                pen.circle(x, GY - 40 - r * 0.4, r, tl, lw=0, sh=0.15)
        for i, x in enumerate(self.trees):
            sway = math.sin(t * 1.4 + i) * 0.05
            y = GY + 10
            pen.soft(x + 30, GY + 14, 130, 22, (0.1, 0.1, 0.05), 0.25)
            if kind == "palms":
                self.palm(pen, x, y, 0.8 + (i % 3) * 0.15, sway, i)
            elif kind == "bushes":
                self.bush(pen, x, y - 10, 0.9 + (i % 2) * 0.3)
            elif kind == "pines":
                self.pine(pen, x, y, 0.8 + (i % 3) * 0.2)
            elif kind == "deadtrees":
                self.deadtree(pen, x, y, 0.8 + (i % 2) * 0.3)

    def palm(self, pen, x, y, s, sway, i=0):
        c = pen.c
        trunk = hexrgb("#8D6E4E")
        bend = 40 + (i % 3) * 18
        top = (x + bend * s, y - 420 * s)
        pen.taper([(x, y), (x + bend * 0.4 * s, y - 210 * s), top], 46 * s, 28 * s, trunk, lw=4, sh=0.2)
        for k in range(7):
            yy = y - 58 * s * (k + 1)
            xx = x + bend * s * ((k + 1) / 7.5) ** 1.6
            pen.line([(xx - 18 * s, yy + 4 * s), (xx, yy - 6 * s), (xx + 18 * s, yy + 2 * s)], lw=3,
                     color=shade(trunk, -0.3))
        c.save()
        c.translate(*top)
        c.rotate(sway)
        leaf = hexrgb("#3FA34D")
        for k, ang in enumerate((-2.9, -2.3, -1.7, -1.1, -0.5, 0.15)):
            L = (240 - abs(k - 2.5) * 12) * s
            wob = math.sin(sway * 20 + k) * 8 * s
            ex, ey = math.cos(ang) * L, math.sin(ang) * L * 0.5 + 75 * s + wob
            mx, my = math.cos(ang) * L * 0.5, math.sin(ang) * L * 0.5 - 45 * s
            col = shade(leaf, -0.16 * (k % 2))
            pen.taper([(0, 0), (mx, my), (ex, ey)], 62 * s, 5 * s, col, lw=4, sh=0.25)
            pen.line([(0, 0), (mx, my + 4 * s), (ex, ey)], lw=2.5, color=shade(col, -0.35))
        for d in (-14, 6, 22):
            pen.circle(d * s, 12 * s + abs(d) * 0.3 * s, 15 * s, hexrgb("#6D4C2F"), lw=3, sh=0.3)
        c.restore()

    def bush(self, pen, x, y, s, berries=False):
        col = hexrgb("#4CAF50")
        for k, (dx, dy, r) in enumerate(((-60, -40, 60), (0, -70, 72), (60, -38, 58), (-20, -30, 64), (30, -26, 60))):
            pen.circle(x + dx * s, y + dy * s, r * s, shade(col, -0.08 * (k % 2)), lw=4, sh=0.25)
        if berries:
            for dx, dy in ((-40, -40), (10, -80), (50, -30), (-10, -20), (30, -60)):
                pen.circle(x + dx * s, y + dy * s, 10 * s, hexrgb("#D81B60"), lw=3, sh=0.3)
                pen.dot(x + dx * s - 3 * s, y + dy * s - 3 * s, 2.5 * s, (1, 1, 1))

    def pine(self, pen, x, y, s):
        pen.taper([(x, y), (x, y - 80 * s)], 26 * s, 20 * s, hexrgb("#6D4C2F"), lw=4)
        for k in range(3):
            w, yy = (150 - k * 35) * s, y - (70 + k * 95) * s
            pen.shape([(x - w, yy), (x, yy - 170 * s), (x + w, yy)], hexrgb("#2E7D5B"), lw=4, smooth=False, sh=0.25)
            pen.shape([(x - w * 0.6, yy - 50 * s), (x, yy - 170 * s), (x + w * 0.6, yy - 50 * s)], (1, 1, 1), lw=0,
                      smooth=False, alpha=0.9)

    def deadtree(self, pen, x, y, s):
        col = hexrgb("#3A2A22")
        pen.taper([(x, y), (x + 10 * s, y - 220 * s), (x - 20 * s, y - 330 * s)], 34 * s, 10 * s, col, lw=4)
        pen.line([(x + 6 * s, y - 180 * s), (x + 80 * s, y - 260 * s)], lw=10 * s, color=col)
        pen.line([(x, y - 120 * s), (x - 70 * s, y - 190 * s)], lw=9 * s, color=col)

    # ------------------------------------------------------------------ piso
    def ground(self, pen: Pen, t):
        c = pen.c
        g, d = hexrgb(self.cfg["ground"]), hexrgb(self.cfg["dirt"])
        if self.cfg.get("deck"):
            self.deck(pen, t, g, d)
            return
        if self.cfg.get("floor"):  # piso de madera en tablas
            _grad(c, GY - 10, H, self.cfg["ground"], self.cfg["dirt"])
            c.rectangle(-400, GY - 10, W + 800, H - GY + 410)
            c.fill()
            for k, y in enumerate((GY + 60, GY + 150, GY + 270, GY + 420, GY + 610)):
                pen.line([(-400, y), (W + 400, y)], lw=3, color=shade(g, -0.35), alpha=0.6, smooth=False)
                for x in range(-400 + (k % 2) * 170, W + 400, 340):
                    pen.line([(x, y - 90 + k * 10), (x, y)], lw=3, color=shade(g, -0.35), alpha=0.45, smooth=False)
            pen.line([(-400, GY - 10), (W + 400, GY - 10)], lw=6, color=INK, smooth=False)
            pen.soft(W * 0.42, GY + 40, 380, 70, (1, 0.93, 0.7), 0.18)
            return
        if self.cfg.get("pitch"):  # césped cortado a franjas con la línea de cal
            _grad(c, GY - 10, H, *(("#3E9B4A", "#3A8F45", "#2C6E36") if self.cfg["sky"] != "night" else ("#2F7D3B", "#2A6F35", "#1E5428")))
            c.rectangle(-400, GY - 10, W + 800, H - GY + 410)
            c.fill()
            for i, x in enumerate(range(-400, W + 400, 180)):
                if i % 2:
                    pen.shape([(x, GY - 10), (x + 180, GY - 10), (x + 260, H + 400), (x + 80, H + 400)],
                              (1, 1, 1), lw=0, smooth=False, alpha=0.06)
            pen.line([(-400, GY + 30), (W + 400, GY + 30)], lw=9, color=(1, 1, 1), alpha=0.85, smooth=False)
            pen.line([(-400, GY - 10), (W + 400, GY - 10)], lw=6, color=INK, smooth=False)
            return
        if self.cfg.get("sea"):
            _grad(c, GY - 40, H, "#1B3A5E", "#0E2440", "#061222")
            c.rectangle(-400, GY - 40, W + 800, H - GY + 440)
            c.fill()
            return
        c.save()
        pen.smooth([(-400, GY + 8), (200, GY - 6), (600, GY + 6), (1000, GY - 4), (W + 400, GY + 6),
                    (W + 400, H + 400), (-400, H + 400)], True, jit=0)
        g2 = cairo.LinearGradient(0, GY, 0, H)
        g2.add_color_stop_rgb(0, *shade(g, 0.15))
        g2.add_color_stop_rgb(0.12, *g)
        g2.add_color_stop_rgb(0.2, *shade(g, -0.25))
        g2.add_color_stop_rgb(0.215, *d)
        g2.add_color_stop_rgb(0.5, *shade(d, -0.15))
        g2.add_color_stop_rgb(1, *shade(d, -0.5))
        c.set_source(g2)
        c.fill_preserve()
        c.set_source_rgb(*INK)
        c.set_line_width(6)
        c.stroke()
        c.restore()
        # vetas de tierra
        for k in range(5):
            yy = GY + 170 + k * 95
            pen.line([(-100, yy), (300, yy + 12), (700, yy - 6), (W + 100, yy + 8)], lw=4, color=shade(d, -0.22),
                     alpha=0.55)
        if self.cfg.get("water"):
            _grad(c, GY + 120, GY + 330, "#59C3F0", "#2C8CC9", "#1C6FA6")
            c.rectangle(-400, GY + 120, W + 800, 210)
            c.fill()
            pen.line([(-400, GY + 121), (W + 400, GY + 121)], lw=5, color=(0.9, 0.97, 1), alpha=0.8)
            for k in range(11):
                xx = ((k * 130 + t * 70) % (W + 300)) - 150
                yy = GY + 160 + (k % 4) * 42
                pen.line([(xx, yy), (xx + 30, yy - 5), (xx + 70, yy)], lw=5, color=(1, 1, 1), alpha=0.7)
        for x, y, r in self.rocks:
            if self.cfg.get("water") and GY + 110 < y < GY + 340:
                continue
            col = shade(d, -0.3)
            pen.ellipse(x, y, r * 1.4, r, col, lw=3, sh=0.3)
            pen.ellipse(x - r * 0.4, y - r * 0.4, r * 0.45, r * 0.22, shade(col, 0.3), lw=0, alpha=0.7)
        gg, gl = shade(g, -0.28), shade(g, 0.2)
        for k, (x, y) in enumerate(self.tufts):
            if self.cfg.get("water") and y > GY + 110:
                continue
            sw = math.sin(t * 2 + x * 0.01) * 3
            col = gg if k % 2 else gl
            pen.line([(x - 10, y), (x - 15 + sw, y - 24)], lw=4, color=col)
            pen.line([(x, y), (x + 1 + sw, y - 32)], lw=4, color=col)
            pen.line([(x + 10, y), (x + 16 + sw, y - 22)], lw=4, color=col)
        if self.cfg["sky"] in ("day", "dawn") and self.cfg.get("far") != "arena":
            for x, y, col in self.flowers:
                if self.cfg.get("water") and y > GY + 110:
                    continue
                for a in range(5):
                    ang = a * 2 * math.pi / 5 + t * 0.2
                    pen.circle(x + math.cos(ang) * 7, y - 16 + math.sin(ang) * 7, 5.5, hexrgb(col), lw=1.5)
                pen.circle(x, y - 16, 4, hexrgb("#FFB300"), lw=0)

    def deck(self, pen: Pen, t, g, d):
        """Cubierta de madera del barco con baranda blanca atrás."""
        c = pen.c
        # baranda (detrás de los personajes)
        rail = (0.96, 0.96, 0.92)
        for x in range(-260, W + 300, 96):
            pen.line([(x, GY - 4), (x, GY - 150)], lw=9, color=INK)
            pen.line([(x, GY - 6), (x, GY - 148)], lw=5, color=rail)
        for yy, lw in ((GY - 150, 16), (GY - 78, 9)):
            pen.line([(-400, yy), (W + 400, yy)], lw=lw + 6, color=INK, smooth=False)
            pen.line([(-400, yy), (W + 400, yy)], lw=lw, color=rail, smooth=False)
        # tablones
        _grad(c, GY - 6, H, shade(g, 0.12), g, shade(g, -0.35))
        c.rectangle(-400, GY - 6, W + 800, H - GY + 400)
        c.fill()
        pen.line([(-400, GY - 6), (W + 400, GY - 6)], lw=6, smooth=False)
        y, k = GY + 30, 0
        while y < H + 50:
            pen.line([(-400, y), (W + 400, y)], lw=3, color=shade(d, -0.1), alpha=0.6, smooth=False)
            off = (k * 173) % 260
            for x in range(-400 + off, W + 400, 260):
                pen.line([(x, y - (24 + k * 7)), (x, y)], lw=3, color=shade(d, -0.1), alpha=0.5, smooth=False)
            k += 1
            y += 30 + k * 7

    # ------------------------------------------------------------------ primer plano (sobre los actores)
    def fg(self, pen: Pen, t):
        kind = self.cfg["fg"]
        if kind == "ferns":
            for i, x in enumerate(self.ferns[::3]):
                self.fern(pen, x, H - 330, 1.1, math.sin(t * 1.6 + i) * 0.06)
        elif kind == "snowdrift":
            pen.shape([(-200, H - 260), (300, H - 330), (700, H - 280), (W + 200, H - 340), (W + 200, H + 50),
                       (-200, H + 50)], (1, 1, 1), lw=5, sh=0.15)
        elif kind == "waterfront":  # agua por delante: los personajes quedan metidos hasta la cintura
            c = pen.c
            top = GY - WATER_TOP[0]
            pts = [(-400, top)] + [(x, top + math.sin(x * 0.012 + t * 2.2) * 12) for x in range(-400, W + 401, 40)] + \
                  [(W + 400, H + 400), (-400, H + 400)]
            pen.shape(pts, hexrgb("#1A3A60"), lw=6, smooth=True, alpha=0.88)
            for k in range(9):
                xx = ((k * 151 + t * 40) % (W + 300)) - 150
                yy = top + 60 + (k % 4) * 90
                pen.line([(xx, yy), (xx + 30, yy - 5), (xx + 70, yy)], lw=4, color=(0.8, 0.9, 1), alpha=0.5)
        elif kind == "rocks":
            pen.ellipse(-20, H - 290, 170, 110, hexrgb("#5E5048"), lw=6, sh=0.3)
            pen.ellipse(W + 30, H - 270, 190, 120, hexrgb("#54473F"), lw=6, sh=0.3)

    def overlay(self, grain):
        """Luz ambiente + grano/viñeta horneados en una sola superficie (una pintada por cuadro)."""
        key = ("overlay", self.cfg["sky"], id(grain))
        surf = _CACHE.get(key)
        if surf is None:
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            oc = cairo.Context(surf)
            self.light(Pen(oc, 0), 0)
            oc.set_source_surface(grain, 0, 0)
            oc.paint()
            _CACHE[key] = surf
        return surf

    def light(self, pen: Pen, t):
        """Luz ambiente cálida desde el sol (en pantalla, sobre todo el escenario)."""
        sk = self.cfg["sky"]
        if sk in SUN:
            sx, sy = SUN[sk]
            col = (1, 0.85, 0.55) if sk != "sunset" else (1, 0.55, 0.3)
            pen.soft(sx, sy, 1300, 1300, col, 0.12)
        elif sk == "lava":
            pen.soft(W / 2, GY, 1200, 900, (1, 0.35, 0.1), 0.14)
        elif sk == "night":
            c = pen.c
            c.set_source_rgba(0.05, 0.08, 0.25, 0.18)
            c.paint()

    def fern(self, pen, x, y, s, sway):
        c = pen.c
        c.save()
        c.translate(x, y)
        c.rotate(sway)
        leaf = hexrgb("#2E8B3E")
        for k, ang in enumerate((-2.4, -2.0, -1.6, -1.25, -0.9, -0.6)):
            L = 270 * s
            col = shade(leaf, -0.12 * (k % 2))
            pts = [(0, 0), (math.cos(ang) * L * 0.5, math.sin(ang) * L * 0.6),
                   (math.cos(ang) * L, math.sin(ang) * L * 0.75 + 40)]
            pen.taper(pts, 50 * s, 6, col, lw=4, sh=0.25)
            pen.line(pts, lw=2.5, color=shade(col, -0.35))
        c.restore()


# ---------------------------------------------------------------------------- objetos del escenario
def draw_set_prop(pen: Pen, kind, x, t, scale=1.0, y=GY, rot=0.0):
    c = pen.c
    c.save()
    c.translate(x, y)
    if rot:
        c.rotate(math.radians(rot))
    c.scale(scale, scale)
    if kind == "ball":  # pelota en el piso (rueda si se le da rot)
        from .actors import football
        c.restore()
        football(pen, x, y - 24 * scale, 24 * scale, t, spin=math.radians(rot))
        return
    if kind == "trophy":  # copa grande en un pedestal
        from .actors import trophy
        c.restore()
        pen.shape([(x - 90 * scale, y), (x + 90 * scale, y), (x + 90 * scale, y - 120 * scale), (x - 90 * scale, y - 120 * scale)],
                  hexrgb("#ECEFF1"), lw=6, smooth=False)
        trophy(pen, x, y - 120 * scale, 0.9 * scale, t)
        return
    if kind == "traffic":  # semáforo
        pen.line([(0, 0), (0, -420)], lw=16, color=INK, smooth=False)
        pen.shape([(-55, -420), (55, -420), (55, -700), (-55, -700)], hexrgb("#263238"), lw=6, smooth=False)
        on = int(t * 1.2) % 3
        for k, col in enumerate(("#E53935", "#FFD400", "#43A047")):
            cc = hexrgb(col)
            pen.circle(0, -650 + k * 90, 34, cc if k == on else shade(cc, -0.6), lw=5)
            if k == on:
                pen.soft(0, -650 + k * 90, 90, 90, cc, 0.5)
        c.restore()
        return
    if kind == "goal":  # arco de fútbol con red
        for gx in (-230, 230):
            pen.line([(gx, 0), (gx, -330)], lw=16, color=INK, smooth=False)
            pen.line([(gx, 0), (gx, -330)], lw=9, color=(1, 1, 1), smooth=False)
        pen.line([(-230, -330), (230, -330)], lw=16, color=INK, smooth=False)
        pen.line([(-230, -330), (230, -330)], lw=9, color=(1, 1, 1), smooth=False)
        for k in range(1, 9):
            pen.line([(-230 + k * 51, -330), (-200 + k * 46, -20)], lw=2.5, color=(1, 1, 1), alpha=0.55, smooth=False)
        for k in range(1, 7):
            pen.line([(-228, -330 + k * 47), (228, -330 + k * 47)], lw=2.5, color=(1, 1, 1), alpha=0.55, smooth=False)
        c.restore()
        return
    if kind == "lifeboat":  # bote salvavidas colgando de sus pescantes, sobre la baranda
        for sx in (-150, 150):
            pen.line([(sx, -150), (sx, -330), (sx * 0.7, -360)], lw=10, smooth=True)
        pen.shape([(-200, -300), (200, -300), (170, -230), (-170, -230)], hexrgb("#F4F1E8"), lw=6)
        pen.line([(-185, -282), (185, -282)], lw=6, color=hexrgb("#E8913A"), smooth=False)
        c.restore()
        return
    if kind == "ship":  # el Titanic a lo lejos (con "tilt" en grados se hunde de proa)
        k = 1.0
        hull = [(-330, -40), (330, -40), (300, 40), (-300, 40)]
        pen.shape(hull, hexrgb("#1C1C1C"), lw=5, smooth=False)
        pen.shape([(-330, -40), (330, -40), (320, -22), (-322, -22)], (0.95, 0.95, 0.95), lw=3, smooth=False)
        pen.shape([(-250, -40), (250, -40), (240, -90), (-240, -90)], (0.96, 0.96, 0.92), lw=4, smooth=False)
        for fx in (-160, -60, 40, 140):
            pen.shape([(fx - 22, -90), (fx + 22, -90), (fx + 18, -190), (fx - 18, -190)], hexrgb("#E3A33C"), lw=4,
                      smooth=False)
            pen.shape([(fx - 18, -190), (fx + 18, -190), (fx + 18, -172), (fx - 18, -172)], INK, lw=0, smooth=False)
        for wx in range(-230, 240, 36):  # ventanas encendidas
            pen.dot(wx, -65, 5, hexrgb("#FFE08A"))
            pen.dot(wx + 14, -5, 4, hexrgb("#FFE08A"))
        c.restore()
        return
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


# ---------------------------------------------------------------------------- llamado a la acción
CTA_TXT = {"es": ("SUSCRIBITE", "SUSCRIPTO", "LIKE", "COMPARTÍ"), "en": ("SUBSCRIBE", "SUBSCRIBED", "LIKE", "SHARE"),
           "tt-es": ("SEGUINOS", "SIGUIENDO", "LIKE", "YOUTUBE"), "tt-en": ("FOLLOW", "FOLLOWING", "LIKE", "YOUTUBE")}
CTA_COMMENT = {"es": "¡COMENTÁ!", "en": "COMMENT!", "tt-es": "¡COMENTÁ!", "tt-en": "COMMENT!"}


def draw_cta(pen: Pen, tl, D, lang="es", y=430):
    """Botón de suscripción que entra con rebote + cursor que hace clic + 'LIKE' y 'COMPARTÍ' que aparecen."""
    c = pen.c
    sub, done, like, share = CTA_TXT.get(lang, CTA_TXT["en"])
    t_click = min(D * 0.45, 1.6)
    clicked = tl >= t_click
    s = ease_back(clamp(tl / 0.3))
    if s <= 0.02:
        return
    press = 1 - 0.08 * max(0, 1 - abs(tl - t_click) / 0.12)
    pulse = 1 + 0.04 * math.sin(tl * 10) * (0 if clicked else 1)
    k = s * press * pulse
    c.save()
    c.translate(W / 2, y)
    c.scale(k, k)
    col = hexrgb("#8A8A8A") if clicked else hexrgb("#E62117")
    bw, bh = 300, 74
    pen.shape([(-bw, -bh), (bw, -bh), (bw + 30, 0), (bw, bh), (-bw, bh), (-bw - 30, 0)], col, lw=8)
    # ícono "play" o campana
    if not clicked:
        pen.shape([(-bw + 30, -34), (-bw + 30, 34), (-bw + 86, 0)], (1, 1, 1), lw=0, smooth=False)
    else:
        a = math.sin(tl * 30) * 0.4 * max(0, 1 - (tl - t_click) / 0.8)
        c.save()
        c.translate(-bw + 58, -6)
        c.rotate(a)
        pen.shape([(-26, 22), (-20, -14), (0, -30), (20, -14), (26, 22)], (1, 1, 1), lw=0)
        pen.dot(0, 30, 8, (1, 1, 1))
        c.restore()
    draw_sprite(c, text_sprite(done if clicked else sub, 84, "#FFFFFF", "#141414", 0, shadow=False), 40, 2)
    c.restore()
    # cursor que va al botón y hace clic
    if tl < t_click + 0.5:
        u = ease(clamp((tl - 0.2) / max(0.3, t_click - 0.2)))
        cx, cy = lerp(W - 120, W / 2 + 120, u), lerp(y + 380, y + 30, u)
        c.save()
        c.translate(cx, cy)
        c.scale(0.9 if abs(tl - t_click) < 0.1 else 1, 0.9 if abs(tl - t_click) < 0.1 else 1)
        pen.shape([(0, 0), (0, 70), (18, 54), (32, 84), (44, 78), (30, 50), (54, 48)], (1, 1, 1), lw=5,
                  smooth=False)
        c.restore()
    # LIKE y COMPARTÍ, uno detrás del otro
    for j, (label, t0, x) in enumerate(((like, t_click + 0.25, W * 0.17), (share, t_click + 0.7, W * 0.83))):
        if tl < t0:
            continue
        ss = ease_back(clamp((tl - t0) / 0.3)) * (1 + 0.05 * math.sin(tl * 9 + j))
        if ss < 0.02:
            continue
        c.save()
        c.translate(x, y + 250)
        c.scale(ss, ss)
        pen.circle(0, -10, 74, hexrgb("#1E88E5") if j == 0 else hexrgb("#43A047"), lw=7)
        if j == 0:  # pulgar arriba
            pen.shape([(-30, -4), (-8, -4), (-8, 36), (-30, 36)], (1, 1, 1), lw=4, smooth=False)
            pen.shape([(-8, -4), (2, -44), (16, -46), (14, -12), (36, -12), (34, 34), (-8, 36)], (1, 1, 1), lw=4)
        else:  # flecha de compartir
            pen.shape([(-34, 26), (-30, -6), (4, -16), (4, -40), (40, -8), (4, 24), (4, 2), (-14, 6)], (1, 1, 1),
                      lw=4, smooth=False)
        draw_sprite(c, text_sprite(label, 60, "#FFFFFF", "#141414", 8, shadow=False), 0, 108)
        c.restore()
    # globo naranja "¡COMENTÁ!" abajo a la derecha, lejos de la cabeza (los comentarios ayudan mucho al alcance)
    t0 = t_click + 0.5
    if tl >= t0:
        ss = ease_back(clamp((tl - t0) / 0.3)) * (1 + 0.04 * math.sin(tl * 8 + 2))
        if ss > 0.02:
            c.save()
            c.translate(W * 0.79, y + 480)
            c.rotate(-0.06 + 0.02 * math.sin(tl * 5))
            c.scale(ss * 0.88, ss * 0.88)
            bw, bh = 190, 50
            pen.shape([(-bw, -bh), (bw, -bh), (bw, bh), (bw * 0.6, bh), (bw * 0.62, bh + 40), (bw * 0.35, bh),
                       (-bw, bh)], hexrgb("#FB8C00"), lw=7, smooth=False)
            draw_sprite(c, text_sprite(CTA_COMMENT.get(lang, CTA_COMMENT["en"]), 64, "#FFFFFF", "#141414", 0,
                                       shadow=False), 0, 2)
            c.restore()

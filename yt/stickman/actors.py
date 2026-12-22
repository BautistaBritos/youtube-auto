"""Personajes animados dibujados por código: el stickman 'Palito' y animales prehistóricos.

Todos se dibujan en coordenadas locales: origen en el piso (entre los pies), mirando a la derecha (+x).
"""
import math

import cairo

from .gfx import INK, LW, Pen, ease, hexrgb, lerp, shade

R = math.radians
WHITE = (1, 1, 1)
RED = hexrgb("#E53935")
SKIN_WHITE = (0.99, 0.99, 0.97)

# --------------------------------------------------------------------------- stickman
# ángulos en grados: 0 = hacia abajo, + = hacia adelante (hacia donde mira). codo/rodilla relativos.
POSES = {
    "stand": dict(lean=0, bs=-10, be=12, fs=10, fe=12, bh=-5, bk=0, fh=5, fk=0),
    "wave": dict(lean=-3, bs=-12, be=10, fs=125, fe=32, bh=-6, bk=0, fh=6, fk=0),
    "cheer": dict(lean=-6, bs=-125, be=-35, fs=125, fe=35, bh=-12, bk=0, fh=12, fk=0),
    "scared": dict(lean=-14, bs=-112, be=-48, fs=112, fe=48, bh=-14, bk=-10, fh=14, fk=-14),
    "point": dict(lean=4, bs=-15, be=10, fs=92, fe=0, bh=-6, bk=0, fh=8, fk=0),
    "think": dict(lean=2, bs=25, be=95, fs=35, fe=125, bh=-5, bk=0, fh=5, fk=0),
    "crouch": dict(lean=25, bs=55, be=35, fs=70, fe=30, bh=80, bk=-120, fh=70, fk=-120),
    "sit": dict(lean=-5, bs=20, be=30, fs=30, fe=40, bh=88, bk=-85, fh=82, fk=-82),
    "hold": dict(lean=0, bs=-10, be=12, fs=40, fe=70, bh=-5, bk=0, fh=5, fk=0),
    "shrug": dict(lean=0, bs=-50, be=-95, fs=55, fe=95, bh=-5, bk=0, fh=5, fk=0),
    "facepalm": dict(lean=10, bs=-10, be=10, fs=60, fe=135, bh=-5, bk=0, fh=5, fk=0),
    "flex": dict(lean=-2, bs=-95, be=-100, fs=95, fe=100, bh=-10, bk=0, fh=10, fk=0),
    "lie": dict(lean=0, bs=-170, be=0, fs=10, fe=10, bh=-4, bk=0, fh=4, fk=0),
}

EXPRESSIONS = ("normal", "happy", "scared", "angry", "shock", "dead", "sleep", "sad", "smug", "cold", "eat")


class Stickman:
    head_r = 46
    torso = 105
    upper, fore = 58, 54
    thigh, shin = 66, 66

    def __init__(self, outfit="caveman", band="#E53935", color="#FFFFFF", cloth=None, kit=None):
        self.outfit = outfit
        kit = kit or {}
        # camiseta de fútbol: color base (cloth), rayas verticales, short y número
        self.stripe = hexrgb(kit["stripe"]) if kit.get("stripe") else None
        self.shorts = hexrgb(kit.get("shorts", "#1F2A44"))
        self.num = str(kit.get("num", "")) or None
        self.numcol = hexrgb(kit.get("numcol", "#141414" if not kit.get("dark") else "#FFFFFF"))
        # dibujo de la camiseta: stripes (rayas verticales), hoops (horizontales), band (franja al pecho, Boca),
        # sash (banda cruzada, River), center (franja central, PSG)
        self.pattern = kit.get("pattern", "stripes")
        self.sleeves = hexrgb(kit["sleeves"]) if kit.get("sleeves") else None
        self.socks = hexrgb(kit["socks"]) if kit.get("socks") else None
        # para que se reconozca al personaje: pelo (short, slick, long, buzz, curly, bun) y barba
        self.hair = hexrgb(kit["hair"]) if kit.get("hair") else None
        self.hairstyle = kit.get("hairstyle", "short")
        self.beard = hexrgb(kit["beard"]) if kit.get("beard") else None
        self.beardstyle = kit.get("beardstyle", "")
        self.band = hexrgb(band) if band and band != "none" else None
        self.color = hexrgb(color)
        self.cloth = hexrgb(cloth or {"toga": "#F4EEDC", "tunic": "#C9A46A", "suit": "#2E3444",
                                      "lifejacket": "#2E3444"}.get(outfit, "#C9A46A"))

    @staticmethod
    def blend(p1, p2, u):
        return {k: lerp(p1[k], p2.get(k, p1[k]), u) for k in p1}

    @staticmethod
    def gait(phase, run=False):
        """Ciclo de caminar/correr (devuelve una pose)."""
        s = math.sin(phase)
        if run:
            A, K, AR = 48, 70, 55
            return dict(lean=14, bs=-AR * s, be=95, fs=AR * s, fe=95, bh=A * s, bk=-K * max(0, math.sin(phase - 1.2)) - 15,
                        fh=-A * s, fk=-K * max(0, math.sin(phase + math.pi - 1.2)) - 15)
        A, K = 28, 40
        return dict(lean=4, bs=-24 * s, be=18, fs=24 * s, fe=18, bh=A * s, bk=-K * max(0, math.sin(phase - 1.1)) - 4,
                    fh=-A * s, fk=-K * max(0, math.sin(phase + math.pi - 1.1)) - 4)

    def _limb(self, base, a1, l1, a2, l2):
        k = (base[0] + math.sin(R(a1)) * l1, base[1] + math.cos(R(a1)) * l1)
        e = (k[0] + math.sin(R(a1 + a2)) * l2, k[1] + math.cos(R(a1 + a2)) * l2)
        return k, e

    def draw(self, pen: Pen, pose: dict, expr="normal", t=0.0, rot=0.0, lift=0.0, prop=None, sweat=False,
             look=0.0, blink_seed=0.0, open_hands=False, squash=0.0):
        c = pen.c
        c.save()
        if squash:  # estirar/aplastar desde los pies (saltos y aterrizajes)
            c.scale(1 + squash * 0.8, 1 - squash)
        hr = self.head_r
        L = R(pose["lean"])
        up = (math.sin(L), -math.cos(L))
        hip = (0.0, 0.0)
        neck = (up[0] * self.torso, up[1] * self.torso)
        sh = (up[0] * self.torso * 0.78, up[1] * self.torso * 0.78)
        head = (up[0] * (self.torso + hr * 0.95), up[1] * (self.torso + hr * 0.95))
        bk_, bf = self._limb(hip, pose["bh"], self.thigh, pose["bk"], self.shin)
        fk_, ff = self._limb(hip, pose["fh"], self.thigh, pose["fk"], self.shin)
        ba_e, ba_h = self._limb(sh, pose["bs"], self.upper, pose["be"], self.fore)
        fa_e, fa_h = self._limb(sh, pose["fs"], self.upper, pose["fe"], self.fore)
        pts = dict(hip=hip, neck=neck, sh=sh, head=head, bk=bk_, bf=bf, fk=fk_, ff=ff,
                   be=ba_e, bh=ba_h, fe=fa_e, fh=fa_h)
        if rot:
            cr, sr = math.cos(R(rot)), math.sin(R(rot))
            pts = {k: (x * cr - y * sr, x * sr + y * cr) for k, (x, y) in pts.items()}
        cand = [pts["bf"][1] + 4, pts["ff"][1] + 4, pts["hip"][1] + 6, pts["bk"][1], pts["fk"][1]]
        if abs(rot) > 30:
            cand += [pts["head"][1] + hr, pts["bh"][1] + 6, pts["fh"][1] + 6, pts["neck"][1] + 6]
        dy = -max(cand) - lift
        P = {k: (x, y + dy) for k, (x, y) in pts.items()}

        ink = INK
        limb_w = 12.5

        def stroke(a, b, cc):
            # extremidad tipo "manguera": curva suave que usa la articulación como punto de control
            p0, k, p1 = pen.j(P[a]), pen.j(P[b]), pen.j(P[cc])
            k = (k[0] + (k[0] - (p0[0] + p1[0]) / 2) * 0.35, k[1] + (k[1] - (p0[1] + p1[1]) / 2) * 0.35)
            c.move_to(*p0)
            c.curve_to(p0[0] + (k[0] - p0[0]) * 2 / 3, p0[1] + (k[1] - p0[1]) * 2 / 3,
                       p1[0] + (k[0] - p1[0]) * 2 / 3, p1[1] + (k[1] - p1[1]) * 2 / 3, *p1)
            c.set_source_rgba(*ink, 1)
            c.set_line_width(limb_w)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.stroke()

        # pierna y brazo de atrás
        stroke("hip", "bk", "bf")
        self._foot(pen, P["bk"], P["bf"])
        stroke("sh", "be", "bh")
        self._hand(pen, P["be"], P["bh"], open_hands, t, 1.3)
        # torso
        pen.line([P["hip"], P["neck"]], lw=limb_w + 1, color=ink, smooth=False)
        if self.outfit == "caveman":
            self._loincloth(pen, P, t)
        # pierna de adelante
        stroke("hip", "fk", "ff")
        self._foot(pen, P["fk"], P["ff"])
        if self.outfit == "jersey":
            self._jersey(pen, P, t)
        elif self.outfit in ("tunic", "toga"):
            self._tunic(pen, P, t)
        elif self.outfit in ("suit", "lifejacket"):
            self._suit(pen, P, t)
        # cabeza
        hx, hy = P["head"]
        pen.circle(hx, hy, hr, self.color, lw=LW)
        if self.band:
            self._band(pen, hx, hy, hr, t)
        if self.beard and self.beardstyle != "stache":
            self._beard(pen, hx, hy, hr)
        self._face(pen, hx, hy, hr, expr, t, look, blink_seed)
        if self.beard and self.beardstyle == "stache":  # bigote tupido sobre la boca
            mx, my = hx + hr * 0.36 + look * 6, hy + hr * 0.27
            pen.shape([(mx - hr * 0.42, my + hr * 0.1), (mx - hr * 0.3, my - hr * 0.08), (mx, my - hr * 0.04), (mx + hr * 0.3, my - hr * 0.08),
                       (mx + hr * 0.42, my + hr * 0.1), (mx, my + hr * 0.06)], self.beard, lw=4)
        if self.hair:
            self._hair(pen, hx, hy, hr)
        if sweat:
            ph = (t * 1.6) % 1
            pen.shape([(hx - hr * 0.9, hy - hr * 0.6 + ph * 40), (hx - hr * 1.02, hy - hr * 0.3 + ph * 40),
                       (hx - hr * 0.78, hy - hr * 0.3 + ph * 40)], (0.55, 0.82, 1.0), lw=3.5, alpha=1 - ph * 0.6)
        # brazo de adelante + objeto en la mano
        stroke("sh", "fe", "fh")
        if prop:
            draw_prop(pen, prop, P["fh"], P["fe"], t)
        self._hand(pen, P["fe"], P["fh"], open_hands and not prop, t, 0.0)
        c.restore()
        return P

    def _arcband(self, pen, hx, hy, r_out, r_in, a0, a1, col):
        """Media luna entre dos radios (pelo o barba), en grados: 0 = derecha, 90 = abajo."""
        n = 18
        out = [(hx + math.cos(R(a0 + (a1 - a0) * i / n)) * r_out, hy + math.sin(R(a0 + (a1 - a0) * i / n)) * r_out) for i in range(n + 1)]
        inn = [(hx + math.cos(R(a1 - (a1 - a0) * i / n)) * r_in, hy + math.sin(R(a1 - (a1 - a0) * i / n)) * r_in) for i in range(n + 1)]
        pen.shape(out + inn, col, lw=4, smooth=False)

    def _hair(self, pen, hx, hy, hr):
        st, col = self.hairstyle, self.hair
        if st == "bald":
            return
        if st in ("spiky", "spiky_tall", "spiky_side"):  # anime: mechas en punta (diseño propio), una sola silueta
            tall = {"spiky": 1.0, "spiky_tall": 1.45, "spiky_side": 0.95}[st]
            lean = 0.45 if st == "spiky_side" else 0.0
            pts, n, a0, a1 = [], 7, 168, 372
            for i in range(n * 2 + 1):  # contorno de afuera: punta, valle, punta...
                a = R(a0 + (a1 - a0) * i / (n * 2))
                if i % 2:
                    mid = 1 - abs(i / (n * 2) - 0.5) * 2  # las del medio, más largas
                    L = hr * (0.42 + 0.5 * mid) * tall
                    r = hr * 1.02 + L
                    pts.append((hx + math.cos(a) * r + lean * L, hy + math.sin(a) * r - 0.1 * L))
                else:
                    pts.append((hx + math.cos(a) * hr * 1.04, hy + math.sin(a) * hr * 1.04))
            # contorno de adentro: patilla derecha, flequillo en zigzag sobre la frente, patilla izquierda
            pts += [(hx + hr * 0.9, hy - hr * 0.05), (hx + hr * 0.62, hy - hr * 0.5), (hx + hr * 0.42, hy - hr * 0.22),
                    (hx + hr * 0.18, hy - hr * 0.55), (hx - hr * 0.05, hy - hr * 0.3), (hx - hr * 0.3, hy - hr * 0.58),
                    (hx - hr * 0.5, hy - hr * 0.24), (hx - hr * 0.7, hy - hr * 0.55), (hx - hr * 0.92, hy - hr * 0.02)]
            pen.shape(pts, col, lw=4.5, smooth=False, sh=0.25)
            return
        thick = {"buzz": 0.16, "slick": 0.34, "long": 0.3, "curly": 0.36}.get(st, 0.26)
        self._arcband(pen, hx, hy, hr * 1.06, hr * (1.0 - thick), 192, 348, col)
        if st == "slick":  # jopo hacia adelante y arriba
            pen.shape([(hx - hr * 0.2, hy - hr * 1.0), (hx + hr * 0.75, hy - hr * 1.12), (hx + hr * 0.95, hy - hr * 0.62),
                       (hx + hr * 0.3, hy - hr * 0.8)], col, lw=4)
        elif st == "long":  # pelo largo a los costados, hasta la mandíbula
            self._arcband(pen, hx, hy, hr * 1.1, hr * 0.84, 150, 205, col)
            self._arcband(pen, hx, hy, hr * 1.1, hr * 0.84, 335, 390, col)
        elif st == "curly":
            for a in range(195, 350, 26):
                pen.circle(hx + math.cos(R(a)) * hr * 0.98, hy + math.sin(R(a)) * hr * 0.98, hr * 0.2, col, lw=3)
        elif st == "bun":
            pen.circle(hx - hr * 0.35, hy - hr * 1.12, hr * 0.28, col, lw=4)

    def _beard(self, pen, hx, hy, hr):
        if getattr(self, "beardstyle", "") == "big":  # barba tupida de capitán: cubre mandíbula y cae bajo el mentón
            self._arcband(pen, hx, hy, hr * 1.2, hr * 0.66, 14, 166, self.beard)
            return
        self._arcband(pen, hx, hy, hr * 1.04, hr * 0.8, 22, 158, self.beard)

    def _hand(self, pen, elbow, hand, open_, t, ph):
        """Mano: puño redondo, o mano abierta con dedos (saludo, miedo, festejo)."""
        a = math.atan2(hand[1] - elbow[1], hand[0] - elbow[0])
        if not open_:
            pen.circle(*hand, 10.5, INK, lw=0)
            return
        pen.circle(*hand, 9.5, INK, lw=0)
        wig = math.sin(t * 14 + ph) * 0.12
        for k, da in enumerate((-0.75, -0.25, 0.25, 0.75)):
            L = 17 if k in (1, 2) else 14
            ang = a + da * 0.9 + wig
            pen.line([hand, (hand[0] + math.cos(ang) * L, hand[1] + math.sin(ang) * L)], lw=5.5, smooth=False)

    def _tunic(self, pen, P, t):
        """Túnica romana (o toga, con banda cruzada) que cubre del hombro a la mitad del muslo."""
        hx, hy = P["hip"]
        nx, ny = P["neck"]
        L = math.hypot(nx - hx, ny - hy) or 1
        d = ((nx - hx) / L, (ny - hy) / L)  # hacia arriba por el torso
        n = (-d[1], d[0])
        sx, sy = hx + d[0] * L * 0.8, hy + d[1] * L * 0.8
        sw = math.sin(t * 3) * 3
        def at(bx, by, w, k):
            return (bx + n[0] * w + d[0] * k, by + n[1] * w + d[1] * k)
        pts = [at(sx, sy, -24, 0), at(sx, sy, 24, 0), at(hx, hy, 34 + sw, -40), at(hx, hy, 12, -46),
               at(hx, hy, -12, -44), at(hx, hy, -34 - sw, -40)]
        pen.shape(pts, self.cloth, lw=6)
        if self.outfit == "toga":
            pen.line([at(sx, sy, -22, -2), at(hx, hy, 0, 10), at(hx, hy, 30, -30)], lw=16,
                     color=shade(self.cloth, 0.78), smooth=True)
        else:
            pen.line([at(hx, hy, -27, 12), at(hx, hy, 27, 12)], lw=8, color=hexrgb("#6B4423"), smooth=False)

    def _jersey(self, pen, P, t):
        """Camiseta de fútbol (lisa o a rayas, con número) y short."""
        hx, hy = P["hip"]
        nx, ny = P["neck"]
        L = math.hypot(nx - hx, ny - hy) or 1
        d = ((nx - hx) / L, (ny - hy) / L)
        n = (-d[1], d[0])
        sx, sy = hx + d[0] * L * 0.86, hy + d[1] * L * 0.86

        def at(bx, by, w, k):
            return (bx + n[0] * w + d[0] * k, by + n[1] * w + d[1] * k)
        # short: del cadero a mitad del muslo
        for leg, sgn in (("bk", -1), ("fk", 1)):
            kx, ky = P[leg]
            m = ((hx + kx) / 2, (hy + ky) / 2)
            pen.shape([at(hx, hy, -20, 8), at(hx, hy, 20, 8), (m[0] + 13, m[1]), (m[0] - 13, m[1])], self.shorts, lw=5)
        if self.socks:  # medias: de la mitad de la canilla al pie
            for kn, ft in (("bk", "bf"), ("fk", "ff")):
                (kx, ky), (fx, fy) = P[kn], P[ft]
                pen.line([(kx + (fx - kx) * 0.35, ky + (fy - ky) * 0.35), (kx + (fx - kx) * 0.92, ky + (fy - ky) * 0.92)],
                         lw=9, color=self.socks, smooth=False)
        body = [at(sx, sy, -26, 0), at(sx, sy, 26, 0), at(hx, hy, 25, -2), at(hx, hy, -25, -2)]
        pen.shape(body, self.cloth, lw=6, smooth=False)
        if self.stripe:
            c = pen.c
            c.save()
            c.new_path()
            c.move_to(*body[0])
            for q in body[1:]:
                c.line_to(*q)
            c.close_path()
            c.clip()
            if self.pattern == "hoops":
                for f in (0.18, 0.46, 0.74):
                    bx, by = sx + (hx - sx) * f, sy + (hy - sy) * f
                    pen.line([at(bx, by, -30, 0), at(bx, by, 30, 0)], lw=11, color=self.stripe, smooth=False)
            elif self.pattern == "band":
                bx, by = sx + (hx - sx) * 0.42, sy + (hy - sy) * 0.42
                pen.line([at(bx, by, -30, 0), at(bx, by, 30, 0)], lw=20, color=self.stripe, smooth=False)
            elif self.pattern == "sash":
                pen.line([at(sx, sy, -26, 4), at(hx, hy, 26, -2)], lw=15, color=self.stripe, smooth=False)
            elif self.pattern == "center":
                pen.line([at(sx, sy, 0, 4), at(hx, hy, 0, -6)], lw=18, color=self.stripe, smooth=False)
            else:
                for w in (-17, 0, 17):
                    pen.line([at(sx, sy, w, 4), at(hx, hy, w, -6)], lw=8, color=self.stripe, smooth=False)
            c.restore()
            pen.line(body + [body[0]], lw=6, color=INK, smooth=False)
        # mangas cortas
        for el in ("be", "fe"):
            ex, ey = P[el]
            a = (sx + (ex - sx) * 0.45, sy + (ey - sy) * 0.45)
            pen.line([(sx, sy), a], lw=26, color=INK, smooth=False)
            sl = self.sleeves or (self.stripe if self.pattern == "stripes" else None) or self.cloth
            pen.line([(sx, sy), a], lw=16, color=sl, smooth=False)
        pen.shape([at(sx, sy, -9, 1), at(sx, sy, 9, 1), at(sx, sy, 0, -12)], (1, 1, 1), lw=3, smooth=False)
        if self.num:
            from .gfx import text_sprite, draw_sprite
            c = pen.c
            mx, my = (sx + hx) / 2, (sy + hy) / 2
            c.save()
            c.translate(mx, my)
            c.rotate(math.atan2(d[1], d[0]) + math.pi / 2)
            k = 0.42
            m = c.get_matrix()
            c.scale(-k if m.xx * m.yy - m.xy * m.yx < 0 else k, k)  # que el número no salga espejado
            col = "#%02X%02X%02X" % tuple(int(v * 255) for v in self.numcol)
            draw_sprite(c, text_sprite(self.num, 64, col, "#FFFFFF" if col != "#FFFFFF" else "#141414", 5), 0, 0)
            c.restore()

    def _suit(self, pen, P, t):
        """Saco de 1912 con camisa blanca (y chaleco salvavidas de corcho si outfit='lifejacket')."""
        hx, hy = P["hip"]
        nx, ny = P["neck"]
        L = math.hypot(nx - hx, ny - hy) or 1
        d = ((nx - hx) / L, (ny - hy) / L)
        n = (-d[1], d[0])
        sx, sy = hx + d[0] * L * 0.8, hy + d[1] * L * 0.8

        def at(bx, by, w, k):
            return (bx + n[0] * w + d[0] * k, by + n[1] * w + d[1] * k)
        pen.shape([at(sx, sy, -24, 0), at(sx, sy, 24, 0), at(hx, hy, 28, -16), at(hx, hy, -28, -16)], self.cloth, lw=6)
        pen.shape([at(sx, sy, -10, 2), at(sx, sy, 10, 2), at(sx, sy, 0, -34)], (1, 1, 1), lw=3, smooth=False)
        if self.outfit == "lifejacket":
            for w in (-17, 17):
                pen.shape([at(sx, sy, w - 13, -6), at(sx, sy, w + 13, -6), at(hx, hy, w + 13, 2), at(hx, hy, w - 13, 2)],
                          (0.97, 0.96, 0.9), lw=5, smooth=False)
            pen.line([at(hx, hy, -30, 30), at(hx, hy, 30, 30)], lw=5, color=hexrgb("#B5651D"), smooth=False)

    def _foot(self, pen, knee, foot):
        pen.line([foot, (foot[0] + 16, foot[1] + 1)], lw=12.5, smooth=False)

    def _loincloth(self, pen, P, t):
        hx, hy = P["hip"]
        nx, ny = P["neck"]
        orange, spot = hexrgb("#E8913A"), hexrgb("#7A3E12")
        pts = [(hx - 24, hy - 26), (hx + 24, hy - 26), (hx + 27, hy + 8), (hx + 16, hy + 26), (hx + 6, hy + 12),
               (hx - 6, hy + 28), (hx - 15, hy + 12), (hx - 27, hy + 24)]
        pen.shape(pts, orange, lw=5, smooth=False)
        for sx, sy in ((-12, -14), (10, -8), (-2, 6)):
            pen.dot(hx + sx, hy + sy, 4.5, spot)

    def _band(self, pen, hx, hy, r, t):
        band = self.band
        # vincha roja con nudo y tiras que flamean atrás
        y0 = hy - r * 0.42
        pen.line([(hx - r * 0.97, y0 + 8), (hx, y0 - 4), (hx + r * 0.97, y0 + 2)], lw=22, color=INK)
        pen.line([(hx - r * 0.97, y0 + 8), (hx, y0 - 4), (hx + r * 0.97, y0 + 2)], lw=14, color=band)
        kx, ky = hx - r * 0.95, y0 + 8
        for k, ph in ((0, 0.0), (1, 1.7)):
            w = math.sin(t * 9 + ph) * 9
            tip = (kx - 44 - k * 4, ky + 12 + k * 18 + w)
            mid = (kx - 22, ky + 4 + k * 10 + w * 0.5)
            pen.taper([(kx, ky), mid, tip], 15, 6, band, lw=4)
        pen.circle(kx, ky, 8, band, lw=4)

    def _face(self, pen, hx, hy, r, expr, t, look, blink_seed):
        ex1, ex2, ey = hx + r * 0.12 + look * 8, hx + r * 0.55 + look * 8, hy - r * 0.02
        mx, my = hx + r * 0.36 + look * 6, hy + r * 0.42
        blink = ((t + blink_seed) % 3.1) < 0.11
        if expr == "dead":
            for ex in (ex1, ex2):
                pen.line([(ex - 9, ey - 9), (ex + 9, ey + 9)], lw=5, smooth=False)
                pen.line([(ex - 9, ey + 9), (ex + 9, ey - 9)], lw=5, smooth=False)
            pen.line([(mx - 14, my), (mx + 14, my)], lw=5, smooth=False)
            pen.ellipse(mx + 6, my + 9, 7, 9, hexrgb("#FF6F91"), lw=3.5)
            return
        if expr in ("sleep",) or (blink and expr in ("normal", "happy", "smug", "angry", "sad", "eat")):
            for ex in (ex1, ex2):
                pen.line([(ex - 9, ey + 2), (ex, ey + 6), (ex + 9, ey + 2)], lw=5)
        elif expr == "happy":
            for ex in (ex1, ex2):
                pen.line([(ex - 10, ey + 4), (ex, ey - 7), (ex + 10, ey + 4)], lw=5.5)
        elif expr in ("scared", "shock", "cold"):
            for ex in (ex1, ex2):
                pen.ellipse(ex, ey - 2, 11.5, 14, WHITE, lw=4)
                pen.dot(ex + 2 + look * 3, ey - 1, 4.2)
        else:
            for ex in (ex1, ex2):
                pen.ellipse(ex, ey, 6.5, 9, INK, lw=0)
                pen.dot(ex + 2, ey - 3, 2.4, WHITE)
        # cejas
        if expr == "angry":
            pen.line([(ex1 - 12, ey - 22), (ex1 + 9, ey - 13)], lw=5.5, smooth=False)
            pen.line([(ex2 - 9, ey - 13), (ex2 + 12, ey - 22)], lw=5.5, smooth=False)
        elif expr in ("scared", "sad", "cold"):
            pen.line([(ex1 - 11, ey - 18), (ex1 + 9, ey - 25)], lw=5, smooth=False)
            pen.line([(ex2 - 9, ey - 25), (ex2 + 11, ey - 18)], lw=5, smooth=False)
        elif expr == "shock":
            pen.line([(ex1 - 10, ey - 30), (ex1 + 8, ey - 32)], lw=5, smooth=False)
            pen.line([(ex2 - 8, ey - 32), (ex2 + 10, ey - 30)], lw=5, smooth=False)
        elif expr == "smug":
            pen.line([(ex2 - 9, ey - 18), (ex2 + 11, ey - 22)], lw=5, smooth=False)
        # boca
        if expr == "happy":
            pen.shape([(mx - 17, my - 6), (mx + 17, my - 6), (mx + 12, my + 9), (mx, my + 14), (mx - 12, my + 9)],
                      INK, lw=3)
            pen.ellipse(mx + 1, my + 7, 7, 4, hexrgb("#FF6F91"), lw=0)
        elif expr in ("scared", "cold"):
            w = math.sin(t * 30) * 2.5 if expr == "cold" else 0
            pen.line([(mx - 15, my + 4 + w), (mx - 7, my - 2 - w), (mx, my + 4 + w), (mx + 7, my - 2 - w),
                      (mx + 15, my + 4 + w)], lw=4.5, smooth=False)
        elif expr == "shock":
            pen.ellipse(mx, my + 4, 11, 15, INK, lw=0)
        elif expr == "angry":
            pen.shape([(mx - 15, my - 2), (mx + 15, my - 2), (mx + 13, my + 9), (mx - 13, my + 9)], WHITE, lw=4,
                      smooth=False)
            pen.line([(mx - 14, my + 3.5), (mx + 14, my + 3.5)], lw=2.5, smooth=False)
        elif expr == "sad":
            pen.line([(mx - 13, my + 7), (mx, my - 2), (mx + 13, my + 7)], lw=5)
        elif expr == "sleep":
            pen.ellipse(mx, my + 2, 6, 5, INK, lw=0)
        elif expr == "eat":
            o = abs(math.sin(t * 12)) * 9
            pen.ellipse(mx, my + 2, 12, 3 + o, INK, lw=0)
        elif expr == "smug":
            pen.line([(mx - 14, my + 2), (mx + 2, my + 6), (mx + 16, my - 6)], lw=5)
        else:
            pen.line([(mx - 13, my), (mx, my + 8), (mx + 13, my)], lw=5)


# --------------------------------------------------------------------------- objetos en la mano
def draw_prop(pen: Pen, kind, hand, elbow, t):
    c = pen.c
    x, y = hand
    wood, dark = hexrgb("#9C6B3C"), hexrgb("#5B3A1E")
    if kind == "ball":
        football(pen, x, y - 22, 26, t)
        return
    if kind in ("yellow", "red"):  # tarjeta del árbitro, levantada
        col = hexrgb("#FFD400" if kind == "yellow" else "#E53935")
        c.save()
        c.translate(x, y)
        c.rotate(0.12)
        pen.shape([(-24, -10), (24, -10), (24, -84), (-24, -84)], col, lw=5, smooth=False)
        c.restore()
        return
    if kind == "trophy":
        trophy(pen, x, y + 10, 0.42, t)
        return
    if kind == "spear":
        a = math.atan2(hand[1] - elbow[1], hand[0] - elbow[0]) - math.pi / 2
        c.save()
        c.translate(x, y)
        c.rotate(a * 0.35 - 0.25)
        pen.line([(0, 110), (0, -150)], lw=15, color=INK, smooth=False)
        pen.line([(0, 110), (0, -150)], lw=8, color=wood, smooth=False)
        pen.shape([(-15, -145), (0, -205), (15, -145), (0, -132)], hexrgb("#9AA5B1"), lw=5, smooth=False)
        c.restore()
    elif kind == "torch":
        c.save()
        c.translate(x, y)
        c.rotate(0.18)
        pen.line([(0, 40), (0, -70)], lw=15, color=INK, smooth=False)
        pen.line([(0, 40), (0, -70)], lw=8, color=wood, smooth=False)
        flame(pen, 0, -72, 0.55, t)
        c.restore()
    elif kind == "club":
        c.save()
        c.translate(x, y)
        c.rotate(0.3)
        pen.shape([(-8, 30), (8, 30), (22, -70), (10, -100), (-14, -96), (-20, -66)], wood, lw=6)
        c.restore()
    elif kind == "meat":
        c.save()
        c.translate(x, y - 10)
        pen.line([(-6, 22), (14, -2)], lw=14, color=INK, smooth=False)
        pen.line([(-6, 22), (14, -2)], lw=8, color=(1, 0.97, 0.9), smooth=False)
        pen.ellipse(28, -22, 34, 26, hexrgb("#C0582B"), lw=6, rot=-0.6)
        pen.ellipse(24, -26, 14, 8, hexrgb("#E07A4F"), lw=0, rot=-0.6)
        c.restore()
    elif kind == "rock":
        pen.shape([(x - 22, y - 4), (x - 12, y - 28), (x + 16, y - 30), (x + 26, y - 6), (x + 6, y + 10)],
                  hexrgb("#9AA0A6"), lw=5)
    elif kind == "berries":
        for dx, dy in ((0, -10), (14, -2), (-12, 2), (4, 8)):
            pen.circle(x + dx, y + dy - 6, 9, hexrgb("#D81B60"), lw=3.5)
    elif kind == "stick":
        c.save()
        c.translate(x, y)
        c.rotate(0.5)
        pen.line([(0, 30), (0, -90)], lw=12, color=INK, smooth=False)
        pen.line([(0, 30), (0, -90)], lw=6, color=wood, smooth=False)
        c.restore()
    elif kind == "bone":
        c.save()
        c.translate(x, y)
        c.rotate(-0.4)
        bone = (0.98, 0.96, 0.88)
        pen.line([(0, 30), (0, -60)], lw=20, color=INK, smooth=False)
        pen.line([(0, 30), (0, -60)], lw=12, color=bone, smooth=False)
        for yy in (30, -60):
            pen.circle(-8, yy, 11, bone, lw=4)
            pen.circle(8, yy, 11, bone, lw=4)
        c.restore()


def trophy(pen: Pen, x, y, s, t=0.0):
    """Copa dorada genérica (base verde, asas y brillo). (x, y) = la base."""
    c = pen.c
    gold, dk = hexrgb("#F4C430"), hexrgb("#C8961E")
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    pen.shape([(-70, 0), (70, 0), (60, -50), (-60, -50)], hexrgb("#2E7D32"), lw=6, smooth=False)
    pen.shape([(-30, -50), (30, -50), (18, -150), (-18, -150)], gold, lw=6, smooth=False)
    pen.shape([(-95, -330), (95, -330), (70, -220), (30, -160), (-30, -160), (-70, -220)], gold, lw=6, sh=0.25,
              ink=INK)
    for sgn in (-1, 1):
        pen.line([(sgn * 88, -310), (sgn * 140, -290), (sgn * 120, -220), (sgn * 60, -200)], lw=22, color=INK)
        pen.line([(sgn * 88, -310), (sgn * 140, -290), (sgn * 120, -220), (sgn * 60, -200)], lw=12, color=dk)
    pen.line([(-50, -300), (-30, -200)], lw=10, color=(1, 1, 1), alpha=0.6)
    gl = 0.5 + 0.5 * math.sin(t * 3)
    pen.soft(30, -280, 60, 60, (1, 1, 0.9), 0.35 * gl)
    c.restore()


def football(pen: Pen, x, y, r, t=0.0, spin=0.0):
    """Pelota clásica blanca con pentágonos negros."""
    c = pen.c
    pen.circle(x, y, r, (1, 1, 1), lw=min(max(3, r * 0.16), 7 + r * 0.03))
    c.save()
    c.arc(x, y, r * 0.92, 0, math.tau)
    c.clip()
    for k in range(6):
        a = spin + k * math.tau / 5
        cx, cy = (x, y) if k == 5 else (x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78)
        rr = r * (0.3 if k == 5 else 0.26)
        pts = [(cx + math.cos(spin + j * math.tau / 5 - math.pi / 2) * rr,
                cy + math.sin(spin + j * math.tau / 5 - math.pi / 2) * rr) for j in range(5)]
        pen.shape(pts, INK, lw=0, smooth=False)
    c.restore()


def flame(pen: Pen, x, y, s, t, seed=0.0):
    """Llama animada en capas (roja, naranja, amarilla)."""
    cols = (hexrgb("#E53935"), hexrgb("#FB8C00"), hexrgb("#FFD54F"))
    for k, col in enumerate(cols):
        sc = s * (1 - k * 0.28)
        pts = []
        n = 9
        for i in range(n):
            a = math.pi * 2 * i / n
            wob = math.sin(t * 14 + i * 1.9 + seed + k) * 0.12
            rr = (1 + wob) * 60 * sc
            px = math.sin(a) * rr * 0.85
            py = -abs(math.cos(a)) * rr * (2.1 if math.cos(a) > 0 else 0.55) + 20 * sc
            if math.cos(a) > 0.6:
                px += math.sin(t * 9 + seed + k) * 14 * sc
            pts.append((x + px, y + py))
        pen.shape(pts, col, lw=4.5 if k == 0 else 0)


# --------------------------------------------------------------------------- dinosaurios y animales
def _rot(p, ang, o):
    ca, sa = math.cos(ang), math.sin(ang)
    x, y = p[0] - o[0], p[1] - o[1]
    return (o[0] + x * ca - y * sa, o[1] + x * sa + y * ca)


def _pt(p, a, L):
    return (p[0] + math.sin(a) * L, p[1] + math.cos(a) * L)


def _claw(pen, base, ang, L=22, col=WHITE):
    """Garra curva (triángulo con punta doblada) desde base, apuntando en ang (radianes, 0 = abajo)."""
    tip = _pt(base, ang, L)
    side = _pt(base, ang + 1.4, L * 0.45)
    mid = _pt(base, ang + 0.35, L * 0.75)
    pen.shape([base, mid, tip, side], col, lw=3)


def _wave(n, x0, y0, dx, dy, t, amp, speed=2.4, lag=0.6, curve=0.0):
    """Línea con onda secundaria (cola / cuello): cada punto sigue al anterior con retraso."""
    pts = []
    for i in range(n):
        k = i / (n - 1)
        off = amp * math.sin(t * speed - i * lag) * k ** 1.3
        pts.append((x0 + dx * k, y0 + dy * k + curve * k * k + off))
    return pts


class TRex:
    """T-rex con piernas articuladas (muslo, tibia, metatarso), garras curvas, cola con onda y volumen."""

    def __init__(self, color="#57B847"):
        self.col = hexrgb(color)

    def _leg_geo(self, p, walking):
        s, c = (math.sin(p), math.cos(p)) if walking else (0.0, -1.0)
        lift = max(0.0, c)
        a1 = math.radians(18 + 24 * s)
        knee = _pt((0, 0), a1, 140)
        a2 = a1 - math.radians(72 + 28 * lift)
        ank = _pt(knee, a2, 120)
        a3 = a2 + math.radians(88 + 10 * lift)
        toe = _pt(ank, a3, 70)
        return a1, knee, ank, toe

    def draw(self, pen: Pen, t, phase=0.0, walking=False, jaw=0.0, head_up=0.0, angry=True, blink_seed=0.0):
        col, dark, belly = self.col, shade(self.col, -0.3), shade(self.col, 0.5)
        far_col = shade(self.col, -0.22)
        hip = (-40, -300)
        legs = [self._leg_geo(phase + math.pi, walking), self._leg_geo(phase, walking)]
        low = max(hip[1] + g[3][1] for g in legs) + 14
        oy = -low
        breath = math.sin(t * 2.2) * 3

        def P(x, y):
            return (x, y + oy)

        def leg(g, cc, dx=0):
            a1, knee, ank, toe = g
            H = P(hip[0] + dx, hip[1])
            K, A, T = [(H[0] + q[0], H[1] + q[1]) for q in (knee, ank, toe)]
            pen.taper([K, ((K[0] + A[0]) / 2 - 6, (K[1] + A[1]) / 2), A], 74, 48, cc, sh=0.2)
            pen.taper([A, T], 48, 36, cc, sh=0.2)
            # dedos con garras
            for k, da in enumerate((-0.25, 0.1, 0.45)):
                base = _pt(T, math.pi / 2 + da * 0.6 - 0.2, 6)
                tip = _pt(base, math.pi / 2 + da * 0.5 - 0.1, 46)
                pen.taper([base, tip], 28, 20, cc, lw=5)
                _claw(pen, (tip[0] - 4, tip[1] - 6), math.pi / 2 + 0.75, 26)
            thigh_c = ((H[0] + K[0]) / 2 + 8, (H[1] + K[1]) / 2 - 10)
            pen.ellipse(*thigh_c, 66, 98, cc, rot=-a1 * 0.9, sh=0.22)

        leg(legs[0], far_col, 45)
        # cola con onda (follow-through)
        tail = _wave(7, -120, -330 + oy, -460, 40, t, 34 if not walking else 44, curve=40)
        pen.taper(tail, 124, 8, col, sh=0.25)
        # cuerpo
        body = [P(-150, -352 - breath), P(-60, -396 - breath), P(60, -396 - breath), P(150, -374), P(202, -330),
                P(184, -270), P(112, -224), P(10, -204), P(-92, -224), P(-158, -278)]
        pen.shape(body, col, sh=0.25)
        pen.shape([P(30, -230), P(140, -256), P(180, -305), P(150, -250), P(20, -212)], belly, lw=0, alpha=0.85)
        for k in range(5):  # rayas del lomo
            x0 = -120 + k * 52
            pen.taper([P(x0, -388 + abs(k - 2) * 6 - breath), P(x0 + 18, -350), P(x0 + 30, -322)], 20, 3, dark, lw=0)
        leg(legs[1], col)
        # bracitos con dos garras
        for k, dx in enumerate((-14, 0)):
            wig = math.sin(t * 5 + k) * 6
            S, E, Hn = P(128 + dx, -296), P(156 + dx, -262), P(182 + dx, -262 + wig)
            pen.taper([S, E, Hn], 28 - k * 4, 16, col if k else far_col, lw=5, sh=0.15)
            _claw(pen, Hn, 0.4, 14)
            _claw(pen, (Hn[0] - 6, Hn[1] + 2), 0.1, 12)
        # cabeza
        nod = math.sin(t * 1.6) * 0.035 + (math.sin(phase * 2) * 0.03 if walking else 0)
        N = P(170, -385)
        a = -head_up + nod

        def Hd(x, y):
            return _rot((N[0] + x, N[1] + y), a, N)
        hinge = (40, -20)
        jaw_a = jaw * 0.62

        def J(x, y):
            return _rot(Hd(x, y), jaw_a, Hd(*hinge))
        if jaw > 0.05:
            pen.shape([Hd(40, -24), Hd(250, -40), J(230, -38), J(60, 10)], hexrgb("#8E1B2E"), lw=4, smooth=False)
            pen.ellipse(*J(150, -8), 50, 13, hexrgb("#FF7A9A"), lw=0, rot=a + jaw_a)
        pen.shape([J(36, -22), J(232, -38), J(226, -6), J(150, 20), J(60, 26), J(20, 8)], col, sh=0.2)
        for k in range(5):
            bx = 80 + k * 32
            pen.shape([J(bx, -26), J(bx + 10, -44), J(bx + 20, -27)], WHITE, lw=3, smooth=False)
        pen.shape([Hd(-60, 70), Hd(-30, -40), Hd(10, -100), Hd(90, -124), Hd(190, -108), Hd(252, -78),
                   Hd(258, -40), Hd(150, -26), Hd(40, -16), Hd(0, 60)], col, sh=0.22)
        for k in range(6):
            bx = 70 + k * 30
            pen.shape([Hd(bx, -28), Hd(bx + 10, -8 - jaw * 4), Hd(bx + 20, -28)], WHITE, lw=3, smooth=False)
        pen.dot(*Hd(226, -86), 5)
        pen.line([Hd(60, -40), Hd(100, -60)], lw=3.5, color=dark)  # pliegue de la mejilla
        ex, ey = Hd(122, -80)
        blink = ((t + blink_seed) % 3.7) < 0.12
        if blink:
            pen.line([(ex - 16, ey), (ex + 16, ey)], lw=5, smooth=False)
        else:
            pen.ellipse(ex, ey, 19, 17, (1, 0.93, 0.35), lw=5)
            pen.ellipse(ex + 5, ey + 1, 5, 12, INK, lw=0)
            pen.dot(ex + 1, ey - 6, 3.5, WHITE)
        if angry:
            pen.taper([Hd(92, -110), Hd(122, -104), Hd(152, -92)], 14, 8, INK, lw=0)
        return N


def _pillar_leg(pen, top, phase, walking, length, w, col, nails=True, fur=None):
    """Pata gruesa (saurópodo/mamut) con rodilla, pie redondeado y uñas."""
    s, c = (math.sin(phase), math.cos(phase)) if walking else (0.0, -1.0)
    lift = max(0.0, c) * 16
    fx = top[0] + s * 26
    knee = (top[0] + s * 10 + 8, top[1] + length * 0.5 - lift * 0.4)
    foot = (fx, top[1] + length - lift)
    pen.taper([top, knee, foot], w, w * 0.82, col, sh=0.2)
    pen.ellipse(foot[0] + 4, foot[1] - 8, w * 0.58, 16, col, lw=6, sh=0.15)
    if fur:
        for k in range(4):
            x0 = foot[0] - w * 0.45 + k * w * 0.3
            pen.line([(x0, foot[1] - 30), (x0 + 6, foot[1] - 12)], lw=4, color=fur)
    if nails:
        for d in (-0.3, 0.0, 0.3):
            pen.ellipse(foot[0] + 4 + d * w, foot[1] - 4, 7, 5, (0.97, 0.95, 0.88), lw=2.5)
    return foot[1]


class LongNeck:
    def __init__(self, color="#7C8CF0"):
        self.col = hexrgb(color)

    def draw(self, pen: Pen, t, phase=0.0, walking=False, chew=False, blink_seed=0.0, **_):
        col, dark, belly = self.col, shade(self.col, -0.28), shade(self.col, 0.5)
        far = shade(col, -0.2)
        bob = abs(math.cos(phase)) * 5 if walking else 0
        br = math.sin(t * 1.8) * 3
        oy = -bob

        def P(x, y):
            return (x, y + oy)
        legs = [(-150, phase + math.pi * 0.5, far), (100, phase + math.pi * 1.5, far),
                (-100, phase + math.pi * 1.5, col), (150, phase + math.pi * 0.5, col)]
        for x, ph, cc in legs[:2]:
            _pillar_leg(pen, P(x, -200), ph, walking, 200, 64, cc)
        pen.taper(_wave(7, -210, -270 + oy, -390, 150, t, 30, speed=1.8, curve=-10), 112, 8, col, sh=0.22)
        sway = math.sin(t * 1.3) * 18
        neck = _wave(6, 160, -300 + oy, 170, -420, t * 0.55, 26, speed=2.0, lag=-0.5, curve=0)
        neck = [(x + sway * (i / 5) ** 1.5 - 40 * math.sin(i / 5 * math.pi) * 0.6, y) for i, (x, y) in enumerate(neck)]
        pen.taper(neck, 100, 50, col, sh=0.2)
        pen.shape([P(-232, -250), P(-150, -372 - br), P(20, -406 - br), P(170, -350), P(226, -270), P(160, -170),
                   P(-120, -160), P(-222, -190)], col, sh=0.25)
        pen.shape([P(-120, -175), P(150, -182), P(190, -240), P(100, -210), P(-60, -200)], belly, lw=0, alpha=0.8)
        for sx, sy, r in ((-90, -330, 20), (0, -362, 15), (80, -330, 13), (-160, -290, 12)):
            pen.ellipse(*P(sx, sy - br), r * 1.4, r, dark, lw=0, alpha=0.8)
        for x, ph, cc in legs[2:]:
            _pillar_leg(pen, P(x, -200), ph, walking, 200, 68, cc)
        hx, hy = neck[-1]
        hx, hy = hx + 16, hy - 26
        pen.ellipse(hx + 10, hy, 72, 44, col, sh=0.2)
        blink = ((t + blink_seed) % 4.1) < 0.12
        if blink:
            pen.line([(hx + 14, hy - 12), (hx + 34, hy - 12)], lw=5, smooth=False)
        else:
            pen.ellipse(hx + 24, hy - 12, 9, 11, INK, lw=0)
            pen.dot(hx + 26, hy - 16, 3, WHITE)
        o = abs(math.sin(t * 8)) * 6 if chew else 0
        pen.line([(hx + 40, hy + 14), (hx + 60, hy + 18 + o), (hx + 78, hy + 8)], lw=5)
        pen.ellipse(hx - 5, hy + 6, 10, 6, hexrgb("#FF9EB5"), lw=0)
        if chew:
            pen.taper([(hx + 76, hy + 10), (hx + 100, hy + 30 + o)], 12, 4, hexrgb("#43A047"), lw=3)


class Ptero:
    def __init__(self, color="#F4A259"):
        self.col = hexrgb(color)

    def draw(self, pen: Pen, t, phase=0.0, **_):
        col, wing, dark = self.col, hexrgb("#E07A3F"), shade(self.col, -0.35)
        f = math.sin(t * 7)
        g = math.sin(t * 7 - 0.6)  # la punta del ala va retrasada (más natural)
        pen.shape([(-10, -12), (-70, -60 - f * 50), (-170, -40 - g * 100), (-80, -10 - g * 30), (-30, 16)],
                  shade(wing, -0.25), lw=6, sh=0.15)
        pen.ellipse(0, f * 6, 78, 30, col, sh=0.25)
        pen.taper([(-70, f * 6), (-120, 8 + f * 4), (-150, 14)], 22, 4, col, lw=5)
        hy = f * 6
        pen.shape([(55, -22 + hy), (95, -40 + hy), (120, -26 + hy), (210, -10 + hy), (118, -6 + hy), (70, 10 + hy)],
                  col, sh=0.2)
        pen.shape([(90, -36 + hy), (40, -70 + hy), (70, -32 + hy)], dark, lw=5, smooth=False)
        pen.ellipse(100, -24 + hy, 8, 9, WHITE, lw=4)
        pen.dot(103, -24 + hy, 3.5)
        pen.shape([(-20, -10), (60, -70 - f * 55), (190, -50 - g * 120), (90, -14 - g * 35), (40, 16)], wing, lw=6,
                  sh=0.15)
        pen.line([(-10, -6), (60, -68 - f * 55), (186, -50 - g * 120)], lw=4, color=dark)  # hueso del ala
        pen.line([(-10, 26), (0, 46)], lw=6, smooth=False)
        pen.line([(14, 26), (24, 46)], lw=6, smooth=False)


class Mammoth:
    def __init__(self, color="#8B5A3C"):
        self.col = hexrgb(color)

    def draw(self, pen: Pen, t, phase=0.0, walking=False, blink_seed=0.0, **_):
        col, dark, fur = self.col, shade(self.col, -0.35), shade(self.col, -0.22)
        bob = abs(math.cos(phase)) * 5 if walking else 0
        br = math.sin(t * 2) * 3
        oy = -bob

        def P(x, y):
            return (x, y + oy)
        legs = [(-130, phase + math.pi * 0.5, dark), (90, phase + math.pi * 1.5, dark),
                (-100, phase + math.pi * 1.5, col), (130, phase + math.pi * 0.5, col)]
        for x, ph, cc in legs[:2]:
            _pillar_leg(pen, P(x, -190), ph, walking, 190, 70, cc, nails=False, fur=fur)
        pen.taper(_wave(4, -210, -300 + oy, -70, 110, t, 14), 26, 10, col, lw=5)
        body = [P(-232, -230), P(-202, -382 - br), P(-60, -444 - br), P(90, -434 - br), P(200, -362), P(222, -220),
                P(150, -150), P(-150, -150)]
        pen.shape(body, col, sh=0.25)
        for k in range(14):  # pelaje largo colgando
            x0 = -200 + k * 30
            sw = math.sin(t * 2 + k) * 4
            pen.line([P(x0, -200), P(x0 + 6 + sw, -158), P(x0 + 2 + sw, -136)], lw=4, color=fur)
        for k in range(8):
            x0 = -170 + k * 40
            yy = -400 + abs(k - 3.5) * 10 - br
            pen.line([P(x0, yy), P(x0 + 12, yy + 22)], lw=4, color=fur)
        for x, ph, cc in legs[2:]:
            _pillar_leg(pen, P(x, -200), ph, walking, 200, 74, cc, nails=False, fur=fur)
        hx, hy = P(230, -360)
        pen.ellipse(hx, hy, 105, 100, col, sh=0.22)
        pen.ellipse(hx - 70, hy + 10, 50, 70, dark, rot=0.2 + math.sin(t * 1.5) * 0.08)
        trunk = _wave(6, hx + 80, hy + 30, 10, 270, t, 30, speed=2.2, lag=0.5)
        trunk = [(x + 40 * math.sin(i / 5 * math.pi * 0.9), y) for i, (x, y) in enumerate(trunk)]
        pen.taper(trunk, 60, 20, col, sh=0.18)
        for k in range(5):
            x, y = trunk[k + 1]
            pen.line([(x - 18, y), (x + 14, y + 4)], lw=3, color=dark)
        tusk = (0.99, 0.96, 0.86)
        pen.taper([(hx + 60, hy + 70), (hx + 140, hy + 140), (hx + 220, hy + 110), (hx + 245, hy + 50)], 26, 8,
                  tusk, lw=5, sh=0.15)
        blink = ((t + blink_seed) % 3.9) < 0.12
        if blink:
            pen.line([(hx + 40, hy - 15), (hx + 60, hy - 15)], lw=5, smooth=False)
        else:
            pen.ellipse(hx + 50, hy - 15, 9, 11, INK, lw=0)
            pen.dot(hx + 52, hy - 19, 3, WHITE)
        pen.line([(hx + 30, hy - 40), (hx + 70, hy - 34)], lw=6, smooth=False)


class SaberCat:
    stripes, fangs, mane, dog = True, True, None, False

    def __init__(self, color="#E0A84A"):
        self.col = hexrgb(color)

    def _leg(self, pen, top, phase, walking, cc):
        s, c = (math.sin(phase), math.cos(phase)) if walking else (0.0, -1.0)
        lift = max(0.0, c) * 22
        knee = (top[0] + 14 + s * 16, top[1] + 75 - lift * 0.5)
        paw = (top[0] + s * 36, top[1] + 150 - lift)
        pen.taper([top, knee, paw], 44, 26, cc, sh=0.2)
        pen.ellipse(paw[0] + 10, paw[1] - 6, 26, 12, cc, lw=5)
        for d in (0, 12, 24):
            _claw(pen, (paw[0] + 10 + d, paw[1] + 2), 0.9, 10)

    def draw(self, pen: Pen, t, phase=0.0, walking=False, jaw=0.0, blink_seed=0.0, **_):
        col, dark = self.col, shade(self.col, -0.4)
        bob = abs(math.cos(phase)) * 8 if walking else 0
        br = math.sin(t * 2.5) * 2.5
        oy = -bob

        def P(x, y):
            return (x, y + oy)
        self._leg(pen, P(-110, -150), phase + math.pi, walking, dark)
        self._leg(pen, P(90, -150), phase, walking, dark)
        pen.taper(_wave(6, -150, -200 + oy, -150, -110, t, 26, speed=3), 30, 12, col, lw=6, sh=0.2)
        pen.shape([P(-172, -190), P(-120, -252 - br), P(60, -262 - br), P(140, -222), P(130, -140), P(-150, -140)],
                  col, sh=0.25)
        for k in range(4 if self.stripes else 0):
            x0 = -110 + k * 55
            pen.shape([P(x0, -252 - br), P(x0 + 14, -200), P(x0 + 26, -255 - br)], dark, lw=0, smooth=False)
        if self.mane:  # mechón de la cola
            tx, ty = P(-196, -96)
            pen.ellipse(tx, ty, 16, 22, hexrgb(self.mane), lw=4)
        self._leg(pen, P(-80, -160), phase, walking, col)
        self._leg(pen, P(110, -160), phase + math.pi, walking, col)
        hx, hy = P(170, -250 + math.sin(t * 1.7) * 4)
        if self.mane:  # melena del león
            mc = hexrgb(self.mane)
            pts = []
            for k in range(22):
                a = k / 22 * math.tau
                r = 112 if k % 2 else 88
                r += math.sin(t * 3 + k) * 4
                pts.append((hx - 14 + math.cos(a) * r, hy + 6 + math.sin(a) * r * 0.95))
            pen.shape(pts, mc, lw=5, smooth=True, sh=0.25)
        pen.ellipse(hx, hy, 70, 58, col, sh=0.2)
        if self.dog:  # oreja caída y lengua afuera
            ear = shade(col, -0.55) if sum(col) > 2.4 else dark
            pen.shape([(hx - 44, hy - 36), (hx - 14, hy - 56), (hx - 2, hy - 40), (hx - 36, hy + 22)], ear, lw=5)
            pen.shape([(hx + 40, hy + 30), (hx + 58, hy + 30), (hx + 54, hy + 58 + math.sin(t * 9) * 4), (hx + 44, hy + 56)],
                      hexrgb("#F06292"), lw=4)
            pen.ellipse(hx + 30, hy - 14, 10, 11, INK, lw=0)
            pen.dot(hx + 33, hy - 18, 3.5, WHITE)
            pen.ellipse(hx + 74, hy + 2, 12, 10, INK, lw=0)
            return
        pen.shape([(hx - 40, hy - 40), (hx - 30, hy - 80), (hx - 5, hy - 48)], col, lw=5, smooth=False)
        open_ = jaw * 26
        pen.shape([(hx + 10, hy + 20), (hx + 80, hy + 14), (hx + 70, hy + 34 + open_), (hx + 20, hy + 40 + open_)],
                  hexrgb("#8E1B2E") if jaw > 0.05 else col, lw=5, smooth=False)
        fl = 70 if self.fangs else 30 + open_ * 0.3
        for dx in (38, 60):
            pen.shape([(hx + dx - 6, hy + 16), (hx + dx + 2, hy + fl), (hx + dx + 8, hy + 16)], WHITE, lw=4,
                      smooth=False)
        blink = ((t + blink_seed) % 3.3) < 0.12
        if blink:
            pen.line([(hx + 16, hy - 16), (hx + 40, hy - 16)], lw=5, smooth=False)
        else:
            pen.ellipse(hx + 28, hy - 16, 12, 10, (1, 0.9, 0.3), lw=4)
            pen.ellipse(hx + 31, hy - 16, 3, 8, INK, lw=0)
        pen.line([(hx + 10, hy - 34), (hx + 46, hy - 26)], lw=7, smooth=False)
        pen.dot(hx + 70, hy - 2, 7)
        for k in (-1, 1):
            pen.line([(hx + 60, hy + 8), (hx + 96, hy + 4 + k * 10)], lw=2.5, color=dark)


class Lion(SaberCat):
    stripes, fangs, mane = False, False, "#A0522D"

    def __init__(self, color="#E2B355"):
        super().__init__(color)


class Dog(SaberCat):
    """Perro (collie blanco y negro, como Pickles): mismo cuerpo que el felino, cara de perro."""
    stripes, fangs, mane, dog = False, False, None, True

    def __init__(self, color="#F5F1E8"):
        super().__init__(color)


ANIMALS = {"dog": Dog, "trex": TRex, "longneck": LongNeck, "ptero": Ptero, "mammoth": Mammoth, "sabercat": SaberCat, "lion": Lion}
SHADOW_W = {"dog": 220, "stickman": 70, "trex": 300, "longneck": 340, "mammoth": 300, "sabercat": 220, "lion": 220, "ptero": 0}

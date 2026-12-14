"""Personajes animados dibujados por código: el stickman 'Palito' y animales prehistóricos.

Todos se dibujan en coordenadas locales: origen en el piso (entre los pies), mirando a la derecha (+x).
"""
import math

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

    def __init__(self, outfit="caveman", band="#E53935", color="#FFFFFF"):
        self.outfit = outfit
        self.band = hexrgb(band)
        self.color = hexrgb(color)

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
             look=0.0, blink_seed=0.0):
        c = pen.c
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
            pen.line([P[a], P[b], P[cc]], lw=limb_w, color=ink, smooth=False)

        # pierna y brazo de atrás
        stroke("hip", "bk", "bf")
        self._foot(pen, P["bk"], P["bf"])
        stroke("sh", "be", "bh")
        pen.dot(*P["bh"], 9.5)
        # torso
        pen.line([P["hip"], P["neck"]], lw=limb_w + 1, color=ink, smooth=False)
        if self.outfit == "caveman":
            self._loincloth(pen, P, t)
        # pierna de adelante
        stroke("hip", "fk", "ff")
        self._foot(pen, P["fk"], P["ff"])
        # cabeza
        hx, hy = P["head"]
        pen.circle(hx, hy, hr, self.color, lw=LW)
        self._band(pen, hx, hy, hr, t)
        self._face(pen, hx, hy, hr, expr, t, look, blink_seed)
        if sweat:
            ph = (t * 1.6) % 1
            pen.shape([(hx - hr * 0.9, hy - hr * 0.6 + ph * 40), (hx - hr * 1.02, hy - hr * 0.3 + ph * 40),
                       (hx - hr * 0.78, hy - hr * 0.3 + ph * 40)], (0.55, 0.82, 1.0), lw=3.5, alpha=1 - ph * 0.6)
        # brazo de adelante + objeto en la mano
        stroke("sh", "fe", "fh")
        if prop:
            draw_prop(pen, prop, P["fh"], P["fe"], t)
        pen.dot(*P["fh"], 9.5)
        return P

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


class TRex:
    def __init__(self, color="#57B847"):
        self.col = hexrgb(color)

    def draw(self, pen: Pen, t, phase=0.0, walking=False, jaw=0.0, head_up=0.0, angry=True, blink_seed=0.0):
        col, dark, belly = self.col, shade(self.col, -0.35), shade(self.col, 0.55)
        sw = math.sin(phase) if walking else 0
        bob = abs(math.cos(phase)) * 10 if walking else math.sin(t * 2.2) * 4
        tail_sway = math.sin(t * 2.4) * 18 + sw * 10
        oy = -bob

        def P(x, y):
            return (x, y + oy)

        # pierna lejana
        self._leg(pen, P(-30, -300), -sw * 24, dark)
        # cola
        pen.taper([P(-130, -330), P(-290, -345), P(-430, -315 + tail_sway * 0.6), P(-570, -258 + tail_sway * 1.5)],
                  118, 10, col)
        # cuerpo
        body = [P(-150, -350), P(-60, -392), P(60, -392), P(150, -372), P(200, -330), P(180, -270), P(110, -226),
                P(10, -206), P(-90, -226), P(-155, -275)]
        pen.shape(body, col)
        pen.shape([P(40, -232), P(140, -258), P(176, -300), P(120, -240), P(20, -214)], belly, lw=0)
        for sx, sy, r in ((-60, -360, 16), (0, -372, 12), (-110, -335, 11), (55, -366, 10)):
            pen.ellipse(*P(sx, sy), r * 1.5, r, dark, lw=0)
        self._leg(pen, P(-60, -290), sw * 24, col)
        # bracito
        pen.taper([P(140, -290), P(172, -262), P(190, -248)], 26, 14, col, lw=5)
        pen.line([P(190, -248), P(200, -240)], lw=5, smooth=False)
        # cabeza (gira hacia arriba al rugir)
        N = P(170, -385)
        a = -head_up
        def H(x, y):  # noqa: E306
            return _rot((N[0] + x, N[1] + y), a, N)
        hinge = (40, -20)
        jaw_a = jaw * 0.62
        def J(x, y):  # noqa: E306
            return _rot(H(x, y), jaw_a, H(*hinge))
        # interior de la boca
        if jaw > 0.05:
            pen.shape([H(40, -24), H(250, -40), J(230, -38), J(60, 10)], hexrgb("#8E1B2E"), lw=4, smooth=False)
            pen.ellipse(*J(150, -8), 50, 13, hexrgb("#FF7A9A"), lw=0, rot=a + jaw_a)
        # mandíbula inferior
        pen.shape([J(36, -22), J(232, -38), J(226, -6), J(150, 20), J(60, 26), J(20, 8)], col)
        for k in range(5):
            bx = 80 + k * 32
            pen.shape([J(bx, -26), J(bx + 10, -44), J(bx + 20, -27)], WHITE, lw=3, smooth=False)
        # cuello + cráneo
        pen.shape([H(-60, 70), H(-30, -40), H(10, -100), H(90, -124), H(190, -108), H(252, -78), H(258, -40),
                   H(150, -26), H(40, -16), H(0, 60)], col)
        for k in range(6):
            bx = 70 + k * 30
            pen.shape([H(bx, -28), H(bx + 10, -8 - jaw * 4), H(bx + 20, -28)], WHITE, lw=3, smooth=False)
        pen.dot(*H(226, -86), 5)
        # ojo y ceja
        ex, ey = H(122, -80)
        blink = ((t + blink_seed) % 3.7) < 0.12
        if blink:
            pen.line([(ex - 16, ey), (ex + 16, ey)], lw=5, smooth=False)
        else:
            pen.ellipse(ex, ey, 19, 17, (1, 0.93, 0.35), lw=5)
            pen.ellipse(ex + 5, ey + 1, 5, 12, INK, lw=0)
        if angry:
            pen.line([H(95, -112), H(150, -94)], lw=9, smooth=False)
        return N

    def _leg(self, pen, hip, a, col):
        k = _rot((hip[0] + 30, hip[1] + 150), math.radians(a), hip)
        ank = (k[0] - 32, k[1] + 120 + (min(0, math.sin(math.radians(a * 3))) * 0))
        lift = max(0, -a) * 1.1
        ank = (ank[0], min(ank[1] - lift, 0 + hip[1] + 300))
        pen.ellipse(hip[0] + 15, hip[1] + 55, 62, 92, col, rot=math.radians(a) * 0.8)
        pen.taper([k, ank], 50, 34, col)
        pen.shape([(ank[0] - 22, ank[1] - 12), (ank[0] + 62, ank[1] - 14), (ank[0] + 72, ank[1] + 2),
                   (ank[0] - 26, ank[1] + 4)], col, lw=6)
        for dx in (40, 60, 74):
            pen.shape([(ank[0] + dx - 6, ank[1] - 4), (ank[0] + dx + 10, ank[1] + 2), (ank[0] + dx - 4, ank[1] + 4)],
                      WHITE, lw=3, smooth=False)


class LongNeck:
    def __init__(self, color="#7C8CF0"):
        self.col = hexrgb(color)

    def draw(self, pen: Pen, t, phase=0.0, walking=False, chew=False, blink_seed=0.0, **_):
        col, dark, belly = self.col, shade(self.col, -0.3), shade(self.col, 0.5)
        sw = math.sin(phase) if walking else 0
        bob = abs(math.cos(phase)) * 6 if walking else math.sin(t * 1.8) * 3
        nsw = math.sin(t * 1.3) * 22

        def P(x, y):
            return (x, y - bob)

        for lx, s, cc in ((-140, -sw, dark), (110, sw, dark)):  # patas lejanas
            pen.shape([P(lx - 30 + s * 14, -170), P(lx + 30 + s * 14, -170), P(lx + 28 + s * 22, 0 + bob),
                       P(lx - 28 + s * 22, 0 + bob)], cc, smooth=False)
        pen.taper([P(-200, -270), P(-360, -240), P(-480, -170 + nsw * 0.5), P(-590, -110 + nsw)], 110, 8, col)
        pen.taper([P(160, -300), P(250, -420), P(310 + nsw * 0.5, -580), P(330 + nsw, -720)], 100, 52, col)
        pen.shape([P(-230, -250), P(-150, -370), P(20, -405), P(170, -350), P(225, -270), P(160, -170),
                   P(-120, -160), P(-220, -190)], col)
        pen.shape([P(-120, -175), P(150, -182), P(190, -240), P(100, -210), P(-60, -200)], belly, lw=0)
        for sx, sy, r in ((-90, -330, 20), (0, -360, 15), (80, -330, 13), (-160, -290, 12)):
            pen.ellipse(*P(sx, sy), r * 1.4, r, dark, lw=0)
        for lx, s in ((-100, sw), (150, -sw)):
            pen.shape([P(lx - 32 + s * 14, -200), P(lx + 32 + s * 14, -200), P(lx + 30 + s * 22, 0 + bob),
                       P(lx - 30 + s * 22, 0 + bob)], col, smooth=False)
            for d in (-18, 0, 18):
                pen.dot(*P(lx + s * 22 + d, -10 + bob), 5, WHITE)
        hx, hy = P(345 + nsw, -748)
        pen.ellipse(hx + 10, hy, 72, 44, col)
        blink = ((t + blink_seed) % 4.1) < 0.12
        if blink:
            pen.line([(hx + 14, hy - 12), (hx + 34, hy - 12)], lw=5, smooth=False)
        else:
            pen.ellipse(hx + 24, hy - 12, 9, 11, INK, lw=0)
            pen.dot(hx + 26, hy - 16, 3, WHITE)
        o = abs(math.sin(t * 8)) * 6 if chew else 0
        pen.line([(hx + 40, hy + 14), (hx + 60, hy + 18 + o), (hx + 78, hy + 8)], lw=5)
        pen.ellipse(hx - 5, hy + 6, 10, 6, hexrgb("#FF9EB5"), lw=0)


class Ptero:
    def __init__(self, color="#F4A259"):
        self.col = hexrgb(color)

    def draw(self, pen: Pen, t, phase=0.0, **_):
        col, wing, dark = self.col, shade(hexrgb("#E07A3F"), 0), shade(self.col, -0.35)
        f = math.sin(t * 9)
        # ala lejana
        pen.shape([(-10, -12), (-70, -60 - f * 50), (-170, -40 - f * 100), (-80, -10 - f * 30), (-30, 16)],
                  shade(wing, -0.25), lw=6)
        # cuerpo
        pen.ellipse(0, 0, 78, 30, col)
        pen.taper([(-70, 0), (-120, 8), (-150, 14)], 22, 4, col, lw=5)
        # cabeza con pico y cresta
        pen.shape([(55, -22), (95, -40), (120, -26), (210, -10), (118, -6), (70, 10)], col)
        pen.shape([(90, -36), (40, -70), (70, -32)], dark, lw=5, smooth=False)
        pen.ellipse(100, -24, 8, 9, WHITE, lw=4)
        pen.dot(103, -24, 3.5)
        # ala cercana
        pen.shape([(-20, -10), (60, -70 - f * 55), (190, -50 - f * 120), (90, -14 - f * 35), (40, 16)], wing, lw=6)
        pen.line([(-10, 26), (0, 46)], lw=6, smooth=False)
        pen.line([(14, 26), (24, 46)], lw=6, smooth=False)


class Mammoth:
    def __init__(self, color="#8B5A3C"):
        self.col = hexrgb(color)

    def draw(self, pen: Pen, t, phase=0.0, walking=False, blink_seed=0.0, **_):
        col, dark, fur = self.col, shade(self.col, -0.35), shade(self.col, -0.2)
        sw = math.sin(phase) if walking else 0
        bob = abs(math.cos(phase)) * 6 if walking else math.sin(t * 2) * 3
        trunk = math.sin(t * 2.6) * 25

        def P(x, y):
            return (x, y - bob)

        for lx, s in ((-130, -sw), (90, sw)):
            pen.shape([P(lx - 34 + s * 14, -180), P(lx + 34 + s * 14, -180), P(lx + 32 + s * 22, 0 + bob),
                       P(lx - 32 + s * 22, 0 + bob)], dark, smooth=False)
        pen.taper([P(-210, -300), P(-260, -250), P(-275, -200)], 26, 10, col, lw=5)
        body = [P(-230, -230), P(-200, -380), P(-60, -440), P(90, -430), P(200, -360), P(220, -220),
                P(150, -150), P(-150, -150)]
        pen.shape(body, col)
        for k in range(9):  # pelaje
            x0 = -190 + k * 42
            pen.line([P(x0, -170), P(x0 + 10, -150), P(x0 + 20, -172)], lw=4, color=fur, smooth=False)
        for k in range(6):
            x0 = -150 + k * 50
            pen.line([P(x0, -380 + abs(k - 2.5) * 12), P(x0 + 14, -360 + abs(k - 2.5) * 12)], lw=4, color=fur,
                     smooth=False)
        for lx, s in ((-100, sw), (130, -sw)):
            pen.shape([P(lx - 36 + s * 14, -200), P(lx + 36 + s * 14, -200), P(lx + 34 + s * 22, 0 + bob),
                       P(lx - 34 + s * 22, 0 + bob)], col, smooth=False)
        hx, hy = P(230, -360)
        pen.ellipse(hx, hy, 105, 100, col)
        pen.ellipse(hx - 70, hy + 10, 50, 70, dark, rot=0.2)
        pen.taper([(hx + 80, hy + 30), (hx + 120, hy + 140), (hx + 110 + trunk * 0.5, hy + 240),
                   (hx + 70 + trunk, hy + 290)], 60, 22, col)
        tusk = (0.99, 0.96, 0.86)
        pen.taper([(hx + 60, hy + 70), (hx + 140, hy + 140), (hx + 220, hy + 110), (hx + 245, hy + 50)], 26, 8,
                  tusk, lw=5)
        pen.ellipse(hx + 50, hy - 15, 9, 11, INK, lw=0)
        pen.dot(hx + 52, hy - 19, 3, WHITE)
        pen.line([(hx + 30, hy - 40), (hx + 70, hy - 34)], lw=6, smooth=False)


class SaberCat:
    def __init__(self, color="#E0A84A"):
        self.col = hexrgb(color)

    def draw(self, pen: Pen, t, phase=0.0, walking=False, jaw=0.0, blink_seed=0.0, **_):
        col, dark = self.col, shade(self.col, -0.4)
        sw = math.sin(phase) if walking else 0
        bob = abs(math.cos(phase)) * 8 if walking else math.sin(t * 2.5) * 3
        tail = math.sin(t * 3) * 20

        def P(x, y):
            return (x, y - bob)

        for lx, s in ((-110, -sw), (80, sw)):
            pen.taper([P(lx + s * 20, -150), P(lx + s * 30, -60), P(lx + s * 36, 0 + bob)], 40, 26, dark)
        pen.taper([P(-150, -200), P(-230, -250 + tail), P(-280, -300 + tail * 1.3)], 30, 12, col, lw=6)
        pen.shape([P(-170, -190), P(-120, -250), P(60, -260), P(140, -220), P(130, -140), P(-150, -140)], col)
        for k in range(4):
            x0 = -110 + k * 55
            pen.shape([P(x0, -252), P(x0 + 14, -200), P(x0 + 26, -255)], dark, lw=0, smooth=False)
        for lx, s in ((-80, sw), (110, -sw)):
            pen.taper([P(lx + s * 20, -160), P(lx + s * 30, -60), P(lx + s * 36, 0 + bob)], 44, 30, col)
        hx, hy = P(170, -250)
        pen.ellipse(hx, hy, 70, 58, col)
        pen.shape([(hx - 40, hy - 40), (hx - 30, hy - 80), (hx - 5, hy - 48)], col, lw=5, smooth=False)
        open_ = jaw * 26
        pen.shape([(hx + 10, hy + 20), (hx + 80, hy + 14), (hx + 70, hy + 34 + open_), (hx + 20, hy + 40 + open_)],
                  hexrgb("#8E1B2E") if jaw > 0.05 else col, lw=5, smooth=False)
        for dx in (38, 60):
            pen.shape([(hx + dx - 6, hy + 16), (hx + dx + 2, hy + 70), (hx + dx + 8, hy + 16)], WHITE, lw=4,
                      smooth=False)
        pen.ellipse(hx + 28, hy - 16, 12, 10, (1, 0.9, 0.3), lw=4)
        pen.ellipse(hx + 31, hy - 16, 3, 8, INK, lw=0)
        pen.line([(hx + 10, hy - 34), (hx + 46, hy - 26)], lw=7, smooth=False)
        pen.dot(hx + 70, hy - 2, 7)


ANIMALS = {"trex": TRex, "longneck": LongNeck, "ptero": Ptero, "mammoth": Mammoth, "sabercat": SaberCat}

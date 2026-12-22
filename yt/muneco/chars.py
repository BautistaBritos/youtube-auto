"""Muñecos estilo "paper doll": de frente, cuerpo de bloques, cabeza grande con los rasgos que hacen
reconocible a cada personaje (pelo, sombrero, bigote, capa, ropa). Todo dibujado por nosotros, en vectores.

Coordenadas locales: origen en el piso entre los pies, y hacia arriba negativo. Altura base ~1000 px.
Pose: ángulos en grados. Brazos: a1 = brazo del lado izquierdo de la pantalla, a2 = derecho.
  (hombro, codo): hombro 0 = colgando, positivo = hacia afuera/arriba; codo positivo sigue hacia afuera,
  negativo se dobla hacia adentro (manos en la cintura, brazos cruzados).
"""
from __future__ import annotations

import math

import cairo

INK = (0.11, 0.08, 0.06)
LW = 5.0


def hx(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def shade(c, k):
    """k>0 aclara, k<0 oscurece."""
    return tuple(min(1, max(0, x + (1 - x) * k if k > 0 else x * (1 + k))) for x in c)


def col(c):
    return hx(c) if isinstance(c, str) else c


# ---------------------------------------------------------------- primitivas
def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def paint(c, fill, lw=LW, grad=0.10, alpha=1.0, ink=INK):
    """Relleno plano con un degradé suave (luz arriba) + contorno oscuro."""
    fill = col(fill)
    if grad:
        x1, y1, x2, y2 = c.fill_extents()
        g = cairo.LinearGradient(0, y1, 0, y2)
        g.add_color_stop_rgba(0, *shade(fill, grad), alpha)
        g.add_color_stop_rgba(1, *shade(fill, -grad * 0.9), alpha)
        c.set_source(g)
    else:
        c.set_source_rgba(*fill, alpha)
    if lw:
        c.fill_preserve()
        c.set_source_rgba(*ink, alpha)
        c.set_line_width(lw)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.stroke()
    else:
        c.fill()


def poly(c, pts, close=True):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    if close:
        c.close_path()


def smooth(c, pts, close=True, k=0.22):
    """Curva suave que pasa por los puntos (Catmull-Rom simplificado)."""
    n = len(pts)
    c.move_to(*pts[0])
    rng = range(n) if close else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        if not close:
            p0 = pts[max(i - 1, 0)]
            p3 = pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k)
        c2 = (p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k)
        c.curve_to(*c1, *c2, *p2)
    if close:
        c.close_path()


def line(c, pts, w, color=INK, alpha=1.0):
    poly(c, pts, close=False)
    c.set_source_rgba(*col(color), alpha)
    c.set_line_width(w)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.stroke()


def capsule(c, p, ang, L, w, fill, r=None):
    """Bloque redondeado desde p en dirección ang (rad, 0 = hacia abajo). Devuelve el extremo."""
    c.save()
    c.translate(*p)
    c.rotate(-ang)
    rr(c, -w / 2, -w * 0.18, w, L + w * 0.36, r if r is not None else w * 0.32)
    c.restore()
    paint(c, fill, grad=0.08)
    return (p[0] + math.sin(ang) * L, p[1] + math.cos(ang) * L)


# ---------------------------------------------------------------- poses
POSES = {
    "idle": dict(a1=(10, -4), a2=(10, -4), l1=4, l2=4, lean=0, head=0),
    "hips": dict(a1=(42, -92), a2=(42, -92), l1=7, l2=7, lean=0, head=0),
    "point": dict(a1=(9, -4), a2=(86, 4), l1=4, l2=6, lean=-2, head=3),
    "cheer": dict(a1=(152, 14), a2=(152, 14), l1=8, l2=8, lean=0, head=-4),
    "cross": dict(a1=(16, -118), a2=(16, -118), l1=6, l2=6, lean=0, head=0),
    "fight": dict(a1=(38, -132), a2=(38, -132), l1=13, l2=13, lean=0, head=0),
    "punch": dict(a1=(36, -130), a2=(88, 0), l1=12, l2=10, lean=-4, head=4),
    "laugh": dict(a1=(118, 26), a2=(118, 26), l1=7, l2=7, lean=0, head=-9),
    "shrug": dict(a1=(38, 72), a2=(38, 72), l1=5, l2=5, lean=0, head=5),
    "think": dict(a1=(10, -4), a2=(22, -152), l1=4, l2=4, lean=0, head=6),
    "scared": dict(a1=(34, -150), a2=(34, -150), l1=10, l2=10, lean=0, head=-3),
    "hold": dict(a1=(10, -4), a2=(58, -66), l1=4, l2=5, lean=0, head=4),
    "power": dict(a1=(52, 30), a2=(52, 30), l1=14, l2=14, lean=0, head=-2),
    "sit": dict(a1=(22, -60), a2=(22, -60), l1=70, l2=70, lean=0, head=0),
}
for _k in list(POSES):  # versiones espejadas (señalar / pegar hacia la izquierda)
    p = POSES[_k]
    POSES[_k + "_l"] = {**p, "a1": p["a2"], "a2": p["a1"], "l1": p["l2"], "l2": p["l1"], "lean": -p["lean"], "head": -p["head"]}


def blend(p, q, u):
    out = {}
    for k in p:
        a, b = p[k], q.get(k, p[k])
        out[k] = tuple(x + (y - x) * u for x, y in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * u
    return out


# ---------------------------------------------------------------- personajes
# Diseños propios con los rasgos icónicos (caricatura hecha desde cero).
CHARS = {
    "luffy": dict(skin="#F3C9A0", hair="messy", hair_col="#16161A", hat="straw", scar="eye", top="vest_open", top_col="#D8322E",
                  chest="abs", scar_chest="x", sash="#F2C230", bottom="shorts", bottom_col="#3D6FB8", feet="sandals", mouth="grin", build=(0.92, 0.92)),
    "barbablanca": dict(skin="#EBC39B", hair="bandana", hair_col="#1E1E22", stache="crescent", stache_col="#F6F6F2", top="bare", chest="abs",
                        scars=True, cape="#C62F2A", cape_in="#F4EFE2", collar=True, epaulettes=True, sash="#3B3550", bottom="pants",
                        bottom_col="#EFE3BF", feet="boots", feet_col="#2A2622", mouth="flat", brows="heavy", build=(1.28, 1.34), age=True),
    "barbanegra": dict(skin="#D9A57A", hair="curly_long", hair_col="#141416", beard="full", beard_col="#141416", top="shirt_open",
                       top_col="#F1EBDD", chest="hairy", belly=True, cape="#1F1D2B", cape_in="#7A1F2A", collar=True, sash="#B23A3A",
                       bottom="pants", bottom_col="#3F7A3C", feet="boots", feet_col="#2A2622", mouth="gaps", build=(1.14, 1.3)),
    "ace": dict(skin="#F1C49A", hair="wavy", hair_col="#16161A", hat="cowboy", freckles=True, top="bare", chest="abs", beads=True,
                sash="#3B2A20", bottom="shorts", bottom_col="#2B2B2E", feet="boots", feet_col="#3A2A20", mouth="smile", build=(1.0, 0.95)),
    "zoro": dict(skin="#EBBE92", hair="short_spiky", hair_col="#3FA45B", scar="zoro", earrings=True, top="robe_open", top_col="#3B6B3A",
                 chest="abs", haramaki="#7FB33A", bottom="pants", bottom_col="#2B2B2E", feet="boots", feet_col="#2A2622", mouth="smirk",
                 swords=True, build=(1.02, 1.0)),
    "roger": dict(skin="#EDC29A", hair="curly_long", hair_col="#141416", stache="curl", stache_col="#141416", top="shirt_open",
                  top_col="#F2A0C4", chest="abs", cape="#C62F2A", cape_in="#E8B23A", collar=True, epaulettes=True, sash="#F2C230",
                  bottom="pants", bottom_col="#F0A62A", feet="boots", feet_col="#3A2A20", mouth="grin", build=(1.08, 1.05)),
    "goku": dict(skin="#F3C9A0", hair="spiky_up", hair_col="#16161A", top="gi", top_col="#F07A1A", under="#2A4FA8", sash="#2A4FA8",
                 bottom="pants", bottom_col="#F07A1A", feet="boots", feet_col="#2A4FA8", wrist="#2A4FA8", mouth="smile", chest="abs", build=(1.0, 1.0)),
    "vegeta": dict(skin="#F1C9A2", hair="spiky_up", hair_col="#16161A", top="gi", top_col="#2E4FB0", under="#F4F4F4", sash="#F4F4F4",
                   bottom="pants", bottom_col="#2E4FB0", feet="boots", feet_col="#F4F4F4", wrist="#F4F4F4", mouth="smirk", chest="abs",
                   brows="heavy", build=(0.92, 0.92)),
    "raditz": dict(skin="#EDC39A", hair="spiky_up", hair_col="#1C1A22", top="gi", top_col="#5A4636", under="#2B2B2E", sash="#2B2B2E",
                   bottom="pants", bottom_col="#2B2B2E", feet="boots", feet_col="#5A4636", wrist="#C62828", mouth="smirk", chest="abs",
                   brows="heavy", mane=True, build=(1.12, 1.08)),
    "naruto": dict(skin="#F3C9A0", hair="spiky_mid", hair_col="#F6C531", hat="headband", whiskers=True, top="gi", top_col="#F07A1A",
                   under="#1E1E22", sash="#1E1E22", bottom="pants", bottom_col="#F07A1A", feet="sandals", mouth="grin", chest="abs",
                   build=(0.95, 0.95)),
    "minato": dict(skin="#F1C49A", hair="spiky_up", hair_col="#F7DE6A", bangs=True, hat="headband", top="gi", top_col="#3E6B3A", under="#1E2A4A",
                   sash="#1E2A4A", cape="#F4F4F4", cape_in="#E8452E", collar=True, bottom="pants", bottom_col="#1E2A4A", feet="sandals",
                   mouth="smile", chest="abs", build=(1.05, 1.05)),
    "sasuke": dict(skin="#F1D2B4", hair="short_spiky", hair_col="#1C1F2E", hat="headband", top="robe_open", top_col="#F2F2F2",
                   chest="abs", sash="#6A3FA0", bottom="pants", bottom_col="#3A3F55", feet="sandals", mouth="flat",
                   build=(0.98, 1.0)),
    "host": dict(skin="#F3C9A0", hair="short_spiky", hair_col="#2A2440", top="hoodie", top_col="#FF3D6E", bottom="pants", bottom_col="#2B2E3A",
                 feet="shoes", feet_col="#F2F2F2", mouth="smile", build=(0.95, 0.95)),
    "marine": dict(skin="#EBC39B", hair="short", hair_col="#3A2A20", top="suit", top_col="#F4F4F4", bottom="pants", bottom_col="#2E3B57",
                   feet="shoes", feet_col="#1E1E22", mouth="flat", cape="#F4F4F4", cape_in="#2E3B57", build=(1.0, 1.0)),
}


class Muneco:
    def __init__(self, key, **over):
        self.k = key
        self.d = {**CHARS.get(key, CHARS["host"]), **over}
        d = self.d
        self.skin = col(d["skin"])
        self.H, self.Wf = d.get("build", (1.0, 1.0))
        # medidas
        self.leg = 400 * self.H
        self.leg_w = 82 * self.Wf
        self.hip = 46 * self.Wf
        self.torso = 330 * self.H
        self.sh_w = 270 * self.Wf
        self.waist = 196 * self.Wf * (1.18 if d.get("belly") else 1)
        self.up, self.fore, self.arm_w = 168 * self.H, 158 * self.H, 64 * self.Wf
        self.head_w, self.head_h = 172 * min(self.Wf, 1.12), 186 * min(self.H, 1.1)

    # -------------------------------------------------------------- dibujo
    def draw(self, c, pose, expr=None, t=0.0, look=0.0, blink=False, talk=0.0):
        d = self.d
        breath = math.sin(t * 2.4) * 0.008
        hip_y = -self.leg
        top_y = hip_y - self.torso * (1 + breath)
        lean = math.radians(pose.get("lean", 0))
        c.save()
        # capa (atrás de todo)
        if d.get("cape"):
            self._cape(c, top_y, hip_y)
        if d.get("mane"):  # melena larga en puntas hasta la cintura, detrás del cuerpo
            w, h = self.head_w, self.head_h
            y0 = top_y - 4 - h - 26 + h * 0.4
            pts = [(-w * 0.5, y0)]
            n, step = 8, (hip_y - y0) / 8
            for i in range(n + 1):
                pts.append((-max(w * 0.62, self.sh_w * 0.5 * min(1, i / 2) + 26) - 16 * (i % 2), y0 + i * step))
            pts += [(-w * 0.3, hip_y + 30), (0, hip_y + 10), (w * 0.3, hip_y + 30)]
            for i in range(n, -1, -1):
                pts.append((max(w * 0.62, self.sh_w * 0.5 * min(1, i / 2) + 26) + 16 * (i % 2), y0 + i * step))
            pts.append((w * 0.5, y0))
            poly(c, pts)
            paint(c, d.get("hair_col"), lw=4.5, grad=0.15)
        # piernas
        for side, a in ((-1, pose.get("l1", 4)), (1, pose.get("l2", 4))):
            self._leg(c, side, a, hip_y)
        # torso (rota levemente desde la cadera)
        c.save()
        c.translate(0, hip_y)
        c.rotate(lean)
        c.translate(0, -hip_y)
        self._torso(c, top_y, hip_y)
        # brazos
        sh_y = top_y + 34 * self.H
        for side, (a, e) in ((-1, pose["a1"]), (1, pose["a2"])):
            self._arm(c, side, a, e, sh_y)
        if d.get("epaulettes"):
            for side in (-1, 1):
                self._epaulette(c, side * (self.sh_w / 2 - 6), top_y + 8)
        # cabeza
        c.save()
        c.translate(0, top_y - 4)
        c.rotate(math.radians(pose.get("head", 0)))
        self._head(c, expr or d.get("mouth", "smile"), t, look, blink, talk)
        c.restore()
        c.restore()
        c.restore()

    def head_point(self, pose):
        """Centro de la cara en coordenadas locales (para encuadrar primeros planos)."""
        return (0, -self.leg - self.torso - self.head_h * 0.55)

    # ---- partes
    def _cape(self, c, top_y, hip_y):
        d = self.d
        w0, w1 = self.sh_w * 0.62, self.sh_w * 0.98
        bot = -70
        poly(c, [(-w0, top_y + 10), (w0, top_y + 10), (w1, bot), (-w1, bot)])
        paint(c, d["cape"], grad=0.12)
        if d.get("cape_in"):  # forro que se ve en los bordes
            for s in (-1, 1):
                poly(c, [(s * w0, top_y + 12), (s * (w0 - 26), top_y + 40), (s * (w1 - 40), bot), (s * w1, bot)])
                paint(c, d["cape_in"], lw=3.5, grad=0.06)

    def _leg(self, c, side, ang, hip_y):
        d = self.d
        a = math.radians(ang) * side
        p = (side * self.hip, hip_y)
        bc = d.get("bottom_col", "#333344")
        L = self.leg - 40
        if d.get("bottom") == "shorts":
            knee = capsule(c, p, a, L * 0.55, self.leg_w * 1.08, bc, r=10)
            end = capsule(c, (knee[0], knee[1] - 6), a, L * 0.47, self.leg_w * 0.62, self.skin)
            # puño del short
            c.save()
            c.translate(*knee)
            c.rotate(-a)
            rr(c, -self.leg_w * 0.58, -16, self.leg_w * 1.16, 24, 8)
            c.restore()
            paint(c, shade(col(bc), -0.12), lw=4)
        else:
            end = capsule(c, p, a, L, self.leg_w * (1.12 if d.get("bottom") == "pants" else 1), bc, r=12)
            if d.get("wrist"):
                pass
        self._foot(c, end, side)

    def _foot(self, c, p, side):
        d = self.d
        kind = d.get("feet", "shoes")
        x, y = p[0], -2
        w = 96 * self.Wf
        if kind == "sandals":
            rr(c, x - w * 0.42 + side * 10, y - 34, w * 0.84, 34, 14)
            paint(c, self.skin)
            line(c, [(x - 26 + side * 10, y - 30), (x + 26 + side * 10, y - 30)], 7, "#8A5A2B")
            return
        fc = d.get("feet_col", "#2A2622")
        h = 74 if kind == "boots" else 40
        rr(c, x - w / 2 + side * 14, y - h, w, h, 16)
        paint(c, fc, grad=0.18)

    def _torso(self, c, top_y, hip_y):
        d = self.d
        sw, ww = self.sh_w / 2, self.waist / 2
        shape = [(-sw, top_y + 26), (-sw + 30, top_y), (sw - 30, top_y), (sw, top_y + 26), (ww + 6, hip_y + 10), (-ww - 6, hip_y + 10)]
        top = d.get("top", "bare")
        base = self.skin if top in ("bare", "vest_open", "shirt_open", "robe_open") else col(d.get("top_col", "#888888"))
        if d.get("belly"):
            smooth(c, [(-sw, top_y + 26), (-sw + 30, top_y), (sw - 30, top_y), (sw, top_y + 26), (ww + 30, hip_y - 90),
                       (ww + 4, hip_y + 10), (-ww - 4, hip_y + 10), (-ww - 30, hip_y - 90)], k=0.16)
        else:
            poly(c, shape)
        paint(c, base, grad=0.12)
        cx = 0
        if top in ("bare", "vest_open", "shirt_open", "robe_open"):
            self._chest(c, top_y, hip_y)
        if top == "gi":  # cuello en V con la remera de abajo
            poly(c, [(-60, top_y + 2), (60, top_y + 2), (0, top_y + 120)])
            paint(c, d.get("under", "#2A4FA8"), lw=4)
            line(c, [(-20, top_y + 60), (0, top_y + 120)], 4)
        if top == "hoodie":
            line(c, [(-40, top_y + 30), (-34, top_y + 110)], 6, shade(base, -0.35))
            line(c, [(40, top_y + 30), (34, top_y + 110)], 6, shade(base, -0.35))
            rr(c, -70, hip_y - 120, 140, 70, 18)
            paint(c, shade(base, -0.1), lw=4)
        if top == "suit":
            poly(c, [(-50, top_y + 2), (50, top_y + 2), (0, top_y + 150)])
            paint(c, "#F4F4F4", lw=4)
            poly(c, [(-10, top_y + 30), (10, top_y + 30), (14, top_y + 120), (0, top_y + 140), (-14, top_y + 120)])
            paint(c, "#2E3B57", lw=3)
        if top in ("vest_open", "shirt_open", "robe_open"):  # dos paneles abiertos
            tc = d.get("top_col", "#D8322E")
            gap = 58 if top == "vest_open" else 44
            for s in (-1, 1):
                pts = [(s * (sw - 2), top_y + 26), (s * (sw - 32), top_y), (s * gap * 0.6, top_y), (s * gap, hip_y + 8), (s * (ww + 6), hip_y + 10)]
                poly(c, pts)
                paint(c, tc, grad=0.10)
                if top == "shirt_open":  # solapa
                    poly(c, [(s * gap * 0.6, top_y), (s * (gap + 50), top_y + 70), (s * (gap + 6), top_y + 120)])
                    paint(c, shade(col(tc), -0.12), lw=3.5)
        if d.get("haramaki"):
            rr(c, -ww - 8, hip_y - 110, (ww + 8) * 2, 100, 16)
            paint(c, d["haramaki"], grad=0.1)
            for k in range(3):
                line(c, [(-ww, hip_y - 86 + k * 28), (ww, hip_y - 86 + k * 28)], 3, shade(col(d["haramaki"]), -0.3), 0.6)
        if d.get("sash"):
            rr(c, -ww - 10, hip_y - 30, (ww + 10) * 2, 52, 12)
            paint(c, d["sash"], grad=0.12)
            poly(c, [(ww - 40, hip_y + 10), (ww - 4, hip_y + 10), (ww + 6, hip_y + 150), (ww - 34, hip_y + 140)])
            paint(c, shade(col(d["sash"]), -0.08), lw=4)
        if d.get("beads"):
            for k in range(13):
                a = math.radians(200 + k * 11.5)
                pass
            for k in range(11):
                u = k / 10
                x = -70 + 140 * u
                y = top_y + 20 + 60 * math.sin(math.pi * u)
                c.arc(x, y, 13, 0, 2 * math.pi)
                paint(c, "#D8322E", lw=3)
        if d.get("swords"):
            for k, cc in enumerate(("#F4F4F4", "#1E1E22", "#C62F2A")):
                x = -ww - 30 - k * 16
                line(c, [(x, hip_y - 40), (x - 40, hip_y + 150)], 14, cc)
                line(c, [(x, hip_y - 40), (x - 40, hip_y + 150)], 3, INK, 0.5)
                line(c, [(x + 8, hip_y - 80), (x, hip_y - 40)], 18, "#2A2622")
        if d.get("collar"):
            for s in (-1, 1):
                poly(c, [(s * 70, top_y + 6), (s * (sw - 10), top_y - 30), (s * (sw + 8), top_y + 30), (s * (sw - 20), top_y + 40)])
                paint(c, d.get("cape_in") if d.get("cape") == "#1F1D2B" else "#F4EFE2", grad=0.06, lw=4)

    def _chest(self, c, top_y, hip_y):
        d = self.d
        sk = shade(self.skin, -0.22)
        sw = self.sh_w / 2
        if d.get("chest") in ("abs", "hairy"):
            # pectorales
            for s in (-1, 1):
                c.move_to(s * 12, top_y + 110 * self.H)
                c.curve_to(s * 40, top_y + 130 * self.H, s * (sw - 50), top_y + 128 * self.H, s * (sw - 40), top_y + 96 * self.H)
                c.set_source_rgba(*sk, 0.9)
                c.set_line_width(4)
                c.stroke()
            if d.get("chest") == "abs" and not d.get("belly"):
                for row in range(3):
                    y = top_y + (160 + row * 48) * self.H
                    for s in (-1, 1):
                        rr(c, s * 6 if s > 0 else -40, y, 34, 38, 12)
                        c.set_source_rgba(*sk, 0.55)
                        c.set_line_width(3.2)
                        c.stroke()
                line(c, [(0, top_y + 125 * self.H), (0, hip_y - 30)], 3, sk, 0.6)
            if d.get("chest") == "hairy":
                for k in range(16):
                    x = math.sin(k * 7.1) * 60
                    y = top_y + 120 + (k * 37) % 200
                    line(c, [(x, y), (x + 6, y + 10)], 3, "#2A1E18", 0.7)
        if d.get("scars"):  # cicatrices cruzadas en el pecho (viejo capitán)
            for (x0, y0, x1, y1) in ((-90, 70, -30, 150), (-70, 60, -110, 130), (30, 90, 90, 180)):
                line(c, [(x0, top_y + y0), (x1, top_y + y1)], 4, shade(self.skin, -0.32), 0.85)
        if d.get("scar_chest") == "x":
            line(c, [(-60, top_y + 70), (40, top_y + 160)], 7, shade(self.skin, -0.3), 0.9)
            line(c, [(50, top_y + 70), (-50, top_y + 160)], 7, shade(self.skin, -0.3), 0.9)
        if d.get("belly"):
            c.arc(0, hip_y - 70, 8, 0, 2 * math.pi)
            c.set_source_rgba(*sk, 0.8)
            c.fill()

    def _arm(self, c, side, a_deg, e_deg, sh_y):
        d = self.d
        a = math.radians(a_deg) * side
        e = math.radians(e_deg) * side
        p = (side * (self.sh_w / 2 - self.arm_w * 0.36), sh_y)
        sleeve = d.get("top") in ("gi", "hoodie", "suit", "shirt_open", "robe_open")
        long_sleeve = d.get("top") in ("hoodie", "suit")
        upc = col(d.get("top_col")) if sleeve else self.skin
        if d.get("top") == "gi":
            upc = col(d.get("under", "#2A4FA8"))
        elbow = capsule(c, p, a, self.up, self.arm_w * (1.12 if sleeve else 1), upc)
        hand = capsule(c, elbow, a + e, self.fore, self.arm_w * (1.05 if long_sleeve else 0.94),
                       col(d.get("top_col")) if long_sleeve else self.skin)
        if d.get("wrist"):
            c.save()
            c.translate(*hand)
            c.rotate(-(a + e))
            rr(c, -self.arm_w * 0.56, -46, self.arm_w * 1.12, 40, 10)
            c.restore()
            paint(c, d["wrist"], lw=4)
        # mano (puño redondeado)
        c.save()
        c.translate(*hand)
        c.rotate(-(a + e))
        rr(c, -34 * self.Wf, -6, 68 * self.Wf, 64, 24)
        c.restore()
        paint(c, self.skin, grad=0.08)

    def _epaulette(self, c, x, y):
        rr(c, x - 52, y - 20, 104, 42, 16)
        paint(c, "#E8B23A", lw=4, grad=0.2)
        for k in range(7):
            line(c, [(x - 44 + k * 14.5, y + 20), (x - 44 + k * 14.5, y + 46)], 6, "#E8B23A")

    # ---- cabeza
    def _head(self, c, mouth, t, look, blink, talk):
        d = self.d
        w, h = self.head_w, self.head_h
        top = -h - 26
        # cuello
        rr(c, -w * 0.2, -40, w * 0.4, 60, 10)
        paint(c, shade(self.skin, -0.08), lw=4)
        # pelo de atrás (largo / rulos)
        if d.get("hair") in ("curly_long",):
            self._hair_back(c, top, w, h)
        # orejas
        for s in (-1, 1):
            c.arc(s * w / 2, top + h * 0.56, 20, 0, 2 * math.pi)
            paint(c, self.skin, lw=4)
        # cara
        smooth(c, [(-w / 2, top + 30), (-w * 0.36, top), (w * 0.36, top), (w / 2, top + 30), (w / 2, top + h * 0.7),
                   (w * 0.26, top + h), (-w * 0.26, top + h), (-w / 2, top + h * 0.7)], k=0.14)
        paint(c, self.skin, grad=0.08)
        # sombra suave del lado derecho (volumen)
        c.save()
        smooth(c, [(-w / 2, top + 30), (-w * 0.36, top), (w * 0.36, top), (w / 2, top + 30), (w / 2, top + h * 0.7),
                   (w * 0.26, top + h), (-w * 0.26, top + h), (-w / 2, top + h * 0.7)], k=0.14)
        c.clip()
        c.rectangle(w * 0.3, top, w * 0.4, h)
        c.set_source_rgba(*shade(self.skin, -0.3), 0.18)
        c.fill()
        c.restore()
        lx = look * w * 0.08
        if d.get("beard") == "full":
            self._beard(c, top, w, h)
        self._face(c, top, w, h, mouth, lx, blink, talk, t)
        if d.get("stache"):
            self._stache(c, top, w, h, lx)
        self._hair(c, top, w, h)
        if d.get("hat"):
            self._hat(c, top, w, h)
        if d.get("earrings"):
            for k in range(3):
                c.arc(-w / 2 - 4, top + h * 0.6 + k * 16, 6, 0, 2 * math.pi)
                paint(c, "#F2C230", lw=2.5)

    def _face(self, c, top, w, h, mouth, lx, blink, talk, t):
        d = self.d
        ey = top + h * 0.5
        brows = d.get("brows", "")
        angry = mouth in ("angry", "flat") or brows == "heavy"
        shock = mouth == "o"
        happy = mouth in ("grin", "laugh", "gaps", "smile")
        for s in (-1, 1):
            ex = s * w * 0.2 + lx
            if d.get("scar") == "zoro" and s == -1:  # ojo cerrado con cicatriz
                line(c, [(ex - 16, ey), (ex + 16, ey)], 5)
                line(c, [(ex + 2, ey - 48), (ex - 4, ey + 40)], 5, "#7A2A22")
            elif blink or mouth == "laugh":
                c.move_to(ex - 17, ey + 4)
                c.curve_to(ex - 8, ey - 12, ex + 8, ey - 12, ex + 17, ey + 4)
                c.set_source_rgb(*INK)
                c.set_line_width(5.5)
                c.stroke()
            else:
                ew, eh = (17, 19) if shock else (16, 15)
                c.save()
                c.translate(ex, ey)
                c.scale(1, eh / ew)
                c.arc(0, 0, ew, 0, 2 * math.pi)
                c.restore()
                paint(c, "#FFFFFF", lw=4, grad=0)
                c.arc(ex + lx * 0.4 + s * 1, ey + 1, 8.5 if not shock else 6.5, 0, 2 * math.pi)
                c.set_source_rgb(*INK)
                c.fill()
                c.arc(ex + lx * 0.4 + s * 1 + 3, ey - 3, 2.6, 0, 2 * math.pi)
                c.set_source_rgb(1, 1, 1)
                c.fill()
            # ceja
            bw = 8 if brows == "heavy" else 6.5
            if angry:  # punta de adentro (hacia la nariz) más baja = ceño fruncido
                line(c, [(ex - s * 20, ey - 20), (ex + s * 22, ey - 38)], bw)
            elif shock:
                line(c, [(ex - 20, ey - 40), (ex + 20, ey - 42)], bw)
            else:
                line(c, [(ex - 20, ey - 32), (ex, ey - 37), (ex + 20, ey - 33)], bw)
        # nariz
        line(c, [(lx * 1.2 + 2, ey + 14), (lx * 1.2 - 6, ey + 40), (lx * 1.2 + 6, ey + 42)], 4, shade(self.skin, -0.4))
        if d.get("freckles"):
            for s in (-1, 1):
                for k in range(3):
                    c.arc(s * w * 0.22 + (k - 1) * 9 + lx, ey + 30 + (k % 2) * 6, 2.6, 0, 2 * math.pi)
                    c.set_source_rgba(0.55, 0.3, 0.2, 0.8)
                    c.fill()
        if d.get("whiskers"):  # tres marcas finas en cada mejilla
            for sgn in (-1, 1):
                for k in range(3):
                    x0 = sgn * w * 0.2 + lx
                    line(c, [(x0, ey + 26 + k * 11), (x0 + sgn * w * 0.2, ey + 22 + k * 13)], 3.2, shade(self.skin, -0.55))
        if d.get("scar") == "eye":  # cicatriz con puntos bajo el ojo
            sx = -w * 0.2 + lx
            line(c, [(sx - 14, ey + 30), (sx + 14, ey + 30)], 3.5)
            for k in (-8, 0, 8):
                line(c, [(sx + k, ey + 24), (sx + k, ey + 36)], 3)
        # boca
        mx, my = lx, top + h * 0.8
        o = 1 + 0.25 * talk
        if mouth in ("grin", "laugh", "gaps"):
            mw = w * (0.34 if mouth != "laugh" else 0.3)
            c.move_to(mx - mw, my - 10)
            c.curve_to(mx - mw * 0.6, my + 34 * o, mx + mw * 0.6, my + 34 * o, mx + mw, my - 10)
            c.close_path()
            paint(c, "#5A1E1E", lw=4.5, grad=0)
            # dientes de arriba
            c.save()
            c.move_to(mx - mw, my - 10)
            c.curve_to(mx - mw * 0.6, my + 34 * o, mx + mw * 0.6, my + 34 * o, mx + mw, my - 10)
            c.close_path()
            c.clip()
            c.rectangle(mx - mw, my - 12, mw * 2, 16)
            c.set_source_rgb(1, 1, 1)
            c.fill()
            if mouth == "gaps":  # sonrisa con dientes que faltan
                for gx in (-0.35, 0.1, 0.5):
                    c.rectangle(mx + gx * mw, my - 12, 12, 16)
                    c.set_source_rgb(*shade(hx("#5A1E1E"), -0.2))
                    c.fill()
            c.restore()
        elif mouth == "o":
            c.save()
            c.translate(mx, my + 6)
            c.scale(1, 1.3)
            c.arc(0, 0, 14, 0, 2 * math.pi)
            c.restore()
            paint(c, "#5A1E1E", lw=4, grad=0)
        elif mouth == "angry":
            rr(c, mx - 34, my - 8, 68, 22, 6)
            paint(c, "#FFFFFF", lw=4, grad=0)
            line(c, [(mx - 30, my + 3), (mx + 30, my + 3)], 2.5)
        elif mouth == "smirk":
            line(c, [(mx - 26, my + 2), (mx + 4, my + 6), (mx + 28, my - 6)], 5)
        elif mouth == "flat":
            line(c, [(mx - 26, my + 2), (mx + 26, my + 2)], 5.5)
        elif mouth == "sad":
            c.move_to(mx - 24, my + 10)
            c.curve_to(mx - 8, my - 6, mx + 8, my - 6, mx + 24, my + 10)
            c.set_source_rgb(*INK)
            c.set_line_width(5)
            c.stroke()
        else:  # smile
            c.move_to(mx - 30, my - 2)
            c.curve_to(mx - 12, my + 18 * o, mx + 12, my + 18 * o, mx + 30, my - 2)
            c.set_source_rgb(*INK)
            c.set_line_width(5.5)
            c.stroke()
        if d.get("age"):  # arrugas
            for s in (-1, 1):
                line(c, [(s * w * 0.32 + lx, ey + 2), (s * w * 0.38 + lx, ey + 10)], 3, shade(self.skin, -0.35))
            line(c, [(-26, top + h * 0.2), (26, top + h * 0.2)], 3, shade(self.skin, -0.3), 0.6)

    def _stache(self, c, top, w, h, lx):
        d = self.d
        cc = d.get("stache_col", "#F6F6F2")
        my = top + h * 0.68
        if d["stache"] == "crescent":  # gran bigote en media luna hacia arriba
            for s in (-1, 1):
                pts = [(lx + s * 2, my + 6), (lx + s * w * 0.3, my + 30), (lx + s * w * 0.7, my - 4),
                       (lx + s * w * 1.0, my - 150), (lx + s * w * 0.62, my - 52), (lx + s * w * 0.3, my - 22), (lx + s * 2, my - 22)]
                smooth(c, pts, k=0.16)
                paint(c, cc, lw=4.5, grad=0.06)
        else:  # rulo (capitán pirata clásico)
            for s in (-1, 1):
                pts = [(lx + s * 2, my - 12), (lx + s * w * 0.3, my - 16), (lx + s * w * 0.46, my + 6), (lx + s * w * 0.5, my - 22),
                       (lx + s * w * 0.56, my + 10), (lx + s * w * 0.3, my + 14), (lx + s * 2, my + 4)]
                smooth(c, pts, k=0.18)
                paint(c, cc, lw=4, grad=0.06)

    def _beard(self, c, top, w, h):
        cc = self.d.get("beard_col", "#141416")
        pts = [(-w / 2 - 2, top + h * 0.45), (-w / 2 + 6, top + h * 0.95), (-w * 0.3, top + h * 1.22), (-w * 0.12, top + h * 1.12),
               (0, top + h * 1.3), (w * 0.12, top + h * 1.12), (w * 0.3, top + h * 1.22), (w / 2 - 6, top + h * 0.95),
               (w / 2 + 2, top + h * 0.45), (w * 0.34, top + h * 0.72), (0, top + h * 0.68), (-w * 0.34, top + h * 0.72)]
        poly(c, pts)
        paint(c, cc, lw=4.5, grad=0.08)

    def _hair_back(self, c, top, w, h):
        cc = self.d.get("hair_col")
        pts = []
        n = 14
        for i in range(n + 1):
            a = math.radians(160 + i * (220 / n))
            r = w * (0.72 + 0.08 * (i % 2))
            pts.append((math.cos(a) * r, top + h * 0.5 + math.sin(a) * r * 0.95 + (60 if 0 < math.sin(a) else 0)))
        pts += [(w * 0.7, top + h * 1.2), (-w * 0.7, top + h * 1.2)]
        smooth(c, pts, k=0.12)
        paint(c, cc, lw=4.5, grad=0.15)

    def _hair(self, c, top, w, h):
        d = self.d
        st, cc = d.get("hair"), d.get("hair_col", "#16161A")
        if not st or st == "bald":
            return
        if st == "bandana":
            smooth(c, [(-w / 2 - 6, top + h * 0.3), (-w * 0.4, top - 26), (w * 0.4, top - 26), (w / 2 + 6, top + h * 0.3),
                       (w * 0.3, top + h * 0.24), (-w * 0.3, top + h * 0.24)], k=0.12)
            paint(c, cc, grad=0.2)
            return
        if st == "messy":  # flequillo desordenado en puntas hacia abajo
            pts = [(-w / 2 - 10, top + h * 0.5), (-w / 2 - 18, top + 10), (-w * 0.3, top - 30), (w * 0.3, top - 30), (w / 2 + 18, top + 10),
                   (w / 2 + 10, top + h * 0.5), (w * 0.42, top + h * 0.28), (w * 0.3, top + h * 0.4), (w * 0.2, top + h * 0.22),
                   (w * 0.05, top + h * 0.38), (-w * 0.08, top + h * 0.2), (-w * 0.22, top + h * 0.36), (-w * 0.32, top + h * 0.2),
                   (-w * 0.44, top + h * 0.34)]
            poly(c, pts)
            paint(c, cc, grad=0.18)
            return
        if st == "wavy":
            pts = [(-w / 2 - 14, top + h * 0.62), (-w / 2 - 20, top + 10), (-w * 0.2, top - 36), (w * 0.3, top - 30), (w / 2 + 20, top + 14),
                   (w / 2 + 14, top + h * 0.62), (w * 0.4, top + h * 0.3), (w * 0.15, top + h * 0.36), (0, top + h * 0.18),
                   (-w * 0.18, top + h * 0.34), (-w * 0.4, top + h * 0.3)]
            smooth(c, pts, k=0.12)
            paint(c, cc, grad=0.18)
            return
        if st == "curly_long":  # rulos grandes enmarcando la cara
            for i in range(9):
                a = math.radians(190 + i * 20)
                c.arc(math.cos(a) * w * 0.52, top + h * 0.42 + math.sin(a) * h * 0.5, w * 0.17, 0, 2 * math.pi)
                paint(c, cc, lw=4, grad=0.2)
            smooth(c, [(-w * 0.45, top + h * 0.3), (-w * 0.2, top - 6), (w * 0.2, top - 6), (w * 0.45, top + h * 0.3), (0, top + h * 0.16)], k=0.15)
            paint(c, cc, grad=0.2)
            return
        if d.get("bangs"):  # dos mechones largos que enmarcan la cara (hasta la mandíbula)
            for sg in (-1, 1):
                smooth(c, [(sg * w * 0.3, top + h * 0.1), (sg * w * 0.56, top + h * 0.3), (sg * w * 0.6, top + h * 0.72),
                           (sg * w * 0.5, top + h * 0.86), (sg * w * 0.46, top + h * 0.5), (sg * w * 0.32, top + h * 0.3)], k=0.15)
                paint(c, cc, lw=4, grad=0.2)
        if st in ("short_spiky", "spiky_up", "short", "spiky_mid"):
            tall = {"short_spiky": 0.42, "spiky_up": 1.25, "short": 0.18, "spiky_mid": 0.72}[st]
            n = 7 if st != "spiky_up" else 6
            pts = [(-w / 2 - 4, top + h * 0.42)]
            for i in range(n * 2 + 1):
                a = math.radians(190 + i * (160 / (n * 2)))
                if i % 2:
                    mid = 1 - abs(i / (n * 2) - 0.5) * 1.4
                    r = w * 0.52 + w * tall * (0.5 + 0.5 * mid)
                else:
                    r = w * 0.56
                pts.append((math.cos(a) * r, top + h * 0.45 + math.sin(a) * r * 0.95))
            pts += [(w / 2 + 4, top + h * 0.42), (w * 0.32, top + h * 0.22), (w * 0.1, top + h * 0.3), (-w * 0.1, top + h * 0.2),
                    (-w * 0.3, top + h * 0.3)]
            poly(c, pts)
            paint(c, cc, grad=0.2)

    def _hat(self, c, top, w, h):
        d = self.d
        if d["hat"] == "headband":
            by = top + h * 0.13
            for sgn in (-1, 1):  # puntas de la tela atrás
                smooth(c, [(sgn * w * 0.5, by + 4), (sgn * w * 0.78, by + 30), (sgn * w * 0.7, by + 50), (sgn * w * 0.48, by + 30)], k=0.2)
                paint(c, d.get("band_col", "#22305A"), lw=4, grad=0.15)
            rr(c, -w * 0.53, by, w * 1.06, 40, 10)
            paint(c, d.get("band_col", "#22305A"), lw=4.5, grad=0.15)
            rr(c, -w * 0.25, by - 4, w * 0.5, 48, 8)
            paint(c, "#C9CED6", lw=4.5, grad=0.35)
            for k in (-1, 1):
                c.arc(k * w * 0.19, by + 20, 3.5, 0, 2 * math.pi)
                c.set_source_rgba(0.35, 0.37, 0.42, 1)
                c.fill()
            return
        if d["hat"] == "straw":
            by = top + h * 0.12
            # copa
            smooth(c, [(-w * 0.5, by), (-w * 0.46, by - 96), (-w * 0.2, by - 130), (w * 0.2, by - 130), (w * 0.46, by - 96), (w * 0.5, by)], k=0.15)
            paint(c, "#F2D16B", grad=0.12)
            rr(c, -w * 0.5, by - 38, w, 36, 6)
            paint(c, "#C62828", lw=4, grad=0.1)
            # ala
            c.save()
            c.translate(0, by + 4)
            c.scale(1, 0.22)
            c.arc(0, 0, w * 0.98, 0, 2 * math.pi)
            c.restore()
            paint(c, "#F2D16B", grad=0.12)
            for k in range(-5, 6):  # tejido de paja
                line(c, [(k * w * 0.16, by - 4), (k * w * 0.18, by + 12)], 2.2, "#B8962E", 0.7)
        elif d["hat"] == "cowboy":
            by = top + h * 0.14
            smooth(c, [(-w * 0.46, by), (-w * 0.42, by - 110), (-w * 0.1, by - 124), (0, by - 100), (w * 0.1, by - 124),
                       (w * 0.42, by - 110), (w * 0.46, by)], k=0.12)
            paint(c, "#F08A24", grad=0.14)
            for k in range(9):  # cordón de cuentas
                c.arc(-w * 0.42 + k * w * 0.105, by - 22, 9, 0, 2 * math.pi)
                paint(c, "#D8322E", lw=3)
            smooth(c, [(-w * 1.0, by - 40), (-w * 0.6, by + 14), (w * 0.6, by + 14), (w * 1.0, by - 40), (w * 0.6, by - 6), (-w * 0.6, by - 6)], k=0.15)
            paint(c, "#F08A24", grad=0.14)

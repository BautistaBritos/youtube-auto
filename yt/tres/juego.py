"""Música y efectos de las historias de bloques: juguetones, suaves y propios (todo sintetizado, sin muestras ajenas).

`musica_juego` acompaña el ánimo de cada toma (lo calcula sonido.mjs mirando caras y poses) sobre un mismo pulso:
- alegre: marimba, ukelele y bajo punteado · fiesta: lo mismo con bombo, palmas y silbido · accion: corridas de punteos
- misterio: pasos en puntas de pie · susto: temblor suave y bajo que camina · triste: cajita de música lenta · tierno: cajita y colchón cálido
El tempo se ajusta para que entren compases enteros y las colas del final caen sobre el principio: al repetirse el Short, la música sigue sin cortarse.
La tonalidad, los acordes y la melodía salen de los tiempos de corte, así que cada video suena distinto y siempre igual a sí mismo.
"""
import zlib

import numpy as np

SR = 48000
T = lambda s: np.arange(int(s * SR)) / SR
H = lambda m: 440 * 2 ** ((m - 69) / 12)
ESC = (0, 2, 4, 5, 7, 9, 11)


def _env(s, a, d, r=.02):
    t = T(s)
    return np.minimum(1, t / a) * np.exp(-np.maximum(0, t - a) / d) * np.minimum(1, (s - t) / r)


def _ruido(s, lo, hi, semilla=3):
    n = int(s * SR)
    f = np.fft.rfftfreq(n, 1 / SR)
    x = np.fft.irfft(np.fft.rfft(np.random.default_rng(semilla).standard_normal(n)) / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), n)
    return x / (np.abs(x).max() + 1e-9)


def _suave(x, hi):
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(np.fft.rfft(x) / (1 + (f / hi) ** 4), len(x))


def _barrido(f, s):
    """Seno cuya frecuencia sigue la función f(u), u de 0 a 1."""
    return np.sin(2 * np.pi * np.cumsum(f(T(s) / s)) / SR)


# ---------- instrumentos ----------
def marimba(m):
    f, s = H(m), .7
    t = T(s)
    return (np.sin(2 * np.pi * f * t) * _env(s, .003, .2) + .22 * np.sin(2 * np.pi * 3.93 * f * t) * _env(s, .002, .04) + .05 * _ruido(s, 300, 1800) * _env(s, .001, .008))


def cajita(m):
    f, s = H(m), 1.7
    t = T(s)
    return np.sin(2 * np.pi * f * t) * _env(s, .003, .5) + .16 * np.sin(2 * np.pi * 3 * f * t) * _env(s, .002, .18) + .05 * np.sin(2 * np.pi * 5.4 * f * t) * _env(s, .002, .06)


def cuerda(m, s=.7, brillo=.5):
    """Cuerda pulsada (ukelele): un golpe de ruido que da vueltas y se va apagando."""
    f = H(m)
    k = int(SR / f)
    p = _suave(np.random.default_rng(int(m) + 40).uniform(-1, 1, k), 2200 + 2500 * brillo)
    p -= p.mean()
    vueltas = [p]
    for _ in range(int(s * SR / k) + 2):
        p = (.5 * p + .25 * np.roll(p, 1) + .25 * np.roll(p, -1)) * .994
        vueltas.append(p)
    x = np.concatenate(vueltas)
    x = np.interp(T(s) * SR * (f * k / SR), np.arange(len(x)), x)  # corrige la afinación de la vuelta entera
    return x / (np.abs(x).max() + 1e-9) * _env(s, .002, .28, .05)


def bajo(m, s=.5):
    t, f = T(s), H(m)
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-t / .09) + .25 * np.sin(6 * np.pi * f * t) * np.exp(-t / .05)) * _env(s, .006, .16)


def colchon(ms, s, br=900):
    t = T(s)
    y = sum(np.sin(2 * np.pi * H(m) * (1 + d) * t + i) + .3 * np.sin(4 * np.pi * H(m) * (1 - d) * t) for i, m in enumerate(ms) for d in (-.0018, .0018))
    return _suave(y, br) / len(ms) / 2 * np.minimum(1, t / .25) * np.minimum(1, (s - t) / .35)


def temblor(ms, s):
    t = T(s)
    y = sum(((t * H(m) * (1 + d)) % 1 - .5) for m in ms for d in (-.003, .003))
    return _suave(y, 1100) / len(ms) * (.62 + .38 * np.sin(2 * np.pi * 11 * t)) * np.minimum(1, t / .12) * np.minimum(1, (s - t) / .15)


def silbido(m, s):
    t = T(s)
    fase = 2 * np.pi * np.cumsum(H(m) * (1 + .006 * np.sin(2 * np.pi * 5.6 * t) * np.minimum(1, t / .15) - .05 * np.exp(-t / .018))) / SR
    return (np.sin(fase) + .05 * np.sin(2 * fase)) * np.minimum(1, t / .025) * np.minimum(1, (s - t) / .06)


GOLPE = {"bombo": lambda: _barrido(lambda u: 52 + 75 * np.exp(-u * 14), .3) * _env(.3, .003, .08),
         "palma": lambda: sum(np.pad(_ruido(.12, 900, 2600, 5 + i) * _env(.12, .001, .022), (int(d * SR), 0))[:int(.12 * SR)] * g for i, (d, g) in enumerate(((0, .6), (.011, 1), (.021, .5)))),
         "chasquido": lambda: _ruido(.06, 1500, 3800, 9) * _env(.06, .001, .012) + .4 * _barrido(lambda u: 1900 - 500 * u, .06) * _env(.06, .001, .009),
         "maraca": lambda: _ruido(.07, 5000, 10500, 11) * _env(.07, .012, .014),
         "madera": lambda: np.sin(2 * np.pi * 980 * T(.08)) * _env(.08, .001, .014)}

# ---------- partitura ----------
# acordes por compás: grado de la escala (0 = tónica, 5 = relativo menor); "M" = dominante del menor, con la sensible
ACORDES = {"alegre": ((0, 3, 0, 4), (0, 5, 3, 4), (0, 4, 5, 3), (3, 0, 4, 0)), "fiesta": ((0, 3, 4, 0), (0, 4, 3, 4)), "accion": ((5, 3, 0, 4), (5, 4, 3, 4)),
           "misterio": ((5, 5, 1, "M"), (5, 3, 5, "M")), "susto": ((5, 5, 3, "M"), (5, 1, 5, "M")), "triste": ((5, 3, 0, 4), (3, 0, 1, 4)), "tierno": ((0, 2, 3, 3), (3, 4, 0, 5))}
# melodías de un compás: (corchea, escalón sobre la raíz del acorde)
MOTIVO = (((0, 4), (2, 2), (3, 4), (5, 7), (6, 4)), ((0, 2), (1, 4), (3, 2), (4, 0), (6, 2)), ((0, 7), (3, 4), (4, 5), (5, 4), (6, 2)), ((0, 4), (1, 4), (2, 4), (4, 7), (6, 4)),
          ((0, 0), (2, 2), (4, 4), (5, 2), (7, 4)), ((1, 4), (2, 7), (4, 4), (5, 2), (6, 0)))
CIERRE = (((0, 4), (2, 2), (4, 0)), ((0, 2), (1, 4), (2, 7), (4, 4)))


def semilla(cortes):
    return zlib.crc32(" ".join(f"{c:.3f}" for c in cortes).encode())


def tonalidad(cortes):
    """Semitonos desde do: entre la bemol y fa, para que la melodía no se vaya ni muy grave ni muy aguda."""
    return semilla(cortes) % 10 - 4


def musica_juego(dur, cortes, animos):
    n, azar, K = int(dur * SR), np.random.default_rng(semilla(cortes)), 60 + tonalidad(cortes)
    x = np.zeros((n, 2))
    compases = max(2, round(dur / (240 / 114)))
    b = dur / compases / 4  # un tiempo; entran compases enteros (queda entre 100 y 128 por minuto salvo en videos de menos de 10 s)
    total = compases * 4
    prog = {a: v[azar.integers(len(v))] for a, v in ACORDES.items()}
    mot = azar.permutation(len(MOTIVO))[:3]
    frase = (MOTIVO[mot[0]], MOTIVO[mot[1]], MOTIVO[mot[0]], CIERRE[azar.integers(2)])
    frase2 = (MOTIVO[mot[2]], MOTIVO[mot[1]], MOTIVO[mot[2]], CIERRE[azar.integers(2)])
    cache = {}

    def pon(t, clave, hacer, g=1., pan=0.):
        """Suma una nota en el segundo t. Lo que se pasa del final sigue en el principio: el video se repite sin corte."""
        s = cache.get(clave)
        if s is None:
            s = cache[clave] = hacer()
        i = int(t * SR) % n
        s = s[:n]
        L = np.stack([s * g * (1 - max(0, pan)), s * g * (1 + min(0, pan))], 1)
        k = min(len(s), n - i)
        x[i:i + k] += L[:k]
        if k < len(s):
            x[:len(s) - k] += L[k:]
    golpe = lambda t, f, g, pan=0.: pon(t, f, GOLPE[f], g, pan)
    nota = lambda g: K + ESC[g % 7] + 12 * (g // 7)

    def acorde(g):
        return [K + 4, K + 8, K + 11] if g == "M" else [nota(g), nota(g + 2), nota(g + 4)]

    def paso_de(g, d):
        """Escalón d contado desde la raíz del acorde, dentro de la escala."""
        return K + 4 + (0, 1, 4, 5, 7, 8, 10)[d % 7] + 12 * (d // 7) if g == "M" else nota(g + d)
    # ánimo de cada tiempo: cambia en el tiempo más cercano al corte
    an = [animos[0]] * total
    for c, a in zip(cortes, animos):
        an[min(total, round(c / b)):] = [a] * (total - min(total, round(c / b)))
    junto = lambda ms: [m - 12 if m > K + 9 else m for m in ms]  # acordes apretados, en el medio
    for k in range(total):
        t, a, q, comp = k * b, an[k], k % 4, k // 4
        g = 4 if k >= total - 4 and total > 8 and a in ("alegre", "fiesta", "tierno") else prog[a][comp % 4]  # el último compás queda abierto y pide volver al principio
        ac, raiz = junto(acorde(g)), acorde(g)[0]
        rb = raiz - 24 if raiz - 24 >= 36 else raiz - 12
        nuevo = k > 0 and an[k - 1] != a
        entra = k == 0 or nuevo or q == 0
        if nuevo:  # marca de cambio: tres notitas que suben, o dos pasos graves
            if a in ("alegre", "fiesta", "tierno"):
                for i, m in enumerate(acorde(g)):
                    pon(t - b / 2 + i * b / 6, ("c", m + 12), lambda m=m: cajita(m + 12), .16, .25)
            elif a in ("misterio", "susto"):
                pon(t, ("b", rb), lambda: bajo(rb), .5)
        mel = (frase, frase2)[comp // 4 % 2][comp % 4]
        suena = [(c, d) for c, d in mel if c // 2 == q]
        if a in ("alegre", "fiesta"):
            F = a == "fiesta"
            if q in (0, 2):
                pon(t, ("b", rb + (7 if q else 0)), lambda m=rb + (7 if q else 0): bajo(m), .62)
            for h in ((.5,) if not F else (.5, .75) if q % 2 else (.5,)):
                for i, m in enumerate(ac):
                    pon(t + h * b + i * .008, ("u", m), lambda m=m: cuerda(m), .17, -.3)
            for c, d in suena:
                m = paso_de(g, d) + (0 if K < 62 else -12)
                pon(t + (c % 2) * b / 2, ("m", m), lambda m=m: marimba(m), .34, .2)
                if F:
                    pon(t + (c % 2) * b / 2, ("s", m + 12), lambda m=m: silbido(m + 12, b * .45), .09, -.15)
            for h in (0, .5):
                golpe(t + h * b, "maraca", .07 if h else .04, .35)
            if q % 2:
                golpe(t, "palma" if F else "chasquido", .2 if F else .1, -.2)
            if F or q == 0:
                golpe(t, "bombo", .5 if F else .34)
        elif a == "accion":
            for h in (0, .5):
                pon(t + h * b, ("bc", rb + (12 if h else 0)), lambda m=rb + (12 if h else 0): bajo(m, .3), .26)
            for i in range(4):
                m = (ac + [ac[1]])[(i + q) % 4] + 12
                pon(t + i * b / 4, ("um", m), lambda m=m: cuerda(m, .5), .3 if i % 2 else .42, -.25 + .5 * (i % 2))
                golpe(t + i * b / 4, "maraca", .035 if i % 2 else .06, .35)
            golpe(t, "palma" if q % 2 else "bombo", .14 if q % 2 else .34)
            if q == 0:
                pon(t, ("m", raiz + 12), lambda: marimba(raiz + 12), .25, .2)
        elif a == "misterio":
            if q in (0, 2):
                pon(t, ("bc", rb + (7 if q else 0)), lambda m=rb + (7 if q else 0): bajo(m, .3), .36)
            for c, d in (((1, 0), (3, 2), (5, 4), (6, 3)), ((1, 4), (3, 2), (5, 0)))[comp % 2]:
                if c // 2 == q:
                    m = paso_de(g, d)
                    pon(t + (c % 2) * b / 2, ("uc", m), lambda m=m: cuerda(m, .35, .1), .55, -.2)
            if q % 2:
                golpe(t, "madera", .05, .3)
            if q == 3 and comp % 2:
                pon(t + b / 2, ("c", ac[2] + 24), lambda: cajita(ac[2] + 24), .06, .4)
        elif a == "susto":
            if entra:
                lar = (4 - q) * b
                for j in range(k + 1, k + 4 - q):  # el temblor termina donde cambia el ánimo
                    if an[j % total] != a:
                        lar = (j - k) * b
                        break
                pon(t, ("t", rb + 12, tuple(ac), round(lar, 4)), lambda: temblor([ac[0], ac[1], ac[2]], lar + .1), .5)
            d = (0, acorde(g)[1] - raiz, 7, acorde(g)[1] - raiz)[q]
            pon(t, ("bc", rb + d), lambda: bajo(rb + d, .3), .28)
            pon(t + b / 2, ("uc", ac[q % 3] + 12), lambda m=ac[q % 3] + 12: cuerda(m, .35, .1), .45, .25)
            if q == 0:
                golpe(t, "bombo", .28)
        else:  # triste y tierno
            if entra:
                lar = (4 - q) * b
                for j in range(k + 1, k + 4 - q):
                    if an[j % total] != a:
                        lar = (j - k) * b
                        break
                pon(t, ("p", tuple(ac), rb, round(lar, 4)), lambda: colchon([rb + 12] + ac, lar + .35), .34)
            if a == "tierno":
                for h in (0, .5):
                    m = ac[(0, 1, 2, 1)[(2 * q + int(2 * h)) % 4]] + 12
                    pon(t + h * b, ("c", m), lambda m=m: cajita(m), .17 if h else .22, .3 * (-1) ** q)
                if q == 0:
                    pon(t, ("bl", rb), lambda: bajo(rb, .8), .35)
            elif q % 2 == 0 or comp % 2:
                m = (ac[2], ac[1], ac[0], ac[1])[q] + 12
                pon(t, ("c", m), lambda m=m: cajita(m), .26, .2 * (-1) ** q)
    # sala chica, también en círculo
    r = sum(np.roll(x[:, ::-1], int(d * SR), 0) * g for d, g in ((.029, .17), (.043, .14), (.071, .1), (.127, .06)))
    x = x + r
    x = x / (np.sqrt((x ** 2).mean()) + 1e-9) * .15  # mismo volumen medio en todos los videos
    return np.tanh(x * 1.1) / 1.1


# ---------- efectos del movimiento (r = velocidad: más de 1, más agudo y corto) ----------
def _pasito():
    return _barrido(lambda u: 210 - 90 * u, .07) * _env(.07, .002, .016) + .35 * _ruido(.07, 350, 1700, 21) * _env(.07, .001, .012)


def _pisada():
    return _barrido(lambda u: 78 + 110 * np.exp(-u * 7), .2) * _env(.2, .003, .05) + .32 * _ruido(.2, 220, 1100, 22) * _env(.2, .002, .03)


def _brinco():
    s = .34  # resorte de dibujito, redondo: sube y tiembla un poco al final
    return _barrido(lambda u: 250 * 2 ** (1.15 * u ** .6) * (1 + .05 * np.sin(2 * np.pi * 15 * s * u) * u), s) * _env(s, .008, .12, .06)


def _silbido_baja():
    s = .6
    f = lambda u: 1250 * 2 ** (-1.35 * u) * (1 + .012 * np.sin(2 * np.pi * 9 * s * u))
    return _barrido(f, s) * np.minimum(1, T(s) / .05) * (1 - .5 * T(s) / s) * np.minimum(1, (s - T(s)) / .09)


def _globo():
    return _barrido(lambda u: 380 + 520 * u ** 1.6, .1) * _env(.1, .006, .035, .03)


def _aparece():
    return _barrido(lambda u: 260 + 700 * u ** 2, .13) * _env(.13, .01, .045, .03) + .12 * _ruido(.13, 1500, 5000, 23) * _env(.13, .002, .02)


def _plin():
    return cajita(84) + .8 * np.pad(cajita(91), (int(.07 * SR), 0))[:int(1.7 * SR)]


def _clic():
    k = _barrido(lambda u: 1500 - 700 * u, .03) * _env(.03, .001, .006, .005) + .5 * _ruido(.03, 1200, 4000, 24) * _env(.03, .0008, .004, .005)
    return np.concatenate([k, np.zeros(int(.055 * SR)), .7 * k])


FX = {"pasito": _pasito, "pisada": _pisada, "brinco": _brinco, "silbido_baja": _silbido_baja, "globo": _globo, "aparece": _aparece, "plin": _plin, "clic": _clic,
      "tictac": lambda: marimba(84)[:int(.2 * SR)] * np.linspace(1, 0, int(.2 * SR))}
PESO = {"golpe_grave": .55, "latido": .45, "toque": .6, "burbuja": .7, "bocina": .4, "crujido": .7, "aplauso": .7, "rugido": .6}  # lo grave y lo que dura, escrito a mano: más blando, en los silencios quedaba muy adelante
AFINADOS = {"plin", "tictac"}  # notas: se pasan a la tonalidad de la música


# ---------- aire libre ----------
def _bichitos(s, hacer, cada, sem):
    az, x, t = np.random.default_rng(sem), np.zeros(int(s * SR)), .2
    while t < s - .1:
        k = hacer(az)
        i = int(t * SR)
        k = k[:len(x) - i]
        x[i:i + len(k)] += k
        t += cada * (.5 + az.random())
    return x / (np.abs(x).max() + 1e-9)


def pajaritos(s):
    def canto(az):
        f0, g = 2500 + 1300 * az.random(), .35 + .65 * az.random()
        una = _barrido(lambda u: f0 * (1 + .22 * np.sin(np.pi * u)), .085) * np.hanning(int(.085 * SR))
        return np.concatenate([np.concatenate([una * (1 - .2 * j), np.zeros(int(.05 * SR))]) for j in range(2 + int(az.random() * 3))]) * g
    return _bichitos(s, canto, 1.5, 31)


def grillos(s):
    def cri(az):
        t = T(.34)
        return np.sin(2 * np.pi * 3900 * t) * np.maximum(0, np.sin(2 * np.pi * 9 * t)) ** 2 * (.6 + .4 * az.random())
    return _bichitos(s, cri, .75, 32)


AMB = {"pajaritos": pajaritos, "grillos": grillos}

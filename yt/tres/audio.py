"""Sonido del motor 3D: ajusta silencios de la voz, sintetiza ambiente/efectos/música y mezcla todo.

python -m yt.tres.audio voz base.mp3 base.json salida      -> salida.wav + salida.json (sin silencios muertos)
python -m yt.tres.audio mezcla voz.wav info.json video.mp4 final.mp4
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

from . import juego

SR = 48000
SFX = Path(__file__).resolve().parents[2] / "assets/sfx"


def leer(p, ch=1):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"], capture_output=True, check=True)
    a = np.frombuffer(r.stdout, np.float32)
    return a.reshape(-1, ch) if ch > 1 else a


def escribir(p, a):
    a = np.asarray(a, np.float32)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2" if a.ndim > 1 else "1", "-i", "-", str(p)], input=a.tobytes(), check=True)


def boca_voz(a, hz=50):
    """Mueve la boca con la voz real: por cada 1/50 s, cuánto se abre (energía de la zona de las vocales) y qué forma toma (100 = ancha, «e/i»; 0 = redonda, «o/u»)."""
    n, h = 2048, SR // hz
    x = np.pad(np.asarray(a, np.float64), n // 2)
    f, v = np.fft.rfftfreq(n, 1 / SR), np.hanning(n)
    P = np.array([np.abs(np.fft.rfft(x[i * h:i * h + n] * v)) ** 2 for i in range(len(a) // h)])
    banda = lambda lo, hi: P[:, (f >= lo) & (f < hi)].sum(1)
    e = np.sqrt(banda(250, 1300))
    e = np.minimum(1, e / (np.percentile(e, 92) + 1e-9)) ** .7
    piso = np.array([e[max(0, i - 7):i + 8].min() for i in range(len(e))])  # marca el cierre entre sílabas aunque la voz no llegue al silencio
    ab = np.convolve(np.clip(e - .45 * piso, 0, 1) / (1 - .45 * piso), [.25, .5, .25], "same")
    r = np.log10((banda(1600, 3200) + 1e-9) / (banda(250, 900) + 1e-9))
    voc = r[e > .35] if (e > .35).any() else r
    fo = np.clip(.5 + (r - np.median(voc)) / (4 * voc.std() + 1e-9), 0, 1) * np.minimum(1, e * 3) + .5 * (1 - np.minimum(1, e * 3))
    fo = np.convolve(np.pad(fo, 2, mode="edge"), np.ones(5) / 5, "valid")
    return {"hz": hz, "abre": [int(round(q * 100)) for q in ab], "forma": [int(round(q * 100)) for q in fo]}


def ajustar_voz(mp3, js, sal, pausa=.26, entre=.3):
    """Recorta los silencios largos entre frases (las voces dejan ~0,8 s) y corre los tiempos de las palabras."""
    a, d = leer(mp3), json.loads(Path(js).read_text(encoding="utf-8"))
    fin_linea = {ln[-1][0] for ln in d["lineas"]}
    w, cortes = d["palabras"], []
    if w[0][0] > .06:
        cortes.append((0, w[0][0] - .06))
    for p, q in zip(w, w[1:]):
        mx = entre if p[0] in fin_linea else pausa
        if q[0] - p[1] > mx + .04:
            ini = p[1] + mx * .62
            cortes.append((ini, q[0] - mx * .38))
    out, pos, f = [], 0, int(.012 * SR)
    for i, z in cortes + [(w[-1][1] + .16, len(a) / SR)]:
        s = a[int(pos * SR):int(i * SR)].copy()
        if len(s) > 2 * f:
            s[:f] *= np.linspace(0, 1, f)
            s[-f:] *= np.linspace(1, 0, f)
        out.append(s)
        pos = z
    mover = lambda t: round(t - sum(min(max(t - i, 0), z - i) for i, z in cortes), 3)
    fx = lambda ws: [[mover(x[0]), mover(x[1]), x[2]] for x in ws]
    out = np.concatenate(out)
    escribir(sal + ".wav", out)
    Path(sal + ".json").write_text(json.dumps({"palabras": fx(w), "lineas": [fx(x) for x in d["lineas"]], "boca": boca_voz(out)}, ensure_ascii=False), encoding="utf-8")


rng = np.random.default_rng(7)
T = lambda s: np.arange(int(s * SR)) / SR


def ruido(s, lo, hi, forma=1.):
    n = int(s * SR)
    f = np.fft.rfftfreq(n, 1 / SR)
    m = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4) / np.maximum(f, 40) ** (forma * .5)
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * m, n)
    return x / (np.abs(x).max() + 1e-9)


def paso(x, lo, hi):
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(np.fft.rfft(x) / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))


def env(s, a, d):
    t = T(s)
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)


def lento(s, vel):
    n = int(s * vel) + 3
    return np.interp(T(s) * vel, np.arange(n), rng.random(n))


def gente(s):
    """Murmullo de estadio: muchas 'voces' de ruido con formantes que suben y bajan."""
    x = sum(ruido(s, lo, lo * 1.7, .4) * (.35 + .65 * lento(s, v)) * g for lo, v, g in ((260, 1.1, 1), (430, 1.7, .9), (700, 2.3, .8), (1150, 3.1, .5), (1900, 4, .25)))
    return x / np.abs(x).max()


def tono(f, s, arm=(1, .5, .25), det=0.):
    t = T(s)
    return sum(a * np.sin(2 * np.pi * f * (k + 1) * t * (1 + det) + k) for k, a in enumerate(arm))


def archivo(n):
    return lambda: leer(SFX / f"{n}.wav").astype(np.float64)


def _grave():
    t = T(1.1)
    return np.sin(2 * np.pi * (38 * t + 60 * (1 - np.exp(-t * 14)) / 14)) * env(1.1, .003, .3) + .5 * ruido(1.1, 60, 900) * env(1.1, .001, .05)


def _patada():
    t = T(.35)
    return np.sin(2 * np.pi * (75 * t + 190 * (1 - np.exp(-t * 40)) / 40)) * env(.35, .001, .07) + .7 * ruido(.35, 700, 4500) * env(.35, .001, .018)


def _toque():
    return .8 * _patada()[:int(.16 * SR)] * np.linspace(1, 0, int(.16 * SR))


def _zas(s=.42, lo=500):
    n = ruido(s, lo, 5200, .2)
    return n * np.exp(-((T(s) - s * .5) / (s * .17)) ** 2)


def _subida(s):
    t = T(s)
    e = (t / s) ** 2.6
    f = 160 * 2 ** (2.4 * (t / s) ** 1.6)
    return (.55 * ruido(s, 500, 9000, .2) + .3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * e


def _ohh():
    return gente(1.7) * env(1.7, .22, .5)


def _rugido():
    x = gente(6) + .6 * ruido(6, 900, 4200, .3) * (.6 + .4 * lento(6, 7))
    return x * env(6, .16, 2.6)


def _latido():
    x = np.zeros(int(1.5 * SR))
    for t0, g in ((0, 1), (.2, .7), (.78, 1), (.98, .7)):
        i, k = int(t0 * SR), T(.25)
        x[i:i + len(k)] += g * np.sin(2 * np.pi * (46 * k + 1.2 * (1 - np.exp(-k * 30)))) * env(.25, .006, .07)
    return x


def _red():
    return ruido(.7, 1800, 8500, .1) * env(.7, .03, .13) * (.6 + .4 * lento(.7, 40))


def _barrida():
    return ruido(.75, 300, 3600, .5) * env(.75, .05, .2) * (.6 + .4 * lento(.75, 45))


def _tachado():
    return _zas(.16, 1800) * .7 + np.pad(_patada() * .45, (0, 0))[:int(.16 * SR)]


def _brillo():
    return sum(np.pad(tono(f, 1.3, (1, .2)) * env(1.3, .002, .4), (int(i * .055 * SR), 0))[:int(1.3 * SR)] for i, f in enumerate((1047, 1319, 1568, 2093))) * .3


def _camara():
    return ruido(.12, 1500, 9000, .1) * (env(.12, .001, .008) + np.roll(env(.12, .001, .012), int(.055 * SR)))


def _martillo():
    return (tono(210, .5, (1, .6, .5, .3)) * env(.5, .001, .045) + .6 * ruido(.5, 400, 3500) * env(.5, .001, .02))


def _aplauso():
    x, n = np.zeros(int(2.6 * SR)), T(.05)
    for t0 in rng.random(420) * 2.4:
        i = int(t0 * SR)
        k = ruido(.05, 700 + rng.random() * 900, 4500, .1) * env(.05, .001, .012)
        x[i:i + len(k)] += k[:len(x) - i] * (.3 + rng.random())
    return x * env(2.6, .15, 1)


def _crujido():
    x = np.zeros(int(3 * SR))
    for t0 in np.sort(rng.random(60)) * 2.6:
        s = .1 + rng.random() * .3
        k = ruido(s, 90 + 300 * rng.random(), 1500, .6) * env(s, .004, s * .3)
        i = int(t0 * SR)
        x[i:i + len(k)] += k[:len(x) - i] * (.3 + .7 * rng.random())
    f = 70 + 25 * lento(3, 3)
    return x + .55 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * paso(ruido(3, 80, 500), 60, 420) * env(3, .1, 1.1)


def _campana():
    return sum(g * np.sin(2 * np.pi * 620 * r * T(2.2)) * env(2.2, .001, d) for r, g, d in ((1, 1, .8), (2.01, .6, .5), (2.99, .5, .35), (4.2, .3, .2), (5.4, .2, .1)))


def _silbato():
    """Silbato de árbitro: dos tonos agudos que baten entre sí, con la bolita (trino) y un poco de aire."""
    t = T(.55)
    tri = 1 + .012 * np.sin(2 * np.pi * 38 * t)
    a = sum(np.sin(2 * np.pi * np.cumsum(f * tri) / SR) for f in (2350, 2475))
    return (a * (.72 + .28 * np.sin(2 * np.pi * 38 * t)) + .5 * ruido(.55, 1800, 5200, 0)) * np.minimum(1, t / .012) * np.minimum(1, (.55 - t) / .07)


def _bocina():
    t = T(3.4)
    return sum(np.tanh(2.2 * np.sin(2 * np.pi * f * t + .3 * np.sin(2 * np.pi * 4.2 * t))) * g for f, g in ((87, 1), (110, .8), (131, .6))) * np.minimum(1, t / .25) * np.minimum(1, (3.4 - t) / .7)


def _llave():
    return sum(np.pad(tono(f, .6, (1, .5, .35)) * env(.6, .001, .09), (int(d * SR), 0))[:int(.6 * SR)] for f, d in ((3150, 0), (4270, .05), (3680, .13), (5100, .19))) * .4


def _viento(s):
    return ruido(s, 180, 700, .6) * (.35 + .65 * lento(s, .7))


def _mar(s):
    return ruido(s, 90, 1100, 1) * (.4 + .6 * lento(s, .45)) + .5 * _viento(s)


def _disparo():
    x = np.zeros(int(1.4 * SR))
    for t0, g in ((0, 1), (.09, .35), (.21, .22), (.38, .12)):
        k = (ruido(.5, 120, 6500, .5) * env(.5, .0008, .045) + .8 * np.sin(2 * np.pi * (60 * T(.5) + 3 * (1 - np.exp(-T(.5) * 40)))) * env(.5, .001, .06)) * g
        i = int(t0 * SR)
        x[i:i + len(k)] += k
    return x


def _burbuja():
    t = T(.22)
    return np.sin(2 * np.pi * np.cumsum(220 + 900 * (t / .22) ** 2) / SR) * env(.22, .01, .06)


def _bestia():
    """Rugido de animal: garganta grave con aspereza y aire, cayendo de tono."""
    d = 1.15
    t = T(d)
    f = 74 + 70 * np.sin(np.pi * np.minimum(1, t / .5)) * np.exp(-t * 1.6) - 16 * t + 3 * lento(d, 14)
    fase = np.cumsum(f) / SR
    voz = sum(((fase * k) % 1 - .5) * g for k, g in ((1, 1.), (1.006, .7), (.5, .6)))
    aspero = .55 + .45 * np.sign(np.sin(2 * np.pi * np.cumsum(27 + 5 * lento(d, 6)) / SR)) * .8
    y = paso(voz * aspero, 90, 1150) + .5 * paso(voz * aspero, 480, 900) + .35 * ruido(d, 300, 2600, .5) * aspero
    y = np.tanh(2.2 * y) * env(d, .09, .42)
    return y / np.abs(y).max()


FX = {"disparo": _disparo, "burbuja": _burbuja, "geiger": lambda: ruido(.02, 1800, 9000, 0) * env(.02, .0004, .0028), "golpe_grave": _grave, "patada": _patada, "toque": _toque, "paso": lambda: ruido(.12, 200, 1600, .6) * env(.12, .002, .025), "zas": _zas, "subida": lambda: _subida(1.6), "subida_corta": lambda: _subida(1.2),
      "ohh": _ohh, "rugido_estadio": _rugido, "rugido": _bestia, "latido": _latido, "red": _red, "barrida": _barrida, "tachado": _tachado, "brillo": _brillo, "camara": _camara, "silbato": _silbato, "martillo": _martillo, "aplauso": _aplauso,
      "tic": lambda: tono(2400, .04, (1, .4)) * env(.04, .001, .008), "crujido": _crujido, "campana": _campana, "bocina": _bocina, "llave": _llave, "salpicon": archivo("splash"), "piedras": archivo("stones"), **juego.FX}
AMB = {"estadio": gente, "mar": _mar, "viento": _viento, "sotano": lambda s: .7 * ruido(s, 45, 160, .5) * (.6 + .4 * lento(s, .8)) + .3 * _viento(s), **juego.AMB}


def musica(tipo, dur, c):
    """Música propia por secciones. c = tiempos de corte que manda la escena."""
    n = int(dur * SR) + SR * 4
    x = np.zeros((n, 2))
    H = lambda m: 440 * 2 ** ((m - 69) / 12)

    def pon(t, s, g=1., pan=0.):
        i = int(t * SR)
        if i < 0 or i >= n:
            return
        s = s[:n - i]
        x[i:i + len(s), 0] += s * g * (1 - max(0, pan))
        x[i:i + len(s), 1] += s * g * (1 + min(0, pan))

    def cuerda(notas, s, br=1300):
        t = T(s)
        y = sum(((t * H(m) * (1 + d)) % 1 - .5) for m in notas for d in (-.0035, .0028, .0004))
        return paso(y, 70, br) / len(notas) * np.minimum(1, t / .25) * np.minimum(1, (s - t) / .3)

    def pulso(m, s=.17, br=900):
        t = T(s)
        return paso(np.sign(np.sin(2 * np.pi * H(m) * t)) + ((t * H(m) * 1.004) % 1 - .5), 50, br) * env(s, .004, .07)

    def taiko(g=1):
        t = T(.7)
        return g * (np.sin(2 * np.pi * (52 * t + 70 * (1 - np.exp(-t * 22)) / 22)) * env(.7, .002, .17) + .3 * ruido(.7, 150, 1800) * env(.7, .001, .03))
    plato = lambda: ruido(.07, 5500, 14000, 0) * env(.07, .001, .016)
    campanita = lambda m: tono(H(m), 1.6, (1, .12, .28)) * env(1.6, .003, .45)
    if tipo == "epica" and len(c) > 8:  # esta música tiene 8 partes: con más cortes se reparten, si no se queda muda a mitad del video
        c = [c[round(i * (len(c) - 1) / 7)] for i in range(8)]
    if tipo == "epica":  # c: inicio, jugada, 3º rival, arquero, gol, camiseta, subasta, fin
        b = 60 / 124
        ac = [(50, 57, 62, 65), (46, 53, 58, 65), (53, 57, 60, 65), (48, 55, 60, 64)]
        t = 0.
        k = 0
        while t < c[4] - .3:
            A = ac[(k // 16) % 4]
            fuerza = .55 if t < c[1] else .5 if t < c[2] else .75 if t < c[3] else .95
            callar = c[4] - .75 < t
            if not callar:
                pon(t, pulso(A[0] - 12 + (12 if k % 4 == 2 else 0), br=500 + 1400 * fuerza), .22 * fuerza, .15 * (-1) ** k)
                if k % 16 == 0:
                    pon(t, cuerda(A, min(4 * b, c[4] - .7 - t) + .01), .34 * fuerza)
                if k % 8 in (0, 3, 6) or (t > c[2] and k % 8 == 5):
                    pon(t, taiko(), .62 * fuerza)
                if k % 2 and t > c[1]:
                    pon(t, plato(), .10 * fuerza, .3)
                if k % 8 == 4:
                    pon(t, ruido(.2, 900, 6500, .2) * env(.2, .001, .05), .34 * fuerza)
            t += b / 4
            k += 1
        t = c[4]
        k = 0
        mel = [74, 77, 81, 86, 84, 81, 77, 81]
        while t < c[5]:  # festejo
            A = [(46, 53, 58, 62), (53, 57, 60, 65), (48, 55, 60, 64), (50, 57, 62, 66)][(k // 8) % 4]
            if k % 8 == 0:
                pon(t, cuerda(A, min(2 * b, c[5] - t + .3), 3200), .5)
            pon(t, pulso(A[0] - 12, br=2000), .22)
            if k % 4 == 0:
                pon(t, taiko(), .7)
            if k % 2 == 0:
                pon(t, campanita(mel[(k // 2) % 8]), .16)
            pon(t, plato(), .1)
            t += b / 4
            k += 1
        t, k = c[5], 0
        arp = [62, 69, 74, 77, 76, 74, 69, 65]
        while t < c[7]:  # vitrina: arpegio suave que crece y vuelve al pulso del principio
            u = (t - c[5]) / (c[7] - c[5])
            A = [(50, 57, 65), (46, 58, 65), (53, 60, 69), (48, 60, 67)][(k // 16) % 4]
            if k % 16 == 0:
                pon(t, cuerda(A, 4 * b + .2, 700 + 900 * u), .3)
            if k % 2 == 0:
                pon(t, campanita(arp[(k // 2) % 8] + (A[0] - 50 if k % 16 else 0) * 0), .10, .4 * (-1) ** (k // 2))
            if t > c[6]:
                pon(t, pulso(A[0] - 12, br=500 + 700 * u), .15 * u)
                if k % 8 == 0:
                    pon(t, taiko(), .4)
            t += b / 4
            k += 1
    elif tipo == "aventura":  # sirve para cualquier cantidad de cortes: cada corte cambia el acorde y entra un golpe
        b = 60 / 112
        prog = [(50, 57, 62, 65), (46, 53, 58, 62), (53, 60, 65, 69), (48, 55, 60, 64), (43, 50, 58, 62), (45, 52, 57, 61)]
        mel = [62, 65, 69, 74, 72, 69, 65, 69]
        for i, t0 in enumerate(c[:-1]):
            t1 = c[i + 1]
            A = prog[i % 6] if i < len(c) - 2 else prog[0]
            u = i / max(1, len(c) - 2)
            pon(t0, cuerda(A, t1 - t0 + .25, 1000 + 900 * u), .36)
            pon(t0, taiko(), .8)
            t, k = t0, 0
            while t < t1 - .05:
                pon(t, pulso(A[0] - 12 + (12 if k % 4 == 2 else 0), br=700 + 900 * u), .2, .15 * (-1) ** k)
                if k and k % 8 in (0, 3, 6):
                    pon(t, taiko(), .5)
                if k % 2:
                    pon(t, plato(), .09, .3)
                if k % 4 == 0 and i % 2 == 0:
                    pon(t, campanita(mel[(k // 4) % 8] + A[0] - 50), .10, .35 * (-1) ** (k // 4))
                t += b / 4
                k += 1
    else:  # misterio: c: inicio, relato, mar, iceberg, choque, juicio, fin
        b = 60 / 84
        t, k = 0., 0
        ac = [(45, 52, 57, 60), (41, 53, 57, 60), (50, 53, 57, 62), (40, 52, 56, 59)]
        mel = [76, 72, 69, 72, 77, 72, 69, 72, 74, 69, 65, 69, 76, 71, 68, 71]
        while t < c[-1]:
            i = (k // 16) % 4
            A = ac[i]
            fase = sum(t >= q for q in c) - 1
            if k % 16 == 0:
                pon(t, cuerda(A, 4 * b + .4, 600 if fase < 3 else 1500 if fase == 3 else 850), .42 if fase != 3 else .6)
                pon(t, np.sin(2 * np.pi * H(A[0] - 12) * T(4 * b)) * env(4 * b, .1, 1.8), .3)
            if fase != 3 and k % 2 == 0:
                pon(t, campanita(mel[(i * 4 + (k // 2) % 4) % 16]), .15 if fase != 2 else .07, .35 * (-1) ** (k // 2))
            if fase == 3:
                pon(t, pulso(A[0], br=1300), .3)
                if k % 4 in (0, 3):
                    pon(t, taiko(), .8)
            elif k % 8 == 0 and fase != 2:
                pon(t, taiko(), .32)
            t += b / 4
            k += 1
    # sala: dos ecos cortos y uno largo
    r = np.zeros_like(x)
    for d, g in ((.031, .3), (.047, .26), (.083, .2), (.19, .12), (.37, .08)):
        i = int(d * SR)
        r[i:] += x[:-i, ::-1] * g
    x = (x + r)[:int(dur * SR)]
    return x / (np.abs(x).max() + 1e-9)


def cuidar_voz(voz, n, fondo=None):
    """Curva de volumen del fondo: en las palabras que suenan más bajas que el resto (un «te», un «y»), la compresión
    no llega a correr el fondo; acá se baja lo que le falte a cada una, con entrada y salida suaves. Con `fondo` (la música),
    también se suaviza el tambor que cae justo encima de una palabra, que es lo que pasa en cada corte; en las pausas pega entero."""
    g, js = np.ones(n), Path(voz).with_suffix(".json")
    if not js.exists():
        return g
    v = leer(voz)
    w = [(p[0], p[1], float(np.sqrt((v[int(p[0] * SR):int(p[1] * SR)] ** 2).mean() + 1e-12))) for p in json.loads(js.read_text(encoding="utf-8"))["palabras"] if (p[1] - p[0]) * SR > 480 and p[1] * SR <= len(v)]
    if not w:
        return g
    ref = float(np.median([x[2] for x in w])) * .7
    for t, z, r in w:
        if r < ref:
            i, k = max(0, int((t - .08) * SR)), min(n, int((z + .05) * SR))
            g[i:k] = np.minimum(g[i:k], max(.2, r / ref))
    if fondo is not None:
        b = np.abs(fondo).mean(1) if fondo.ndim > 1 else fondo
        d = [float(np.sqrt((b[int(t * SR):int(z * SR)] ** 2).mean() + 1e-12)) / max(r, 1e-4) for t, z, r in w]
        tope = float(np.median(d)) * .85
        for (t, z, r), q in zip(w, d):
            if q > tope:
                i, k = max(0, int((t - .06) * SR)), min(n, int((z + .02) * SR))
                g[i:k] = np.minimum(g[i:k], max(.15, tope / q))
    f = int(.05 * SR)
    c = np.cumsum(np.concatenate([np.full(f, g[0]), g, np.full(f, g[-1])]))  # promedio móvil: sin saltos ni clics
    return ((c[2 * f:] - c[:-2 * f]) / (2 * f))[:n]


def mezclar(voz, info, video, final):
    info = json.loads(Path(info).read_text())
    dur, mu = info["dur"], info["musica"]
    n = int(dur * SR)
    fx, amb, cache = np.zeros((n, 2)), np.zeros((n, 2)), {}
    for e in info["sonidos"]:
        if e["v"] <= 0:
            continue
        if e["f"] in AMB:
            t, z = max(0, e["t"]), min(e.get("hasta", dur), dur)
            s = AMB[e["f"]](z - t)
            k = min(int(.3 * SR), len(s) // 3)
            if t > 0:
                s[:k] *= np.linspace(0, 1, k)
            if z < dur:
                s[-k:] *= np.linspace(1, 0, k)
            i = int(t * SR)
            s = s[:n - i]
            o = np.roll(s, SR // 7)
            amb[i:i + len(s)] += np.stack([s + .4 * o, o + .4 * s], 1) * e["v"] * .7
            continue
        if e["f"] not in FX:  # un efecto mal escrito no tira abajo el video entero
            print("efecto desconocido, se saltea:", e["f"])
            continue
        s = cache.get(e["f"])
        if s is None:
            s = FX[e["f"]]()
            s = cache[e["f"]] = s / (np.abs(s).max() + 1e-9)
        i = max(0, int(e["t"] * SR))
        if "r" in e or e["f"] in juego.AFINADOS:  # más agudo y corto, o más grave y largo; las notas, en la tonalidad de la música
            r = e.get("r", 1) * (2 ** (juego.tonalidad(mu["cortes"]) / 12) if e["f"] in juego.AFINADOS and mu["tipo"] == "juego" else 1)
            s = np.interp(np.arange(int(len(s) / r)) * r, np.arange(len(s)), s)
        s = s[:max(0, n - i)]
        if mu["tipo"] == "juego":
            s = s * juego.PESO.get(e["f"], 1)
        p = e.get("p", 0)  # lado en que se ve: -1 izquierda, 1 derecha
        fx[i:i + len(s)] += (s * e["v"])[:, None] * (1 - max(0, p), 1 + min(0, p))
    tmp = Path(final).with_suffix("")
    pista = juego.musica_juego(dur, mu["cortes"], mu["animos"]) if mu["tipo"] == "juego" else musica(mu["tipo"], dur, mu["cortes"])
    cuida = cuidar_voz(voz, n, None if mu["tipo"] == "juego" else pista)[:, None]
    escribir(f"{tmp}.mus.wav", (pista * mu.get("v", .5) + amb * .5) * cuida)
    escribir(f"{tmp}.fx.wav", np.tanh(fx * .75) * cuida)
    # en las historias de bloques los efectos siguen la animación: se apartan menos (antes quedaban 35-45 dB debajo de la voz: no se oían) y tienen un tope más bajo en los silencios
    fx_f = "[3:a]volume=%s,equalizer=f=2600:t=q:w=.9:g=-4,alimiter=limit=%s:level=0[f];[f][k2]sidechaincompress=threshold=0.03:ratio=%s:attack=4:release=200[fd];" % ((.95, .2, 1.8) if mu["tipo"] == "juego" else (.4, .26, 5))
    filtro = ("[1:a]aresample=48000,highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.1:g=2.5,treble=g=2:f=9000,"
              "acompressor=threshold=-20dB:ratio=3.2:attack=6:release=110:makeup=5dB,aformat=channel_layouts=stereo,apad,asplit=3[v][ka][kb];[ka]atrim=start=0.07,asetpts=PTS-STARTPTS[k];[kb]atrim=start=0.07,asetpts=PTS-STARTPTS[k2];"  # las llaves van 70 ms adelantadas: el fondo se aparta antes de la palabra
              "[2:a]volume=0.5,equalizer=f=2200:t=q:w=.8:g=-4[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=10:release=280[md];"
              # los efectos también se apartan cuando suena la voz (pedido del usuario: que nunca la tapen)
              + fx_f +
              "[v]volume=1.15[vv];[vv][md][fd]amix=inputs=3:normalize=0:duration=shortest,"
              "loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", voz, "-i", f"{tmp}.mus.wav", "-i", f"{tmp}.fx.wav", "-filter_complex", filtro, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", "-movflags", "+faststart", final], check=True)


if __name__ == "__main__":
    {"voz": ajustar_voz, "mezcla": mezclar}[sys.argv[1]](*sys.argv[2:])

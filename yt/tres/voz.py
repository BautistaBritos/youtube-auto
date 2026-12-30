"""Voz de los guiones 3D: todo el texto de una sola vez (entonación natural) y tiempos por palabra y por línea.

python -m yt.tres.voz scripts/tres/x.json ...   -> previews/tres/voz/<id>/<voz>.mp3 + .json
"""
import json
import os
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from ..ffmpeg import probe_duration
from ..tts import synthesize

OUT = Path("previews/tres/voz")


def norm(w):
    return re.sub(r"\W", "", w.lower())


def por_linea(lineas, words):
    """Reparte las palabras (con tiempos) entre las líneas del guion."""
    out, i = [], 0
    for ln in lineas:
        n = len([w for w in ln.split() if norm(w)])
        ws = words[i:i + n]
        i += n
        out.append(ws)
    return out


# Voz actuada: cada frase se pide aparte con su emoción (velocidad, tono, volumen) y se unen. En el guion: "emo": ["a", "n g", ...], una letra por frase.
EMO = {"n": ("+12%", "+3Hz", 1.), "a": ("+16%", "+16Hz", 1.), "g": ("+16%", "+30Hz", 1.08), "u": ("+24%", "+24Hz", 1.05), "s": ("+0%", "-6Hz", .74), "t": ("-3%", "-9Hz", .86),
       "i": ("+4%", "-3Hz", .92), "r": ("+9%", "+10Hz", 1.), "p": ("+10%", "+18Hz", 1.)}
FUERTE = set("agu")


def frases(ln):
    return [q.strip() for q in re.findall(r"[^.!?]+(?:[.!?:]+|$)(?=\s|$)", ln) if norm(q)] or [ln]


HILO = threading.local()


def _frase(texto, voz, rate, pitch, lang):
    """Una frase, con lo ya grabado guardado en la máquina: si el servicio corta a mitad de un guion no se empieza de cero."""
    import hashlib
    import tempfile
    base = Path(tempfile.gettempdir()) / "frases" / hashlib.sha1("|".join((texto, voz, rate, pitch, lang)).encode()).hexdigest()
    base.parent.mkdir(exist_ok=True)
    mp3, js = base.with_suffix(".mp3"), base.with_suffix(".json")
    if not js.exists():
        for i in range(4):
            try:
                _, ws = synthesize(texto, {"voice": voz}, mp3, retries=2, rate=rate, pitch=pitch)
                break
            except Exception as e:  # noqa: BLE001
                if i == 3:
                    raise RuntimeError(f"«{texto}»: {str(e)[:90]}") from e
                time.sleep(6 * (i + 1))
        js.write_text(json.dumps(ws))
    return mp3, json.loads(js.read_text())


def _idioma(lang):
    """Las voces multilingües adivinan el idioma: en frases cortas hay que decírselo."""
    from edge_tts import communicate as c
    HILO.lang = lang   # por hilo: en la misma máquina se graban guiones en los dos idiomas a la vez
    c.mkssml = lambda tc, t: (f"<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='{'es-MX' if HILO.lang == 'es' else 'en-US'}'><voice name='{tc.voice}'>"
                              f"<prosody pitch='{tc.pitch}' rate='{tc.rate}' volume='{tc.volume}'>{t.decode('utf-8') if isinstance(t, bytes) else t}</prosody></voice></speak>")


def actuada(d, voz, sal):
    import numpy as np

    from .audio import SR, escribir, leer
    _idioma(d.get("lang", "es"))
    todo, words, t = [], [], 0.
    for i, (ln, em) in enumerate(zip(d["lineas"], d["emo"], strict=True)):
        fs, cs = frases(ln), em.split()
        if len(fs) != len(cs):
            raise ValueError(f"{d['id']} línea {i}: {len(fs)} frases y {len(cs)} emociones")
        # frases seguidas con la misma emoción van juntas: suenan más naturales y las de una sola palabra no salen con acento inglés
        gr = []
        for fr, e in zip(fs, cs):
            if gr and gr[-1][1] == e:
                gr[-1][0].append(fr)
            else:
                gr.append(([fr], e))
        for k, (juntas, e) in enumerate(gr):
            rate, pitch, vol = EMO[e]
            fr = " ".join(juntas)
            # el énfasis sale de los signos; el subtítulo no cambia
            dicho = " ".join(("¡" if d.get("lang", "es") == "es" else "") + q[:-1] + "!" if e in FUERTE and q[-1] == "." and not q.endswith("..") else q for q in juntas)
            f, ws = _frase(dicho, voz, rate, pitch, d.get("lang", "es"))
            toks = [w for w in fr.split() if norm(w)]
            if len(ws) != len(toks):
                raise ValueError(f"{d['id']} «{fr}»: {len(ws)} palabras de {len(toks)}")
            if d.get("lang", "es") == "es":
                f, ws = _clara(f, ws, toks, dicho, voz, rate, pitch)
            a = leer(f)
            ini, fin = max(0, ws[0][0] - .05), min(len(a) / SR, ws[-1][1] + .22)
            s = a[int(ini * SR):int(fin * SR)] * vol
            n = int(.01 * SR)
            s[:n] *= np.linspace(0, 1, n)
            s[-n:] *= np.linspace(1, 0, n)
            words += [[round(t + w[0] - ini, 3), round(t + w[1] - ini, 3), q] for w, q in zip(ws, toks)]
            hueco = .30 if fr.endswith("...") else .12 if k < len(gr) - 1 else .16
            todo += [s, np.zeros(int(hueco * SR), np.float32)]
            t += len(s) / SR + int(hueco * SR) / SR
    escribir(sal, np.clip(np.concatenate(todo), -1, 1))
    return probe_duration(sal), words


CANDADO = threading.Lock()
# Frases que van adelante de una corta para que la voz multilingüe no la lea con acento inglés; después se recortan.
GUIAS = ("Esto fue lo que pasó esa tarde en el pueblo.", "Mirá lo que te cuento ahora, porque es buenísimo.")


def _clara(f, ws, toks, dicho, voz, rate, pitch):
    """Si la frase no se entiende, la graba de nuevo con una guía en español adelante y se queda con la que mejor se entiende."""
    def nota(g, w):
        o = oido(g, [" ".join(toks)], "es", max(0, w[0][0] - .05), w[-1][1] + .22)
        return o["parecido"] if o else 1.
    primera = nota(f, ws)
    mejor = (primera, f, ws)
    lenta = f"{int(rate[:-1]) - 10:+d}%"   # último recurso: la misma frase un poco más despacio
    for guia, rate in ((GUIAS[0], rate), (GUIAS[1], rate), (GUIAS[0], lenta)):
        if mejor[0] >= .8:
            break
        n = len([w for w in guia.split() if norm(w)])
        try:
            g, wg = _frase(f"{guia} {dicho}", voz, rate, pitch, "es")
        except RuntimeError:   # el servicio no contestó: queda la que ya estaba
            break
        if len(wg) == n + len(toks):
            mejor = max(mejor, (nota(g, wg[n:]), g, wg[n:]), key=lambda q: q[0])
    if primera < .8:
        print(f"   «{dicho}»: se entendía {primera:.2f}, quedó en {mejor[0]:.2f}", flush=True)
    return mejor[1:]


def oido(mp3, lineas, lang, desde=0., hasta=None):
    """Escucha la voz ya hecha y dice qué parte del texto se entiende (0 a 1): avisa si una frase salió con acento de otro idioma."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None
    import difflib

    import numpy as np
    with CANDADO:   # de a uno: el modelo usa todos los núcleos
        m = oido.m = getattr(oido, "m", None) or WhisperModel("small", device="cpu", compute_type="int8")
        pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(mp3), *(["-af", f"atrim={desde:.3f}:{hasta:.3f},adelay=300:all=1,apad=pad_dur=0.4"] if hasta else []),
                              "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
        txt = " ".join(q.text for q in m.transcribe(np.frombuffer(pcm, np.float32), language=lang, beam_size=3)[0])
    a, b = [norm(w) for w in " ".join(lineas).split() if norm(w)], [norm(w) for w in txt.split() if norm(w)]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return {"parecido": round(sum(q.size for q in sm.get_matching_blocks()) / max(1, len(a)), 3), "distinto": [[" ".join(a[i:j]), " ".join(b[k:n])] for o, i, j, k, n in sm.get_opcodes() if o != "equal"]}


def hecha(d, voz, rate):
    f = (OUT / d["id"] / voz).with_suffix(".json")
    ya = json.loads(f.read_text()) if f.exists() else {}
    return ya.get("texto") == d["lineas"] and ya.get("rate", rate) == rate and ya.get("emo") == d.get("emo")


def una(d, voz, rate):
    base = OUT / d["id"] / voz
    if hecha(d, voz, rate):
        return
    base.parent.mkdir(parents=True, exist_ok=True)
    base.with_suffix(".json").unlink(missing_ok=True)   # si se corta en el medio no queda un audio nuevo con los tiempos viejos
    if d.get("emo"):
        dur, words = actuada(d, voz, base.with_suffix(".mp3"))
    else:
        dur, words = synthesize(" ".join(d["lineas"]), {"voice": voz}, base.with_suffix(".mp3"), rate=rate, pitch="+0Hz")
    base.with_suffix(".json").write_text(json.dumps({"voz": voz, "rate": rate, "lang": d.get("lang", "es"), "dur": dur, "texto": d["lineas"], "palabras": words,
                                                     "lineas": por_linea(d["lineas"], words), **({"emo": d["emo"], "oido": oido(base.with_suffix(".mp3"), d["lineas"], d.get("lang", "es"))} if d.get("emo") else {})}, ensure_ascii=False), encoding="utf-8")
    print(d["id"], voz, round(dur, 1), "s", len(words), "palabras", flush=True)
    if os.environ.get("GUARDA"):   # en GitHub: cada voz se sube apenas está
        with CANDADO:
            subprocess.run([*os.environ["GUARDA"].split(), d["id"]], timeout=240)


def intenta(x):
    try:
        una(*x)
    except Exception as e:
        print("reintento después:", x[0]["id"], x[1], str(e)[:120], flush=True)
        return x


def main(files):
    """Si el servicio de voz corta, sigue con las demás y reintenta al final (hasta 4 vueltas)."""
    faltan = [(d, v, r) for d in (json.loads(Path(f).read_text(encoding="utf-8")) for f in files) for v, r in d["voces"]]
    faltan = [x for x in faltan if not hecha(*x)]
    if os.environ.get("PARTE"):   # «1/4»: esta máquina hace la segunda de cuatro partes
        i, n = map(int, os.environ["PARTE"].split("/"))
        faltan = faltan[i::n]
    for vuelta in range(4):
        with ThreadPoolExecutor(2) as ex:
            faltan = [x for x in ex.map(intenta, faltan) if x]
        if not faltan:
            return
        time.sleep(20 * (vuelta + 1))
    sys.exit("sin voz: " + ", ".join(d["id"] for d, _, _ in faltan))


if __name__ == "__main__":
    main(sys.argv[1:])

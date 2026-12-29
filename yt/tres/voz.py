"""Voz de los guiones 3D: todo el texto de una sola vez (entonación natural) y tiempos por palabra y por línea.

python -m yt.tres.voz scripts/tres/x.json ...   -> previews/tres/voz/<id>/<voz>.mp3 + .json
"""
import json
import os
import re
import sys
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


def _idioma(lang):
    """Las voces multilingües adivinan el idioma: en frases cortas hay que decírselo."""
    from edge_tts import communicate as c
    c.mkssml = lambda tc, t: (f"<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='{'es-MX' if lang == 'es' else 'en-US'}'><voice name='{tc.voice}'>"
                              f"<prosody pitch='{tc.pitch}' rate='{tc.rate}' volume='{tc.volume}'>{t.decode('utf-8') if isinstance(t, bytes) else t}</prosody></voice></speak>")


def actuada(d, voz, sal):
    import tempfile

    import numpy as np

    from .audio import SR, escribir, leer
    _idioma(d.get("lang", "es"))
    todo, words, t = [], [], 0.
    with tempfile.TemporaryDirectory() as tmp:
        for i, (ln, em) in enumerate(zip(d["lineas"], d["emo"], strict=True)):
            fs, cs = frases(ln), em.split()
            if len(fs) != len(cs):
                raise ValueError(f"{d['id']} línea {i}: {len(fs)} frases y {len(cs)} emociones")
            for k, (fr, e) in enumerate(zip(fs, cs)):
                rate, pitch, vol = EMO[e]
                dicho = fr
                if e in FUERTE and fr[-1] == "." and not fr.endswith(".."):   # el énfasis sale de los signos; el subtítulo no cambia
                    dicho = ("¡" if d.get("lang", "es") == "es" else "") + fr[:-1] + "!"
                f = Path(tmp) / f"{i}-{k}.mp3"
                _, ws = synthesize(dicho, {"voice": voz}, f, rate=rate, pitch=pitch)
                toks = [w for w in fr.split() if norm(w)]
                if len(ws) != len(toks):
                    raise ValueError(f"{d['id']} «{fr}»: {len(ws)} palabras de {len(toks)}")
                a = leer(f)
                ini, fin = max(0, ws[0][0] - .05), min(len(a) / SR, ws[-1][1] + .22)
                s = a[int(ini * SR):int(fin * SR)] * vol
                n = int(.01 * SR)
                s[:n] *= np.linspace(0, 1, n)
                s[-n:] *= np.linspace(1, 0, n)
                words += [[round(t + w[0] - ini, 3), round(t + w[1] - ini, 3), q] for w, q in zip(ws, toks)]
                hueco = .30 if fr.endswith("...") else .12 if k < len(fs) - 1 else .16
                todo += [s, np.zeros(int(hueco * SR), np.float32)]
                t += len(s) / SR + int(hueco * SR) / SR
    escribir(sal, np.clip(np.concatenate(todo), -1, 1))
    return probe_duration(sal), words


def oido(mp3, lineas, lang):
    """Escucha la voz ya hecha y dice qué parte del texto se entiende (0 a 1): avisa si una frase salió con acento de otro idioma."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None
    import difflib
    m = oido.m = getattr(oido, "m", None) or WhisperModel("small", device="cpu", compute_type="int8")
    txt = " ".join(q.text for q in m.transcribe(str(mp3), language=lang, beam_size=3)[0])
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
    if d.get("emo"):
        dur, words = actuada(d, voz, base.with_suffix(".mp3"))
    else:
        dur, words = synthesize(" ".join(d["lineas"]), {"voice": voz}, base.with_suffix(".mp3"), rate=rate, pitch="+0Hz")
    base.with_suffix(".json").write_text(json.dumps({"voz": voz, "rate": rate, "lang": d.get("lang", "es"), "dur": dur, "texto": d["lineas"], "palabras": words,
                                                     "lineas": por_linea(d["lineas"], words), **({"emo": d["emo"], "oido": oido(base.with_suffix(".mp3"), d["lineas"], d.get("lang", "es"))} if d.get("emo") else {})}, ensure_ascii=False), encoding="utf-8")
    print(d["id"], voz, round(dur, 1), "s", len(words), "palabras", flush=True)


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
        with ThreadPoolExecutor(3) as ex:
            faltan = [x for x in ex.map(intenta, faltan) if x]
        if not faltan:
            return
        time.sleep(20 * (vuelta + 1))
    sys.exit("sin voz: " + ", ".join(d["id"] for d, _, _ in faltan))


if __name__ == "__main__":
    main(sys.argv[1:])

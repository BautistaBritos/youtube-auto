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


def hecha(d, voz, rate):
    f = (OUT / d["id"] / voz).with_suffix(".json")
    ya = json.loads(f.read_text()) if f.exists() else {}
    return ya.get("texto") == d["lineas"] and ya.get("rate", rate) == rate


def una(d, voz, rate):
    base = OUT / d["id"] / voz
    if hecha(d, voz, rate):
        return
    base.parent.mkdir(parents=True, exist_ok=True)
    dur, words = synthesize(" ".join(d["lineas"]), {"voice": voz}, base.with_suffix(".mp3"), rate=rate, pitch="+0Hz")
    base.with_suffix(".json").write_text(json.dumps({"voz": voz, "rate": rate, "lang": d.get("lang", "es"), "dur": dur, "texto": d["lineas"], "palabras": words,
                                                     "lineas": por_linea(d["lineas"], words)}, ensure_ascii=False), encoding="utf-8")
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

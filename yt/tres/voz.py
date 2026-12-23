"""Voz de los guiones 3D: todo el texto de una sola vez (entonación natural) y tiempos por palabra y por línea.

python -m yt.tres.voz scripts/tres/x.json ...   -> previews/tres/voz/<id>/<voz>.mp3 + .json
"""
import json
import re
import sys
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


def main(files):
    for f in files:
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        for voz, rate in d["voces"]:
            base = OUT / d["id"] / voz
            if base.with_suffix(".json").exists() and json.loads(base.with_suffix(".json").read_text())["texto"] == d["lineas"]:
                continue
            base.parent.mkdir(parents=True, exist_ok=True)
            dur, words = synthesize(" ".join(d["lineas"]), {"voice": voz}, base.with_suffix(".mp3"), rate=rate, pitch="+0Hz")
            base.with_suffix(".json").write_text(json.dumps({"voz": voz, "rate": rate, "dur": dur, "texto": d["lineas"], "palabras": words,
                                                             "lineas": por_linea(d["lineas"], words)}, ensure_ascii=False), encoding="utf-8")
            print(d["id"], voz, round(dur, 1), "s", len(words), "palabras")


if __name__ == "__main__":
    main(sys.argv[1:])

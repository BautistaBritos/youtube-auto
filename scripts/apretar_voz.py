"""Acelera apenas una voz ya generada (sin cambiar el tono) y corrige sus tiempos: para Shorts que se pasan por uno o dos segundos.

python scripts/apretar_voz.py salto-en 1.07
"""
import json
import subprocess
import sys
from pathlib import Path

id_, k = sys.argv[1], float(sys.argv[2])
assert 1 < k <= 1.1, "más de 10 % se nota"
j = next(Path("previews/tres/voz", id_).glob("*.json"))
d = json.loads(j.read_text(encoding="utf-8"))
assert not d.get("apretada"), "ya está apretada"
m, t = j.with_suffix(".mp3"), j.with_suffix(".tmp.mp3")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", m, "-af", f"atempo={k}", "-b:a", "96k", t], check=True)
t.replace(m)


def esc(x):  # [inicio, fin, palabra] o {start, end, ...}
    if isinstance(x, list):
        return [esc(y) for y in x] if x and isinstance(x[0], (list, dict)) else [v / k if isinstance(v, (int, float)) else v for v in x]
    return {a: v / k if a in ("start", "end", "dur", "t0", "t1") else v for a, v in x.items()}


d["dur"] /= k
d["palabras"], d["lineas"], d["apretada"] = esc(d["palabras"]), esc(d["lineas"]), k
j.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
print(id_, "×", k, "→", round(d["dur"], 1), "s")

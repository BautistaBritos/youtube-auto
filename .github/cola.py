"""Lista los guiones a renderizar (uno por máquina) para la matriz de render.yml.

Orden: primero lo que se publica antes. Tope por canal: la cuota diaria de YouTube alcanza para unas 6 subidas.
"""
import json
import os
from collections import Counter
from pathlib import Path

POR_CANAL = 5


def main():
    fs = sorted(Path("scripts/queue").rglob("*.json"), key=lambda f: (json.loads(f.read_text(encoding="utf-8")).get("publish_at") or f.name[:10], f.name))
    n, lista, caps = Counter(), [], []
    for f in fs:
        n[f.parent.name] += 1
        if n[f.parent.name] <= POR_CANAL:
            g = {"canal": f.parent.name, "archivo": str(f), "nombre": f.stem}
            np = len(json.loads(f.read_text(encoding="utf-8")).get("partes") or [])
            caps += [{**g, "k": k} for k in range(np)]  # video largo 3D: un capítulo por máquina
            lista.append({**g, "largo": np > 0})
    print(len(lista), "guiones:", [x["nombre"] for x in lista])
    with open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a") as o:
        cortos, largos = [g for g in lista if not g["largo"]], [g for g in lista if g["largo"]]
        for nombre, x in (("guiones", cortos), ("largos", largos), ("capitulos", caps)):
            o.write(f"{nombre}={json.dumps(x)}\nn_{nombre}={len(x)}\n")


if __name__ == "__main__":
    main()

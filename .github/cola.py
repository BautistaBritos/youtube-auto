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
    n, lista = Counter(), []
    for f in fs:
        n[f.parent.name] += 1
        if n[f.parent.name] <= POR_CANAL:
            lista.append({"canal": f.parent.name, "archivo": str(f), "nombre": f.stem})
    print(len(lista), "guiones:", [x["nombre"] for x in lista])
    with open(os.environ.get("GITHUB_OUTPUT", "/dev/null"), "a") as o:
        o.write(f"guiones={json.dumps(lista)}\nn={len(lista)}\n")


if __name__ == "__main__":
    main()

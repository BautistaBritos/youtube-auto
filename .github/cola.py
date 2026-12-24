"""Lista los guiones a renderizar (uno por máquina) para la matriz de render.yml.

Orden: primero lo que se publica antes. Tope por canal: la cuota diaria de YouTube alcanza para unas 6 subidas.
CORRIDA_VIEJA: mientras siga en marcha una ejecución del reparto anterior, no toca los guiones que esa ya tomó.
"""
import json
import os
import subprocess
from collections import Counter
from pathlib import Path

POR_CANAL = 5


def salida(*c):
    return subprocess.run(c, capture_output=True, text=True).stdout.strip()


def main():
    fs = sorted(Path("scripts/queue").rglob("*.json"), key=lambda f: (json.loads(f.read_text(encoding="utf-8")).get("publish_at") or f.name[:10], f.name))
    vieja, desde = os.environ.get("CORRIDA_VIEJA", ""), int(os.environ.get("CORRIDA_VIEJA_DESDE", "0"))
    if vieja and salida("gh", "run", "view", vieja, "--json", "status", "-q", ".status") != "completed":
        alta = {f: int(salida("git", "log", "--diff-filter=A", "--format=%ct", "-1", "--", str(f)) or 0) for f in fs}
        print("los tiene la corrida anterior:", [f.name for f in fs if alta[f] < desde])
        fs = [f for f in fs if alta[f] >= desde]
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

"""Lista los guiones a renderizar (uno por máquina) para la matriz de render.yml.

Orden: primero lo que se publica antes. Tope por canal: la cuota diaria de YouTube alcanza para unas 6 subidas.
"""
import json
import os
import subprocess
from collections import Counter
from pathlib import Path

POR_CANAL = 5


def en_marcha():
    """Trabajos sin terminar de otras ejecuciones de este flujo (para no pedir dos veces el mismo video ni sus capítulos)."""
    repo, yo = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GITHUB_RUN_ID")
    if not repo or not yo:
        return set()

    def api(ruta, q):
        return subprocess.run(["gh", "api", "--paginate", f"repos/{repo}/{ruta}", "-q", q], capture_output=True, text=True, check=True, timeout=90).stdout.split("\n")

    try:
        ids = [i for e in ("in_progress", "queued", "pending", "waiting") for i in api(f"actions/workflows/render.yml/runs?status={e}&per_page=50", ".workflow_runs[].id") if i and i != yo]
        return {t.split(" · ")[0] for i in set(ids) for t in api(f"actions/runs/{i}/jobs?per_page=100", '.jobs[]|select(.status!="completed")|.name') if t}
    except Exception as e:  # sin esa información se renderiza igual: peor es no subir
        print("no pude ver las otras ejecuciones:", e)
        return set()


def main():
    otros = en_marcha()
    fs = sorted(Path("scripts/queue").rglob("*.json"), key=lambda f: (json.loads(f.read_text(encoding="utf-8")).get("publish_at") or f.name[:10], f.name))
    n, lista, caps = Counter(), [], []
    for f in fs:
        if f.stem in otros:
            print("ya lo está haciendo otra ejecución:", f.stem)
            continue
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

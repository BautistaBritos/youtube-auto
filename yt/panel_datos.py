"""Arma docs/stats.json (lo lee docs/panel.html): estadísticas + cola + historial diario de vistas y subs."""
import json
import time

from .config import ROOT

RECONVERTIDOS = {"roblox-es", "roblox-en"}   # cuentas que cambiaron de tema: las vistas de los videos viejos (privados) no se cuentan


def main():
    st = json.loads((ROOT / "data" / "stats" / "latest.json").read_text(encoding="utf-8"))
    for ch, c in st["channels"].items():
        # el total del canal que da YouTube llega con ~1 día de atraso: usar la suma de los videos si es mayor
        c["views_canal"] = c.get("views", 0)
        suma = sum(v.get("views", 0) for v in c.get("videos", []))
        c["views"] = suma if ch in RECONVERTIDOS else max(c.get("views", 0), suma)   # canal reconvertido: solo cuentan los videos nuevos
        c["queue"] = len(list((ROOT / "scripts" / "queue" / ch).glob("*.json")))
        c["waiting"] = len(list((ROOT / "scripts" / "espera" / ch).glob("*.json")))
        c["paused"] = (ROOT / "scripts" / "queue" / ch / ".cuota-agotada").exists()
    hp = ROOT / "docs" / "historial.json"
    hist = json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else {}
    day = time.strftime("%Y-%m-%d", time.gmtime(time.time() - 3 * 3600))  # día en hora argentina
    hist[day] = {ch: {"views": c.get("views", 0), "subs": c.get("subs", 0)} for ch, c in st["channels"].items()}
    hist = dict(sorted(hist.items())[-90:])
    hp.write_text(json.dumps(hist, separators=(",", ":")), encoding="utf-8")
    st["history"] = hist
    cp = ROOT / "data" / "comentarios" / "todos.json"
    if cp.exists():  # los últimos comentarios del público, para el panel
        com = sorted(json.loads(cp.read_text(encoding="utf-8")).values(), key=lambda c: c["fecha"], reverse=True)
        st["comments"] = [{k: c[k] for k in ("canal", "video", "titulo", "texto", "likes", "fecha")} for c in com[:60]]
    (ROOT / "docs" / "stats.json").write_text(json.dumps(st, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("docs/stats.json listo")


if __name__ == "__main__":
    main()

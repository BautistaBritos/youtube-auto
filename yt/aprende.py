"""Qué está funcionando en NUESTROS canales: cada video contra la mediana de su propio canal (idea de /yt-viral) y qué rasgos de
gancho, título y duración acompañan a los que rinden. Sin red ni claves: lee docs/stats.json y scripts/done.

  python -m yt.aprende        -> data/aprendizaje.md
Es correlación con pocos videos, no una promesa: sirve para elegir, nunca para copiar una fórmula a ciegas.
"""
import collections
import datetime as dt
import json
import math
import random
import re
import statistics as st

from .config import ROOT

ARRANCAN = 200  # mediana mínima para que un canal entre en el análisis de rasgos (con 5 vistas por video no se aprende nada)
GRANDES = re.compile(r"messi|cristiano|ronaldo|maradona|\bpel[eé]\b|neymar|mbapp|haaland|yamal|zidane|dibu|goku|naruto|pok[eé]mon|pikachu|one piece|"
                     r"dragon ball|marvel|hulk|ghibli|totoro|titanic|chern[oó]b|einstein|napole|pompe|everest|jurassic", re.I)
MUERTE = re.compile(r"\b(muert\w*|muri\w*|salv\w+|rob\w+|prohib\w+|preso\w*|dead|die[ds]?|death|sav\w+|stole\w*|bann\w+|prison)\b", re.I)
RASGOS = {
    "dura 30 s o menos": lambda r: r["secs"] <= 30, "dura 31-37 s": lambda r: 31 <= r["secs"] <= 37, "dura 42 s o más": lambda r: r["secs"] >= 42,
    "gancho de 9 palabras o menos": lambda r: len(r["g"].split()) <= 9, "gancho de 15 palabras o más": lambda r: len(r["g"].split()) >= 15,
    "gancho con nombre gigante": lambda r: bool(GRANDES.search(r["g"])), "título con nombre gigante": lambda r: bool(GRANDES.search(r["t"])),
    "gancho en pregunta": lambda r: "?" in r["g"], "gancho con número": lambda r: bool(re.search(r"\d", r["g"])),
    "gancho con puntos suspensivos": lambda r: "..." in r["g"] or "…" in r["g"], "gancho con vida o muerte": lambda r: bool(MUERTE.search(r["g"])),
    "«¿Cuánto durarías?»": lambda r: bool(re.search(r"cuánto durar|how long would", r["t"], re.I)),
}


def videos():
    d = json.loads((ROOT / "docs" / "stats.json").read_text(encoding="utf-8"))
    ahora = dt.datetime.now(dt.timezone.utc)
    por_id = {v["id"]: (c, v) for c, x in d["channels"].items() for v in x["videos"] if v.get("privacy") == "public"}
    out = []
    for f in [*ROOT.glob("scripts/done/*/*.json"), *ROOT.glob("scripts/viejos/**/*.json")]:
        try:
            s = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for sh, vid in zip(s.get("shorts", []), (s.get("result") or {}).get("short_ids") or []):
            if vid not in por_id:
                continue
            c, v = por_id.pop(vid)
            lin = sh.get("lineas") or [x.get("text", "") for x in sh.get("segments", [])] or [sh.get("hook", "")]
            horas = (ahora - dt.datetime.fromisoformat(v["published"].replace("Z", "+00:00"))).total_seconds() / 3600
            out.append({"c": c, "id": vid, "t": re.sub(r"\s*#shorts", "", v["title"], flags=re.I), "g": lin[0], "v": v["views"], "secs": v["secs"],
                        "h": horas, "likes": v["likes"], "com": v["comments"], "nuevo": "-3d-" in f.name or "-rb-" in f.name, "hora": (dt.datetime.fromisoformat(v["published"].replace("Z", "+00:00")).hour - 3) % 24, "hecho": (s.get("result") or {}).get("rendered_at", "")})
    return out


def rasgos(q, vueltas=1000):
    rnd, out = random.Random(1), []
    for n, f in RASGOS.items():
        a, b = [r["m"] for r in q if f(r)], [r["m"] for r in q if not f(r)]
        if min(len(a), len(b)) < 8:
            continue
        dif, z, k = st.mean(a) - st.mean(b), a + b, 0
        for _ in range(vueltas):
            rnd.shuffle(z)
            k += abs(st.mean(z[:len(a)]) - st.mean(z[len(a):])) >= abs(dif)
        out.append((math.exp(dif), n, len(a), k / vueltas))
    return sorted(out, reverse=True)


ARRANQUE = "2026-12-29T07:00Z"  # los renders desde esta hora abren con el protagonista de cerca y el subtítulo ya escrito


def parejo(rs):
    """Comparación justa: vistas a la misma cantidad de horas (data/stats/horas.json lo junta yt.stats)."""
    f = ROOT / "data" / "stats" / "horas.json"
    H = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    md = ["", "## A igual cantidad de horas (sólo estilo nuevo, canales que ya arrancaron)", "",
          "Cada Short contra la mediana de su canal a esa misma hora. «Rompió la pared» = 40 % o más por encima (casi todos frenan cerca de las 1.000).", "",
          "| Grupo | Horas | Shorts | Rinde (mediana) | Rompieron la pared |", "|---|---|---|---|---|"]
    grupos = {"28-31 s": lambda r: r["secs"] <= 31, "32-37 s": lambda r: 32 <= r["secs"] <= 37, "38 s o más": lambda r: r["secs"] >= 38,
              "arranque nuevo": lambda r: r["hecho"] >= ARRANQUE, "arranque de antes": lambda r: r["hecho"] < ARRANQUE}
    for h in ("24", "48"):
        por = collections.defaultdict(list)
        for r in rs:
            if r["nuevo"] and h in H.get(r["id"], {}):
                por[r["c"]].append({**r, "x": H[r["id"]][h]})
        q = []
        for g in por.values():
            med = st.median(r["x"] for r in g)
            if len(g) >= 4 and med >= ARRANCAN:
                q += [{**r, "x": r["x"] / med} for r in g]
        for n, f in grupos.items():
            v = [r["x"] for r in q if f(r)]
            if v:
                md.append(f"| {n} | {h} | {len(v)} | x{st.median(v):.2f} | {sum(x >= 1.4 for x in v)} de {len(v)} |")
    return md


FRANJAS = (("madrugada (0-7)", 0, 7), ("mañana (7-12)", 7, 12), ("tarde (12-18)", 12, 18), ("noche (18-24)", 18, 24))  # hora argentina


def por_hora(rs):
    """¿A qué hora conviene publicar? Vistas a las 24 h de salir, por franja y por canal, contra la mediana del canal."""
    f = ROOT / "data" / "stats" / "horas.json"
    H = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    md = ["", "## Hora de salida (hora argentina), vistas a las 24 h", "",
          "Contra la mediana del propio canal. Con menos de 5 Shorts en la franja es sólo una pista. Entre paréntesis, cuántos Shorts.", "",
          "| Canal | Mediana | " + " | ".join(n for n, *_ in FRANJAS) + " |", "|---|---|" + "---|" * len(FRANJAS)]
    por = collections.defaultdict(list)
    for r in rs:
        if "24" in H.get(r["id"], {}):
            por[r["c"]].append((r["hora"], H[r["id"]]["24"]))
    for c, q in sorted(por.items()):
        med = st.median(x for _, x in q)
        if len(q) < 6 or med < 50:
            continue
        cel = []
        for _, a, b in FRANJAS:
            v = [x for h, x in q if a <= h < b]
            cel.append(f"x{st.median(v) / med:.2f} ({len(v)})" if len(v) >= 2 else "—")
        md.append(f"| {c} | {med:.0f} | " + " | ".join(cel) + " |")
    return md


def arranque(q):
    """Cuánto tardó cada canal en despegar y qué pasó con lo publicado antes. Despegue = primer Short de tres seguidos con 300 vistas o más."""
    md = ["", "## Arranque en frío", "", "Despegue = primer Short de tres seguidos con 300 vistas o más. Lo que salió antes casi nunca levanta después: si es bueno, conviene reestrenarlo "
          "(versión nueva, la vieja en privado) cuando el canal ya despegó.", "", "| Canal | Días hasta despegar | Shorts antes | De esos, hoy con 300 o más |", "|---|---|---|---|"]
    frios = []
    for c in sorted({r["c"] for r in q}):
        rs = sorted([r for r in q if r["c"] == c], key=lambda r: -r["h"])
        i = next((i for i in range(len(rs) - 2) if all(r["v"] >= 300 for r in rs[i:i + 3])), None)
        antes = rs[:i] if i is not None else rs
        dias = f"{(rs[0]['h'] - rs[i]['h']) / 24:.0f}" if i is not None else f"todavía no ({rs[0]['h'] / 24:.0f} hasta hoy)"
        md.append(f"| {c} | {dias} | {len(antes)} | {sum(r['v'] >= 300 for r in antes)} |")
        if i is not None and c.startswith("roblox"):
            frios += [f"- {c} · {r['v']} vistas · [{r['t']}](https://youtu.be/{r['id']})" for r in antes if r["v"] < 50]
    return md + (["", "Para reestrenar:", *frios] if frios else [])


def main():
    todos = [r for r in videos() if r["h"] >= 24 and r["secs"] <= 180]
    grupo = collections.defaultdict(list)
    for r in todos:
        grupo[r["c"]].append(r)
    md = [f"# Qué funciona en nuestros canales — {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC", "",
          "Lo arma `python -m yt.aprende`. «x2,0» = el doble de la mediana de los últimos 40 Shorts de ese canal (con 24 h o más publicados).", ""]
    usar = []
    for c, rs in sorted(grupo.items()):
        rs = sorted(rs, key=lambda r: r["h"])[:40]
        nue = [r for r in rs if r["nuevo"]]
        if len(nue) >= 4 and st.median(r["v"] for r in nue) > 3 * st.median(r["v"] for r in rs):
            rs = nue  # el canal arrancó con el estilo nuevo: lo de antes no sirve de vara
        med = st.median(r["v"] for r in rs)
        ult = [r for r in rs if r["h"] < 24 * 5]
        md.append(f"## {c}: mediana {med:.0f} vistas" + (f" · últimos 4 días {st.mean(r['v'] for r in ult):.0f} de media en {len(ult)} Shorts" if ult else ""))
        if med < 50:
            md += ["Todavía no arranca: con tan pocas vistas no se puede comparar un video con otro.", ""]
            continue
        for r in sorted(rs, key=lambda r: -r["v"])[:5]:
            md.append(f"- x{r['v'] / med:.1f} · {r['v']} vistas · {r['secs']} s · [{r['t']}](https://youtu.be/{r['id']})")
        flojos = [r for r in rs if r["v"] < med * .4 and r["h"] >= 48]
        if flojos:
            md.append("- Flojos: " + "; ".join(f"{r['t']} ({r['v']}, {r['secs']} s)" for r in sorted(flojos, key=lambda r: r["v"])[:4]))
        md.append("")
        if med >= ARRANCAN:
            for est in (True, False):
                g = [r for r in rs if r["nuevo"] == est]
                if len(g) >= 4:
                    m = st.median(r["v"] for r in g)
                    usar += [{**r, "m": math.log((r["v"] + 20) / (m + 20))} for r in g]
    md += [f"## Rasgos de los que rinden ({len(usar)} Shorts de los canales que ya arrancaron)", "",
           "Cada uno contra los de su canal y su estilo. «Azar» = probabilidad de ver esa diferencia por pura casualidad: sólo tomar en serio las de menos de 5 %.", "",
           "| Rasgo | Videos | Rinde | Azar |", "|---|---|---|---|"]
    md += [f"| {n} | {k} | x{x:.2f} | {100 * p:.0f} % |" for x, n, k, p in rasgos(usar)] if len(usar) > 30 else ["| (pocos datos) | | | |"]
    md += parejo([r for r in todos if r["h"] < 24 * 21])
    md += por_hora([r for r in todos if r["h"] < 24 * 21 and r["nuevo"]])
    md += arranque(todos)
    (ROOT / "data" / "aprendizaje.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()

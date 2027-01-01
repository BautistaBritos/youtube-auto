"""Video largo de Roblox con historias que ya existen como Shorts: python3 -m scripts.generadores.roblox_largo <clave> <es|en> <AAAA-MM-DDTHH:MM>
Los textos están en roblox_largos.json: {clave: {partes: [ids], es: {t, d, mini, titulos}, en: {...}}}. La primera y la última parte son la apertura y el cierre.
En los capítulos se corta la frase puente del final y el «suscribite» (salvo en el primero).
"""
import json
import sys
from pathlib import Path

from .roblox_cola import FIN, HS, TG


def main(k, g, cuando):
    T = json.loads(Path("scripts/generadores/roblox_largos.json").read_text(encoding="utf-8"))[k]
    m, partes = T[g], []
    for i, p in enumerate(T["partes"]):
        d = json.loads(Path(f"scripts/tres/{p}-{g}.json").read_text(encoding="utf-8"))
        q = {"titulo": m["titulos"][i], "escena": p, "lineas": d["lineas"], "audio": f"previews/tres/voz/{p}-{g}/{d['voces'][0][0]}", "corta": []}
        assert Path(q["audio"] + ".json").exists(), q["audio"]
        if 0 < i < len(T["partes"]) - 1:
            sus = [j for j, x in enumerate(d["lineas"]) if x.lower().startswith(("suscribite", "subscribe"))]
            q |= {"num": i, "corta": ([] if i == 1 else sus) + [-1]}
            if T.get("rotulo"):  # «PUERTA 3» en vez de «DÍA 3»
                q["rotulo"] = T["rotulo"][g]
        partes.append(q)
    tags = list(dict.fromkeys(x.strip() for x in (m["tg"] + "," + TG[g]).split(",")))
    while sum(len(t) + 3 for t in tags) > 455:
        tags.pop()
    o = {"id": f"{cuando[:10]}-largo-{k}-{g}", "channel": f"roblox-{g}", "engine": "tres", "title": m["t"], "description": m["d"] + "\n\n" + FIN[g],
         "hashtags": ["#" + h for h in dict.fromkeys((m["hs"] + " " + HS[g]).split())][:15], "tags": tags, "mini": m["mini"], "thumbnail_text": " ".join(m["mini"]["texto"]),
         "publish_at": cuando + ":00Z", "voz": d["voces"][0], "partes": partes, "segments": [], "shorts": []}
    f = Path(f"scripts/queue/roblox-{g}/{o['id']}.json")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f, len(m["t"]), sum(len(x.split()) for p in partes for x in p["lineas"]), "palabras")


if __name__ == "__main__":
    main(*sys.argv[1:])

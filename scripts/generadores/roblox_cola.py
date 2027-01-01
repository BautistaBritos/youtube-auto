"""Cola de los canales de Roblox: python3 -m scripts.generadores.roblox_cola <id-lang> <AAAA-MM-DDTHH:MM> ...
Los textos de YouTube de cada episodio están en scripts/generadores/roblox_textos.json: {id: {es: {t,h,d,hs,tg}, en: {...}}, n: número de la serie}.
"""
import json
import sys
from pathlib import Path

T = json.loads(Path("scripts/generadores/roblox_textos.json").read_text(encoding="utf-8"))
HS = {"es": "roblox cuentosinfantiles cuentosparaniños historiasderoblox robloxespañol robloxshorts tinocubo animacion3d shorts", "en": "roblox robloxstory robloxstories robloxshorts robloxanimation tinocube 3danimation shorts"}
TG = {"es": "cuentos infantiles, cuentos para niños animados, cuentos cortos para niños, dibujos animados para niños, roblox, historias de roblox, roblox en español, cuentos de roblox, roblox para niños, roblox shorts, animacion de roblox, tino cubo, juegos de roblox, roblox animado, roblox gracioso",
      "en": "roblox, roblox story, roblox stories, roblox animation, roblox shorts, funny roblox, roblox short story, roblox for kids, tino cube, roblox games, animated roblox story, roblox cartoon, roblox movie"}
FIN = {"es": "Historia original de ficción con personajes propios, hecha por fans. No es contenido oficial de Roblox.", "en": "An original fictional story with our own characters, made by fans. Not official Roblox content."}
CUENTO = {"es": "Un cuento animado para chicos, con Tino, Luna y todo el pueblo.", "en": ""}  # los canales chicos «para niños» que explotan se presentan como cuento (1/1, data/outliers)
SERIE = {"es": "Historias de Roblox", "en": "Roblox Stories"}


def main(a):
    for idl, cuando in zip(a[::2], a[1::2]):
        k, g = idl.rsplit("-", 1)
        m, d = T[k][g], json.loads(Path(f"scripts/tres/{idl}.json").read_text(encoding="utf-8"))
        tags, n = [], 0
        for t in (x.strip() for x in (m["tg"] + "," + TG[g]).split(",")):
            c = len(t) + (2 if " " in t else 0) + 1
            if t and t not in tags and n + c <= 455:
                tags.append(t)
                n += c
        hs = ["#" + h for h in dict.fromkeys((m["hs"] + " " + HS[g]).split())][:15]
        desc = "\n\n".join(x for x in (m["d"], CUENTO[g], FIN[g]) if x)
        o = {"id": f"{cuando[:10]}-rb-{idl}", "channel": f"roblox-{g}", "engine": "tres", "title": m["t"], "description": desc, "hashtags": hs, "tags": tags, "segments": [],
             "shorts": [{"title": m["t"], "hook": m["h"], "description": desc, "escena": k, "voz": d["voces"][0], "lineas": d["lineas"], "credits": [],
                         **({"historia": True} if sum(len(x.split()) for x in d["lineas"]) > 125 else {})}],
             "serie": {"name": SERIE[g], "n": T[k]["n"]}, "publish_at": cuando + ":00Z"}
        p = Path(f"scripts/queue/roblox-{g}/{o['id']}.json")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(o, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(p, len(m["t"]), n, len(hs))


if __name__ == "__main__":
    main(sys.argv[1:])

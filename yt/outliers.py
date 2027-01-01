"""Busca "outliers": videos recientes con muchas vistas en canales CHICOS (el tema/formato funciona solo, no por la fama del canal).

Para cada nicho y búsqueda: videos de los últimos N días ordenados por vistas, se queda con los de canales con pocos
suscriptores y muchas vistas. Deja data/outliers/latest.json y latest.md (lo usa la gestión diaria para elegir temas).
Cada búsqueda gasta 100 de cuota de la API (una subida gasta 1.600): por eso son pocas y repartidas entre canales.

  python -m yt.outliers [dias] [nicho ...]     (con nichos: actualiza solo esos y deja los demás como estaban)
"""
import datetime as dt
import json
import statistics
import sys

from .config import ROOT, load_channel
from .upload import client, credentials_for

MAX_SUBS = 10000      # canal chico
MIN_VIEWS = 50000     # video que explotó igual
BUSQUEDAS = {  # nicho: (canal cuya credencial se usa, [(búsqueda, idioma)])
    "futbol": ("futbol-es", [("futbol curiosidades", "es"), ("historia del futbol", "es"), ("messi cristiano", "es"),
                            ("football facts", "en"), ("football story", "en")]),
    "misterios": ("misterios-es", [("misterios de la historia", "es"), ("historia real", "es"),
                                  ("history mystery", "en"), ("history facts", "en")]),
    "stickman": ("stickman-es", [("sobrevivirias", "es"), ("stickman historia", "es"),
                                ("could you survive", "en"), ("stickman history", "en")]),
    "anime": ("anime-es", [("anime curiosidades", "es"), ("dragon ball curiosidades", "es"), ("anime facts", "en"), ("one piece facts", "en")]),
    "roblox": ("roblox-es", [("historias de roblox", "es"), ("roblox animacion", "es"), ("roblox story", "en"), ("roblox animation funny", "en"), ("brookhaven story", "en"), ("roblox sad story", "en")]),
    "infantil": ("roblox-en", [("cuentos para niños animados", "es"), ("kids story animation shorts", "en"), ("roblox for kids", "en")]),  # ¿un canal chico «para niños» puede explotar?
}


def multiplo(yt, x):
    """(mediana de sus últimos 30 videos, veces que este la superó). Cuesta 2 de cuota. Con menos de 4 videos no dice nada.
    Piso de 100: un canal con mediana 2 inflaría cualquier número."""
    try:
        r = yt.playlistItems().list(part="contentDetails", playlistId="UU" + x["ch"][2:], maxResults=30).execute()
        ids = [i["contentDetails"]["videoId"] for i in r.get("items", []) if i["contentDetails"]["videoId"] != x["id"]]
        vs = [int(v["statistics"].get("viewCount", 0)) for v in yt.videos().list(part="statistics", id=",".join(ids)).execute().get("items", [])]
        med = statistics.median(vs) if len(vs) >= 4 else None
        return (round(med), round(x["views"] / max(med, 100), 1)) if med is not None else (None, None)
    except Exception as e:  # noqa: BLE001
        print("sin mediana:", x["channel"], str(e)[:80])
        return None, None


def main(argv):
    dias = int(argv[0]) if argv else 30
    desde = (dt.datetime.utcnow() - dt.timedelta(days=dias)).strftime("%Y-%m-%dT%H:%M:%SZ")
    hace90 = (dt.datetime.utcnow() - dt.timedelta(days=90)).strftime("%Y-%m-%d")
    res = {"generated": dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%MZ"), "days": dias, "niches": {}}
    solo, previo = argv[1:], ROOT / "data" / "outliers" / "latest.json"
    if solo and previo.exists():
        viejo = json.loads(previo.read_text(encoding="utf-8"))
        res["niches"], res["kids"] = viejo.get("niches", {}), viejo.get("kids", {})
    for nicho, (ch_id, qs) in BUSQUEDAS.items():
        if solo and nicho not in solo:
            continue
        cred = credentials_for(load_channel(ch_id))
        if not cred:
            continue
        yt = client(cred)
        vistos, out, todos = set(), [], []
        for q, lang in qs:
            r = yt.search().list(part="snippet", q=q, type="video", order="viewCount", publishedAfter=desde,
                                 relevanceLanguage=lang, maxResults=50).execute()
            ids = [i["id"]["videoId"] for i in r.get("items", []) if i["id"]["videoId"] not in vistos]
            vistos.update(ids)
            if not ids:
                continue
            vids = yt.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids)).execute().get("items", [])
            chs = {c["id"]: c for c in yt.channels().list(part="statistics,snippet", id=",".join(
                {v["snippet"]["channelId"] for v in vids})).execute().get("items", [])}
            for v in vids:
                c = chs.get(v["snippet"]["channelId"], {})
                subs = int(c.get("statistics", {}).get("subscriberCount", 0) or 0)
                views = int(v["statistics"].get("viewCount", 0))
                kids, creado = v.get("status", {}).get("madeForKids"), c.get("snippet", {}).get("publishedAt", "")[:10]
                todos.append((bool(kids), subs <= MAX_SUBS and views >= MIN_VIEWS, creado >= hace90))
                if subs <= MAX_SUBS and views >= MIN_VIEWS:
                    out.append({"q": q, "lang": lang, "id": v["id"], "title": v["snippet"]["title"], "views": views,
                                "ch": v["snippet"]["channelId"],
                                "channel": c.get("snippet", {}).get("title", ""), "subs": subs,
                                "ratio": round(views / max(subs, 1)), "dur": v["contentDetails"]["duration"],
                                "published": v["snippet"]["publishedAt"][:10],
                                "kids": kids, "canal_creado": creado})
        res.setdefault("kids", {})[nicho] = {"videos": len(todos), "para_ninos": sum(k for k, _, _ in todos), "chicos": sum(c for _, c, _ in todos),
                                             "chicos_para_ninos": sum(k and c for k, c, _ in todos), "chicos_nuevos": sum(c and n for _, c, n in todos),
                                             "chicos_nuevos_para_ninos": sum(k and c and n for k, c, n in todos)}
        out = sorted(out, key=lambda x: -x["views"])[:30]
        for x in out:  # cuántas veces superó a la mediana de su propio canal: separa el buen tema del canal que ya venía fuerte
            x["mediana"], x["multiplo"] = multiplo(yt, x)
        res["niches"][nicho] = sorted(out, key=lambda x: -(x["multiplo"] or 0))
    d = ROOT / "data" / "outliers"
    d.mkdir(parents=True, exist_ok=True)
    (d / "latest.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# Outliers (canales ≤{MAX_SUBS} subs, videos ≥{MIN_VIEWS} vistas, últimos {dias} días) — {res['generated']}"]
    for n, items in res["niches"].items():
        md.append(f"\n## {n}")
        k = res.get("kids", {}).get(n)
        if k:
            md.append(f"Marcados «para niños»: {k['para_ninos']} de {k['videos']} encontrados; {k['chicos_para_ninos']} de {k['chicos']} en canales chicos que explotaron; "
                      f"{k['chicos_nuevos_para_ninos']} de {k['chicos_nuevos']} en canales chicos creados hace menos de 90 días.\n")
        md += [f"- {('x%s su canal · ' % x['multiplo']) if x.get('multiplo') else ''}{x['views']:,} vistas · {x['subs']:,} subs · {x['dur']} · [{x['title']}](https://youtu.be/{x['id']}) — {x['channel']}{' (creado ' + x['canal_creado'] + ')' if x.get('canal_creado') else ''}{' · PARA NIÑOS' if x.get('kids') else ''}"
               for x in items]
    (d / "latest.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

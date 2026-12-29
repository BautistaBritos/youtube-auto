"""Estadísticas de los videos de cada canal (vistas, likes, comentarios) -> data/stats/latest.json.

Sirve para ver qué temas y formatos funcionan y decidir qué hacer después.
"""
import datetime as dt
import json
import re

from .config import ROOT, all_channels
from .upload import client, credentials_for


def _dur(s):
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", s or "")
    h, mi, se = (int(x or 0) for x in m.groups()) if m else (0, 0, 0)
    return h * 3600 + mi * 60 + se


def marcas(antes, ahora, m):
    """Vistas justo a las 12, 24 y 48 h de publicado (interpolando entre dos lecturas): lo único justo para comparar un Short con otro."""
    lee = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    for c, x in ahora["channels"].items():
        viejo = {v["id"]: v for v in antes.get("channels", {}).get(c, {}).get("videos", [])}
        for v in x["videos"]:
            a = viejo.get(v["id"])
            if x.get("stale") or not a or v.get("privacy") != "public" or a.get("privacy") != "public":
                continue
            h0, h1 = ((lee(d["generated"]) - lee(v["published"])).total_seconds() / 3600 for d in (antes, ahora))
            for h in (12, 24, 48):
                if h0 <= h <= h1 and 0 < h1 - h0 < 8:
                    m.setdefault(v["id"], {})[str(h)] = round(a["views"] + (v["views"] - a["views"]) * (h - h0) / (h1 - h0))
    return m


def main():
    out = {"generated": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "channels": {}}
    lp = ROOT / "data" / "stats" / "latest.json"
    antes = json.loads(lp.read_text(encoding="utf-8")) if lp.exists() else {}
    prev = antes.get("channels", {})
    for ch in all_channels():
        cred = credentials_for(ch)
        if not cred:
            continue
        retirados = set()
        for f in (ROOT / "scripts" / "done" / ch["id"]).glob("*.json"):
            r = json.loads(f.read_text(encoding="utf-8")).get("result") or {}
            retirados |= set(r.get("short_ids") or []) if r.get("reemplazado_por") else set()
        arch = ROOT / "data" / "archivo" / f"{ch.get('reemplaza_a')}.json"   # canal reconvertido: lo viejo no va al panel
        if arch.exists():
            retirados |= {v["id"] for v in json.loads(arch.read_text(encoding="utf-8"))["videos"]}
        try:
            yt = client(cred)
            c = yt.channels().list(part="contentDetails,statistics,snippet", mine=True).execute()["items"][0]
            pl = c["contentDetails"]["relatedPlaylists"]["uploads"]
            ids, tok = [], None
            while len(ids) < 1000:
                r = yt.playlistItems().list(part="contentDetails", playlistId=pl, maxResults=50, pageToken=tok).execute()
                ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
                tok = r.get("nextPageToken")
                if not tok:
                    break
            ids = list(dict.fromkeys(ids))  # la lista de subidas a veces repite un video
            vids = []
            for k in range(0, len(ids), 50):
                r = yt.videos().list(part="snippet,statistics,contentDetails,status", id=",".join(ids[k:k + 50])).execute()
                for v in r.get("items", []):
                    st = v.get("statistics", {})
                    vids.append({"id": v["id"], "title": v["snippet"]["title"], "published": v["snippet"]["publishedAt"],
                                 "secs": _dur(v["contentDetails"]["duration"]), "views": int(st.get("viewCount", 0)),
                                 "likes": int(st.get("likeCount", 0)), "comments": int(st.get("commentCount", 0)),
                                 "privacy": v["status"].get("privacyStatus"), "sale": v["status"].get("publishAt"), "upload": v["status"].get("uploadStatus"),
                                 "kids": v["status"].get("madeForKids"), "rejection": v["status"].get("rejectionReason"),
                                 "region": v["contentDetails"].get("regionRestriction"), "lang": v["snippet"].get("defaultAudioLanguage")})
            vids = [v for v in vids if v["id"] not in retirados]  # reemplazados por una versión más corta: quedan privados, no van al panel
            vids.sort(key=lambda v: -v["views"])
            s = c["statistics"]
            out["channels"][ch["id"]] = {"subs": int(s.get("subscriberCount", 0)), "views": int(s.get("viewCount", 0)),
                                         "videos": vids}
            print(f"{ch['id']}: {s.get('subscriberCount')} subs, {s.get('viewCount')} vistas, {len(vids)} videos")
            for v in vids[:8]:
                print(f"   {v['views']:>7}  {'S' if v['secs'] <= 180 else 'L'}  {v['title'][:70]}")
        except Exception as e:  # noqa: BLE001
            print(f"✗ {ch['id']}: {str(e)[:200]}")
            if ch["id"] in prev:  # sin cuota o error de la API: dejar el último dato conocido (nunca "desaparecer" un canal)
                out["channels"][ch["id"]] = {**prev[ch["id"]], "stale": True}
    p = ROOT / "data" / "stats"
    p.mkdir(parents=True, exist_ok=True)
    if antes.get("generated"):
        hp = p / "horas.json"
        m = marcas(antes, out, json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else {})
        hp.write_text(json.dumps(m, separators=(",", ":"), sort_keys=True).replace("},", "},\n"), encoding="utf-8")
    (p / "latest.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()

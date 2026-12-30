"""Reconversión de un canal: guarda la lista de lo que tenía y deja esos videos privados (y sin fecha de salida). No borra nada.

  python -m yt.archivo roblox-en            # primero lo programado, después lo público
  python -m yt.archivo roblox-en --volver   # deshacer: lo que era público vuelve a ser público
La lista queda en data/archivo/<canal viejo>.json. Sólo toca los videos anteriores a la primera corrida.
"""
import datetime as dt
import json
import sys

from .config import ROOT, load_channel
from .retirados import saca_fecha
from .upload import client, credentials_for


def lista(yt, extra=()):   # extra: ids que la lista de subidas de YouTube a veces no trae
    pl = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, tok = [], None
    while True:
        r = yt.playlistItems().list(part="contentDetails", playlistId=pl, maxResults=50, pageToken=tok).execute()
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        tok = r.get("nextPageToken")
        if not tok:
            break
    ids, out = list(dict.fromkeys([*ids, *extra])), []
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part="snippet,status,statistics", id=",".join(ids[k:k + 50])).execute().get("items", []):
            out.append({"id": v["id"], "titulo": v["snippet"]["title"], "estado": v["status"]["privacyStatus"],
                        "sale": v["status"].get("publishAt"), "vistas": int(v.get("statistics", {}).get("viewCount", 0))})
    return out


def main(chid, volver=False):
    ch = load_channel(chid)
    f = ROOT / "data" / "archivo" / f"{ch['reemplaza_a']}.json"
    yt = client(credentials_for(ch))
    extra = [v["id"] for v in json.loads(f.read_text(encoding="utf-8"))["videos"]] if f.exists() else []
    ahora = {v["id"]: v for v in lista(yt, extra)}
    f.parent.mkdir(parents=True, exist_ok=True)
    if not f.exists():
        f.write_text(json.dumps({"canal": ch["reemplaza_a"], "id_canal": yt.channels().list(part="id", mine=True).execute()["items"][0]["id"], "fecha": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
                                 "videos": list(ahora.values())}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    viejos = json.loads(f.read_text(encoding="utf-8"))["videos"]
    kids = False   # los viejos no eran para chicos: se deja la declaración que tenían

    def pone(vid, p):
        yt.videos().update(part="status", body={"id": vid, "status": {"embeddable": True, "selfDeclaredMadeForKids": kids, "privacyStatus": p}}).execute()

    sin_kids = {**ch, "upload": {**ch["upload"], "made_for_kids": False}}
    hechos = quedan = 0
    try:
        for v in sorted(viejos, key=lambda v: v["sale"] or "9"):
            a = ahora.get(v["id"])
            if not a:
                continue
            if volver:
                if v["estado"] == "public" and a["estado"] != "public":
                    pone(v["id"], "public")
                    hechos += 1
                continue
            if a["sale"]:
                if (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=365)).isoformat() < a["sale"]:
                    continue
                saca_fecha(yt, v["id"], sin_kids)
                hechos += 1
            elif a["estado"] != "private":
                pone(v["id"], "private")
                hechos += 1
    except Exception as e:  # noqa: BLE001
        print("✗ se cortó:", str(e)[:250])
    ahora = lista(yt, extra)
    ids = {v["id"] for v in viejos}
    quedan = [v for v in ahora if v["id"] in ids and (v["estado"] != "private" or (v["sale"] or "9") < "2028")]
    print(f"{chid}: {hechos} cambiados; de los {len(viejos)} viejos quedan visibles o con fecha: {len(quedan)}")
    return len(quedan) and not volver


if __name__ == "__main__":
    volver = "--volver" in sys.argv
    raise SystemExit(1 if [c for c in sys.argv[1:] if not c.startswith("--") and main(c, volver)] else 0)

"""Datos públicos de videos de referencia (para estudiar por qué funcionan): título, vistas, likes, comentarios,
duración, canal, descripción, tags y la miniatura. Uso: REF_IDS="id1 id2" python -m yt.referencias
Sólo para análisis: no se reutiliza nada de esos videos."""
import json
import os
import re

import requests

from .config import ROOT, all_channels
from .upload import client, credentials_for

P = ROOT / "data" / "referencias"


def main():
    ids = [re.sub(r".*(?:shorts/|v=|youtu\.be/)", "", x).split("?")[0].split("&")[0] for x in os.environ.get("REF_IDS", "").split()]
    ids = [i for i in ids if i]
    if not ids:
        return
    P.mkdir(parents=True, exist_ok=True)
    cred = next(c for c in (credentials_for(ch) for ch in all_channels()) if c)
    yt = client(cred)
    r = yt.videos().list(part="snippet,statistics,contentDetails", id=",".join(ids)).execute()
    for it in r.get("items", []):
        sn, st = it["snippet"], it.get("statistics", {})
        ch = yt.channels().list(part="snippet,statistics", id=sn["channelId"]).execute()["items"][0]
        d = {"id": it["id"], "titulo": sn["title"], "canal": sn["channelTitle"], "publicado": sn["publishedAt"],
             "duracion": it["contentDetails"]["duration"], "vistas": int(st.get("viewCount", 0)), "likes": int(st.get("likeCount", 0)),
             "comentarios": int(st.get("commentCount", 0)), "descripcion": sn.get("description", ""), "tags": sn.get("tags", []),
             "canal_subs": ch["statistics"].get("subscriberCount"), "canal_videos": ch["statistics"].get("videoCount"),
             "canal_desc": ch["snippet"].get("description", "")[:500]}
        th = sn["thumbnails"].get("maxres") or sn["thumbnails"].get("high")
        try:
            (P / f"{it['id']}.jpg").write_bytes(requests.get(th["url"], timeout=30).content)
        except Exception:  # noqa: BLE001
            pass
        (P / f"{it['id']}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        print(d["titulo"], d["vistas"], d["likes"], d["comentarios"])


if __name__ == "__main__":
    main()

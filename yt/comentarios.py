"""Junta los comentarios de los 6 canales -> data/comentarios/todos.json y latest.md.

Sirve para responder pedidos del público (p. ej. «hacé un video de X») con Shorts rápidos.
"""
import datetime as dt
import json
import os

from .config import ROOT, all_channels
from .upload import client, credentials_for

P = ROOT / "data" / "comentarios"


def main():
    P.mkdir(parents=True, exist_ok=True)
    fp = P / "todos.json"
    todos = json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else {}
    titulos = {}
    sp = ROOT / "data" / "stats" / "latest.json"
    if sp.exists():
        for c in json.loads(sp.read_text(encoding="utf-8"))["channels"].values():
            titulos.update({v["id"]: v["title"] for v in c["videos"]})
    for ch in all_channels():
        cred = credentials_for(ch)
        if not cred:
            continue
        try:
            yt = client(cred)
            cid = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
            kw = dict(part="snippet", allThreadsRelatedToChannelId=cid, maxResults=100, order="time", textFormat="plainText")
            try:  # token nuevo (con permiso de comentarios)
                r = client(cred, comments=True).commentThreads().list(**kw).execute()
            except Exception:  # noqa: BLE001
                if not os.environ.get("YT_API_KEY"):
                    raise
                from googleapiclient.discovery import build  # o una clave de API: sólo lectura
                r = build("youtube", "v3", developerKey=os.environ["YT_API_KEY"], cache_discovery=False).commentThreads().list(**kw).execute()
            n = 0
            for it in r.get("items", []):
                s = it["snippet"]["topLevelComment"]["snippet"]
                vid = it["snippet"].get("videoId", "")
                if it["id"] not in todos:
                    n += 1
                todos[it["id"]] = {"canal": ch["id"], "video": vid, "titulo": titulos.get(vid, ""),
                                   "autor": s.get("authorDisplayName", ""), "texto": s.get("textDisplay", ""),
                                   "likes": s.get("likeCount", 0), "respuestas": it["snippet"].get("totalReplyCount", 0),
                                   "fecha": s.get("publishedAt", "")}
            print(f"{ch['id']}: {len(r.get('items', []))} comentarios ({n} nuevos)")
        except Exception as e:  # noqa: BLE001
            print(f"✗ {ch['id']}: {str(e)[:200]}")
    fp.write_text(json.dumps(todos, ensure_ascii=False, indent=1), encoding="utf-8")
    hace = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=14)).strftime("%Y-%m-%d")
    rec = sorted((c for c in todos.values() if c["fecha"] >= hace), key=lambda c: c["fecha"], reverse=True)
    lines = ["# Comentarios de las últimas 2 semanas", "",
             "Pedidos del público = ideas de Shorts rápidos (responder haciéndolos).", ""]
    for c in rec:
        lines.append(f"- **{c['canal']}** {c['fecha'][:10]} · 👍{c['likes']} · «{c['texto'][:300]}» "
                     f"— en [{c['titulo'][:60] or c['video']}](https://youtu.be/{c['video']})")
    (P / "latest.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

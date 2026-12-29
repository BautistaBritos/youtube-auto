"""Escribe en YouTube con la cuenta de cada canal (necesita los tokens nuevos, con permiso de comentarios):

1) En cada video subido en los últimos 3 días, deja un comentario con la pregunta del guion
   (comment_q) + «comentá qué querés ver en el próximo video». Fijarlo (pin) no se puede por API: eso es a mano.
2) Responde los comentarios que estén en data/comentarios/respuestas.json ({"id_comentario": "texto"}),
   que escribe la tarea diaria después de leer data/comentarios/latest.md. Pocas por día, nada de spam.

Lo hecho queda en data/comentarios/hechos.json para no repetir. Dar like o corazón a comentarios: YouTube no lo permite por API.
"""
import datetime as dt
import json

from .config import ROOT, all_channels
from .upload import client, credentials_for

P = ROOT / "data" / "comentarios"
CIERRE = {"es": "👇 Y comentá qué querés ver en el próximo video: los más pedidos los hacemos.",
          "en": "👇 And comment what you want to see next: we make the most requested ones."}
MAX_RESP = 15


def mios(yt, vid, cid):
    """Comentarios principales del propio canal en un video (más viejo primero)."""
    r = yt.commentThreads().list(part="snippet", videoId=vid, maxResults=100, order="time").execute()
    out = [it for it in r.get("items", [])
           if it["snippet"]["topLevelComment"]["snippet"].get("authorChannelId", {}).get("value") == cid]
    return sorted(out, key=lambda it: it["snippet"]["topLevelComment"]["snippet"]["publishedAt"])


def ya_comento(yt, vid, cid):
    return bool(mios(yt, vid, cid))


def deduplicar():
    """Borra copias repetidas de NUESTRA pregunta (mismo texto) y deja la primera."""
    hechos = json.loads((P / "hechos.json").read_text(encoding="utf-8"))
    for ch in all_channels():
        cred = credentials_for(ch)
        if not cred or ch.get("upload", {}).get("made_for_kids"):   # los videos para chicos no tienen comentarios
            continue
        try:
            yt = client(cred, comments=True)
            cid = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
            ids = set(hechos["videos"]) & set(_videos_del_canal(ch))
            borrados = 0
            for vid in ids:
                vistos = set()
                for it in mios(yt, vid, cid):
                    sn = it["snippet"]["topLevelComment"]["snippet"]
                    txt = sn.get("textOriginal") or sn.get("textDisplay", "")
                    if txt in vistos:
                        yt.comments().delete(id=it["snippet"]["topLevelComment"]["id"]).execute()
                        borrados += 1
                    vistos.add(txt)
            print(f"{ch['id']}: {borrados} copias borradas")
        except Exception as e:  # noqa: BLE001
            print(f"✗ {ch['id']}: {str(e)[:200]}")


def _videos_del_canal(ch):
    out = []
    for f in (ROOT / "scripts" / "done" / ch["id"]).glob("*.json"):
        r = json.loads(f.read_text(encoding="utf-8")).get("result") or {}
        out += ([r["video_id"]] if r.get("video_id") else []) + list(r.get("short_ids") or [])
    return out


def main():
    P.mkdir(parents=True, exist_ok=True)
    hp = P / "hechos.json"
    hechos = json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else {"videos": [], "respuestas": []}
    rp = P / "respuestas.json"
    resp = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {}
    todos = json.loads((P / "todos.json").read_text(encoding="utf-8")) if (P / "todos.json").exists() else {}
    hace = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=3)).strftime("%Y-%m-%dT")
    for ch in all_channels():
        cred = credentials_for(ch)
        if not cred or ch.get("upload", {}).get("made_for_kids"):   # los videos para chicos no tienen comentarios
            continue
        lang = ch.get("language", "es")
        try:
            yt = client(cred, comments=True)
            cid = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
            n = 0
            for f in sorted((ROOT / "scripts" / "done" / ch["id"]).glob("*.json")):
                d = json.loads(f.read_text(encoding="utf-8"))
                res = d.get("result") or {}
                if (res.get("rendered_at") or "") < hace or res.get("reemplazado_por"):
                    continue
                ids = ([res["video_id"]] if res.get("video_id") else []) + list(res.get("short_ids") or [])
                q = d.get("comment_q") or ((d.get("shorts") or [{}])[0].get("comment_q"))
                ahora = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                for vid in ids:
                    if vid in hechos["videos"] or not q:
                        continue
                    if (res.get("publish_at") or {}).get(vid, "") > ahora:
                        continue  # programado (todavía privado): la pregunta va cuando se publique
                    try:
                        if ya_comento(yt, vid, cid):  # control en YouTube mismo: nunca repetir
                            hechos["videos"].append(vid)
                            continue
                        yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": vid, "topLevelComment": {
                            "snippet": {"textOriginal": f"{q}\n{CIERRE[lang]}"}}}}).execute()
                    except Exception as e:  # noqa: BLE001
                        if "quota" in str(e).lower():
                            raise
                        print(f"  {vid}: {str(e)[:120]}")
                        continue
                    hechos["videos"].append(vid)
                    n += 1
            m = 0
            for cid, texto in resp.items():
                if cid in hechos["respuestas"] or m >= MAX_RESP or todos.get(cid, {}).get("canal") != ch["id"]:
                    continue
                yt.comments().insert(part="snippet", body={"snippet": {"parentId": cid, "textOriginal": texto}}).execute()
                hechos["respuestas"].append(cid)
                m += 1
            print(f"{ch['id']}: {n} preguntas puestas, {m} respuestas")
        except Exception as e:  # noqa: BLE001
            print(f"✗ {ch['id']}: {str(e)[:200]}")
    hp.write_text(json.dumps(hechos, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    import sys
    deduplicar() if "--deduplicar" in sys.argv else main()

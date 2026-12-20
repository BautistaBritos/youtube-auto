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
        if not cred:
            continue
        lang = ch.get("language", "es")
        try:
            yt = client(cred, comments=True)
            n = 0
            for f in sorted((ROOT / "scripts" / "done" / ch["id"]).glob("*.json")):
                d = json.loads(f.read_text(encoding="utf-8"))
                res = d.get("result") or {}
                if (res.get("rendered_at") or "") < hace:
                    continue
                ids = ([res["video_id"]] if res.get("video_id") else []) + list(res.get("short_ids") or [])
                q = d.get("comment_q") or ((d.get("shorts") or [{}])[0].get("comment_q"))
                for vid in ids:
                    if vid in hechos["videos"] or not q:
                        continue
                    yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": vid, "topLevelComment": {
                        "snippet": {"textOriginal": f"{q}\n{CIERRE[lang]}"}}}}).execute()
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
    main()

"""Actualiza videos YA subidos (título, descripción, hashtags, tags, visibilidad/programación).

Uso: python -m yt.actualizar scripts/done/<canal>/<id>.json [...]
Lee del guion:
  "title"/"description"/"hashtags"/"tags" (video largo, solo si "update_long": true)
  "update_thumbnail": true -> regenera "thumbnails" y reemplaza la del video largo
  "update_date": true -> solo mueve la publicación programada a "publish_at" (no toca nada más)
  "update_title": true -> solo cambia el título de los Shorts
  "update_meta": true -> solo hashtags y tags (más "frase", un renglón de la descripción)
  shorts[i]: "title", "description", "publish": "now" | "YYYY-MM-DDTHH:MM:SSZ" | "private"
Los IDs salen de result.video_id / result.short_ids.
"""
import json
import sys
from pathlib import Path

from .config import load_channel
from .upload import client, credentials_for

FULL = {"es": "Video completo:", "en": "Full video:"}


def update_video(yt, vid, title, description, tags, ch, publish=None, log=print):
    snippet = {"title": title[:100], "description": description[:4900], "tags": tags,
               "categoryId": ch["upload"].get("category_id", "27"),
               "defaultLanguage": ch["upload"].get("default_language", ch["language"]),
               "defaultAudioLanguage": ch["upload"].get("default_language", ch["language"])}
    body = {"id": vid, "snippet": snippet}
    parts = "snippet"
    if publish:
        status = {"selfDeclaredMadeForKids": bool(ch["upload"].get("made_for_kids", False)),
                  "embeddable": True, "publicStatsViewable": True}
        if publish == "now":
            status["privacyStatus"] = "public"
        elif publish == "private":
            status["privacyStatus"] = "private"
        else:
            status["privacyStatus"] = "private"
            status["publishAt"] = publish
        body["status"] = status
        parts += ",status"
    res = yt.videos().update(part=parts, body=body).execute()
    st = res.get("status", {})
    log(f"   ✓ {vid}: «{res['snippet']['title']}» → {st.get('privacyStatus', '?')}"
        f"{' (programado ' + st['publishAt'] + ')' if st.get('publishAt') else ''}")
    return res


def run(path: Path, log=print):
    data = json.loads(path.read_text(encoding="utf-8"))
    ch = load_channel(data["channel"])
    cred = credentials_for(ch)
    if not cred:
        log(f"✗ {ch['id']}: sin credenciales")
        return False
    yt = client(cred)
    r = data.get("result", {})
    lang = ch["language"]
    hs = [h if h.startswith("#") else "#" + h for h in data.get("hashtags", [])]
    log(f"▶ {ch['id']} / {data['id']}")
    ok = True
    if data.get("update_thumbnail") and r.get("video_id"):  # rehace la miniatura y la reemplaza en YouTube
        from googleapiclient.http import MediaFileUpload
        from .miniatura import build_all
        if data.get("mini"):  # videos largos del motor 3D
            from .tres.largo import miniatura
            sal = Path("out") / f"{data['id']}-thumb.jpg"
            sal.parent.mkdir(exist_ok=True)
            outs = [miniatura(data["mini"], sal, lang)]
        elif data.get("stick_thumb"):
            from .stickman.thumb import make_stick_thumb
            outs = [make_stick_thumb(data["stick_thumb"], Path("out") / f"{data['id']}-thumb.jpg")]
        else:
            outs = build_all(data, ch, None, log)
        if outs:
            try:
                yt.thumbnails().set(videoId=r["video_id"], media_body=MediaFileUpload(str(outs[0]))).execute()
                log(f"   ✓ miniatura nueva en {r['video_id']}")
            except Exception as e:  # noqa: BLE001
                ok = False
                log(f"   ✗ miniatura {r['video_id']}: {e}")
        else:
            ok = False
            log("   ✗ no se pudo generar la miniatura")
    if data.get("update_long") and r.get("video_id"):
        desc = data["description"].strip() + ("\n\n" + " ".join(hs[:15]) if hs else "")
        try:
            update_video(yt, r["video_id"], data["title"], desc, data.get("tags", []), ch, data.get("publish"), log)
        except Exception as e:  # noqa: BLE001
            ok = False
            log(f"   ✗ largo {r['video_id']}: {e}")
    if data.get("update_date"):  # solo mueve la fecha programada; no toca título, descripción ni tags
        for vid in r.get("short_ids", []) or [r.get("video_id")]:
            try:
                st = yt.videos().update(part="status", body={"id": vid, "status": {
                    "privacyStatus": "private", "publishAt": data["publish_at"], "embeddable": True, "publicStatsViewable": True,
                    "selfDeclaredMadeForKids": bool(ch["upload"].get("made_for_kids", False))}}).execute()["status"]
                log(f"   ✓ {vid} → programado {st.get('publishAt')}")
            except Exception as e:  # noqa: BLE001
                ok = False
                log(f"   ✗ fecha {vid}: {e}")
        return ok
    if data.get("update_title"):  # solo el título del Short: descripción (con créditos), tags y fecha quedan como están en YouTube
        for sh, sid in zip(data.get("shorts", []), r.get("short_ids", [])):
            try:
                v = yt.videos().list(part="snippet,status", id=sid).execute()["items"][0]
                sn = {k: v["snippet"][k] for k in ("description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in v["snippet"]}
                sn["title"] = sh["title"] if "#shorts" in sh["title"].lower() else f"{sh['title'][:88]} #shorts"
                n = yt.videos().update(part="snippet", body={"id": sid, "snippet": sn}).execute()["snippet"]
                log(f"   ✓ {sid}: «{v['snippet']['title']}» → «{n['title']}» (sale {v['status'].get('publishAt', 'ya publicado')}; descripción {'igual' if n['description'] == v['snippet']['description'] else 'CAMBIÓ'})")
            except Exception as e:  # noqa: BLE001
                ok = False
                log(f"   ✗ título {sid}: {e}")
        return ok
    if data.get("update_meta"):  # solo hashtags y tags (y "frase": un renglón que se suma arriba de los hashtags): título, resto de la descripción y fecha quedan igual
        for sid in r.get("short_ids", []) or [r.get("video_id")]:
            try:
                v = yt.videos().list(part="snippet,status", id=sid).execute()["items"][0]
                sn = {k: v["snippet"][k] for k in ("title", "categoryId", "defaultLanguage", "defaultAudioLanguage") if k in v["snippet"]}
                par = [x for x in v["snippet"]["description"].split("\n\n") if not x.lstrip().startswith("#")]
                if data.get("frase") and data["frase"] not in par:
                    par.append(data["frase"])
                corto = bool(r.get("short_ids"))
                sn["description"] = "\n\n".join(par + [" ".join((["#shorts"] if corto else []) + [h for h in hs if h.lower() != "#shorts"][:14])])
                sn["tags"] = data.get("tags", []) + (["shorts"] if corto else [])
                yt.videos().update(part="snippet", body={"id": sid, "snippet": sn}).execute()
                log(f"   ✓ {sid}: «{sn['title']}» con hashtags y tags nuevos (sale {v['status'].get('publishAt', 'ya publicado')})")
            except Exception as e:  # noqa: BLE001
                ok = False
                log(f"   ✗ meta {sid}: {e}")
        return ok
    for sh, sid in zip(data.get("shorts", []) if data.get("update_shorts", True) else [], r.get("short_ids", [])):
        title = sh["title"] if "#shorts" in sh["title"].lower() else f"{sh['title'][:88]} #shorts"
        desc = sh.get("description", "").strip()
        if r.get("video_id"):
            desc += f"\n\n{FULL.get(lang, 'Full video:')} https://youtu.be/{r['video_id']}"
        if hs:
            desc += "\n\n" + " ".join(["#shorts"] + [h for h in hs if h.lower() != "#shorts"][:14])
        try:
            update_video(yt, sid, title, desc, data.get("tags", []) + ["shorts"], ch, sh.get("publish"), log)
        except Exception as e:  # noqa: BLE001
            ok = False
            log(f"   ✗ short {sid}: {e}")
    return ok


if __name__ == "__main__":
    results = [run(Path(f)) for f in sys.argv[1:]]
    sys.exit(0 if all(results) else 1)

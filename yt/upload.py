"""Subida a YouTube con la API oficial (YouTube Data API v3).

Cada canal tiene UN secreto (nombre en channels/<canal>.yaml -> upload.token_secret)
cuyo valor es el JSON que imprime `python -m yt.get_token`:
  {"client_id": "...", "client_secret": "...", "refresh_token": "..."}
"""
import datetime as dt
import json
import os
import time

SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube"]
# permiso extra para leer y escribir comentarios (los tokens nuevos de get_token lo piden)
FORCE_SSL = "https://www.googleapis.com/auth/youtube.force-ssl"


def credentials_for(channel: dict):
    name = channel.get("upload", {}).get("token_secret", "")
    raw = os.environ.get(name, "").strip()
    if not raw:
        return None
    return json.loads(raw)


def client(cred: dict, comments: bool = False):
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build

    creds = Credentials(None, refresh_token=cred["refresh_token"], token_uri="https://oauth2.googleapis.com/token",
                        client_id=cred["client_id"], client_secret=cred["client_secret"], scopes=SCOPES + [FORCE_SSL] if comments else SCOPES)
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def next_slot(hhmm: str | None) -> str | None:
    """Próxima ocurrencia de HH:MM (UTC) en formato RFC3339, al menos 20 min en el futuro."""
    if not hhmm:
        return None
    h, m = map(int, hhmm.split(":"))
    now = dt.datetime.now(dt.timezone.utc)
    slot = now.replace(hour=h, minute=m, second=0, microsecond=0)
    if slot < now + dt.timedelta(minutes=20):
        slot += dt.timedelta(days=1)
    return slot.strftime("%Y-%m-%dT%H:%M:%SZ")


def _fit_tags(tags, limit=490):
    """YouTube rechaza el video si las tags suman más de 500 (las de varias palabras cuentan con comillas)."""
    out, n = [], 0
    for t in dict.fromkeys(t.strip() for t in tags if t and t.strip()):
        k = len(t) + (2 if " " in t else 0) + (1 if out else 0)
        if n + k > limit:
            continue
        out.append(t)
        n += k
    return out


def upload_video(yt, path, title, description, tags, channel, thumbnail=None, publish_at=None, log=print):
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload

    up = channel.get("upload", {})
    privacy = up.get("privacy", "private")
    status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": bool(up.get("made_for_kids", False))}
    if publish_at and privacy == "public":
        status.update(privacyStatus="private", publishAt=publish_at)
    body = {
        "snippet": {"title": title[:100], "description": description[:4900], "tags": _fit_tags(tags),
                    "categoryId": str(up.get("category_id", "27")),
                    "defaultLanguage": up.get("default_language", channel.get("language")),
                    "defaultAudioLanguage": up.get("default_language", channel.get("language"))},
        "status": status,
    }
    media = MediaFileUpload(str(path), chunksize=8 * 1024 * 1024, resumable=True, mimetype="video/mp4")
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    resp, tries = None, 0
    while resp is None:
        try:
            _, resp = req.next_chunk()
        except HttpError as e:
            if e.resp.status in (500, 502, 503, 504) and tries < 5:
                tries += 1
                time.sleep(2 ** tries)
                continue
            raise
    vid = resp["id"]
    log(f"   subido: https://youtu.be/{vid} ({status['privacyStatus']}{', publica ' + publish_at if publish_at else ''})")
    if thumbnail:
        try:
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumbnail))).execute()
        except HttpError as e:
            log(f"   ! no se pudo poner la miniatura (¿canal sin verificar por teléfono?): {e}")
    return vid

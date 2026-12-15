"""Publicación en TikTok con la API oficial (Login Kit + Content Posting API).

Cada canal con `tiktok: true` en su YAML tiene su cuenta de TikTok conectada. El token de esa cuenta se guarda
CIFRADO en data/tiktok/<canal>.enc (la clave sale de TIKTOK_CLIENT_SECRET, que solo está en GitHub Secrets),
porque TikTok renueva el refresh token y hay que poder guardarlo de nuevo sin tocar los secretos a mano.

  python -m yt.tiktok conectar <canal> <código>     # una vez por cuenta (lo hace el flujo «TikTok: conectar cuenta»)
  python -m yt.tiktok publicar <canal> <video.mp4> "<texto>"

Mientras la app no esté aprobada por TikTok, los videos solo pueden quedar privados (SELF_ONLY): eso se controla
con la variable TIKTOK_PRIVACY (por defecto SELF_ONLY; después de la aprobación, PUBLIC_TO_EVERYONE).
"""
import base64
import hashlib
import json
import math
import os
import sys
import time
from pathlib import Path

import requests

from .config import ROOT

API = "https://open.tiktokapis.com"
REDIRECT = "https://bautistabritos.github.io/youtube-auto/tiktok.html"
STATE_DIR = ROOT / "data" / "tiktok"


def _keys():
    k, s = os.environ.get("TIKTOK_CLIENT_KEY", "").strip(), os.environ.get("TIKTOK_CLIENT_SECRET", "").strip()
    return (k, s) if k and s else (None, None)


def _fernet():
    from cryptography.fernet import Fernet
    _, secret = _keys()
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(("yt-auto/tiktok/" + secret).encode()).digest()))


def _state_path(ch_id):
    return STATE_DIR / f"{ch_id}.enc"


def load_state(ch_id):
    p = _state_path(ch_id)
    if not p.exists() or not _keys()[0]:
        return None
    try:
        return json.loads(_fernet().decrypt(p.read_bytes()))
    except Exception:  # noqa: BLE001 — clave cambiada o archivo roto: hay que reconectar
        return None


def save_state(ch_id, st):
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    _state_path(ch_id).write_bytes(_fernet().encrypt(json.dumps(st).encode()))


def _token(data):
    r = requests.post(f"{API}/v2/oauth/token/", data=data, timeout=60,
                      headers={"Content-Type": "application/x-www-form-urlencoded"})
    j = r.json()
    if r.status_code != 200 or "access_token" not in j:
        raise RuntimeError(f"TikTok token: {r.status_code} {j}")
    j["expires_at"] = time.time() + int(j.get("expires_in", 0)) - 120
    return j


def connect(ch_id, code):
    key, secret = _keys()
    st = _token({"client_key": key, "client_secret": secret, "code": code.strip(),
                 "grant_type": "authorization_code", "redirect_uri": REDIRECT})
    save_state(ch_id, st)
    me = user_info(ch_id)
    return me


def access_token(ch_id):
    st = load_state(ch_id)
    if not st:
        return None
    if time.time() > st.get("expires_at", 0):
        key, secret = _keys()
        new = _token({"client_key": key, "client_secret": secret, "grant_type": "refresh_token",
                      "refresh_token": st["refresh_token"]})
        st.update(new)
        save_state(ch_id, st)
    return st["access_token"]


def _post(ch_id, path, body):
    r = requests.post(f"{API}{path}", json=body, timeout=60,
                      headers={"Authorization": f"Bearer {access_token(ch_id)}",
                               "Content-Type": "application/json; charset=UTF-8"})
    j = r.json()
    if r.status_code != 200 or j.get("error", {}).get("code", "ok") != "ok":
        raise RuntimeError(f"TikTok {path}: {r.status_code} {j.get('error')}")
    return j.get("data", {})


def user_info(ch_id):
    r = requests.get(f"{API}/v2/user/info/?fields=open_id,display_name,avatar_url", timeout=30,
                     headers={"Authorization": f"Bearer {access_token(ch_id)}"})
    return r.json().get("data", {}).get("user", {})


def publish(ch_id, mp4, caption, log=print):
    """Sube un video a la cuenta de TikTok del canal. Devuelve el publish_id (o None si no hay cuenta conectada)."""
    if not load_state(ch_id):
        return None
    info = _post(ch_id, "/v2/post/publish/creator_info/query/", {})
    wanted = os.environ.get("TIKTOK_PRIVACY", "SELF_ONLY")
    opts = info.get("privacy_level_options") or ["SELF_ONLY"]
    privacy = wanted if wanted in opts else ("SELF_ONLY" if "SELF_ONLY" in opts else opts[0])
    size = Path(mp4).stat().st_size
    chunk = size if size <= 64 * 2**20 else 10 * 2**20
    n = 1 if chunk == size else math.floor(size / chunk)
    src = {"source": "FILE_UPLOAD", "video_size": size, "chunk_size": chunk, "total_chunk_count": n}
    mode = os.environ.get("TIKTOK_MODE", "direct")
    d = None
    if mode == "direct":
        try:
            d = _post(ch_id, "/v2/post/publish/video/init/", {
                "post_info": {"title": caption[:2200], "privacy_level": privacy, "disable_duet": False,
                              "disable_comment": False, "disable_stitch": False, "video_cover_timestamp_ms": 1500},
                "source_info": src})
        except RuntimeError as e:
            if "unaudited" not in str(e):
                raise
            log("   (TikTok: la app todavía no está aprobada para publicar directo; va como borrador a la bandeja)")
    if d is None:  # borrador en la bandeja de TikTok: el dueño lo publica con un toque
        privacy = "BORRADOR"
        d = _post(ch_id, "/v2/post/publish/inbox/video/init/", {"source_info": src})
    pid, url = d["publish_id"], d["upload_url"]
    with open(mp4, "rb") as fh:
        for i in range(n):
            start = i * chunk
            end = size - 1 if i == n - 1 else start + chunk - 1
            fh.seek(start)
            body = fh.read(end - start + 1)
            r = requests.put(url, data=body, timeout=300, headers={
                "Content-Type": "video/mp4", "Content-Length": str(len(body)),
                "Content-Range": f"bytes {start}-{end}/{size}"})
            if r.status_code not in (200, 201, 206):
                raise RuntimeError(f"TikTok subida parte {i + 1}/{n}: {r.status_code} {r.text[:200]}")
    for _ in range(40):
        time.sleep(6)
        s = _post(ch_id, "/v2/post/publish/status/fetch/", {"publish_id": pid})
        st = s.get("status")
        if st in ("PUBLISH_COMPLETE", "SEND_TO_USER_INBOX"):
            log("   ✓ TikTok: enviado como borrador a la bandeja (falta tocar Publicar en la app)" if privacy == "BORRADOR"
                else f"   ✓ TikTok ({privacy}): publicado")
            return pid
        if st == "FAILED":
            raise RuntimeError(f"TikTok rechazó el video: {s.get('fail_reason')}")
    log("   … TikTok sigue procesando el video (queda publicándose solo)")
    return pid


def main(argv):
    if len(argv) >= 3 and argv[0] == "conectar":
        me = connect(argv[1], argv[2])
        print(f"✓ {argv[1]}: conectado a la cuenta de TikTok «{me.get('display_name', '?')}»")
        return 0
    if len(argv) >= 4 and argv[0] == "publicar":
        print(publish(argv[1], argv[2], argv[3]))
        return 0
    if len(argv) >= 3 and argv[0] == "estado":
        print(_post(argv[1], "/v2/post/publish/status/fetch/", {"publish_id": argv[2]}))
        return 0
    if argv and argv[0] == "verificar":
        from .config import all_channels
        for ch in all_channels():
            if ch.get("tiktok"):
                if not load_state(ch["id"]):
                    print(f"–  {ch['id']}: sin cuenta de TikTok conectada")
                    continue
                try:
                    print(f"✓  {ch['id']}: TikTok «{user_info(ch['id']).get('display_name', '?')}»")
                except Exception as e:  # noqa: BLE001
                    print(f"✗  {ch['id']}: {e}")
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

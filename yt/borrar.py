"""Borra videos de un canal propio (p. ej. subidas duplicadas).

Uso: python -m yt.borrar <canal> <id> [<id> ...]
Se niega a borrar un id que figure como resultado en scripts/done/ (los que valen).
"""
import json
import sys

from .config import ROOT, load_channel
from .upload import client, credentials_for


def protegidos(ch_id: str) -> set:
    ids = set()
    for f in (ROOT / "scripts" / "done" / ch_id).glob("*.json"):
        r = json.loads(f.read_text()).get("result") or {}
        ids.update(i for i in [r.get("video_id"), *(r.get("short_ids") or [])] if i)
    return ids


def main():
    ch_id, ids = sys.argv[1], sys.argv[2:]
    ch = load_channel(ch_id)
    yt = client(credentials_for(ch))
    ok = protegidos(ch_id)
    for vid in ids:
        if vid in ok:
            print(f"✗ {vid}: figura en scripts/done (es el que vale), no lo borro"); continue
        it = yt.videos().list(part="snippet", id=vid).execute().get("items") or []
        if not it:
            print(f"✗ {vid}: no existe o no es de este canal"); continue
        print(f"borrando {vid}: {it[0]['snippet']['title']}")
        yt.videos().delete(id=vid).execute()
        print("   ✓ borrado")


if __name__ == "__main__":
    main()

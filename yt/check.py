"""Verifica que cada canal tenga credenciales válidas y apunten al canal de YouTube correcto."""
import sys

from .config import all_channels
from .upload import client, credentials_for


def publico(ids):
    """Cómo se ve cada canal desde afuera (con la cuenta de otro canal): estado, ajustes y si sus videos aparecen."""
    todos = [c for c in all_channels() if c["id"] in ids]
    for ch in todos:
        otro = next(c for c in todos if c["id"] != ch["id"])
        yt, propio = client(credentials_for(otro)), client(credentials_for(ch))
        try:
            m = propio.channels().list(part="snippet,status,brandingSettings,contentDetails", mine=True).execute()["items"][0]
            f = yt.channels().list(part="snippet,status,statistics", id=m["id"]).execute().get("items", [])
            vis = yt.playlistItems().list(part="contentDetails", playlistId=m["contentDetails"]["relatedPlaylists"]["uploads"], maxResults=15).execute().get("items", [])
            vs = yt.videos().list(part="status,statistics,contentDetails,snippet", id=",".join(v["contentDetails"]["videoId"] for v in vis)).execute().get("items", []) if vis else []
            aj = m.get("brandingSettings", {}).get("channel", {})
            print(f"·  {ch['id']}: creado {m['snippet']['publishedAt'][:10]} · país {m['snippet'].get('country')} · estado {m['status']} · "
                  f"ajustes {({k: aj.get(k) for k in ('country', 'defaultLanguage', 'unsubscribedTrailer', 'moderateComments')})}")
            print(f"     desde afuera: canal {'visible' if f else 'NO visible'} {f[0]['statistics'] if f else ''} · {len(vs)} videos visibles · "
                  f"{[(v['id'], v['status']['privacyStatus'], v['status'].get('madeForKids'), v['contentDetails'].get('contentRating'), v['snippet']['categoryId'], v['statistics'].get('viewCount')) for v in vs[:4]]}")
        except Exception as e:  # noqa: BLE001
            print(f"·  {ch['id']}: no se pudo mirar desde afuera: {e}")


def main():
    ok = True
    for ch in all_channels():
        name = ch["upload"]["token_secret"]
        try:
            cred = credentials_for(ch)
        except ValueError as e:
            print(f"✗  {ch['id']}: el secreto {name} no es un JSON válido (revisá comillas, dos puntos y comas): {e}")
            ok = False
            continue
        if not cred:
            print(f"–  {ch['id']}: sin secreto {name}")
            continue
        try:
            r = client(cred).channels().list(part="snippet,statistics", mine=True).execute()
            for it in r.get("items", []):
                s = it["statistics"]
                print(f"✓  {ch['id']}: conectado a «{it['snippet']['title']}» "
                      f"({s.get('subscriberCount', '?')} suscriptores, {s.get('videoCount', '?')} videos) "
                      f"https://www.youtube.com/{it['snippet'].get('customUrl') or 'channel/' + it['id']}")
            if not r.get("items"):
                print(f"✗  {ch['id']}: el token no tiene canal de YouTube asociado")
                ok = False
        except Exception as e:  # noqa: BLE001
            print(f"✗  {ch['id']}: error con {name}: {e}")
            ok = False
    publico([c["id"] for c in all_channels() if credentials_for(c)])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

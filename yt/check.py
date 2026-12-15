"""Verifica que cada canal tenga credenciales válidas y apunten al canal de YouTube correcto."""
import sys

from .config import all_channels
from .upload import client, credentials_for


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
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

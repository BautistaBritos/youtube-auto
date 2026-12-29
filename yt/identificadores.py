"""Mira si un identificador (@nombre) de YouTube ya lo usa algún canal: python -m yt.identificadores <canal> @uno @dos ...
«parece libre» = ningún canal lo tiene; YouTube puede tenerlo reservado, y eso recién se sabe al elegirlo en Studio."""
import sys

from .config import load_channel
from .upload import client, credentials_for

if __name__ == "__main__":
    yt = client(credentials_for(load_channel(sys.argv[1])), comments=True)
    for h in sys.argv[2:]:
        it = yt.channels().list(part="snippet,statistics", forHandle=h).execute().get("items") or []
        print(f"IDENT {h}: " + (f"ocupado ({it[0]['statistics'].get('subscriberCount', '?')} subs) por {it[0]['id']} «{it[0]['snippet']['title']}»" if it else "parece libre"))
    for c in ("roblox-es", "roblox-en"):   # cómo están hoy los dos canales
        cr = credentials_for(load_channel(c))
        if cr:
            x = client(cr, comments=True).channels().list(part="snippet,brandingSettings,status", mine=True).execute()["items"][0]
            print(f"IDENT {c}: {x['id']} «{x['snippet']['title']}» {x['snippet'].get('customUrl')} · banner {'sí' if x.get('brandingSettings', {}).get('image') else 'no'} · niños {x['status'].get('madeForKids')} · foto {x['snippet']['thumbnails']['default']['url'][-60:]}")

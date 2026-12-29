"""Mira si un identificador (@nombre) de YouTube ya lo usa algún canal: python -m yt.identificadores <canal> @uno @dos ...
«parece libre» = ningún canal lo tiene; YouTube puede tenerlo reservado, y eso recién se sabe al elegirlo en Studio."""
import sys

from .config import load_channel
from .upload import client, credentials_for

if __name__ == "__main__":
    yt = client(credentials_for(load_channel(sys.argv[1])), comments=True)
    for h in sys.argv[2:]:
        it = yt.channels().list(part="snippet,statistics", forHandle=h).execute().get("items") or []
        print(f"IDENT {h}: " + (f"ocupado ({it[0]['statistics'].get('subscriberCount', '?')} subs)" if it else "parece libre"))

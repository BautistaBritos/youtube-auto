"""Carga la marca de un canal por la API: descripción, palabras clave, idioma/país y banner.
(La foto de perfil NO se puede cambiar por la API de YouTube: se sube a mano en Studio > Personalización > Marca.)

  python -m yt.marca anime-es
Lee channels/<id>.yaml → bloque `marca: {description, keywords, banner, country}`.
"""
import sys

from googleapiclient.http import MediaFileUpload

from .config import ROOT, load_channel
from .upload import client, credentials_for


def main(chid):
    ch = load_channel(chid)
    m = ch.get("marca") or {}
    cred = credentials_for(ch)
    if not cred:
        print(f"– {chid}: sin token")
        return
    yt = client(cred, comments=True)
    it = yt.channels().list(part="brandingSettings,snippet", mine=True).execute()["items"][0]
    bs = it.get("brandingSettings", {})
    c = bs.setdefault("channel", {})
    if m.get("description"):
        c["description"] = m["description"].strip()
    if m.get("keywords"):
        c["keywords"] = " ".join(f'"{k}"' if " " in k else k for k in m["keywords"])
    c["defaultLanguage"] = ch.get("language", "es")
    if m.get("country"):
        c["country"] = m["country"]
    if m.get("banner"):
        p = ROOT / m["banner"]
        r = yt.channelBanners().insert(media_body=MediaFileUpload(str(p), mimetype="image/jpeg")).execute()
        bs.setdefault("image", {})["bannerExternalUrl"] = r["url"]
        print(f"   banner subido")
    yt.channels().update(part="brandingSettings", body={"id": it["id"], "brandingSettings": bs}).execute()
    kids = bool(ch.get("upload", {}).get("made_for_kids"))
    if kids:   # todo el canal queda declarado como contenido para chicos
        try:
            yt.channels().update(part="status", body={"id": it["id"], "status": {"selfDeclaredMadeForKids": True}}).execute()
            print("   canal declarado para niños")
        except Exception as e:  # noqa: BLE001
            print(f"   ! audiencia del canal: {str(e)[:200]} (cada video ya va declarado)")
    print(f"   id del canal: {it['id']}")
    print(f"✓ {chid}: marca actualizada en «{it['snippet']['title']}»")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        try:
            main(a)
        except Exception as e:  # noqa: BLE001
            print(f"✗ {a}: {str(e)[:300]}")

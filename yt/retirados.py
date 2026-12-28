"""Saca de la programación los Shorts viejos que ya tienen su versión corta subida (result.reemplazado_por en scripts/done).

YouTube no borra la fecha si sólo se la omite: hay que pasar el video por «no listado» y volverlo a «privado». Si aun así quedara
con fecha, se la manda a dentro de casi dos años. Nunca toca un video que ya es público. No borra nada.

python -m yt.retirados   -> revisa todos los canales (corre solo cada hora en estado.yml)
"""
import datetime as dt
import json
import os
import time

from .config import ROOT, all_channels
from .upload import client, credentials_for


def estado(yt, vid):
    it = yt.videos().list(part="status", id=vid).execute().get("items") or []
    return it[0]["status"] if it else None


def saca_fecha(yt, vid, ch, log=print):
    """Deja `vid` privado y sin fecha; devuelve True si quedó así (o si no existe)."""
    kids = bool(ch.get("upload", {}).get("made_for_kids", False))

    def pone(**k):
        yt.videos().update(part="status", body={"id": vid, "status": {"embeddable": True, "selfDeclaredMadeForKids": kids, **k}}).execute()

    st = estado(yt, vid)
    if st and st["privacyStatus"] == "public":
        log(f"   ⚠ {vid} ya es público: no se toca")
        return False
    if st and st.get("publishAt"):
        pone(privacyStatus="unlisted")
        pone(privacyStatus="private")
        for espera in (3, 10, 25):   # YouTube tarda unos segundos en mostrar que la fecha ya no está
            time.sleep(espera)
            st = estado(yt, vid)
            if not st.get("publishAt") and st["privacyStatus"] == "private":
                break
        if st.get("publishAt") or st["privacyStatus"] != "private":
            lejos = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=700)).strftime("%Y-%m-%dT%H:%M:%SZ")
            pone(privacyStatus="private", publishAt=lejos)
            st = estado(yt, vid)
    log(f"   ↩ {vid} retirado: {st['privacyStatus'] if st else 'no existe'}, fecha {(st or {}).get('publishAt', 'ninguna')}")
    return True


def main():
    mal = 0
    # Los que quedaron con la fecha lejana se vuelven a intentar una vez por día (o al lanzarlo a mano), para no gastar cupo cada hora
    repaso = os.getenv("GITHUB_EVENT_NAME") == "workflow_dispatch" or dt.datetime.now(dt.timezone.utc).hour == 12
    for ch in all_channels():
        ids = []
        for f in (ROOT / "scripts" / "done" / ch["id"]).glob("*.json"):
            r = json.loads(f.read_text(encoding="utf-8")).get("result") or {}
            if r.get("reemplazado_por"):
                ids += r.get("short_ids") or []
        cred = credentials_for(ch) if ids else None
        if not cred:
            continue
        try:
            yt = client(cred)
            for i in range(0, len(ids), 50):
                for v in yt.videos().list(part="status", id=",".join(ids[i:i + 50])).execute().get("items", []):
                    print(f"   {v['id']}: {v['status']['privacyStatus']}, fecha {v['status'].get('publishAt', 'ninguna')}")
                    fecha = v["status"].get("publishAt")
                    if fecha and (repaso or fecha[:10] < str(dt.date.today() + dt.timedelta(days=365))):
                        saca_fecha(yt, v["id"], ch)
            print(f"{ch['id']}: {len(ids)} reemplazados revisados")
        except Exception as e:  # noqa: BLE001
            mal += 1
            print(f"✗ {ch['id']}: {str(e)[:200]}")
    return mal


if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)

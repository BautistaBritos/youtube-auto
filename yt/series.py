"""Series de Shorts ("Mitos que todos creen #1, #2...", "Récords imposibles del fútbol #3"...).

En el guion:  "serie": {"name": "Mitos que todos creen", "n": 3}   (arriba o dentro del Short)
- build.py, al subir, agrega el Short a la lista de reproducción de la serie (la crea si no existe).
  Sin estado guardado: busca la lista por título en el canal (1 unidad) y la crea solo la primera vez (50).
- `python -m yt.series` muestra cómo rinde cada serie (vistas promedio por capítulo vs. el promedio
  del canal) para decidir cuáles seguir: si una serie supera al canal, hacer más capítulos; si queda
  muy por debajo dos capítulos seguidos, cortarla.
- Repartir capítulos en días: el nombre del archivo lleva la fecha (dosificar no lo sube antes),
  p. ej. 2 capítulos hoy, 1 mañana, saltear un día, otro pasado.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict

from .config import ROOT

DESC = {"es": "Todos los capítulos de la serie, en orden. Suscribite para no perderte el próximo.",
        "en": "Every episode of the series, in order. Subscribe so you don't miss the next one."}


def _find_playlist(yt, title):
    req = yt.playlists().list(part="snippet", mine=True, maxResults=50)
    while req is not None:
        res = req.execute()
        for it in res.get("items", []):
            if it["snippet"]["title"].strip().lower() == title.strip().lower():
                return it["id"]
        req = yt.playlists().list_next(req, res)
    return None


def add_to_series(yt, ch, serie, video_id, log=print):
    name = serie["name"]
    pid = _find_playlist(yt, name)
    if not pid:
        lang = ch.get("language", "es")
        pid = yt.playlists().insert(part="snippet,status", body={
            "snippet": {"title": name[:150], "description": DESC.get(lang, DESC["en"]), "defaultLanguage": lang},
            "status": {"privacyStatus": "public"}}).execute()["id"]
        log(f"   📺 lista nueva para la serie «{name}»: https://www.youtube.com/playlist?list={pid}")
    _insert(yt, pid, video_id)
    log(f"   📺 agregado a «{name}» (cap. {serie.get('n', '?')})")
    return pid


def _in_playlist(yt, pid, video_id):
    res = yt.playlistItems().list(part="id", playlistId=pid, videoId=video_id, maxResults=5).execute()
    return bool(res.get("items"))


def _insert(yt, pid, video_id):
    """Una lista recién creada a veces responde 409 unos segundos: reintentar y no duplicar."""
    import time
    from googleapiclient.errors import HttpError
    for wait in (0, 4, 10, 20):
        time.sleep(wait)
        try:
            yt.playlistItems().insert(part="snippet", body={"snippet": {
                "playlistId": pid, "resourceId": {"kind": "youtube#video", "videoId": video_id}}}).execute()
            return
        except HttpError as e:
            if e.resp.status != 409:
                raise
            try:
                if _in_playlist(yt, pid, video_id):
                    return
            except HttpError:
                pass
    raise RuntimeError("la lista no aceptó el video después de varios intentos")


def reparar(chids):
    """Agrega a su lista los capítulos ya subidos que hayan quedado afuera."""
    from .config import load_channel
    from .upload import client, credentials_for
    for chid in chids:
        ch = load_channel(chid)
        cred = credentials_for(ch)
        if not cred:
            print(f"{chid}: sin credenciales")
            continue
        yt = client(cred)
        for f in sorted((ROOT / "scripts" / "done" / chid).glob("*.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            ids = (d.get("result") or {}).get("short_ids") or []
            for sh, vid in zip(d.get("shorts") or [], ids):
                s = sh.get("serie") or d.get("serie")
                if not s or not vid:
                    continue
                pid = _find_playlist(yt, s["name"])
                if pid and _in_playlist(yt, pid, vid):
                    continue
                add_to_series(yt, ch, s, vid)


def informe():
    stats = json.loads((ROOT / "docs" / "stats.json").read_text(encoding="utf-8"))["channels"]
    rows = defaultdict(list)
    for f in (ROOT / "scripts" / "done").glob("*/*.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        for sh in d.get("shorts") or []:
            s = sh.get("serie") or d.get("serie")
            if not s:
                continue
            ids = (d.get("result") or {}).get("short_ids") or []
            rows[(d["channel"], s["name"])] += [(s.get("n"), i) for i in ids if i]
    if not rows:
        print("Todavía no hay series subidas.")
        return
    for (chid, name), eps in sorted(rows.items()):
        vids = {v["id"]: v for v in (stats.get(chid) or {}).get("videos", [])}
        shorts = [v["views"] for v in vids.values() if v.get("secs", 999) <= 180]
        avg = sum(shorts) / len(shorts) if shorts else 0
        vs = [(n, vids[i]["views"]) for n, i in sorted(eps) if i in vids]
        mean = sum(v for _, v in vs) / len(vs) if vs else 0
        verdict = ("SEGUIR (rinde más que el canal)" if mean >= avg * 1.15 else
                   "cortar" if len(vs) >= 2 and all(v < avg * 0.6 for _, v in vs[-2:]) else "probar 1 más")
        print(f"{chid} · {name}: " + ", ".join(f"#{n}={v}" for n, v in vs) +
              f" · prom {mean:.0f} vs canal {avg:.0f} → {verdict}")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--reparar":
        reparar(sys.argv[2:])
    else:
        informe() if len(sys.argv) < 2 else print(__doc__)

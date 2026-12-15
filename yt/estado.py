"""Panel de estado de subidas: genera docs/estado.html (se ve en GitHub Pages).

Por canal: cuántos videos subió en las últimas 24 h (dato real de la API de YouTube), cuándo se libera
el próximo lugar, si está en pausa, qué queda en la cola y las veces que YouTube cortó las subidas
(con eso se estima el límite real de cada canal, que YouTube no publica).
"""
import datetime as dt
import html
import json

from .config import QUEUE_DIR, ROOT, all_channels
from .upload import client, credentials_for

ART = dt.timezone(dt.timedelta(hours=-3))
NOW = dt.datetime.now(dt.timezone.utc)


def _t(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def _art(d):
    return d.astimezone(ART).strftime("%d/%m %H:%M")


def _uploads(yt):
    ch = yt.channels().list(part="contentDetails,snippet,statistics", mine=True).execute()["items"][0]
    pl = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    items = yt.playlistItems().list(part="snippet", playlistId=pl, maxResults=50).execute().get("items", [])
    ups = sorted(_t(i["snippet"]["publishedAt"]) for i in items)
    return ch, ups


def _queue(ch_id):
    files = sorted((QUEUE_DIR / ch_id).glob("*.json"))
    n = 0
    for f in files:
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        r = d.get("result_partial", {})
        n += (1 if d.get("segments") and not r.get("video_id") else 0)
        ids = r.get("short_ids") or []
        n += sum(1 for j in range(len(d.get("shorts", []))) if not (ids[j] if j < len(ids) else None))
    return [f.stem for f in files], n


def _limits(ch_id):
    f = ROOT / "data" / "limites" / f"{ch_id}.jsonl"
    if not f.exists():
        return []
    out = []
    for line in f.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            pass
    return out


def main():
    rows = []
    for ch in all_channels():
        if not ch.get("enabled", True):
            continue
        cred = credentials_for(ch)
        if not cred:
            continue
        r = {"id": ch["id"], "name": ch["id"], "ups": [], "err": None}
        try:
            info, ups = _uploads(client(cred))
            r["name"] = info["snippet"]["title"]
            r["subs"] = info["statistics"].get("subscriberCount", "?")
            r["videos"] = info["statistics"].get("videoCount", "?")
            r["ups"] = ups
        except Exception as e:  # noqa: BLE001
            r["err"] = str(e)[:160]
        last24 = [u for u in r["ups"] if NOW - u < dt.timedelta(hours=24)]
        r["n24"] = len(last24)
        r["libera"] = [u + dt.timedelta(hours=24) for u in last24]
        lims = _limits(ch["id"])
        est = []
        for lm in lims:
            if lm.get("tipo") != "canal":
                continue
            t = _t(lm["t"])
            est.append((t, sum(1 for u in r["ups"] if dt.timedelta(0) <= t - u < dt.timedelta(hours=24))))
        r["est"] = est
        mk = QUEUE_DIR / ch["id"] / ".cuota-agotada"
        r["pausa"] = None
        if mk.exists():
            try:
                p = _t(mk.read_text().strip())
                r["pausa"] = p if p > NOW else None
            except ValueError:
                pass
        r["cola"], r["pend"] = _queue(ch["id"])
        rows.append(r)

    cards = []
    for r in rows:
        e = html.escape
        lim = f"{max(n for _, n in r['est'])} por día (estimado)" if r["est"] and max(n for _, n in r["est"]) else "todavía no lo alcanzó"
        estado = (f"<b class=pausa>⏸ En pausa hasta {_art(r['pausa'])}</b>" if r["pausa"]
                  else "<b class=ok>▶ Subiendo normalmente</b>")
        prox = (", ".join(_art(x) for x in r["libera"][:6]) or "—")
        hist = "".join(f"<li>{_art(t)}: cortó después de {n} subidas en 24 h</li>" for t, n in r["est"][-5:]) or "<li>Nunca</li>"
        cola = "".join(f"<li>{e(c)}</li>" for c in r["cola"]) or "<li>Vacía</li>"
        err = f"<p class=pausa>Error al consultar: {e(r['err'])}</p>" if r["err"] else ""
        cards.append(f"""<section class=card><h2>{e(r['name'])}</h2>{err}
<p>{estado}</p>
<div class=nums><div><span>{r['n24']}</span>subidos en 24 h</div><div><span>{r['pend']}</span>videos en cola</div>
<div><span>{e(str(r.get('subs', '?')))}</span>suscriptores</div><div><span>{e(str(r.get('videos', '?')))}</span>videos</div></div>
<p><b>Límite del canal:</b> {lim}</p>
<p><b>Se liberan lugares:</b> {prox}</p>
<details><summary>Veces que YouTube cortó las subidas</summary><ul>{hist}</ul></details>
<details><summary>Cola</summary><ul>{cola}</ul></details></section>""")
    page = f"""<!DOCTYPE html><html lang=es><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Estado de subidas</title><meta name=robots content=noindex><style>
body{{font-family:system-ui,sans-serif;background:#0f1115;color:#e8e8e8;margin:0;padding:16px;max-width:900px;margin:auto}}
h1{{font-size:22px}} .card{{background:#191c22;border-radius:12px;padding:14px 16px;margin:12px 0}}
h2{{font-size:18px;margin:0 0 6px}} .ok{{color:#2EE06F}} .pausa{{color:#FFB020}}
.nums{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;text-align:center;font-size:12px;color:#aaa}}
.nums span{{display:block;font-size:24px;color:#fff;font-weight:700}} summary{{cursor:pointer;color:#9ab}} p{{margin:6px 0}}
</style></head><body><h1>Estado de subidas</h1>
<p>Actualizado: {_art(NOW)} (hora de Argentina). Se actualiza solo cada hora y después de cada tanda de subidas.</p>
<p style="color:#aaa;font-size:13px">YouTube no publica el límite de cada canal: lo estimamos contando cuántos videos se habían subido en las 24 h anteriores cada vez que cortó. El límite es una ventana móvil de 24 h: cada video libera su lugar 24 h después de subido. La cuota de la API se renueva a las 05:00.</p>
{''.join(cards)}</body></html>"""
    (ROOT / "docs" / "estado.html").write_text(page, encoding="utf-8")
    for r in rows:
        print(f"{r['id']}: {r['n24']} en 24 h, {r['pend']} en cola, pausa={r['pausa']}, cortes={len(r['est'])}")


if __name__ == "__main__":
    main()

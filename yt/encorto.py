"""Pone en la cola la versión corta (31-38 s) de Shorts ya programados.

python -m yt.encorto                       -> lista lo que falta, por fecha
python -m yt.encorto anastasia-es ...      -> los encola con la misma fecha, título y descripción
python -m yt.encorto --dia                 -> encola la tanda del día (POR_DIA por canal, primero lo que sale antes); lo corre encorto.yml

El texto corto está en scripts/tres/<tema>c-<idioma>.json y el plan de fotos en yt/tres/planes/<tema>-c.json. Al subirse el nuevo,
build.py deja el viejo privado y sin fecha. Si el viejo ya se publicó, no se sube otro igual.
"""
import datetime as dt
import json
import sys

from .config import ROOT


POR_DIA = {"misterios-es": 4, "misterios-en": 4}   # el resto 2: hay que dejar cupo de YouTube para los 3 nuevos de cada noche


def busca(a):
    k, lang = a.rsplit("-", 1)
    fs = [f for f in (ROOT / "scripts" / "done").glob(f"*/*-3d-{k}-{lang}.json") if (ROOT / "scripts" / "tres" / f"{k}c-{lang}.json").exists()]
    return k, lang, (fs[0] if len(fs) == 1 else None)


def fecha(d, vid):
    p = d["result"].get("publish_at")
    p = p.get(vid) if isinstance(p, dict) else p
    return VIVO.get(vid, {}).get("sale") or d.get("publish_at") or p


def lista():
    ahora = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = []
    for f in sorted((ROOT / "scripts" / "tres").glob("*c-e[sn].json")):
        k, lang = f.stem.rsplit("-", 1)
        _, _, g = busca(f"{k[:-1]}-{lang}")
        if not g:
            continue
        d = json.loads(g.read_text(encoding="utf-8"))
        vid = d["result"]["short_ids"][0]
        if not (ROOT / "channels" / f"{d['channel']}.yaml").exists():   # canal reconvertido: ya no se sube ahí
            continue
        pa = fecha(d, vid)
        en_cola = list((ROOT / "scripts" / "queue").glob(f"*/*-3d-{k}-{lang}.json"))
        if pa > ahora and not d["result"].get("reemplazado_por") and not en_cola:
            out.append((pa, d["channel"], f"{k[:-1]}-{lang}"))
    return sorted(out)


def encola(a):
    k, lang, f = busca(a)
    d = json.loads(f.read_text(encoding="utf-8"))
    vid = d["result"]["short_ids"][0]
    pa = fecha(d, vid).replace(".000Z", "Z")
    t = json.loads((ROOT / "scripts" / "tres" / f"{k}c-{lang}.json").read_text(encoding="utf-8"))
    for x in ("result", "result_partial", "update_date", "update_title", "update_shorts", "update_thumbnail"):
        d.pop(x, None)
    s = d["shorts"][0]
    s["lineas"], s["voz"] = t["lineas"], t["voces"][0]
    if s["escena"] == "fotos":
        s["plan"] = f"{k}-c"
    s.pop("publish_at", None)
    d["id"], d["publish_at"] = f"{pa[:10]}-3d-{k}c-{lang}", pa
    d["reemplaza"] = {"id": vid, "archivo": str(f.relative_to(ROOT))}
    q = ROOT / "scripts" / "queue" / d["channel"] / (d["id"] + ".json")
    q.parent.mkdir(parents=True, exist_ok=True)
    q.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(q.relative_to(ROOT), pa, s["title"])


_st = ROOT / "docs" / "stats.json"
VIVO = {v["id"]: v for c in json.loads(_st.read_text(encoding="utf-8"))["channels"].values() for v in c["videos"]} if _st.exists() else {}
if __name__ == "__main__":
    if sys.argv[1:] == ["--dia"]:
        pronto = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=4)).strftime("%Y-%m-%dT%H:%M:%SZ")   # con menos de 4 h no llega a renderizar
        van = {}
        for f in (ROOT / "scripts" / "queue").glob("*/*c-e[sn].json"):   # lo que ya esté esperando cuenta para el cupo
            van[f.parent.name] = van.get(f.parent.name, 0) + ('"reemplaza"' in f.read_text(encoding="utf-8"))
        for pa, canal, a in lista():
            if pa > pronto and van.get(canal, 0) < POR_DIA.get(canal, 2):
                van[canal] = van.get(canal, 0) + 1
                encola(a)
    elif sys.argv[1:]:
        for a in sys.argv[1:]:
            encola(a)
    else:
        for x in lista():
            print(*x)

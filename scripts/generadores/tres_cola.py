"""Pasa un guion 3D (scripts/tres/<id>.json) a la cola con sus textos de YouTube.

from scripts.generadores.tres_cola import encolar
encolar("chilena-es", "2026-12-24", hook=..., desc=..., q=..., hs="#a #b", tg="a, b", hora="20:00", titulo=None, carpeta="queue")
"""
import json
from pathlib import Path


# términos del nicho para completar las etiquetas hasta ~450 caracteres (después de las propias del tema)
EXTRA = {
    "futbol-es": "futbol, historias de futbol, datos de futbol, curiosidades del futbol, futbol mundial, leyendas del futbol, momentos historicos del futbol, champions league, mundial, shorts de futbol",
    "futbol-en": "football, soccer, football stories, soccer history, football legends, football moments, world cup, champions league, football shorts, soccer shorts, football trivia",
    "stickman-es": "historia, curiosidades historicas, sabias que, historia en un minuto, datos historicos, historia universal, cultura general, animacion, historia divertida, shorts de historia",
    "stickman-en": "history, history in one minute, did you know, world history, historical facts, fun history, history explained, animation, general knowledge, history shorts, weird history",
    "anime-es": "anime, curiosidades, datos curiosos de anime, animes famosos, manga y anime, sabias que anime, historia del anime, anime shorts, mangaka, noticias de anime, animacion 3d",
    "anime-en": "anime, anime facts you didn't know, famous anime, manga facts, anime history, mangaka, anime shorts, anime explained, anime stories, did you know anime, 3d animation",
    "misterios-es": "misterios, historia, misterios sin resolver, casos sin resolver, enigmas, documental, historia oculta, fotos historicas, sabias que, shorts de misterio",
    "misterios-en": "mystery, history, unsolved mysteries, mysteries, hidden history, documentary, historical photos, did you know, mystery shorts, true mysteries",
}


def encolar(id_, fecha, hook, desc, q, hs, tg, hora=None, titulo=None, carpeta="queue", serie=None):
    d = json.loads(Path(f"scripts/tres/{id_}.json").read_text(encoding="utf-8"))
    titulo, n, tags = titulo or d["title"], 0, []
    for t in (x.strip() for x in (tg + "," + EXTRA.get(d["channel"], "")).split(",")):
        k = len(t) + (2 if " " in t else 0) + 1
        if t and t not in tags and n + k <= 460:
            tags.append(t)
            n += k
    hs = hs.split()
    assert 12 <= len(hs) <= 15, (id_, len(hs))
    assert len(titulo) <= 80 and len(hook) <= 40, (id_, titulo, hook)
    o = {"id": f"{fecha}-3d-{id_}", "channel": d["channel"], "engine": "tres", "title": titulo, "description": desc, "comment_q": q, "hashtags": hs, "tags": tags,
         "segments": [], "shorts": [{"title": titulo, "hook": hook, "description": desc, "comment_q": q, "escena": d["escena"], "voz": d["voces"][0],
                                     "lineas": d["lineas"], "credits": [], **({"plan": d["plan"]} if d.get("plan") else {})}]}
    if serie:  # (nombre, número): lista de reproducción propia, para que pasen de un capítulo al otro
        o["serie"] = {"name": serie[0], "n": serie[1]}
    if hora:
        o["publish_at"] = f"{fecha}T{hora}:00Z"
    p = Path(f"scripts/{carpeta}/{d['channel']}/{o['id']}.json")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
    print(p, len(titulo), n)

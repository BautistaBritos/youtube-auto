"""Pone en la cola un video largo hecho con el motor 3D, juntando los capítulos scripts/tres/<base>-<parte>-<idioma>.json."""
import json
import sys
from pathlib import Path


def encolar_largo(base, partes, lang, canal, id_, publica, titulo, desc, q, hs, tags, mini, voz):
    ps = []
    for k in partes:
        d = json.loads(Path(f"scripts/tres/{base}-{k}-{lang}.json").read_text(encoding="utf-8"))
        ps.append({"titulo": d["title"], "escena": d["escena"], "plan": d["plan"], "lineas": d["lineas"]})
    assert len(titulo) <= 80 and 12 <= len(hs.split()) <= 15, (len(titulo), len(hs.split()))
    ts, n = [], 0
    for t in (x.strip() for x in tags.split(",")):
        k = len(t) + (2 if " " in t else 0) + 1
        if n + k <= 460:
            ts.append(t)
            n += k
    o = {"id": id_, "channel": canal, "engine": "tres", "title": titulo, "thumbnail_text": " ".join(mini["texto"]), "description": desc, "comment_q": q,
         "hashtags": hs.split(), "tags": ts, "publish_at": publica, "voz": voz, "mini": mini, "partes": ps, "segments": [], "shorts": []}
    p = Path(f"scripts/queue/{canal}/{id_}.json")
    p.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
    print(p, len(titulo), n)


if __name__ == "__main__":
    P = ["0-intro", "1-einstein", "2-stonehenge", "3-tsunami", "4-chaplin", "5-titanic"]
    fotos = [["einstein/albert-einstein-1947-1", .5, .36, 1.0], ["titanic/willy-st-wer-titanic-2", .56, .5, 1.05], ["chaplin/chaplin-the-tramp-1915-4", .5, .36, 1.0]]
    encolar_largo("largo-casos1", P, "es", "misterios-es", "2026-12-27-largo-casos1-es", "2026-12-27T21:00:00Z",
        "5 casos reales que cuesta creer: Titanic, Einstein y Chaplin",
        "La llave que nunca viajó en el Titanic, el cerebro robado de Einstein, el cuerpo de Chaplin que pidieron rescatar, la piedra de Stonehenge que vino de Escocia y la nena de diez años que le ganó a un tsunami. Cinco historias reales, con fotos de archivo, contadas del cinco al uno.",
        "¿La llave pudo salvar al Titanic o es una leyenda?", "#misterios #titanic #historia #einstein #chaplin #stonehenge #casosreales #tsunami #documental #historiasreales #curiosidades #misteriosreales #datoscuriosos",
        "casos reales, titanic, la llave del titanic, cerebro de einstein, albert einstein, charlie chaplin, cuerpo de chaplin robado, stonehenge, piedra del altar, tilly smith, tsunami 2004, misterios reales, historias reales, documental en español, misterios sin resolver, curiosidades de la historia, david blair titanic, frederick fleet, historias increibles, casos increibles",
        {"fotos": fotos, "texto": ["5 CASOS REALES", "QUE CUESTA CREER"]}, ["es-MX-JorgeNeural", "+4%"])
    encolar_largo("largo-casos1", P, "en", "misterios-en", "2026-12-27-largo-casos1-en", "2026-12-27T22:00:00Z",
        "5 True Cases That Sound Fake: Titanic, Einstein and Chaplin",
        "The key that missed the Titanic, Einstein's stolen brain, Charlie Chaplin's body held for ransom, the Stonehenge stone that came from Scotland, and the ten-year-old girl who beat a tsunami. Five true stories, told with real archive photos, counting down from five to one.",
        "Could that key have saved the Titanic, or is it just a legend?", "#mystery #titanic #history #einstein #chaplin #stonehenge #truestory #tsunami #documentary #historyfacts #unsolved #truestories #facts",
        "true stories, titanic, titanic key, einsteins brain, albert einstein, charlie chaplin, chaplin body stolen, stonehenge, altar stone, tilly smith, 2004 tsunami, real mysteries, history documentary, strange history, unsolved mysteries, history facts, david blair titanic, frederick fleet, unbelievable true stories",
        {"fotos": fotos, "texto": ["5 TRUE CASES", "THAT SOUND FAKE"]}, ["en-US-AndrewMultilingualNeural", "-1%"])

"""Videos LARGOS armados con Shorts que ya rindieron (temas famosos), para los canales stickman/fútbol.

Toma los bloques de cada Short (sin los llamados a suscribirse ni el «¿...? Comentalo» final), les pone un capítulo
(«Número 1: ...»), una presentación, un llamado a mitad y un cierre, y deja el guion en scripts/pruebas/.
Uso: python scripts/generadores/recopilar.py <nombre>   (ver RECOPILACIONES)
"""
import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "pruebas"

ORD = {"es": ["Número uno", "Número dos", "Número tres", "Número cuatro", "Número cinco", "Número seis", "Número siete", "Número ocho",
              "Número nueve", "Número diez"],
       "en": ["Number one", "Number two", "Number three", "Number four", "Number five", "Number six", "Number seven", "Number eight",
              "Number nine", "Number ten"]}
END_Q = {"es": re.compile(r"\s*(¿[^?]*\?\s*)+(Dale like[^.]*\.\s*)?(Comentalo|Contame|Decime[^.]*|Comentá[^.]*)\.?\s*$"),
         "en": re.compile(r"\s*([^.?!]*\?\s*)+(Hit like[^.]*\.\s*)?(Tell me[^.]*|Let me know[^.]*|Comment[^.]*)\.?\s*$")}

RECOPILACIONES = {
    "messi-cristiano-1": dict(
        id="2026-12-21-l-messi-cristiano-secretos", chans=("futbol-es", "futbol-en"),
        src=["2026-12-19-b-messi-primer-gol", "2026-12-15-b-mil-goles", "2026-12-21-a-messi-roja-barsa", "2026-12-20-k-cristiano-reagan",
             "2026-12-21-j-messi-91", "2026-12-18-cr7-1000", "2026-12-19-h-messi-lamine", "2026-12-22-f-camiseta-bolsa"],
        title=("Messi y Cristiano: 8 secretos que casi nadie conoce", "Messi and Ronaldo: 8 Secrets Almost Nobody Knows"),
        hook=("8 SECRETOS", "8 SECRETS"),
        intro=("Messi y Cristiano. Los conocés de memoria... o eso creés. Acá van ocho secretos que casi nadie conoce. Y el último es el más emocionante.",
               "Messi and Ronaldo. You think you know everything about them. Here are eight secrets almost nobody knows. And the last one is the best."),
        mid=("Si ya aprendiste algo nuevo, dale like y suscribite a Fútbol Oculto, que se viene lo mejor.",
             "If you've learned something new already, hit like and subscribe to Football Uncovered, the best part is coming."),
        end=("¿Cuál de los ocho no sabías? Dale like, suscribite y comentá de qué jugador querés el próximo video.",
             "Which of the eight didn't you know? Hit like, subscribe and comment which player you want in the next video."),
        q=("¿Cuál de los ocho secretos no sabías?", "Which of the eight secrets didn't you know?"),
        desc=("Ocho historias reales de Messi y Cristiano Ronaldo: el primer gol de Messi que le anularon, la única roja de Messi en el Barça, "
              "por qué a Cristiano le pusieron Ronaldo, los 91 goles de Messi en un año, Cristiano y los 1000 goles, y más.",
              "Eight true stories about Messi and Cristiano Ronaldo: Messi's first Barça goal that was disallowed, his only Barça red card, "
              "why Cristiano was named Ronaldo, Messi's 91 goals in a year, Ronaldo and 1,000 goals, and more."),
        hs=(["#messi", "#cristiano", "#cristianoronaldo", "#cr7", "#leomessi", "#barcelona", "#realmadrid", "#futbol", "#curiosidades",
             "#datoscuriosos", "#historiadelfutbol", "#futboloculto", "#messivsronaldo"],
            ["#messi", "#ronaldo", "#cristianoronaldo", "#cr7", "#leomessi", "#barcelona", "#realmadrid", "#football", "#facts",
             "#footballfacts", "#footballhistory", "#footballuncovered", "#messivsronaldo"]),
        tags=(["messi", "cristiano ronaldo", "messi y cristiano", "secretos de messi", "secretos de cristiano", "curiosidades de messi",
               "curiosidades de cristiano", "primer gol de messi", "roja de messi", "messi 91 goles", "cristiano 1000 goles",
               "por que cristiano se llama ronaldo", "messi lamine yamal", "historias del futbol", "futbol oculto", "datos curiosos del futbol"],
              ["messi", "cristiano ronaldo", "messi and ronaldo", "messi secrets", "ronaldo secrets", "messi facts", "ronaldo facts",
               "messi first goal", "messi red card", "messi 91 goals", "ronaldo 1000 goals", "why is cristiano called ronaldo",
               "messi lamine yamal", "football stories", "football uncovered", "football facts", "messi vs ronaldo", "goat debate", "messi stories", "ronaldo stories"])),
    "mitos-historia-1": dict(
        id="2026-12-21-l-mitos-historia", chans=("stickman-es", "stickman-en"),
        src=["2026-12-19-vikingos-v2", "2026-12-20-n-napoleon-bajito", "2026-12-20-o-maria-antonieta", "2026-12-21-m-ninjas-negro",
             "2026-12-20-j-espartanos", "2026-12-20-f-ataud-campana"],
        title=("Mitos de la historia que todos creen (y son mentira)", "History Myths Everyone Believes (That Are Totally False)"),
        hook=("ES MENTIRA", "IT'S A MYTH"),
        intro=("Los vikingos con cuernos, Napoleón bajito, los ninjas de negro. Todos lo creímos... y es mentira. Vamos uno por uno.",
               "Short Napoleon, ninjas in black, Marie Antoinette and her cake. We all believed it... and it's false. Let's go one by one."),
        mid=("Si te está gustando, dale like y suscribite, que el último mito es el más loco.",
             "If you're enjoying this, hit like and subscribe, the last myth is the craziest one."),
        end=("¿Cuál de estos mitos te creías? Dale like, suscribite y comentá qué otro mito querés que desmintamos.",
             "Which of these myths did you believe? Hit like, subscribe and comment which myth we should bust next."),
        q=("¿Cuál de estos mitos te creías?", "Which of these myths did you believe?"),
        desc=("Los mitos de la historia más famosos, desmentidos: los cascos con cuernos de los vikingos, la altura de Napoleón, "
              "«que coman pasteles», los ninjas de negro, los espartanos y los ataúdes con campana.",
              "The most famous history myths, busted: Viking horned helmets, Napoleon's height, \"let them eat cake\", "
              "ninjas in black, the Spartans and coffins with bells."),
        hs=(["#historia", "#mitos", "#vikingos", "#napoleon", "#mariaantonieta", "#ninjas", "#esparta", "#curiosidades", "#datoscuriosos",
             "#historiareal", "#sabiasque", "#stickman", "#animacion"],
            ["#history", "#myths", "#vikings", "#napoleon", "#marieantoinette", "#ninjas", "#sparta", "#facts", "#historyfacts",
             "#truestory", "#didyouknow", "#stickman", "#animation"]),
        tags=(["mitos de la historia", "mitos que todos creen", "vikingos cascos con cuernos", "napoleon era bajito", "que coman pasteles",
               "ninjas de negro", "espartanos", "enterrados vivos campana", "curiosidades de la historia", "datos curiosos", "historia animada",
               "stickman historia", "mentiras de la historia"],
              ["history myths", "myths everyone believes", "viking horned helmets", "was napoleon short", "let them eat cake",
               "ninjas wearing black", "spartans", "buried alive bell", "history facts", "fun facts", "animated history",
               "stickman history", "history lies", "false history facts", "history explained", "things you learned wrong", "amazing history facts"])),
}


def clean_end(text, lang):
    return END_Q[lang].sub("", text).strip()


def make(name):
    R = RECOPILACIONES[name]
    for li, ch in enumerate(R["chans"]):
        lang = "es" if ch.endswith("-es") else "en"
        chapters, cta_tpl, n = [], None, 0
        for sid in R["src"]:
            f = ROOT / "done" / ch / f"{sid}.json"
            if not f.exists():
                print(f"   (falta {ch}/{sid}: lo salteo)")
                continue
            d = json.loads(f.read_text(encoding="utf-8"))
            if d.get("engine") != "stickman" or not d.get("shorts"):
                continue
            segs = [copy.deepcopy(s) for s in d["shorts"][0]["segments"] if not s.get("loop_bridge")]
            for s_ in segs:  # el reloj y el medidor de cada Short no tienen sentido en una recopilación
                s_.pop("meter", None)
                s_.pop("clock", None)
            cta_tpl = cta_tpl or next((s for s in segs if s.get("cta")), None)
            body = [s for s in segs if not s.get("cta")]
            body[-1]["text"] = clean_end(body[-1]["text"], lang)
            body = [s for s in body if s["text"]]
            body[0]["text"] = f"{ORD[lang][n]}. {body[0]['text']}"
            body[0]["pop"] = f"#{n + 1} · {body[0].get('pop') or ''}".rstrip(" ·")
            body[0]["fx"] = ["flash"]
            chapters.append(body)
            n += 1
        intro = copy.deepcopy(chapters[0][1])
        intro.update(text=R["intro"][li], pop=R["hook"][li], cam="zoom_in", fx=["flash"])
        segs = [intro]
        for i, c in enumerate(chapters):
            segs += c
            if i == len(chapters) // 2 - 1 and cta_tpl:
                m = copy.deepcopy(cta_tpl)
                m["text"] = R["mid"][li]
                segs.append(m)
        if cta_tpl:
            e = copy.deepcopy(cta_tpl)
            e["text"] = R["end"][li]
            segs.append(e)
        out = {"id": R["id"], "channel": ch, "engine": "stickman", "title": R["title"][li], "hook": R["hook"][li],
               "thumbnail_text": R["hook"][li], "music": "sneaky-snitch", "comment_q": R["q"][li], "description": R["desc"][li],
               "hashtags": R["hs"][li], "tags": R["tags"][li], "segments": segs, "shorts": []}
        fn = OUT / f"{ch}-{R['id']}.json"
        fn.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, n, "capítulos,", len(segs), "bloques,", sum(len(s["text"].split()) for s in segs), "palabras")


if __name__ == "__main__":
    for nm in sys.argv[1:] or RECOPILACIONES:
        make(nm)

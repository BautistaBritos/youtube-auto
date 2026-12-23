"""Stickman — «Mitos que todos creen» #7-#9:
- Edison no inventó la bombita: Humphry Davy hizo luz eléctrica a principios del 1800 y Joseph Swan mostró una lamparita incandescente en
  Inglaterra en 1879. Edison la hizo práctica y duradera (patente de enero de 1880, filamento de bambú carbonizado de unas 1.200 horas).
  Swan y Edison terminaron armando una empresa juntos (Ediswan, 1883).
- Las pirámides no las hicieron esclavos: en 1990 se encontraron en Giza las tumbas de los obreros, enterrados con honores junto al faraón,
  con pan y cerveza y huesos rotos curados por médicos. Eran trabajadores egipcios: unos fijos y pagados, otros por turnos obligatorios.
  Lo de los esclavos viene de Heródoto y de las películas.
- Marco Polo no trajo los fideos de China: volvió en 1295, y en un inventario de Génova de 1279 ya figura «una cesta llena de macarrones».
  El mito lo difundió en 1929 una revista de la industria de pastas de Estados Unidos (Macaroni Journal).
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import S, build, ROOT  # noqa: E402
from stickman_virales import HASH, BASE  # noqa: E402
from stickman_virales6 import mshort  # noqa: E402
from stickman_virales7 import EXTRA  # noqa: E402
from stickman_mitos8 import SERIE  # noqa: E402

LAB = "19th century inventor laboratory with glass light bulbs, wires and wooden workbenches, warm glow"
LONDON = "Victorian England street at night lit by early electric lamps"
GIZA = "Giza pyramids in the desert under a bright sun, sand dunes, blue sky"
CAMP = "ancient Egyptian workers village near the pyramids with mud brick houses, bread ovens and jars of beer"
CINE = "old Hollywood movie set of ancient Egypt with cameras and lights"
VENICE = "medieval Venice harbor with wooden ships returning from a long voyage, 13th century"
GENOA = "medieval Italian kitchen with fresh pasta drying on wooden racks, 13th century"
CHINA = "ancient Chinese market with silk and noodles, red lanterns"

EDI = {"band": "none", "outfit": "suit", "cloth": "#2F2F33", "look": {"hair": "#D9D9D9", "hairstyle": "short"}}
EGY = {"band": "none", "outfit": "tunic", "cloth": "#E8DDBF", "look": {"hair": "#1B1B1B", "hairstyle": "buzz"}}
POLO = {"band": "none", "outfit": "tunic", "cloth": "#7A2E2E", "look": {"hair": "#5D4037", "hairstyle": "long", "beard": "#5D4037"}}

EDISON = [
 S("Thomas Edison no inventó la bombita de luz. Es un mito.",
   "Thomas Edison didn't invent the light bulb. It's a myth.",
   LAB, ("¿EDISON?", "EDISON?"), do="shrug", face="smug", pk=EDI, scene="room", cam="zoom_in", fx=["flash"]),
 S("Décadas antes, otros ya habían hecho luz con electricidad. Y en Inglaterra, Joseph Swan mostró su lamparita en mil ochocientos setenta y nueve.",
   "Decades earlier, others had already made light with electricity. And in England, Joseph Swan showed off his bulb in 1879.",
   LONDON, ("SWAN, 1879", "SWAN, 1879"), do="point", face="shock", pk=EDI, scene="night"),
 S("Lo que hizo Edison fue mejorarla: probó miles de materiales hasta encontrar un filamento que duraba más de mil horas.",
   "What Edison did was improve it: he tested thousands of materials until he found a filament that lasted over a thousand hours.",
   LAB, ("+1.000 HORAS", "1,000+ HOURS"), do="think", face="normal", pk=EDI, scene="room", fx=["shake"]),
 S("Y al final, Edison y Swan terminaron armando una empresa juntos.",
   "And in the end, Edison and Swan started a company together.",
   LONDON, ("SOCIOS", "PARTNERS"), do="cheer", face="happy", pk=EDI, scene="night"),
]
PIRAMIDES = [
 S("Las pirámides de Egipto no las construyeron esclavos.",
   "The pyramids of Egypt were not built by slaves.",
   GIZA, ("¿ESCLAVOS?", "SLAVES?"), do="shrug", face="smug", pk=EGY, scene="sunset", cam="zoom_in", fx=["flash"]),
 S("En mil novecientos noventa encontraron, al lado de las pirámides, las tumbas de los obreros. Los habían enterrado con honores, cerca del faraón.",
   "In 1990, right next to the pyramids, archaeologists found the workers' tombs. They had been buried with honors, near the pharaoh.",
   GIZA, ("SUS TUMBAS", "THEIR TOMBS"), do="point", face="shock", pk=EGY, scene="sunset"),
 S("Comían pan y tomaban cerveza todos los días. Y tenían médicos: hay esqueletos con huesos rotos que se curaron.",
   "They ate bread and drank beer every day. And they had doctors: there are skeletons with broken bones that healed.",
   CAMP, ("PAN Y CERVEZA", "BREAD AND BEER"), do="eat", face="happy", pk=EGY, scene="plains"),
 S("Eran trabajadores egipcios, unos pagados y otros por turnos. Lo de los esclavos lo inventaron un historiador griego y Hollywood.",
   "They were Egyptian workers, some paid and some doing shifts. The slaves part came from a Greek historian and Hollywood.",
   CINE, ("HOLLYWOOD", "HOLLYWOOD"), do="facepalm", face="normal", pk=EGY, scene="room", fx=["shake"]),
]
MARCO = [
 S("Marco Polo no trajo los fideos de China a Italia.",
   "Marco Polo didn't bring noodles from China to Italy.",
   GENOA, ("¿LOS FIDEOS?", "THE NOODLES?"), do="shrug", face="smug", pk=POLO, scene="room", cam="zoom_in", fx=["flash"]),
 S("Volvió de su viaje en mil doscientos noventa y cinco. Pero en Génova, dieciséis años antes, ya había un papel que hablaba de una canasta llena de macarrones.",
   "He came back from his trip in 1295. But in Genoa, sixteen years earlier, a document already mentioned a basket full of macaroni.",
   VENICE, ("1279: MACARRONES", "1279: MACARONI"), do="point", face="shock", pk=POLO, scene="coast"),
 S("En China sí había fideos hace miles de años. Pero en Italia ya tenían los suyos.",
   "China did have noodles thousands of years ago. But Italy already had its own.",
   CHINA, ("YA LOS TENÍAN", "ALREADY HAD THEM"), do="eat", face="happy", pk=POLO, scene="plains"),
 S("El mito lo difundió en mil novecientos veintinueve una revista de fábricas de pasta de Estados Unidos, para vender más.",
   "The myth was spread in 1929 by an American pasta industry magazine, to sell more.",
   GENOA, ("MARKETING DE 1929", "1929 MARKETING"), do="facepalm", face="normal", pk=POLO, scene="room", fx=["shake"]),
]

SHORTS = [
 dict(id="2026-12-25-g-edison-bombita", n=7, title=("Edison no inventó la bombita de luz: lo que nadie te contó", "Edison Didn't Invent the Light Bulb: What Nobody Told You"),
      hook=("¿EDISON?", "EDISON?"),
      sdesc=("Antes de Edison ya había luz eléctrica, y Joseph Swan mostró su lamparita en 1879. Edison la hizo durar más de mil horas. Terminaron siendo socios.",
             "Before Edison there was already electric light, and Joseph Swan showed his bulb in 1879. Edison made it last over a thousand hours. They ended up partners."),
      q=("¿Sabías lo de Edison?", "Did you know this about Edison?"), loop=("Por eso, aunque lo diga el libro,", "So even if the textbook says it,"),
      music="investigations", segs=mshort(EDISON, 1), pk=EDI,
      tags=(["edison bombilla", "quien invento la bombita", "thomas edison", "joseph swan", "mitos de la historia", "inventos famosos"],
            ["edison light bulb", "who invented the light bulb", "thomas edison", "joseph swan", "history myths", "famous inventions"])),
 dict(id="2026-12-26-e-piramides-esclavos", n=8, title=("Las pirámides no las hicieron esclavos: lo que hallaron en 1990", "Slaves Didn't Build the Pyramids: What They Found in 1990"),
      hook=("¿ESCLAVOS?", "SLAVES?"),
      sdesc=("En 1990 aparecieron en Giza las tumbas de los obreros de las pirámides: enterrados con honores, con pan, cerveza y médicos. Lo de los esclavos es de Hollywood.",
             "In 1990 the tombs of the pyramid workers were found at Giza: buried with honors, with bread, beer and doctors. The slave story is Hollywood."),
      q=("¿Vos creías que eran esclavos?", "Did you think they were slaves?"), loop=("Y aun así, en todas las películas,", "And still, in every movie,"),
      music="investigations", segs=mshort(PIRAMIDES, 1), pk=EGY,
      tags=(["piramides de egipto", "quien construyo las piramides", "esclavos piramides", "giza", "mitos de la historia", "antiguo egipto"],
            ["pyramids of egypt", "who built the pyramids", "pyramid slaves myth", "giza", "history myths", "ancient egypt"])),
 dict(id="2026-12-27-c-marco-polo-fideos", n=9, title=("Marco Polo no trajo los fideos de China: el mito de 1929", "Marco Polo Didn't Bring Pasta From China: A 1929 Myth"),
      hook=("¿LOS FIDEOS?", "THE NOODLES?"),
      sdesc=("Marco Polo volvió en 1295, pero en Génova ya había macarrones en 1279. El mito lo difundió una revista de pasta de EE.UU. en 1929.",
             "Marco Polo returned in 1295, but Genoa already had macaroni in 1279. The myth was spread by a US pasta magazine in 1929."),
      q=("¿Qué otro mito de comida conocés?", "What other food myth do you know?"), loop=("Y así fue como todos terminamos creyendo que", "And that's how we all ended up believing"),
      music="investigations", segs=mshort(MARCO, 1), pk=POLO,
      tags=(["marco polo fideos", "origen de la pasta", "marco polo", "historia de los fideos", "mitos de la historia", "italia"],
            ["marco polo pasta", "origin of pasta", "marco polo", "history of noodles", "history myths", "italy"])),
]


if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "stickman-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li],
                 "description": sh["sdesc"][li], "hashtags": HASH[lang] + (["#mitos", "#historiaoculta"] if li == 0 else ["#myths", "#hiddenhistory"]),
                 "tags": sh["tags"][li] + BASE[lang] + EXTRA[lang], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "loop": sh["loop"][li], "serie": {**SERIE[li], "n": sh["n"]},
                             "music": sh["music"], "segments": build(sh["segs"], li)}]}
            segs = d["shorts"][0]["segments"]
            for i, sg in enumerate(segs):  # el llamado a suscribirse, en el mismo escenario y con la misma ropa
                if sg.get("cta") and i:
                    sg["scene"] = segs[i - 1]["scene"]
                    for a in sg["actors"]:
                        a.update(dict(sh["pk"]))
            while len(",".join(d["tags"])) >= 480:
                d["tags"].pop()
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in segs), len(",".join(d["tags"])), len(d["hashtags"]))

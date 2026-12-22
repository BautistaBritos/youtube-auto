"""Stickman — serie «Mitos que todos creen» / «Myths Everyone Believes» #1-#3 (famosos, con gancho + loop):
- Einstein no reprobó matemáticas: antes de los 15 dominaba el cálculo diferencial e integral (lo dijo él en 1935 cuando le
  mostraron la nota de «Aunque usted no lo crea» de Ripley's); en la escuela suiza de Aarau el 6 era la nota máxima.
- Colón no demostró que la Tierra era redonda: los griegos lo sabían; Eratóstenes calculó su tamaño hacia el 240 a. C.;
  Colón creía que era más chica de lo que es; el mito lo popularizó la biografía de Washington Irving (1828).
- Nerón no tocó la lira mientras Roma ardía: el incendio del año 64 empezó cuando estaba en Antium; según Tácito volvió y
  abrió sus jardines para refugiados; además el violín («fiddle») no existió hasta el siglo XVI.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import S, build, ROOT  # noqa: E402
from stickman_virales import HASH, BASE  # noqa: E402
from stickman_virales6 import mshort  # noqa: E402
from stickman_virales7 import EXTRA  # noqa: E402

SCHOOL = "old Swiss school classroom in 1895 with wooden desks and a blackboard full of equations, warm daylight"
OFFICE35 = "Princeton professor office in 1935 with bookshelves and a chalkboard with equations, warm lamp light"
PORT = "Spanish port in 1492 with three wooden caravel ships, sunny morning, sea"
ATHENS = "ancient Greek library with scrolls and a globe, columns, bright daylight"
SEA = "wooden caravel ship sailing on the open Atlantic ocean in 1492, blue sky"
ROMEF = "ancient Rome burning at night in the year 64, flames over the city and temples, smoke, orange sky"
VILLA = "Roman seaside villa at Antium with columns, calm sea, sunset"
GARDEN = "Roman imperial gardens at night full of refugees with tents and torches, city glowing in the distance"

EIN = {"band": "none", "outfit": "suit", "cloth": "#6D5A4A", "look": {"hair": "#ECECEC", "hairstyle": "curly", "beard": "#ECECEC",
                                                                      "beardstyle": "stache"}}
COL = {"band": "none", "outfit": "tunic", "cloth": "#7B1F2A", "look": {"hair": "#E0E0E0", "hairstyle": "long"}}
NER = {"band": "none", "outfit": "toga", "cloth": "#F2EBDD", "look": {"hair": "#B5651D", "beard": "#B5651D"}}

EINS = [
 S("Einstein nunca reprobó matemáticas. Es uno de los mitos más repetidos del mundo.",
   "Einstein never failed math. It's one of the most repeated myths in the world.",
   OFFICE35, ("¿REPROBÓ?", "HE FAILED?"), do="facepalm", face="smug", pk=EIN, scene="room", cam="zoom_in", fx=["flash"]),
 S("En mil novecientos treinta y cinco le mostraron un recorte que decía que había reprobado. Y respondió: antes de los quince ya dominaba el cálculo.",
   "In 1935 someone showed him a clipping claiming he had failed. He answered: before fifteen I had already mastered calculus.",
   OFFICE35, ("CÁLCULO A LOS 15", "CALCULUS AT 15"), do="point", face="smug", pk=EIN, scene="room"),
 S("¿De dónde salió entonces? En su escuela de Suiza el seis era la mejor nota... y en otros países el seis parecía un desastre.",
   "So where did it come from? At his school in Switzerland a six was the top grade... and in other countries a six looked terrible.",
   SCHOOL, ("6 = LA MEJOR NOTA", "6 = TOP GRADE"), do="think", face="shock", pk=EIN, scene="room", fx=["shake"]),
 S("Lo que sí reprobó fue la parte de idiomas de un examen de ingreso, a los dieciséis. En matemáticas, sacó notas altísimas.",
   "What he did fail was the language part of an entrance exam, at sixteen. In math, his scores were outstanding.",
   SCHOOL, ("REPROBÓ IDIOMAS", "HE FAILED LANGUAGES"), do="shrug", face="happy", pk=EIN, scene="room"),
]
COLO = [
 S("Colón no demostró que la Tierra era redonda. Eso ya se sabía hace milenios.",
   "Columbus didn't prove the Earth was round. People had known that for almost two thousand years.",
   PORT, ("¿TIERRA PLANA?", "FLAT EARTH?"), do="shrug", face="smug", pk=COL, scene="coast", cam="zoom_in", fx=["flash"]),
 S("Los griegos ya lo sabían. Y un sabio llamado Eratóstenes hasta calculó su tamaño con sombras, unos doscientos cuarenta años antes de Cristo.",
   "The ancient Greeks knew it. And a scholar named Eratosthenes even calculated its size using shadows, around 240 BC.",
   ATHENS, ("240 a. C.", "240 BC"), do="point", face="happy", pk={"band": "none", "outfit": "toga", "cloth": "#F2EBDD",
                                                                  "look": {"hair": "#9E9E9E", "beard": "#9E9E9E"}}, scene="roman"),
 S("La discusión con Colón era otra: él creía que la Tierra era mucho más chica. Y estaba equivocado.",
   "The real argument with Columbus was different: he thought the Earth was much smaller. And he was wrong.",
   SEA, ("ERA MÁS CHICA", "IT WAS SMALLER"), do="think", face="shock", pk=COL, scene="deck", fx=["shake"]),
 S("Si América no hubiera estado en el medio, se quedaba sin comida en pleno océano. El mito de la Tierra plana lo inventó un escritor en mil ochocientos veintiocho.",
   "If America hadn't been in the way, he'd have run out of food mid-ocean. The flat Earth story was invented by a writer in 1828.",
   SEA, ("MITO DE 1828", "AN 1828 MYTH"), do="facepalm", face="sad", pk=COL, scene="deck"),
]
NERO = [
 S("Nerón no tocó la lira mientras Roma se incendiaba.",
   "Nero didn't play the lyre while Rome burned.",
   ROMEF, ("¿TOCABA LA LIRA?", "PLAYING WHILE IT BURNED?"), do="shrug", face="smug", pk=NER, scene="night", cam="zoom_in", fx=["flash"]),
 S("El gran incendio empezó en julio del año sesenta y cuatro. Y Nerón ni siquiera estaba en Roma: estaba en su villa de Antium, junto al mar.",
   "The great fire started in July of the year 64. And Nero wasn't even in Rome: he was at his villa in Antium, by the sea.",
   VILLA, ("NI ESTABA AHÍ", "HE WASN'T THERE"), do="point", face="shock", pk=NER, scene="coast"),
 S("Según el historiador Tácito, volvió corriendo y abrió sus propios jardines para refugiar a la gente que se había quedado sin casa.",
   "According to the historian Tacitus, he rushed back and opened his own gardens to shelter people who had lost their homes.",
   GARDEN, ("ABRIÓ SUS JARDINES", "HE OPENED HIS GARDENS"), do="wave", face="sad", pk=NER, scene="night", fx=["shake"]),
 S("Y en inglés se dice que tocaba el violín... pero el violín se inventó mil cuatrocientos años después.",
   "And in English they say he fiddled... but the violin wasn't invented until fourteen hundred years later.",
   ROMEF, ("EL VIOLÍN NO EXISTÍA", "NO VIOLINS YET"), do="facepalm", face="smug", pk=NER, scene="night"),
]

SERIE = ({"name": "Mitos que todos creen"}, {"name": "Myths Everyone Believes"})
SHORTS = [
 dict(id="2026-12-23-g-einstein-matematicas", n=1, title=("Einstein nunca reprobó matemáticas: de dónde salió el mito", "Einstein Never Failed Math: Where the Myth Came From"),
      hook=("¿REPROBÓ?", "HE FAILED?"),
      sdesc=("Einstein dominaba el cálculo antes de los 15. El mito nació de un recorte de 1935 y de la escala de notas de su escuela suiza.",
             "Einstein had mastered calculus before 15. The myth came from a 1935 clipping and his Swiss school's grading scale."),
      q=("¿Qué otro mito sobre genios creías?", "What other myth about geniuses did you believe?"), loop=("Y aun así todos dicen que", "And still everyone says"),
      music="investigations", segs=mshort(EINS, 1), pk=EIN,
      tags=(["einstein reprobo matematicas", "albert einstein", "mitos de la historia", "einstein mito", "einstein escuela", "genios de la historia"],
            ["einstein failed math", "albert einstein", "history myths", "einstein myth", "einstein school", "geniuses in history",
             "einstein facts"])),
 dict(id="2026-12-24-c-colon-tierra-plana", n=2, title=("Colón no demostró que la Tierra era redonda (ya se sabía)", "Columbus Didn't Prove the Earth Was Round"),
      hook=("¿TIERRA PLANA?", "FLAT EARTH?"),
      sdesc=("Los griegos sabían que la Tierra era redonda y Eratóstenes la midió en el 240 a. C. Colón creía que era más chica. El mito es de 1828.",
             "The Greeks knew the Earth was round and Eratosthenes measured it around 240 BC. Columbus thought it was smaller. The myth is from 1828."),
      q=("¿Te enseñaron este mito en la escuela?", "Were you taught this myth at school?"), loop=("Por eso, aunque lo repitan,", "So even if they keep saying it,"),
      music="investigations", segs=mshort(COLO, 1), pk=COL,
      tags=(["colon tierra redonda", "cristobal colon", "tierra plana mito", "eratostenes", "1492", "mitos de la historia", "descubrimiento de america"],
            ["columbus round earth", "christopher columbus", "flat earth myth", "eratosthenes", "1492", "history myths", "discovery of america"])),
 dict(id="2026-12-24-d-neron-lira", n=3, title=("Nerón no tocó la lira mientras Roma ardía", "Nero Didn't Play While Rome Burned"),
      hook=("¿TOCABA LA LIRA?", "PLAYING WHILE IT BURNED?"),
      sdesc=("El incendio de Roma del año 64 empezó con Nerón en Antium. Según Tácito abrió sus jardines a los refugiados. Y el violín no existía.",
             "The fire of Rome in 64 AD started while Nero was in Antium. Tacitus says he opened his gardens to refugees. And violins didn't exist."),
      q=("¿Qué emperador romano te parece el peor?", "Which Roman emperor was the worst?"), loop=("Y sin embargo, todos creen que", "And yet everyone believes"),
      music="investigations", segs=mshort(NERO, 1), pk=NER,
      tags=(["neron roma ardia", "neron lira", "incendio de roma", "emperador neron", "imperio romano", "tacito", "mitos de roma"],
            ["nero fiddled while rome burned", "nero lyre", "great fire of rome", "emperor nero", "roman empire", "tacitus", "roman myths"])),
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
                        a.update({k: v for k, v in sh["pk"].items()})
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in segs), len(",".join(d["tags"])), len(d["hashtags"]))

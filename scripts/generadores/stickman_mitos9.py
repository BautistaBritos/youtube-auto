"""Stickman — «Mitos que todos creen» #4-#6 (la serie rinde más que el canal en español):
- Walt Disney no está congelado: murió el 15/12/1966 y lo cremaron; sus cenizas están en Forest Lawn (Glendale). La primera
  criopreservación (James Bedford) fue en enero de 1967, un mes después. El rumor lo difundió una revista francesa en 1969.
- Newton y la manzana: no le cayó en la cabeza. En 1666, con Cambridge cerrada por la peste, vio caer una manzana en la granja de su
  familia (Woolsthorpe) y se preguntó por qué siempre cae derecho al piso; se lo contó ya anciano a William Stukeley. El árbol sigue vivo.
- Gladiadores: no hay prueba de que el pulgar abajo significara «que muera»; «pollice verso» (pulgar girado) no dice hacia dónde. La imagen
  viene del cuadro de Gérôme de 1872. Además muchos combates no terminaban en muerte: un gladiador entrenado costaba muy caro.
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

STUDIO = "1960s Hollywood animation studio office with drawing desks and cartoon sketches on the walls, warm light"
LAB = "cold 1960s laboratory with a large metal cryogenic tank and frost, blue light"
CEMET = "quiet green memorial park in California with trees and marble, sunny afternoon"
FARM = "English countryside farm in 1666 with an apple tree full of red apples, stone farmhouse, sunny day"
STUDY = "17th century scholar study with books, candles and astronomy instruments"
ARENA = "Roman Colosseum arena full of cheering crowd, sand floor, bright sun"
PAINT = "19th century art gallery with a large painting of a Roman arena in a golden frame"

DIS = {"band": "none", "outfit": "suit", "cloth": "#4A4E57", "look": {"hair": "#4E342E", "hairstyle": "slick", "beard": "#4E342E",
                                                                      "beardstyle": "stache"}}
NEW = {"band": "none", "outfit": "suit", "cloth": "#3E3A36", "look": {"hair": "#D9D9D9", "hairstyle": "long"}}
GLA = {"band": "none", "outfit": "tunic", "cloth": "#8D2A2A", "look": {"hair": "#2B1B12", "hairstyle": "buzz", "beard": "#2B1B12"}}

DISNEY = [
 S("Walt Disney no está congelado esperando volver. Es puro mito.",
   "Walt Disney is not frozen waiting to come back. It's a total myth.",
   LAB, ("¿CONGELADO?", "FROZEN?"), do="shrug", face="smug", pk=DIS, scene="room", cam="zoom_in", fx=["flash"]),
 S("Murió el quince de diciembre de mil novecientos sesenta y seis. Dos días después lo cremaron, y sus cenizas están en un cementerio de California.",
   "He died on December fifteenth, 1966. Two days later he was cremated, and his ashes rest in a cemetery in California.",
   CEMET, ("CREMADO EN 1966", "CREMATED IN 1966"), do="point", face="normal", pk=DIS, scene="plains"),
 S("Y hay un detalle que lo desarma: la primera persona congelada de la historia fue en enero de mil novecientos sesenta y siete. Un mes después de su muerte.",
   "And one detail destroys it: the first person ever frozen was in January 1967. A month after he died.",
   LAB, ("1 MES DESPUÉS", "1 MONTH LATER"), do="think", face="shock", pk=DIS, scene="room", fx=["shake"]),
 S("El rumor lo largó una revista francesa en mil novecientos sesenta y nueve, y nunca más murió.",
   "The rumor was started by a French magazine in 1969, and it never died.",
   STUDIO, ("UNA REVISTA FRANCESA", "A FRENCH MAGAZINE"), do="facepalm", face="smug", pk=DIS, scene="room"),
]
NEWTON = [
 S("A Newton nunca le cayó una manzana en la cabeza.",
   "An apple never fell on Newton's head.",
   FARM, ("¿EN LA CABEZA?", "ON HIS HEAD?"), do="facepalm", face="smug", pk=NEW, scene="plains", cam="zoom_in", fx=["flash"]),
 S("Mil seiscientos sesenta y seis: la peste cerró la universidad de Cambridge y Newton volvió a la granja de su familia.",
   "1666: the plague shut down Cambridge University and Newton went back to his family's farm.",
   FARM, ("1666 · LA PESTE", "1666 · THE PLAGUE"), do="point", face="normal", pk=NEW, scene="plains"),
 S("Ahí vio caer una manzana de un árbol y se preguntó: ¿por qué siempre cae derecho al piso, y nunca para el costado?",
   "There he saw an apple fall from a tree and wondered: why does it always fall straight down, and never sideways?",
   FARM, ("¿POR QUÉ CAE?", "WHY DOES IT FALL?"), do="think", face="shock", pk=NEW, scene="plains", fx=["shake"]),
 S("Así lo contó él mismo, ya viejo, a un amigo. De la cabeza, ni una palabra. Y lo mejor: ese árbol todavía está vivo.",
   "That's how he told it himself, as an old man, to a friend. Not a word about his head. And the best part: that tree is still alive.",
   STUDY, ("EL ÁRBOL SIGUE VIVO", "THE TREE IS STILL ALIVE"), do="cheer", face="happy", pk=NEW, scene="room"),
]
GLADIAD = [
 S("El pulgar abajo en el Coliseo no significaba «que muera».",
   "Thumbs down in the Colosseum didn't mean «kill him».",
   ARENA, ("¿PULGAR ABAJO?", "THUMBS DOWN?"), do="shrug", face="smug", pk=GLA, scene="arena", cam="zoom_in", fx=["flash"]),
 S("Los romanos escribían «pulgar girado», pero ningún texto dice hacia dónde. Nadie sabe bien cuál era el gesto.",
   "The Romans wrote «turned thumb», but no text says which way. Nobody really knows what the gesture was.",
   ARENA, ("¿HACIA DÓNDE?", "WHICH WAY?"), do="think", face="shock", pk=GLA, scene="arena"),
 S("La imagen que todos tenemos sale de un cuadro francés de mil ochocientos setenta y dos. Y después la copiaron las películas.",
   "The image we all have comes from an 1872 French painting. Then the movies copied it.",
   PAINT, ("UN CUADRO DE 1872", "AN 1872 PAINTING"), do="point", face="normal", pk=GLA, scene="museum", fx=["shake"]),
 S("Además, muchas peleas no terminaban en muerte: un gladiador entrenado costaba una fortuna, y nadie quería perderlo.",
   "Plus, many fights didn't end in death: a trained gladiator cost a fortune, and nobody wanted to lose one.",
   ARENA, ("VALÍAN UNA FORTUNA", "WORTH A FORTUNE"), do="flex", face="happy", pk=GLA, scene="arena"),
]

SHORTS = [
 dict(id="2026-12-23-h-walt-disney-congelado", n=4, title=("Walt Disney no está congelado: así se inventó el mito", "Walt Disney Isn't Frozen: How the Myth Started"),
      hook=("¿CONGELADO?", "FROZEN?"),
      sdesc=("Walt Disney murió en 1966 y fue cremado. La primera criopreservación fue un mes después. El rumor salió de una revista francesa en 1969.",
             "Walt Disney died in 1966 and was cremated. The first cryopreservation happened a month later. The rumor came from a French magazine in 1969."),
      q=("¿Vos te creías lo de Disney congelado?", "Did you believe the frozen Disney story?"), loop=("Y aun así muchos siguen diciendo:", "And yet many people still say:"),
      music="investigations", segs=mshort(DISNEY, 1), pk=DIS,
      tags=(["walt disney congelado", "walt disney", "mitos de la historia", "criogenia", "mito de disney", "leyendas urbanas"],
            ["walt disney frozen", "walt disney", "history myths", "cryonics", "disney myth", "urban legends"])),
 dict(id="2026-12-24-e-newton-manzana", n=5, title=("A Newton nunca le cayó una manzana en la cabeza", "An Apple Never Hit Newton on the Head"),
      hook=("¿EN LA CABEZA?", "ON HIS HEAD?"),
      sdesc=("1666: con Cambridge cerrada por la peste, Newton vio caer una manzana y se preguntó por qué cae derecho. Lo de la cabeza es un mito. El árbol sigue vivo.",
             "1666: with Cambridge closed by the plague, Newton watched an apple fall and wondered why it falls straight down. The head part is a myth. The tree is still alive."),
      q=("¿Qué otro mito de científicos conocés?", "What other scientist myth do you know?"), loop=("Por eso, aunque lo repitan,", "So even if they keep repeating it,"),
      music="investigations", segs=mshort(NEWTON, 1), pk=NEW,
      tags=(["newton manzana", "isaac newton", "gravedad", "mitos de la historia", "manzana de newton", "historia de la ciencia"],
            ["newton apple", "isaac newton", "gravity", "history myths", "newton apple tree", "history of science"])),
 dict(id="2026-12-25-e-gladiadores-pulgar", n=6, title=("El pulgar abajo no era «que muera»: el mito de los gladiadores", "Thumbs Down Didn't Mean Death: The Gladiator Myth"),
      hook=("¿PULGAR ABAJO?", "THUMBS DOWN?"),
      sdesc=("Ningún texto romano dice hacia dónde iba el pulgar. La imagen salió de un cuadro de 1872 y del cine. Y muchos gladiadores no morían: valían una fortuna.",
             "No Roman text says which way the thumb went. The image came from an 1872 painting and the movies. And many gladiators didn't die: they were worth a fortune."),
      q=("¿Vos te animarías a ser gladiador?", "Would you dare to be a gladiator?"), loop=("Y sin embargo todos creen que", "And yet everyone believes"),
      music="investigations", segs=mshort(GLADIAD, 1), pk=GLA,
      tags=(["gladiadores", "pulgar abajo", "coliseo romano", "mitos de roma", "pollice verso", "imperio romano"],
            ["gladiators", "thumbs down", "roman colosseum", "roman myths", "pollice verso", "roman empire"])),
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

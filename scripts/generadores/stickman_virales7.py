"""Stickman, mitos: Cleopatra y la Luna, los caballeros y la grúa, Onoda (29 años en la selva)
(guias/temas-pendientes.md S17, S18 + clásico)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import S, X, build, short, ROOT  # noqa: E402
from stickman_virales import HASH, BASE  # noqa: E402
from stickman_virales5 import EXTRA as EX5  # noqa: E402
from stickman_virales6 import END_MITO, mshort  # noqa: E402

PYR = "Great Pyramid of Giza under construction with workers and ramps, desert, bright sunny day"
ALEX = "ancient Alexandria palace by the sea with columns, bright sunny day, palm trees"
MOON = "lunar surface with an American flag and a lunar module, black sky, Earth in the distance"
CASTLE = "medieval castle courtyard with a horse and a stable, sunny day"
ARM = "medieval armory with suits of plate armor on stands, warm torch light"
FIELD = "medieval tournament field with tents and banners, sunny day, green grass"
JUNGLE = "dense tropical jungle on a Philippine island, mountains, humid, sunlight through trees"
CAMP44 = "Japanese army camp in a jungle in 1944, palm trees, wooden huts"
HAND = "jungle clearing in 1974, soldiers and a Japanese officer meeting, sunny day"

CLEO = {"band": "none", "cloth": "#F5E6B8", "look": {"hair": "#111111", "hairstyle": "long"}}
KN = {"band": "none", "cloth": "#9EA7B0"}
ONO = {"band": "none", "cloth": "#6B7B3A", "look": {"hair": "#1B1B1B", "hairstyle": "buzz"}}

CL = [
 S("Cleopatra vivió más cerca de la llegada a la Luna que de la construcción de las pirámides.",
   "Cleopatra lived closer in time to the Moon landing than to the building of the pyramids.",
   MOON, ("¿MÁS CERCA DE LA LUNA?", "CLOSER TO THE MOON?"), do="shrug", face="shock", pk=CLEO, scene="moon", cam="zoom_in", fx=["flash"]),
 S("La Gran Pirámide se terminó hace unos cuatro mil quinientos años, cerca del dos mil quinientos sesenta antes de Cristo.",
   "The Great Pyramid was finished about four and a half thousand years ago, around 2560 BC.",
   PYR, ("2560 a. C.", "2560 BC"), do="point", face="normal", pk=CLEO, scene="plains"),
 S("Cleopatra murió en el treinta antes de Cristo: dos mil quinientos años después de la pirámide. Y de ella a la Luna, en mil novecientos sesenta y nueve, hay unos dos mil.",
   "Cleopatra died in 30 BC: two and a half thousand years after the pyramid. And from her to the Moon landing in 1969, about two thousand.",
   ALEX, ("2.500 vs 2.000 AÑOS", "2,500 vs 2,000 YEARS"), do="think", face="shock", pk=CLEO, scene="coast", fx=["shake"]),
 S("Y otro dato: no era egipcia de origen. Su familia venía de un general griego de Alejandro Magno. ¿Qué dato de la historia te voló la cabeza? Comentalo.",
   "And another fact: she wasn't Egyptian by origin. Her family descended from a Greek general of Alexander the Great. What history fact blew your mind? Tell me.",
   ALEX, ("¡NO ERA EGIPCIA!", "SHE WASN'T EGYPTIAN!"), do="cheer", face="happy", pk=CLEO, scene="coast"),
]
CAB = [
 S("Los caballeros no necesitaban una grúa para subirse al caballo.",
   "Knights didn't need a crane to get on their horses.",
   CASTLE, ("¿UNA GRÚA?", "A CRANE?"), do="facepalm", face="smug", pk=KN, scene="roman", cam="zoom_in", fx=["flash"]),
 S("Una armadura completa de batalla pesaba unos veinte o veinticinco kilos, repartidos por todo el cuerpo. Menos de lo que carga un soldado de hoy.",
   "A full suit of battle armor weighed about forty-five to fifty-five pounds, spread over the whole body. Less than a modern soldier carries.",
   ARM, ("20-25 KG", "45-55 LB"), do="flex", face="smug", pk=KN, scene="museum"),
 S("Cada pieza estaba articulada: podían correr, agacharse, levantarse del piso y subir al caballo solos, de un salto.",
   "Every piece was jointed: they could run, crouch, get up off the ground and mount their horse on their own, in one jump.",
   FIELD, ("¡DE UN SALTO!", "IN ONE JUMP!"), do="jump", face="happy", pk=KN, scene="plains", fx=["shake"]),
 S("Lo de la grúa salió de libros del siglo diecinueve y de películas. ¿Vos aguantarías un día con veinticinco kilos encima? Comentalo.",
   "The crane thing came from nineteenth-century books and movies. Could you last a day with fifty pounds of armor? Tell me.",
   FIELD, ("PURO CINE", "JUST MOVIES"), do="point", face="smug", pk=KN, scene="plains"),
]
ONOD = [
 S("Un soldado japonés siguió peleando la Segunda Guerra Mundial... veintinueve años después de que terminó.",
   "A Japanese soldier kept fighting World War Two... for twenty-nine years after it ended.",
   JUNGLE, ("29 AÑOS", "29 YEARS"), do="crouch", face="angry", pk=ONO, scene="jungle", cam="zoom_in", fx=["flash"]),
 S("Se llamaba Hiroo Onoda. En mil novecientos cuarenta y cuatro lo mandaron a una isla de Filipinas con una orden: no rendirse nunca.",
   "His name was Hiroo Onoda. In 1944 he was sent to an island in the Philippines with one order: never surrender.",
   CAMP44, ("NO RENDIRSE NUNCA", "NEVER SURRENDER"), do="hold", face="normal", pk=ONO, scene="jungle"),
 S("La guerra terminó en mil novecientos cuarenta y cinco, pero él pensó que los volantes que lo anunciaban eran trampas del enemigo. Y siguió escondido en la selva.",
   "The war ended in 1945, but he thought the leaflets announcing it were enemy tricks. And he kept hiding in the jungle.",
   JUNGLE, ("¿UNA TRAMPA?", "A TRICK?"), do="think", face="angry", pk=ONO, scene="jungle", fx=["shake"]),
 S("Recién en mil novecientos setenta y cuatro se rindió, cuando su antiguo comandante viajó a la isla a darle la orden en persona. ¿Vos hubieras aguantado tanto? Comentalo.",
   "He only surrendered in 1974, when his former commander flew to the island to give him the order in person. Could you have held out that long? Tell me.",
   HAND, ("1974: SE RINDIÓ", "1974: HE SURRENDERED"), do="stand", face="sad", pk=ONO, scene="jungle"),
]

SHORTS = [
 dict(id="2026-12-21-s-cleopatra-luna", title=("Cleopatra vivió más cerca de la Luna que de las pirámides", "Cleopatra Lived Closer to the Moon Landing Than the Pyramids"),
      hook=("¿MÁS CERCA DE LA LUNA?", "CLOSER TO THE MOON?"),
      sdesc=("La Gran Pirámide: ~2560 a. C. Cleopatra murió en el 30 a. C. De ella a la llegada a la Luna (1969) pasaron menos años que de la pirámide a ella.",
             "The Great Pyramid: ~2560 BC. Cleopatra died in 30 BC. Fewer years separate her from the 1969 Moon landing than from the pyramid."),
      q=("¿Qué dato de la historia te voló la cabeza?", "What history fact blew your mind?"), music="investigations",
      segs=mshort(CL, 1), cloth=CLEO["cloth"], look=CLEO["look"],
      tags=(["cleopatra", "piramides de egipto", "llegada a la luna", "datos que vuelan la cabeza", "historia de egipto", "mitos de la historia"],
            ["cleopatra", "pyramids of egypt", "moon landing", "mind blowing facts", "ancient egypt", "history myths"])),
 dict(id="2026-12-21-t-caballeros-grua", title=("Los caballeros no necesitaban grúa para subir al caballo", "Knights Didn't Need a Crane to Get on Their Horses"),
      hook=("¿UNA GRÚA?", "A CRANE?"),
      sdesc=("Una armadura de batalla pesaba 20-25 kg repartidos por el cuerpo. Los caballeros corrían y subían solos al caballo; la grúa es un mito del siglo XIX y del cine.",
             "Battle armor weighed 45-55 lb spread over the body. Knights ran and mounted on their own; the crane is a 19th-century and movie myth."),
      q=("¿Aguantarías un día con 25 kg de armadura?", "Could you last a day in 50 lb of armor?"), music="life-of-riley",
      segs=mshort(CAB, 1), cloth=KN["cloth"],
      tags=(["caballeros medievales", "armadura medieval", "cuanto pesaba una armadura", "edad media", "mitos de la historia", "caballeros grua"],
            ["medieval knights", "medieval armor", "how heavy was armor", "middle ages", "history myths", "knight crane myth"])),
 dict(id="2026-12-21-u-onoda", title=("Siguió peleando la guerra 29 años después de que terminó", "He Kept Fighting WWII for 29 Years After It Ended"),
      hook=("29 AÑOS", "29 YEARS"),
      sdesc=("Hiroo Onoda, soldado japonés, siguió escondido en una isla de Filipinas hasta 1974: creía que el fin de la guerra era una trampa.",
             "Hiroo Onoda, a Japanese soldier, kept hiding on a Philippine island until 1974: he thought the end of the war was a trick."),
      q=("¿Vos hubieras aguantado tanto?", "Could you have held out that long?"), music="investigations",
      segs=short(ONOD, 1), cloth=ONO["cloth"], look=ONO["look"],
      tags=(["hiroo onoda", "segunda guerra mundial", "soldado japones", "29 años en la selva", "historias increibles", "sobrevivirias"],
            ["hiroo onoda", "world war 2", "japanese soldier", "29 years in the jungle", "incredible true stories", "would you survive"])),
]

EXTRA = {"es": EX5["es"] + ["mitos que todos creen", "mentiras de la historia"],
         "en": EX5["en"] + ["myths everyone believes", "history lies"]}

if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "stickman-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li],
                 "description": sh["sdesc"][li], "hashtags": HASH[lang], "tags": sh["tags"][li] + BASE[lang] + EXTRA[lang], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "music": sh["music"], "segments": build(sh["segs"], li)}]}
            segs = d["shorts"][0]["segments"]
            for i, sg in enumerate(segs):  # el llamado a suscribirse, en el mismo escenario y con la misma ropa
                if sg.get("cta") and i:
                    sg["scene"] = segs[i - 1]["scene"]
                    for a in sg["actors"]:
                        a["cloth"], a["band"] = sh["cloth"], "none"
                        if sh.get("look"):
                            a["look"] = sh["look"]
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in segs), len(",".join(d["tags"])))

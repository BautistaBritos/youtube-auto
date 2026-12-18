"""Stickman vs la Historia / Stickman vs History: 2 Shorts "¿Sobrevivirías...?" (piratas y Shackleton). Datos reales."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import P, X, S, build, short, ROOT  # noqa: E402

PIR = lambda **k: P(**{"cloth": "#7B1F1F", **k})
BB = lambda **k: X("barbanegra", "#141414", **k)
SH = lambda **k: X("shackleton", "#5D4037", **k)

DECK = "wooden pirate ship deck in the Caribbean at sunset, sails and ropes, calm turquoise sea"
GALLEY = "dark wooden ship hold with barrels and hard biscuits on a table, lantern light"
VOTE = "pirate crew gathered on a ship deck raising hands to vote, Caribbean sea, daytime"
SMOKE = "dark stormy sea at night with a black pirate ship, smoke and fire, lightning"
ICE = "ship trapped in thick Antarctic sea ice, white endless ice, cold blue sky"
CRUSH = "wooden ship being crushed by pack ice in Antarctica, broken masts, grey sky"
CAMP = "small camp of tents on Antarctic ice floe, lifeboats on the ice, penguins nearby"
BOAT = "small wooden lifeboat in a huge stormy Southern Ocean, giant grey waves"
GEORGIA = "snowy mountains of South Georgia island with a whaling station in a bay below"

PIRATA = [
 S("¿Sobrevivirías un día como pirata? Primero, olvidate del tablón: casi no hay registros de piratas que obligaran a caminarlo.",
   "Could you survive a day as a pirate? First, forget walking the plank: there are almost no records of pirates actually doing it.",
   DECK, ("¿SOBREVIVIRÍAS COMO PIRATA?", "COULD YOU SURVIVE AS A PIRATE?"), do="shrug", face="smug", pk={"cloth": "#7B1F1F"},
   scene="deck", cam="zoom_in", fx=["flash"]),
 S("El desayuno: galleta dura, a veces con gusanos, y agua que se pudría en los barriles. Por eso tomaban tanto ron.",
   "Breakfast: hard biscuit, sometimes with weevils, and water that went bad in the barrels. That's why they drank so much rum.",
   GALLEY, ("GALLETA CON GUSANOS", "BISCUIT WITH WORMS"), do="eat", face="eat", pk={"cloth": "#7B1F1F"}, scene="deck"),
 S("Pero había algo muy raro para la época: votaban. Elegían al capitán, y si no les gustaba, lo podían echar.",
   "But there was something very unusual for the time: they voted. They elected the captain, and if they didn't like him, they could kick him out.",
   VOTE, ("¡VOTABAN!", "THEY VOTED!"), scene="deck",
   actors=[PIR(x=0.3, do="cheer", face="happy"), X("p2", "#1E4E8C", x=0.55, do="cheer", face="happy"), X("cap", "#141414", x=0.8, do="scared", face="shock", facing="left")]),
 S("Y tenían seguro: según los códigos piratas, si perdías el brazo derecho en combate, te pagaban seiscientas monedas de plata.",
   "And they had insurance: under pirate codes, if you lost your right arm in battle, you got six hundred silver coins.",
   DECK, ("SEGURO PIRATA", "PIRATE INSURANCE"), do="flex", face="smug", pk={"cloth": "#7B1F1F"}, scene="deck"),
 S("El más temido de todos, Barbanegra, se ponía mechas encendidas en la barba y el sombrero para parecer un demonio entre el humo.",
   "The most feared of all, Blackbeard, put lit fuses in his beard and hat to look like a demon in the smoke.",
   SMOKE, ("BARBANEGRA", "BLACKBEARD"), scene="sea",
   actors=[BB(x=0.65, do="point", face="angry", facing="left", prop="torch"), PIR(x=0.3, do="scared", face="shock")], fx=["flash", "shake"]),
 S("Murió en 1718 peleando en cubierta: dicen que tenía cinco balazos y unas veinte heridas de espada. ¿Vos durabas un día? Comentalo.",
   "He died in 1718 fighting on deck: reports say he had five gunshot wounds and about twenty sword cuts. Would you last a day? Tell me in the comments.",
   SMOKE, ("5 BALAZOS Y 20 CORTES", "5 SHOTS, 20 CUTS"), scene="sea",
   actors=[BB(x=0.5, do="lie", face="dead")]),
]
SHACK = [
 S("¿Sobrevivirías al viaje de Shackleton? 1915: su barco, el Endurance, queda atrapado en el hielo de la Antártida.",
   "Could you survive Shackleton's expedition? 1915: his ship, the Endurance, gets trapped in the Antarctic ice.",
   ICE, ("ATRAPADOS EN EL HIELO", "TRAPPED IN THE ICE"), do="shiver", face="cold", pk={"cloth": "#5D4037"}, scene="ice",
   cam="zoom_in", fx=["flash"]),
 S("El hielo aprieta tanto que aplasta el barco como si fuera de papel. Veintiocho hombres quedan viviendo arriba del hielo, en carpas.",
   "The ice squeezes so hard it crushes the ship like paper. Twenty-eight men are left living on the ice, in tents.",
   CRUSH, ("28 HOMBRES EN EL HIELO", "28 MEN ON THE ICE"), do="scared", face="shock", pk={"cloth": "#5D4037"}, scene="ice", fx=["shake"]),
 S("Pasan meses comiendo focas y pingüinos. Cuando el hielo se rompe, escapan en tres botes hasta una isla desierta.",
   "They spend months eating seals and penguins. When the ice breaks up, they escape in three boats to a deserted island.",
   CAMP, ("FOCAS Y PINGÜINOS", "SEALS AND PENGUINS"), do="eat", face="eat", pk={"cloth": "#5D4037"}, scene="ice"),
 S("Ahí Shackleton toma un bote de siete metros y cruza unos mil trescientos kilómetros del mar más bravo del mundo, para pedir ayuda.",
   "There Shackleton takes a seven-meter boat and crosses about thirteen hundred kilometers of the roughest sea on Earth, to get help.",
   BOAT, ("1.300 KM EN UN BOTE", "1,300 KM IN A BOAT"), scene="sea",
   actors=[SH(x=0.5, do="point", face="angry")], fx=["shake"]),
 S("Llega, cruza montañas nevadas a pie hasta una estación ballenera, y vuelve a rescatarlos. Sobrevivieron los veintiocho. ¿Vos aguantabas? Comentalo.",
   "He makes it, crosses snowy mountains on foot to a whaling station, and goes back to rescue them. All twenty-eight survived. Would you have made it? Tell me in the comments.",
   GEORGIA, ("¡SOBREVIVIERON LOS 28!", "ALL 28 SURVIVED!"), scene="ice",
   actors=[SH(x=0.35, do="wave", face="happy"), P(x=0.65, do="cheer", face="happy", cloth="#5D4037")], fx=["flash"]),
]

SHORTS = [
 dict(id="2026-12-18-g-pirata", title=("¿Sobrevivirías un día como pirata? (no es como en las películas)", "Could You Survive a Day as a Pirate? (Not Like the Movies)"),
      hook=("¿SOBREVIVIRÍAS COMO PIRATA?", "COULD YOU SURVIVE AS A PIRATE?"),
      sdesc=("Galletas con gusanos, votaciones, seguro por perder un brazo y Barbanegra con la barba prendida fuego. La vida pirata real.",
             "Wormy biscuits, elections, insurance for losing an arm and Blackbeard with his beard on fire. Real pirate life."),
      q=("¿Vos durabas un día como pirata?", "Would you last a day as a pirate?"),
      music="sneaky-snitch", segs=short(PIRATA, 2),
      tags=(["piratas", "barbanegra", "vida pirata", "piratas del caribe", "sobrevivirias como pirata", "codigo pirata"],
            ["pirates", "blackbeard", "pirate life", "pirates of the caribbean", "could you survive as a pirate", "pirate code"])),
 dict(id="2026-12-19-d-shackleton", title=("¿Sobrevivirías atrapado en el hielo de la Antártida?", "Could You Survive Being Trapped in Antarctic Ice?"),
      hook=("¿AGUANTABAS EN LA ANTÁRTIDA?", "COULD YOU SURVIVE ANTARCTICA?"),
      sdesc=("1915: el Endurance de Shackleton aplastado por el hielo, 28 hombres y 1.300 km en un bote. Y sobrevivieron todos.",
             "1915: Shackleton's Endurance crushed by ice, 28 men and 1,300 km in a lifeboat. And they all survived."),
      q=("¿Vos aguantabas en el hielo?", "Would you have survived on the ice?"),
      music="volatile-reaction", segs=short(SHACK, 2),
      tags=(["shackleton", "endurance", "antartida", "supervivencia", "sobrevivirias en la antartida", "expedicion"],
            ["shackleton", "endurance", "antarctica", "survival", "could you survive antarctica", "expedition"])),
]

HASH = {"es": ["#stickman", "#sobrevivirias", "#historia", "#curiosidades", "#datoscuriosos", "#animacion", "#sabiasque",
               "#historiareal", "#supervivencia", "#stickmanvslahistoria", "#shorts", "#viral"],
        "en": ["#stickman", "#couldyousurvive", "#history", "#facts", "#funfacts", "#animation", "#didyouknow",
               "#truestory", "#survival", "#stickmanvshistory", "#shorts", "#viral"]}
BASE = {"es": ["stickman", "stickman vs la historia", "sobrevivirias", "historia", "curiosidades", "datos curiosos", "animacion",
               "historia animada", "maquina del tiempo", "sabias que", "historias reales", "supervivencia"],
        "en": ["stickman", "stickman vs history", "could you survive", "history", "fun facts", "history facts", "animation",
               "animated history", "time machine", "did you know", "true stories", "survival"]}


if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "stickman-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li],
                 "description": sh["sdesc"][li], "hashtags": HASH[lang], "tags": sh["tags"][li] + BASE[lang], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "music": sh["music"], "segments": build(sh["segs"], li)}]}
            segs = d["shorts"][0]["segments"]
            for i, sg in enumerate(segs):  # el llamado a suscribirse, en el mismo escenario y con la misma ropa
                if sg.get("cta") and i:
                    sg["scene"] = segs[i - 1]["scene"]
                    for a in sg["actors"]:
                        a["cloth"] = "#7B1F1F" if "pirata" in sh["id"] else "#5D4037"
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in d["shorts"][0]["segments"]))

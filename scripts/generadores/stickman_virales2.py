"""Stickman: Shorts "¿Sobrevivirías...?" (Hindenburg, Everest, Apolo 13). Fuentes: guias/temas-pendientes.md (S2, S3, S5)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import P, X, S, build, short, ROOT  # noqa: E402
from stickman_virales import HASH, BASE  # noqa: E402

LAKE = "giant silver zeppelin airship over a New Jersey airfield at dusk in 1937, mooring mast, people on the ground"
FIRE = "giant zeppelin airship burning in the sky at dusk, flames and smoke, airfield below"
CAMP = "Everest high camp with yellow tents on snow at 8000 meters, thin blue sky, prayer flags"
DEATH = "steep snowy ridge near the summit of Mount Everest, line of climbers, strong wind, blue sky"
CABIN = "cramped 1970 spacecraft cabin interior with switches and small windows showing Earth, dim cold light"
SPACE = "small spacecraft floating in black space with the Moon far away, stars"
BOX = "cardboard, plastic bag, hose and grey duct tape on a spacecraft panel, close up, cold light"

AST = lambda **k: X("astro", "#ECEFF1", **k)

HINDEN = [
 S("¿Sobrevivirías al Hindenburg? 1937: el dirigible más grande del mundo llega a Estados Unidos con noventa y siete personas.",
   "Could you survive the Hindenburg? 1937: the biggest airship in the world arrives in the US with ninety-seven people on board.",
   LAKE, ("¿SOBREVIVIRÍAS AL HINDENBURG?", "COULD YOU SURVIVE THE HINDENBURG?"), do="wave", face="happy", pk={"cloth": "#37474F"},
   scene="plains", cam="zoom_in", fx=["flash"]),
 S("Estaba lleno de hidrógeno, un gas que arde muy fácil. Y justo al aterrizar, se prende fuego.",
   "It was filled with hydrogen, a gas that burns very easily. And just as it's landing, it catches fire.",
   FIRE, ("¡FUEGO!", "FIRE!"), do="scared", face="shock", pk={"cloth": "#37474F"}, scene="plains", fx=["flash", "shake"]),
 S("Ardió de la cola a la punta en unos treinta y cuatro segundos. Elegí: ¿saltás o te quedás adentro?",
   "It burned from tail to nose in about thirty-four seconds. Your choice: do you jump or stay inside?",
   FIRE, ("34 SEGUNDOS", "34 SECONDS"), do="think", face="scared", pk={"cloth": "#37474F"}, scene="plains", meter=100),
 S("Lo increíble: de las noventa y siete personas, sobrevivieron sesenta y dos. Muchos saltaron cuando el dirigible ya estaba cerca del piso.",
   "The incredible part: of the ninety-seven people, sixty-two survived. Many jumped when the airship was already close to the ground.",
   LAKE, ("¡SOBREVIVIERON 62!", "62 SURVIVED!"), do="jump", face="happy", pk={"cloth": "#37474F"}, scene="plains", fx=["flash"]),
 S("¿Vos saltabas o te quedabas adentro? Comentalo.",
   "Would you jump or stay inside? Tell me in the comments.",
   LAKE, ("¿SALTÁS O TE QUEDÁS?", "JUMP OR STAY?"), do="shrug", face="smug", pk={"cloth": "#37474F"}, scene="plains"),
]
EVEREST = [
 S("¿Sobrevivirías en la zona de la muerte del Everest? Arriba de los ocho mil metros, tu cuerpo empieza a morir.",
   "Could you survive Everest's death zone? Above eight thousand meters, your body starts dying.",
   DEATH, ("LA ZONA DE LA MUERTE", "THE DEATH ZONE"), do="shiver", face="cold", pk={"cloth": "#E65100"}, scene="ice",
   cam="zoom_in", fx=["flash"]),
 S("Hay más o menos un tercio del oxígeno que tenés a nivel del mar. Cada paso cuesta como si corrieras.",
   "There's about a third of the oxygen you get at sea level. Every step feels like sprinting.",
   CAMP, ("1/3 DEL OXÍGENO", "1/3 OF THE OXYGEN"), do="crouch", face="scared", pk={"cloth": "#E65100"}, scene="ice"),
 S("Por eso no se recomienda pasar más de cuarenta y ocho horas ahí arriba.",
   "That's why spending more than forty-eight hours up there is not recommended.",
   CAMP, ("MÁXIMO 48 HORAS", "48 HOURS MAX"), do="think", face="cold", pk={"cloth": "#E65100"}, scene="ice"),
 S("Y lo más impresionante: en la montaña siguen alrededor de doscientos cuerpos. Algunos los usan los escaladores como referencia en el camino.",
   "And the most shocking part: around two hundred bodies remain on the mountain. Some are used by climbers as landmarks on the route.",
   DEATH, ("200 CUERPOS", "200 BODIES"), do="scared", face="shock", pk={"cloth": "#E65100"}, scene="ice", fx=["shake"], meter=100),
 S("Bajar uno puede llevar a varios sherpas casi un día entero. ¿Vos subirías al Everest? Comentalo.",
   "Bringing one down can take several sherpas almost a whole day. Would you climb Everest? Tell me in the comments.",
   CAMP, ("¿SUBIRÍAS?", "WOULD YOU CLIMB?"), do="shrug", face="normal", pk={"cloth": "#E65100"}, scene="ice"),
]
APOLO = [
 S("¿Sobrevivirías al Apolo 13? Abril de 1970, camino a la Luna, explota un tanque de oxígeno.",
   "Could you survive Apollo 13? April 1970, on the way to the Moon, an oxygen tank explodes.",
   SPACE, ("¿SOBREVIVIRÍAS AL APOLO 13?", "COULD YOU SURVIVE APOLLO 13?"), scene="moon", cam="zoom_in", fx=["flash", "shake"],
   actors=[AST(x=0.5, do="scared", face="shock")]),
 S("Los tres astronautas se pasan al módulo lunar, que usan como bote salvavidas. Pero estaba pensado para dos personas y dos días.",
   "The three astronauts move into the lunar module and use it as a lifeboat. But it was built for two people and two days.",
   CABIN, ("PARA 2 PERSONAS", "BUILT FOR 2"), scene="moon",
   actors=[AST(x=0.3, do="think", face="scared"), X("a2", "#ECEFF1", x=0.55, do="shiver", face="cold"), X("a3", "#ECEFF1", x=0.8, do="scared", face="shock")]),
 S("El aire se llena de dióxido de carbono. Los filtros de repuesto eran cuadrados... y el hueco, redondo.",
   "The air fills with carbon dioxide. The spare filters were square... and the slot was round.",
   CABIN, ("CUADRADO EN REDONDO", "SQUARE PEG, ROUND HOLE"), scene="moon", meter=100,
   actors=[AST(x=0.5, do="facepalm", face="scared")]),
 S("Desde la Tierra inventaron un arreglo con cartón, una bolsa, una manguera, cinta adhesiva y una media. Y funcionó.",
   "From Earth they invented a fix with cardboard, a bag, a hose, duct tape and a sock. And it worked.",
   BOX, ("CINTA Y UNA MEDIA", "DUCT TAPE AND A SOCK"), scene="moon", fx=["flash"],
   actors=[AST(x=0.5, do="cheer", face="happy")]),
 S("Pasaron frío como en una heladera para ahorrar energía, y volvieron los tres vivos. ¿Vos qué usabas para arreglar el filtro? Comentalo.",
   "They froze like in a fridge to save power, and all three made it home alive. What would you have used to fix the filter? Tell me in the comments.",
   SPACE, ("¡VOLVIERON LOS 3!", "ALL 3 CAME HOME!"), scene="moon",
   actors=[AST(x=0.5, do="wave", face="happy")]),
]

SHORTS = [
 dict(id="2026-12-19-e-hindenburg", title=("¿Sobrevivirías al Hindenburg? Ardió en 34 segundos", "Could You Survive the Hindenburg? It Burned in 34 Seconds"),
      hook=("¿SALTÁS O TE QUEDÁS?", "JUMP OR STAY?"),
      sdesc=("1937: el dirigible más grande del mundo ardió en 34 segundos. Y casi 2 de cada 3 sobrevivieron.",
             "1937: the world's biggest airship burned in 34 seconds. And almost 2 out of 3 survived."),
      q=("¿Saltabas o te quedabas adentro?", "Would you jump or stay inside?"), music="carefree", segs=short(HINDEN, 2),
      tags=(["hindenburg", "dirigible", "zepelin", "desastre del hindenburg", "sobrevivirias al hindenburg", "elegi a o b"],
            ["hindenburg", "airship", "zeppelin", "hindenburg disaster", "could you survive the hindenburg", "choose a or b"])),
 dict(id="2026-12-20-c-everest", title=("¿Sobrevivirías en la zona de la muerte del Everest?", "Could You Survive Everest's Death Zone? (8,000 m)"),
      hook=("LA ZONA DE LA MUERTE", "THE DEATH ZONE"),
      sdesc=("Arriba de 8.000 m hay un tercio del oxígeno. Y en la montaña siguen unos 200 cuerpos.",
             "Above 8,000 m there's a third of the oxygen. And around 200 bodies remain on the mountain."),
      q=("¿Subirías al Everest?", "Would you climb Everest?"), music="investigations", segs=short(EVEREST, 2),
      tags=(["everest", "zona de la muerte", "monte everest", "sobrevivirias en el everest", "alpinismo", "sherpas"],
            ["everest", "death zone", "mount everest", "could you survive everest", "mountaineering", "sherpas"])),
 dict(id="2026-12-21-b-apolo-13", title=("¿Sobrevivirías al Apolo 13? Se les acababa el aire", "Could You Survive Apollo 13? They Were Running Out of Air"),
      hook=("SE ACABABA EL AIRE", "RUNNING OUT OF AIR"),
      sdesc=("1970: explota un tanque camino a la Luna. Lo arreglaron con cartón, cinta y una media. Historia real.",
             "1970: a tank explodes on the way to the Moon. They fixed it with cardboard, tape and a sock. True story."),
      q=("¿Qué hubieras usado vos para arreglar el filtro?", "What would you have used to fix the filter?"), music="hyperfun", segs=short(APOLO, 1),
      tags=(["apolo 13", "nasa", "espacio", "sobrevivirias en el espacio", "astronautas", "houston tenemos un problema"],
            ["apollo 13", "nasa", "space", "could you survive in space", "astronauts", "houston we have a problem"])),
]

CLOTH = {"hindenburg": "#37474F", "everest": "#E65100", "apolo": "#ECEFF1"}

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
            cloth = next(v for k, v in CLOTH.items() if k in sh["id"])
            for i, sg in enumerate(segs):  # el llamado a suscribirse, en el mismo escenario y con la misma ropa
                if sg.get("cta") and i:
                    sg["scene"] = segs[i - 1]["scene"]
                    for a in sg["actors"]:
                        a["cloth"] = cloth
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in segs))

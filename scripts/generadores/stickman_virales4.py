"""Stickman: espartanos, legionarios, Gran Muralla, incendio de Londres. Fuentes: guias/temas-pendientes.md (S6, S7, S8, S11)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import S, build, short, ROOT  # noqa: E402
from stickman_virales import HASH, BASE  # noqa: E402

SPARTA = "ancient Sparta training ground with young boys and spears, dry hills, olive trees, harsh sunlight"
CAMPN = "ancient Roman army camp being built at dusk, wooden palisade, ditches, tents, soldiers digging"
MARCH = "column of Roman legionaries marching on a dirt road through green hills, shields and packs, morning"
WALL = "Great Wall of China winding over green mountains, workers carrying stones, misty morning"
RICE = "ancient Chinese workers mixing sticky rice and lime mortar in big pots, bricks, wooden scaffolding"
FIRE = "London in 1666 burning at night, wooden houses in flames, people fleeing with carts along the Thames"
RUINS = "smoking ruins of old London after the great fire, St Paul's cathedral burned, grey sky"

SPA = {"cloth": "#B71C1C"}
LEG = {"cloth": "#C62828"}
OBR = {"cloth": "#5D4037"}
LON = {"cloth": "#37474F"}

ESP = [
 S("A los espartanos los sacaban de su casa a los siete años. Y les enseñaban a robar.",
   "Spartan boys were taken from home at seven years old. And they were taught to steal.",
   SPARTA, ("¡A LOS 7 AÑOS!", "AT AGE 7!"), do="scared", face="shock", pk=SPA, scene="roman", cam="zoom_in", fx=["flash"]),
 S("Pasaban al entrenamiento del Estado, el agogé. Una sola capa para todo el año, y descalzos, para endurecerse.",
   "They entered the state training, the agoge. One cloak for the whole year, and barefoot, to toughen up.",
   SPARTA, ("UNA CAPA POR AÑO", "ONE CLOAK A YEAR"), do="shiver", face="cold", pk=SPA, scene="roman"),
 S("Les daban poca comida a propósito. Robar comida estaba permitido... pero si te atrapaban, te castigaban. No por robar: por dejarte atrapar.",
   "They were given little food on purpose. Stealing food was allowed... but if you got caught, you were punished. Not for stealing: for getting caught.",
   SPARTA, ("¡NO TE DEJES ATRAPAR!", "DON'T GET CAUGHT!"), do="crouch", face="smug", pk=SPA, scene="roman", fx=["shake"], meter=100),
 S("Y así durante años, hasta ser soldados. ¿Hasta qué edad durabas vos? Comentalo.",
   "And it went on for years, until they became soldiers. How long would you last? Tell me in the comments.",
   SPARTA, ("¿CUÁNTO DURABAS?", "HOW LONG WOULD YOU LAST?"), do="think", face="normal", pk=SPA, scene="roman"),
]
LEGI = [
 S("¿Sobrevivirías como legionario romano? Marchabas todo el día... y a la noche construías un fuerte.",
   "Could you survive as a Roman legionary? You marched all day... and at night you built a fort.",
   MARCH, ("UN FUERTE CADA NOCHE", "A FORT EVERY NIGHT"), do="scared", face="shock", pk=LEG, scene="rome", cam="zoom_in", fx=["flash"]),
 S("El paso normal era de veinte millas romanas en cinco horas, unos treinta kilómetros, cargando armas, comida y herramientas.",
   "The standard pace was twenty Roman miles in five hours, about eighteen miles, carrying weapons, food and tools.",
   MARCH, ("30 KM EN 5 HORAS", "18 MILES IN 5 HOURS"), do="walk", face="sad", pk=LEG, scene="rome"),
 S("Y en territorio enemigo, cada noche cavaban una zanja, levantaban una empalizada y armaban un campamento fortificado. A la mañana, lo desarmaban.",
   "And in enemy territory, every night they dug a ditch, built a palisade and set up a fortified camp. In the morning, they took it down.",
   CAMPN, ("¡Y A LA MAÑANA LO DESARMABAN!", "AND TOOK IT DOWN AT DAWN!"), do="hold", face="angry", pk=LEG, scene="rome", fx=["shake"], meter=100),
 S("Al otro día, otra vez. ¿Vos aguantabas la primera marcha? Comentalo.",
   "The next day, again. Would you survive the first march? Tell me in the comments.",
   CAMPN, ("¿AGUANTABAS?", "COULD YOU HANDLE IT?"), do="sit", face="sad", pk=LEG, scene="rome"),
]
MUR = [
 S("¿Sobrevivirías construyendo la Gran Muralla china? Mide más de veintiún mil kilómetros.",
   "Could you survive building the Great Wall of China? It's over thirteen thousand miles long.",
   WALL, ("+21.000 KM", "13,000+ MILES"), do="scared", face="shock", pk=OBR, scene="plains", cam="zoom_in", fx=["flash"]),
 S("La levantaron durante siglos, con soldados, campesinos y presos cargando piedras por montañas empinadas.",
   "It was built over centuries, by soldiers, farmers and prisoners carrying stones up steep mountains.",
   WALL, ("SIGLOS DE TRABAJO", "CENTURIES OF WORK"), do="hold", face="sad", pk=OBR, scene="plains"),
 S("Y en una época el pegamento era... arroz. Mezclaban arroz pegajoso con cal, y lo confirmaron en laboratorio.",
   "And at one point the glue was... rice. They mixed sticky rice with lime, and labs have confirmed it.",
   RICE, ("PEGAMENTO DE ARROZ", "RICE MORTAR"), do="think", face="smug", pk=OBR, scene="plains", meter=100),
 S("Ah, y el mito: no, no se ve a simple vista desde el espacio. ¿Pirámides o Gran Muralla, dónde durabas más? Comentalo.",
   "Oh, and the myth: no, you can't see it with the naked eye from space. Pyramids or Great Wall, where would you last longer? Tell me in the comments.",
   WALL, ("NO SE VE DESDE EL ESPACIO", "NOT VISIBLE FROM SPACE"), do="shrug", face="smug", pk=OBR, scene="plains", fx=["shake"]),
]
LONDRES = [
 S("En mil seiscientos sesenta y seis se quemaron trece mil casas en Londres. Y oficialmente murieron... seis personas.",
   "In 1666, thirteen thousand houses burned in London. And officially... six people died.",
   FIRE, ("¿SOLO 6?", "ONLY 6?"), do="scared", face="shock", pk=LON, scene="sunset", cam="zoom_in", fx=["flash", "shake"]),
 S("El fuego arrancó en una panadería y en una ciudad de casas de madera pegadas, el viento lo llevó por todos lados durante días.",
   "The fire started in a bakery, and in a city of wooden houses packed together, the wind carried it everywhere for days.",
   FIRE, ("¡CASAS DE MADERA!", "WOODEN HOUSES!"), do="flee", face="scared", pk=LON, scene="sunset", meter=100),
 S("Ardieron más de trece mil casas y ochenta y siete iglesias. Unas cien mil personas se quedaron sin techo.",
   "Over thirteen thousand houses and eighty-seven churches burned. About a hundred thousand people were left homeless.",
   RUINS, ("100.000 SIN CASA", "100,000 HOMELESS"), do="sit", face="sad", pk=LON, scene="ashfall"),
 S("Pero los historiadores creen que murieron muchos más: a los pobres casi no se los registraba. ¿Vos cómo escapabas? Comentalo.",
   "But historians think many more died: the poor were barely recorded. How would you escape? Tell me in the comments.",
   RUINS, ("MUCHOS MÁS", "MANY MORE"), do="think", face="normal", pk=LON, scene="ashfall"),
]

SHORTS = [
 dict(id="2026-12-20-j-espartanos", title=("A los espartanos los entrenaban para robar desde los 7 años", "Spartan Kids Were Trained to Steal From Age 7"),
      hook=("¡A LOS 7 AÑOS!", "AT AGE 7!"),
      sdesc=("El agogé espartano: a los 7 años al Estado, una capa por año, descalzos y con poca comida. Robar valía, dejarse atrapar no.",
             "The Spartan agoge: taken at 7, one cloak a year, barefoot and underfed. Stealing was fine, getting caught wasn't."),
      q=("¿Hasta qué edad durabas vos?", "How long would you last?"), music="funky-chunk", segs=short(ESP, 1), cloth=SPA["cloth"],
      tags=(["espartanos", "esparta", "agoge", "entrenamiento espartano", "300", "antigua grecia"],
            ["spartans", "sparta", "agoge", "spartan training", "300", "ancient greece"])),
 dict(id="2026-12-21-i-legionario", title=("¿Sobrevivirías como legionario? Un fuerte cada noche", "Could You Survive as a Roman Legionary? A Fort Every Night"),
      hook=("UN FUERTE CADA NOCHE", "A FORT EVERY NIGHT"),
      sdesc=("30 km en 5 horas cargando todo, y a la noche un campamento fortificado que a la mañana se desarmaba. La vida del legionario.",
             "18 miles in 5 hours carrying everything, then a fortified camp every night, taken down at dawn. Legionary life."),
      q=("¿Vos aguantabas la primera marcha?", "Would you survive the first march?"), music="daily-beetle", segs=short(LEGI, 1), cloth=LEG["cloth"],
      tags=(["legionario romano", "ejercito romano", "campamento romano", "imperio romano", "sobrevivirias en roma", "roma antigua"],
            ["roman legionary", "roman army", "roman fort every night", "roman empire", "could you survive in rome", "ancient rome"])),
 dict(id="2026-12-22-e-gran-muralla", title=("¿Sobrevivirías construyendo la Gran Muralla china?", "Could You Survive Building the Great Wall of China?"),
      hook=("+21.000 KM", "13,000+ MILES"),
      sdesc=("Más de 21.000 km, siglos de trabajo y un mortero hecho con arroz. Y no, no se ve desde el espacio.",
             "Over 13,000 miles, centuries of work and a mortar made with rice. And no, you can't see it from space."),
      q=("¿Pirámides o Gran Muralla: dónde durabas más?", "Pyramids or Great Wall: where would you last longer?"), music="wallpaper", segs=short(MUR, 1), cloth=OBR["cloth"],
      tags=(["gran muralla china", "muralla china", "china antigua", "mortero de arroz", "se ve desde el espacio", "maravillas del mundo"],
            ["great wall of china", "great wall", "ancient china", "sticky rice mortar", "visible from space myth", "wonders of the world"])),
 dict(id="2026-12-23-c-incendio-londres", title=("Se quemaron 13.200 casas y solo se registraron 6 muertos", "13,200 Houses Burned... and Only 6 Deaths Were Recorded"),
      hook=("¿SOLO 6?", "ONLY 6?"),
      sdesc=("El Gran Incendio de Londres, 1666: 13.200 casas y 87 iglesias quemadas, 100.000 sin techo... y 6 muertes registradas.",
             "The Great Fire of London, 1666: 13,200 houses and 87 churches burned, 100,000 homeless... and 6 recorded deaths."),
      q=("¿Vos cómo escapabas?", "How would you escape?"), music="investigations", segs=short(LONDRES, 1), cloth=LON["cloth"],
      tags=(["gran incendio de londres", "londres 1666", "incendio historico", "historia de inglaterra", "sobrevivirias", "desastres historicos"],
            ["great fire of london", "london 1666", "historic fire", "english history", "could you survive", "historic disasters"])),
]

EXTRA = {"es": ["sobrevivirias", "que harias", "historia animada", "stickman en español", "historia para principiantes", "datos que no sabias",
                "curiosidades historicas", "animacion"],
         "en": ["would you survive", "what would you do", "animated history", "stickman animation", "history explained", "facts you didn't know",
                "history facts", "animation"]}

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
                        a["cloth"] = sh["cloth"]
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in segs), len(",".join(d["tags"])))

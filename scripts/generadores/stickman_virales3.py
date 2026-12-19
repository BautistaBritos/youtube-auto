"""Stickman: Shorts «¿Sobrevivirías...?» (avalancha A/B, ataúdes con campana, Mayflower, eyección). Fuentes: guias/temas-pendientes.md (S4, S9, S10, S13)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import S, build, short, ROOT  # noqa: E402
from stickman_virales import HASH, BASE  # noqa: E402

SLOPE = "snowy mountain slope with a huge avalanche of white snow rushing down, skier in red jacket, blue sky"
BURIED = "person buried under deep white snow, only a hand visible, rescue dog and rescuers with probes, bright day"
GRAVE = "old 1800s cemetery at night with a small bell on a post above a fresh grave, foggy, full moon"
COFFIN = "victorian safety coffin with a rope and bell, old patent drawing style, candlelight"
SHIP = "old wooden sailing ship Mayflower on a stormy grey Atlantic ocean in 1620, huge waves"
HOLD = "cramped dark lower deck of a 1620 wooden ship, families sitting on the floor, lanterns, wet wood"
WINTER = "snowy 1620 New England coast in winter, small wooden huts, grey sky, sailing ship anchored in the bay"
JET = "grey fighter jet flying low over mountains, blue sky, contrail"
EJECT = "pilot ejecting from a fighter jet with a rocket seat, canopy flying off, smoke trail, blue sky"
CHUTE = "parachute with a pilot floating down over green fields, fighter jet crashing far away, blue sky"

SKI = {"cloth": "#D32F2F"}
PIL = {"cloth": "#556B2F"}
PIL2 = {"cloth": "#1B2B44"}

AVA = [
 S("¿Sobrevivirías a una avalancha? Te quedás enterrado bajo la nieve. Elegí: A, gritar con todas tus fuerzas. B, hacerte un hueco de aire frente a la cara.",
   "Could you survive an avalanche? You're buried under the snow. Choose: A, scream as loud as you can. B, make an air pocket in front of your face.",
   SLOPE, ("¿A O B?", "A OR B?"), do="scared", face="shock", pk=SKI, scene="ice", cam="zoom_in", fx=["flash", "shake"]),
 S("Si elegiste B, bien: es lo que recomiendan los rescatistas. Gritar gasta aire, y bajo la nieve casi nadie te escucha.",
   "If you picked B, good: that's what rescuers recommend. Screaming wastes air, and under the snow almost nobody can hear you.",
   BURIED, ("¡LA B!", "B!"), do="crouch", face="scared", pk=SKI, scene="ice"),
 S("Ahora, el reloj: si te sacan en los primeros dieciocho minutos, sobrevive más del noventa por ciento.",
   "Now, the clock: if they dig you out in the first eighteen minutes, more than ninety percent survive.",
   BURIED, ("18 MINUTOS", "18 MINUTES"), do="think", face="cold", pk=SKI, scene="ice", meter=100),
 S("Pero entre los diecinueve y los treinta y cinco minutos, solo un tercio. Por eso los esquiadores van con baliza y pala: tus amigos son tu rescate. ¿Elegiste A o B? Comentalo.",
   "But between nineteen and thirty-five minutes, only about a third. That's why skiers carry a beacon and a shovel: your friends are your rescue. Did you pick A or B? Tell me in the comments.",
   BURIED, ("SOLO UN TERCIO", "ONLY A THIRD"), do="shiver", face="cold", pk=SKI, scene="ice", fx=["shake"]),
]
ATA = [
 S("En el mil ochocientos, a algunos los enterraban con una campana... por si estaban vivos.",
   "In the 1800s, some people were buried with a bell... in case they were still alive.",
   GRAVE, ("UNA CAMPANA", "A BELL"), do="scared", face="shock", pk={"cloth": "#212121"}, scene="night", cam="zoom_in", fx=["flash"]),
 S("El miedo a que te entierren vivo era tan común que se inventaron los ataúdes de seguridad. Solo en Alemania se patentaron más de treinta modelos.",
   "The fear of being buried alive was so common that people invented safety coffins. In Germany alone, more than thirty designs were patented.",
   COFFIN, ("ATAÚDES DE SEGURIDAD", "SAFETY COFFINS"), do="think", face="scared", pk={"cloth": "#212121"}, scene="night"),
 S("Uno de los más famosos, patentado en mil ochocientos sesenta y ocho, tenía una cuerda atada a la mano y una campana afuera. Algunos traían hasta un tubo para respirar.",
   "One of the most famous, patented in 1868, had a rope tied to your hand and a bell above ground. Some even had a tube to breathe.",
   COFFIN, ("CUERDA + CAMPANA", "ROPE + BELL"), do="hold", face="smug", pk={"cloth": "#212121"}, scene="night", meter=100),
 S("¿Y cuántos se salvaron con uno? Que se sepa, ninguno. No hay ni un caso documentado. ¿Vos pedirías la campana? Comentalo.",
   "And how many were saved by one? As far as we know, none. Not a single documented case. Would you ask for the bell? Tell me in the comments.",
   GRAVE, ("¿CUÁNTOS SE SALVARON?", "HOW MANY WERE SAVED?"), do="shrug", face="smug", pk={"cloth": "#212121"}, scene="night", fx=["shake"]),
]
MAY = [
 S("¿Sobrevivirías al viaje del Mayflower? Casi la mitad no llegó a la primavera.",
   "Could you survive the Mayflower? Almost half didn't see spring.",
   SHIP, ("CASI LA MITAD", "ALMOST HALF"), do="scared", face="shock", pk={"cloth": "#4E342E"}, scene="deck", cam="zoom_in", fx=["flash", "shake"]),
 S("Mil seiscientos veinte: ciento dos pasajeros cruzan el Atlántico apretados en la bodega de un barco de carga, durante más de dos meses.",
   "1620: a hundred and two passengers cross the Atlantic crammed into the hold of a cargo ship, for more than two months.",
   HOLD, ("102 PASAJEROS", "102 PASSENGERS"), do="crouch", face="scared", pk={"cloth": "#4E342E"}, scene="deck"),
 S("Llegan en pleno invierno, sin casas, con escorbuto y poca comida. Muchos siguen viviendo en el barco.",
   "They arrive in the middle of winter, with no houses, scurvy and little food. Many keep living on the ship.",
   WINTER, ("INVIERNO Y ESCORBUTO", "WINTER AND SCURVY"), do="shiver", face="cold", pk={"cloth": "#4E342E"}, scene="ice", meter=100),
 S("Para la primavera habían muerto cuarenta y cinco de los ciento dos. ¿Vos te subías al barco? Comentalo.",
   "By spring, forty-five of the hundred and two had died. Would you get on the ship? Tell me in the comments.",
   WINTER, ("45 DE 102", "45 OF 102"), do="think", face="sad", pk={"cloth": "#4E342E"}, scene="ice"),
]
EJE = [
 S("¿Sobrevivirías si te eyectás de un avión de combate? Tenés un segundo para decidir.",
   "Could you survive ejecting from a fighter jet? You have one second to decide.",
   JET, ("¡EYECTATE!", "EJECT!"), do="scared", face="shock", pk=PIL, scene="plains", cam="zoom_in", fx=["flash", "shake"]),
 S("Tirás de la manija y un cohete debajo del asiento te dispara fuera del avión, con cabina y todo volando por el aire.",
   "You pull the handle and a rocket under your seat fires you out of the jet, canopy flying off.",
   EJECT, ("UN COHETE EN EL ASIENTO", "A ROCKET IN YOUR SEAT"), do="cheer", face="shock", pk=PIL, scene="plains", fx=["shake"], meter=100),
 S("Los primeros asientos eran tan bruscos que las lesiones de espalda eran comunes. Pero funcionaban.",
   "The first seats were so violent that back injuries were common. But they worked.",
   CHUTE, ("LESIONES DE ESPALDA", "BACK INJURIES"), do="crouch", face="scared", pk=PIL, scene="plains"),
 S("Una sola empresa, Martin-Baker, ya salvó más de siete mil ochocientos pilotos desde mil novecientos cuarenta y nueve. ¿Te eyectabas o intentabas aterrizar? Comentalo.",
   "One company alone, Martin-Baker, has saved more than seven thousand eight hundred pilots since 1949. Would you eject or try to land? Tell me in the comments.",
   CHUTE, ("+7.800 SALVADOS", "7,800+ SAVED"), do="wave", face="happy", pk=PIL, scene="plains", fx=["flash"]),
]

SHORTS = [
 dict(id="2026-12-19-k-avalancha", title=("¿Sobrevivirías a una avalancha? Tenés solo 18 minutos", "Could You Survive an Avalanche? You Have 18 Minutes"),
      hook=("¿A O B?", "A OR B?"),
      sdesc=("Elegí A o B: qué hacer si te entierra una avalancha. Los primeros 18 minutos lo cambian todo.",
             "Choose A or B: what to do if an avalanche buries you. The first 18 minutes change everything."),
      q=("¿Elegiste A o B?", "Did you pick A or B?"), music="local-forecast-elevator", segs=short(AVA, 1), cloth=SKI["cloth"],
      tags=(["avalancha", "sobrevivirias a una avalancha", "elegi a o b", "que hacer en una avalancha", "esqui", "supervivencia"],
            ["avalanche", "could you survive an avalanche", "choose a or b", "what to do in an avalanche", "skiing", "survival"])),
 dict(id="2026-12-20-f-ataud-campana", title=("En 1800 te enterraban con una campana por si estabas vivo", "In the 1800s, Coffins Had Bells in Case You Were Alive"),
      hook=("UNA CAMPANA", "A BELL"),
      sdesc=("Los ataúdes de seguridad del siglo XIX: cuerda, campana y hasta un tubo para respirar. ¿Cuántos se salvaron?",
             "19th-century safety coffins: a rope, a bell and even a breathing tube. How many were saved?"),
      q=("¿Vos pedirías la campana?", "Would you ask for the bell?"), music="investigations", segs=short(ATA, 1), cloth="#212121",
      tags=(["ataud de seguridad", "enterrado vivo", "campana en el ataud", "siglo xix", "historia rara", "datos curiosos"],
            ["safety coffin", "buried alive", "coffin bell", "1800s", "weird history", "fun facts"])),
 dict(id="2026-12-21-e-mayflower", title=("¿Sobrevivirías al Mayflower? La mitad no pasó el invierno", "Could You Survive the Mayflower? Half Didn't See Spring"),
      hook=("CASI LA MITAD", "ALMOST HALF"),
      sdesc=("1620: 102 pasajeros, más de dos meses en la bodega y un invierno brutal. Murieron 45 antes de la primavera.",
             "1620: 102 passengers, over two months in the hold and a brutal winter. 45 died before spring."),
      q=("¿Vos te subías al barco?", "Would you get on the ship?"), music="pixel-peeker-polka-faster", segs=short(MAY, 1), cloth="#4E342E",
      tags=(["mayflower", "sobrevivirias al mayflower", "peregrinos", "1620", "historia de estados unidos", "supervivencia"],
            ["mayflower", "could you survive the mayflower", "pilgrims", "1620", "thanksgiving history", "survival"])),
 dict(id="2026-12-22-b-eyeccion", title=("¿Sobrevivirías si te eyectás de un avión de combate?", "Could You Survive Ejecting From a Fighter Jet?"),
      hook=("¡EYECTATE!", "EJECT!"),
      sdesc=("Un cohete debajo del asiento te saca del avión en un segundo. Martin-Baker ya salvó más de 7.800 pilotos.",
             "A rocket under your seat fires you out in a second. Martin-Baker has saved over 7,800 pilots."),
      q=("¿Te eyectabas o intentabas aterrizar?", "Would you eject or try to land?"), music="hyperfun", segs=short(EJE, 1), cloth=PIL["cloth"],
      tags=(["asiento eyectable", "eyectarse de un avion", "piloto de combate", "top gun", "martin baker", "supervivencia"],
            ["ejection seat", "ejecting from a fighter jet", "fighter pilot", "top gun", "martin baker", "survival"])),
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

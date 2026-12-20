"""Stickman: Saturnales (la «Navidad» romana) y Vesna Vulović (10.000 m sin paracaídas). Fuentes: guias/temas-pendientes.md (S20, S21)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import S, X, build, short, ROOT  # noqa: E402
from stickman_virales import HASH, BASE  # noqa: E402

FEAST = "ancient Roman banquet hall in December lit by oil lamps and candles, long tables with food, garlands, festive"
STREET = "ancient Roman street at night during Saturnalia festival, people with felt caps celebrating, lamps, dice games"
GIFTS = "ancient Roman market stall with small clay figurines, candles and oil lamps as gifts, warm light"
PLANE = "airliner cabin in 1972, flight attendant with cart, seats, small windows, daylight"
SKY = "airplane tail section falling through clouds over snowy forested mountains, dramatic sky"
SNOW = "snowy forested mountain slope with broken airplane tail among trees, rescuers arriving, winter day"

ESC = {"cloth": "#8D6E4E"}
AMO = {"cloth": "#6A1B9A"}
AZA = {"cloth": "#1565C0"}

SAT = [
 S("¿Sobrevivirías a la Navidad romana? Durante una semana, los esclavos se sentaban en la mesa de sus amos. Elegí: ¿amo o esclavo?",
   "Could you survive a Roman Christmas? For a whole week, slaves sat at their masters' tables. Choose: master or slave?",
   FEAST, ("¿AMO O ESCLAVO?", "MASTER OR SLAVE?"), scene="roman", cam="zoom_in", fx=["flash"],
   actors=[X("amo", AMO["cloth"], x=0.3, do="shrug", face="smug"), X("esclavo", ESC["cloth"], x=0.7, do="cheer", face="happy", facing="left")]),
 S("Se llamaban Saturnales, en honor al dios Saturno. Arrancaban el diecisiete de diciembre y duraban una semana: banquetes, juegos de dados y regalos.",
   "It was called Saturnalia, for the god Saturn. It started on December seventeenth and lasted a week: feasts, dice games and gifts.",
   STREET, ("17 DE DICIEMBRE", "DECEMBER 17"), do="cheer", face="happy", pk=ESC, scene="roman"),
 S("Todos usaban un gorrito de fieltro, el de los esclavos liberados. Y según algunos autores, hasta los amos servían la comida.",
   "Everyone wore a felt cap, the one worn by freed slaves. And according to some writers, masters even served the food.",
   FEAST, ("¡LOS AMOS SERVÍAN!", "MASTERS SERVED!"), scene="roman", fx=["shake"], meter=100,
   actors=[X("amo", AMO["cloth"], x=0.3, do="hold", face="sad"), X("esclavo", ESC["cloth"], x=0.7, do="flex", face="smug", facing="left")]),
 S("Y el último día se regalaban velas y muñequitos de barro. Suena conocido, ¿no? ¿Vos qué elegías, amo o esclavo? Comentalo.",
   "And on the last day people gave candles and little clay figurines. Sounds familiar, right? Which would you pick, master or slave? Tell me in the comments.",
   GIFTS, ("VELAS Y MUÑEQUITOS", "CANDLES AND FIGURINES"), do="wave", face="happy", pk=ESC, scene="roman"),
]
VES = [
 S("Cayó desde diez mil metros sin paracaídas. Y sobrevivió. Es récord Guinness.",
   "She fell thirty-three thousand feet without a parachute. And survived. It's a Guinness record.",
   SKY, ("10.000 METROS", "33,000 FEET"), do="scared", face="shock", pk=AZA, scene="ice", cam="zoom_in", fx=["flash", "shake"]),
 S("Mil novecientos setenta y dos. Vesna Vulović, azafata, ni siquiera tenía que estar en ese vuelo: la confundieron con otra azafata que también se llamaba Vesna.",
   "1972. Vesna Vulović, a flight attendant, wasn't even supposed to be on that flight: they mixed her up with another attendant also named Vesna.",
   PLANE, ("NI SIQUIERA LE TOCABA", "SHE WASN'T EVEN SCHEDULED"), do="wave", face="happy", pk=AZA, scene="plains"),
 S("Sobre Checoslovaquia, una bomba hace explotar el avión. Ella queda atrapada en la cola, que cae sobre una ladera nevada con árboles.",
   "Over Czechoslovakia, a bomb blows up the plane. She's trapped in the tail, which falls onto a snowy, wooded slope.",
   SKY, ("ATRAPADA EN LA COLA", "TRAPPED IN THE TAIL"), do="crouch", face="scared", pk=AZA, scene="ice", fx=["shake"], meter=100),
 S("Fue la única sobreviviente. Años después, Paul McCartney le entregó el certificado del récord. ¿Vos volverías a subirte a un avión? Comentalo.",
   "She was the only survivor. Years later, Paul McCartney handed her the record certificate. Would you ever get on a plane again? Tell me in the comments.",
   SNOW, ("LA ÚNICA SOBREVIVIENTE", "THE ONLY SURVIVOR"), do="think", face="normal", pk=AZA, scene="ice"),
]

SHORTS = [
 dict(id="2026-12-21-l-saturnales", title=("¿Sobrevivirías a la Navidad romana? Los esclavos mandaban", "Could You Survive a Roman Christmas? Slaves Were in Charge"),
      hook=("¿AMO O ESCLAVO?", "MASTER OR SLAVE?"),
      sdesc=("Las Saturnales: una semana de diciembre con banquetes, regalos y los roles al revés. La «Navidad» de los romanos.",
             "Saturnalia: a December week of feasts, gifts and roles turned upside down. The Romans' «Christmas»."),
      q=("¿Qué elegías ser en las Saturnales: amo o esclavo?", "Which would you be at Saturnalia: master or slave?"), music="life-of-riley",
      segs=short(SAT, 1), cloth=ESC["cloth"],
      tags=(["saturnales", "navidad romana", "saturnalia", "roma antigua", "origen de la navidad", "elegi a o b"],
            ["saturnalia", "roman christmas", "ancient rome", "origin of christmas", "roman festival", "choose a or b"])),
 dict(id="2026-12-23-e-vesna", title=("¿Sobrevivirías a caer 10.000 m sin paracaídas? Ella sí", "She Fell 33,000 Feet Without a Parachute and Survived"),
      hook=("10.000 METROS", "33,000 FEET"),
      sdesc=("Vesna Vulović, 1972: cayó 10.160 metros atrapada en la cola de un avión y sobrevivió. Récord Guinness.",
             "Vesna Vulović, 1972: she fell 33,330 feet trapped in a plane's tail and survived. A Guinness record."),
      q=("¿Vos volverías a subirte a un avión?", "Would you ever get on a plane again?"), music="investigations", segs=short(VES, 1), cloth=AZA["cloth"],
      tags=(["vesna vulovic", "caida sin paracaidas", "record guinness", "sobrevivio a una caida", "sobrevivirias", "historias increibles"],
            ["vesna vulovic", "fall without parachute", "guinness world record", "survived a fall", "could you survive", "incredible true stories"])),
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

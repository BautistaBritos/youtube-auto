"""Fútbol: Shorts clásicos de «lo que no sabías» (guias/temas-pendientes.md F7, F9, F10, F11, F12)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402
from futbol_tendencia3 import EXTRA  # noqa: E402

M.add_teams({"col": ("#FCD116", {"shorts": "#003893", "numcol": "#003893", "socks": "#CE1126"}),
             "mfc": ("#FFFFFF", {"stripe": "#141414", "pattern": "hoops", "shorts": "#141414"}),
             "fra06": ("#1F3A93", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#C8102E"}),
             "ita06": ("#1E63C8", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#1E63C8"})})

BERLIN = "Berlin Olympic stadium at night during the 2006 World Cup final, floodlights, packed crowd, green pitch"
OLDPITCH = "muddy 1890 football field in Ireland, old wooden goal posts without nets, men in caps watching, grey sky"
TV70 = "1970 living room with an old black and white television showing a football match, family on the sofa, warm light"
WEMBLEY = "old Wembley stadium in 1995 with twin towers, evening, crowd, green pitch"
ROSARIO = "small football pitch in Rosario Argentina in the 1990s, kids playing, sunny afternoon"
CAMP = "Camp Nou stadium in Barcelona, sunny day, blue and red seats, green pitch"

ZIZOU = lambda x=0.5, do="stand", face="normal", **k: {**J("fra06", "10", x, do, face, **k), "id": "zidane"}
MATE = lambda x=0.7, do="stand", face="normal", **k: {**J("ita06", "23", x, do, face, **k), "id": "materazzi", "look": {"hair": "#1B1B1B", "hairstyle": "buzz", "beard": "#1B1B1B"}}
MCCRUM = lambda x=0.5, do="stand", face="normal", **k: {**J("mfc", "1", x, do, face, **k), "id": "mccrum", "look": {"hair": "#5D4037", "beard": "#5D4037"}}
HIGUITA = lambda x=0.5, do="stand", face="normal", **k: {**J("col", "1", x, do, face, **k), "id": "higuita", "look": {"hair": "#1B1B1B", "hairstyle": "curly"}}
NENE = lambda x=0.5, do="stand", face="normal", **k: {**J("arg", "10", x, do, face, **k), "id": "messi", "look": {"hair": "#5D4037"}, "scale": 0.8}
MESSI = lambda x=0.5, do="stand", face="normal", t="bar", n="30", **k: {**J(t, n, x, do, face, **k), "id": "messi"}

ZID = [
 S("Zidane se despidió del fútbol con una roja... y aun así lo eligieron el mejor jugador del Mundial.",
   "Zidane said goodbye to football with a red card... and was still voted the best player of the World Cup.",
   BERLIN, [ZIZOU(0.5, "facepalm", "sad")], ("ROJA EN SU DESPEDIDA", "RED CARD IN HIS LAST GAME"), cam="zoom_in", fx=["flash"]),
 S("Final del Mundial dos mil seis, Italia contra Francia, alargue. Materazzi le dice algo y Zidane le pega un cabezazo en el pecho.",
   "2006 World Cup final, Italy against France, extra time. Materazzi says something and Zidane headbutts him in the chest.",
   BERLIN, [ZIZOU(0.4, "point", "angry"), MATE(0.72, "scared", "shock", facing="left")], ("¡EL CABEZAZO!", "THE HEADBUTT!"), fx=["shake"], meter=100),
 S("No había VAR: el árbitro no lo vio, pero lo expulsó por lo que le dijo su asistente por el auricular. Francia perdió por penales.",
   "There was no VAR: the referee didn't see it, but sent him off after his assistant told him through the earpiece. France lost on penalties.",
   BERLIN, [ZIZOU(0.5, "sit", "sad"), M.REF(0.78, "point", "angry", facing="left")], ("SIN VAR", "NO VAR")),
 S("Y el premio al mejor del Mundial fue igual para él, porque la prensa ya estaba votando durante la final. ¿Vos le dabas el premio? Comentalo.",
   "And he still won the best player award, because the press was already voting during the final. Would you have given it to him? Tell me in the comments.",
   BERLIN, [ZIZOU(0.5, "shrug", "smug")], ("¿SE LO MERECÍA?", "DID HE DESERVE IT?")),
]
PEN = [
 S("El penal lo inventó un arquero. Y murió sin un peso.",
   "The penalty kick was invented by a goalkeeper. And he died penniless.",
   OLDPITCH, [MCCRUM(0.5, "think", "normal")], ("EL INVENTOR DEL PENAL", "THE PENALTY INVENTOR"), scene="plains", cam="zoom_in", fx=["flash"]),
 S("Se llamaba William McCrum, arquero de un club de Irlanda. Estaba harto de que los defensores frenaran los goles a patadas sin castigo.",
   "His name was William McCrum, a goalkeeper in Ireland. He was tired of defenders stopping goals by kicking people with no punishment.",
   OLDPITCH, [MCCRUM(0.35, "point", "angry"), J("mfc", "4", 0.72, "jump", "angry", facing="left")], ("HARTO DE LAS PATADAS", "SICK OF THE FOULS"), scene="plains"),
 S("Propuso un tiro libre desde cerca del arco, y en mil ochocientos noventa y uno lo aprobaron. Ese mismo año se pateó el primer penal en Inglaterra.",
   "He proposed a free kick close to goal, and in 1891 it was approved. That same year the first penalty was taken in England.",
   OLDPITCH, [MCCRUM(0.5, "cheer", "happy")], ("1891", "1891"), scene="plains", fx=["shake"], meter=100),
 S("Pero McCrum perdió su fortuna con el juego y la bebida, y murió en la ruina. Hoy tiene una estatua en su pueblo. ¿Quién es el mejor pateador de penales de la historia? Comentalo.",
   "But McCrum lost his fortune to gambling and drink, and died broke. Today he has a statue in his hometown. Who's the best penalty taker ever? Tell me in the comments.",
   OLDPITCH, [MCCRUM(0.5, "sit", "sad")], ("MURIÓ EN LA RUINA", "DIED BROKE"), scene="plains"),
]
TEL = [
 S("La pelota de fútbol se hizo blanca y negra por culpa de la televisión.",
   "The football became black and white because of TV.",
   TV70, [MAN("#5D4037", 0.5, "point", "happy", i="hincha")], ("POR LA TELE", "BECAUSE OF TV"), scene="plains", cam="zoom_in", fx=["flash"]),
 S("México mil novecientos setenta: el primer Mundial transmitido en vivo a medio mundo. Pero casi todos tenían el televisor en blanco y negro.",
   "Mexico 1970: the first World Cup broadcast live around the world. But almost everyone had a black and white TV.",
   TV70, [MAN("#5D4037", 0.35, "think", "normal", i="hincha"), MAN("#7B1FA2", 0.7, "shrug", "normal", i="hincha2", facing="left")], ("TELE EN BLANCO Y NEGRO", "BLACK AND WHITE TV"),
   scene="plains"),
 S("Una pelota de un solo color no se distinguía en la pantalla. La Telstar, con doce pentágonos negros y veinte hexágonos blancos, se veía perfecta.",
   "A one-color ball was hard to see on screen. The Telstar, with twelve black pentagons and twenty white hexagons, stood out perfectly.",
   TV70, [MAN("#5D4037", 0.5, "cheer", "happy", i="hincha")], ("12 NEGROS + 20 BLANCOS", "12 BLACK + 20 WHITE"), scene="plains", meter=100),
 S("El nombre venía de un satélite, y ese diseño quedó como la pelota de toda la vida. ¿Cuál es la pelota de Mundial más linda? Comentalo.",
   "The name came from a satellite, and that design became the classic football. What's the most beautiful World Cup ball? Tell me in the comments.",
   TV70, [MAN("#5D4037", 0.5, "shrug", "happy", i="hincha")], ("TELSTAR = SATÉLITE", "TELSTAR = SATELLITE"), scene="plains"),
]
HIG = [
 S("La atajada más famosa de Higuita no valía. Era offside.",
   "Higuita's most famous save didn't even count. It was offside.",
   WEMBLEY, [HIGUITA(0.5, "jump", "happy")], ("¡NO VALÍA!", "IT DIDN'T COUNT!"), scene="pitch", cam="zoom_in", fx=["flash"]),
 S("Wembley, mil novecientos noventa y cinco, amistoso Inglaterra contra Colombia. Le tiran un centro al arco y Higuita se tira de cabeza para adelante y la despeja con los talones. El escorpión.",
   "Wembley, 1995, England versus Colombia friendly. A cross comes in and Higuita dives forward and clears it with his heels. The scorpion kick.",
   WEMBLEY, [HIGUITA(0.4, "lie", "happy"), J("eng", "8", 0.75, "scared", "shock", facing="left")], ("EL ESCORPIÓN", "THE SCORPION"), scene="pitch",
   fx=["shake"], meter=100),
 S("Pero el asistente ya había levantado el banderín por offside. Daba igual cómo la sacara: la jugada no contaba.",
   "But the linesman had already raised his flag for offside. It didn't matter how he cleared it: the play didn't count.",
   WEMBLEY, [HIGUITA(0.5, "shrug", "smug"), M.REF(0.8, "point", "normal", facing="left")], ("OFFSIDE", "OFFSIDE"), scene="pitch"),
 S("Higuita dijo que hacía años que esperaba un centro así para hacerlo. ¿Es el arquero más loco de la historia? Comentalo.",
   "Higuita said he'd been waiting years for a cross like that to try it. Is he the craziest goalkeeper ever? Tell me in the comments.",
   WEMBLEY, [HIGUITA(0.5, "flex", "smug")], ("¿EL MÁS LOCO?", "THE CRAZIEST?"), scene="pitch"),
]
TRA = [
 S("Messi necesitaba inyecciones para crecer. Y las terminó pagando el Barça.",
   "Messi needed injections to grow. And Barcelona ended up paying for them.",
   ROSARIO, [NENE(0.5, "think", "sad")], ("INYECCIONES PARA CRECER", "INJECTIONS TO GROW"), scene="plains", cam="zoom_in", fx=["flash"]),
 S("De chico, en Rosario, le detectaron un problema de hormona de crecimiento. El tratamiento costaba cerca de mil dólares por mes.",
   "As a kid in Rosario, he was diagnosed with a growth hormone problem. The treatment cost close to a thousand dollars a month.",
   ROSARIO, [NENE(0.5, "scared", "sad")], ("MIL DÓLARES POR MES", "$1,000 A MONTH"), scene="plains", meter=100),
 S("A los trece años viajó a Barcelona a probarse, y el club aceptó hacerse cargo del tratamiento.",
   "At thirteen he flew to Barcelona for a trial, and the club agreed to cover his treatment.",
   CAMP, [NENE(0.5, "cheer", "happy")], ("EL BARÇA LO PAGÓ", "BARÇA PAID"), scene="plains", fx=["flash"]),
 S("El resto es historia: el máximo goleador de la historia del Barcelona. ¿Qué hubiera pasado si el Barça no lo fichaba? Comentalo.",
   "The rest is history: Barcelona's all-time top scorer. What if Barça had never signed him? Tell me in the comments.",
   CAMP, [MESSI(0.5, "flex", "smug", n="10")], ("EL RESTO ES HISTORIA", "THE REST IS HISTORY"), scene="pitch"),
]

SHORTS = [
 dict(id="2026-12-20-g-zidane-roja", title=("Zidane se despidió con una roja y aun así lo eligieron el mejor", "Zidane Got a Red Card in His Last Game... and Won Best Player"),
      hook=("ROJA Y PREMIO", "RED CARD AND AWARD"), sdesc=("Final 2006: el cabezazo a Materazzi, la roja sin VAR y el Balón de Oro del Mundial igual.",
             "2006 final: the headbutt on Materazzi, the red card without VAR, and the World Cup Golden Ball anyway."),
      q=("¿Vos le dabas el premio?", "Would you have given him the award?"), music="funky-chunk", segs=short(ZID, 1, ZIZOU()),
      hs=(["#zidane", "#materazzi", "#francia", "#italia", "#mundial2006", "#cabezazo", "#zizou", "#finaldelmundial"],
          ["#zidane", "#materazzi", "#france", "#italy", "#worldcup2006", "#headbutt", "#zizou", "#worldcupfinal"]),
      tags=(["zidane cabezazo materazzi", "zidane roja final 2006", "final mundial 2006", "zidane balon de oro mundial", "zidane despedida"],
            ["zidane headbutt materazzi", "zidane red card 2006 final", "world cup final 2006", "zidane golden ball", "zidane last game"])),
 dict(id="2026-12-20-h-inventor-penal", title=("El penal lo inventó un arquero y murió sin un peso", "A Goalkeeper Invented the Penalty Kick and Died Penniless"),
      hook=("EL INVENTOR DEL PENAL", "THE PENALTY INVENTOR"), sdesc=("William McCrum, arquero irlandés, inventó el penal en 1891. Perdió todo y murió en la ruina.",
             "William McCrum, an Irish goalkeeper, invented the penalty in 1891. He lost everything and died broke."),
      q=("¿Quién es el mejor pateador de penales de la historia?", "Who's the best penalty taker ever?"), music="bossa-antigua", segs=short(PEN, 1, MCCRUM()),
      hs=(["#penal", "#historiadelfutbol", "#arquero", "#irlanda", "#origen", "#reglasdelfutbol", "#williammccrum", "#penales"],
          ["#penalty", "#footballhistory", "#goalkeeper", "#ireland", "#origin", "#footballrules", "#williammccrum", "#penalties"]),
      tags=(["quien invento el penal", "origen del penal", "william mccrum", "historia del penal", "reglas del futbol"],
            ["who invented the penalty kick", "penalty kick origin", "william mccrum", "history of the penalty", "football rules history"])),
 dict(id="2026-12-21-f-pelota-tele", title=("La pelota era blanca y negra por culpa de la televisión", "The Football Was Black and White Because of TV"),
      hook=("POR LA TELE", "BECAUSE OF TV"), sdesc=("La Telstar de México 70: 12 pentágonos negros y 20 hexágonos blancos para que se viera en la tele en blanco y negro.",
             "The 1970 Telstar: 12 black pentagons and 20 white hexagons so it could be seen on black and white TVs."),
      q=("¿Cuál es la pelota de Mundial más linda?", "What's the most beautiful World Cup ball?"), music="easy-lemon", segs=short(TEL, 1, MAN("#5D4037", i="hincha")),
      hs=(["#pelota", "#telstar", "#mexico70", "#mundial", "#adidas", "#historiadelfutbol", "#sabiasque", "#television"],
          ["#football", "#telstar", "#mexico70", "#worldcup", "#adidas", "#footballhistory", "#didyouknow", "#television"]),
      tags=(["por que la pelota es blanca y negra", "telstar 1970", "pelota mundial mexico 70", "historia de la pelota", "pelotas de los mundiales"],
            ["why is the football black and white", "telstar 1970", "1970 world cup ball", "history of the football", "world cup balls"])),
 dict(id="2026-12-21-g-higuita-escorpion", title=("La atajada más famosa de Higuita no valía: era offside", "Higuita's Famous Scorpion Kick Didn't Even Count"),
      hook=("¡NO VALÍA!", "IT DIDN'T COUNT!"), sdesc=("Wembley 1995: el escorpión de René Higuita. El banderín ya estaba levantado por offside.",
             "Wembley 1995: René Higuita's scorpion kick. The flag was already up for offside."),
      q=("¿Es el arquero más loco de la historia?", "Is he the craziest goalkeeper ever?"), music="hyperfun", segs=short(HIG, 1, HIGUITA()),
      hs=(["#higuita", "#escorpion", "#colombia", "#wembley", "#arquero", "#renehiguita", "#atajada", "#inglaterra"],
          ["#higuita", "#scorpionkick", "#colombia", "#wembley", "#goalkeeper", "#renehiguita", "#save", "#england"]),
      tags=(["higuita escorpion", "rene higuita wembley", "atajada del escorpion", "higuita offside", "arqueros locos"],
            ["higuita scorpion kick", "rene higuita wembley", "scorpion save", "higuita offside", "crazy goalkeepers"])),
 dict(id="2026-12-22-c-messi-tratamiento", title=("Messi necesitaba inyecciones para crecer y las pagó el Barça", "Messi Needed Growth Injections... Barcelona Paid for Them"),
      hook=("INYECCIONES PARA CRECER", "INJECTIONS TO GROW"), sdesc=("De chico, Messi tenía un problema de hormona de crecimiento. El tratamiento costaba cerca de mil dólares por mes y lo pagó el Barça.",
             "As a kid, Messi had a growth hormone problem. The treatment cost about a thousand dollars a month, and Barça paid for it."),
      q=("¿Qué hubiera pasado si el Barça no lo fichaba?", "What if Barça had never signed him?"), music="carefree", segs=short(TRA, 1, MESSI()),
      hs=(["#messi", "#leomessi", "#barcelona", "#barça", "#rosario", "#superacion", "#historiadevida", "#argentina"],
          ["#messi", "#leomessi", "#barcelona", "#rosario", "#inspiration", "#lifestory", "#argentina", "#football"]),
      tags=(["messi hormona de crecimiento", "messi tratamiento barcelona", "messi de chico", "historia de messi", "messi rosario"],
            ["messi growth hormone", "messi treatment barcelona", "messi as a kid", "messi story", "messi rosario"])),
]

if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "futbol-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li], "description": sh["sdesc"][li],
                 "hashtags": sh["hs"][li] + BASE[lang][0], "tags": sh["tags"][li] + BASE[lang][1] + EXTRA[lang], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "music": sh["music"], "segments": build(sh["segs"], li)}]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in d["shorts"][0]["segments"]), len(",".join(d["tags"])))

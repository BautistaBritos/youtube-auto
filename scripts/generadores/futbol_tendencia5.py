"""Fútbol: Cristiano y Reagan, los 91 goles de Messi, el nene de la camiseta de bolsa (guias/temas-pendientes.md F15, F16, F18)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402
from futbol_tendencia3 import EXTRA  # noqa: E402

M.add_teams({"bolsa": ("#9ED3F0", {"stripe": "#FFFFFF", "shorts": "#5D4037", "numcol": "#1565C0"}),
             "vll": ("#5E2C83", {"stripe": "#FFFFFF", "shorts": "#5E2C83", "numcol": "#FFFFFF"})})

MADEIRA = "small house on the hills of Madeira island in 1985, ocean view, sunny, flowers"
TV80 = "1980s living room with an old television showing an American cowboy movie, cozy, warm light"
LISBOA = "huge football stadium at night, Portugal national team colors red and green, floodlights, crowd"
VALLA = "Spanish football stadium in Valladolid in December 2012, night, floodlights, crowd in purple"
CAMP = "Camp Nou stadium in Barcelona at night, floodlights, crowd, green pitch"
VILLAGE = "small rural village in Afghanistan, dusty street, mountains in the background, sunny day"
DOHA = "modern football stadium in Doha at night, floodlights, crowd, green pitch"

CR = lambda x=0.5, do="stand", face="normal", t="por", n="7", **k: {**J(t, n, x, do, face, **k), "id": "cr7"}
NENECR = lambda x=0.5, do="stand", face="normal", **k: {**J("por", "7", x, do, face, **k), "id": "cr7", "scale": 0.75, "look": {"hair": "#1B1B1B"}}
PAPA = lambda x=0.3, do="stand", face="normal", **k: MAN("#5D4037", x, do, face, i="papa", look={"hair": "#3E2723", "beard": "#3E2723"}, **k)
MESSI = lambda x=0.5, do="stand", face="normal", t="bar", n="10", **k: {**J(t, n, x, do, face, **k), "id": "messi"}
MURTAZA = lambda x=0.5, do="stand", face="normal", **k: {**J("bolsa", "10", x, do, face, **k), "id": "murtaza", "scale": 0.7, "look": {"hair": "#1B1B1B"}}

REA = [
 S("Cristiano Ronaldo se llama Ronaldo... por un presidente de Estados Unidos.",
   "Cristiano Ronaldo is called Ronaldo... because of a US president.",
   LISBOA, [CR(0.5, "think", "smug")], ("¿POR QUÉ RONALDO?", "WHY RONALDO?"), cam="zoom_in", fx=["flash"]),
 S("Su papá, José Dinis, era fanático de un actor de películas de vaqueros: Ronald Reagan.",
   "His dad, José Dinis, was a huge fan of a cowboy movie actor: Ronald Reagan.",
   TV80, [PAPA(0.4, "point", "happy")], ("FAN DE REAGAN", "A REAGAN FAN"), scene="plains"),
 S("Cuando Cristiano nació, en mil novecientos ochenta y cinco, Reagan ya era presidente de Estados Unidos. Y el papá eligió el nombre: Ronaldo.",
   "When Cristiano was born in 1985, Reagan was already the US president. And his dad chose the name: Ronaldo.",
   MADEIRA, [PAPA(0.35, "cheer", "happy"), NENECR(0.7, "wave", "happy", facing="left")], ("RONALD → RONALDO", "RONALD → RONALDO"), scene="plains",
   fx=["shake"], meter=100),
 S("El mismo Cristiano lo contó: su papá lo admiraba. Y hoy está a nueve goles de los mil. ¿Sabías esto? Contame qué otro dato de Cristiano querés.",
   "Cristiano told the story himself: his dad admired him. And today he's nine goals away from a thousand. Did you know this? Tell me what other Cristiano fact you want.",
   LISBOA, [CR(0.5, "flex", "smug", t="ans")], ("A 9 DE LOS 1000", "9 FROM 1,000")),
]
M91 = [
 S("Messi hizo noventa y un goles en un solo año. Y nadie, nunca, se le acercó.",
   "Messi scored ninety-one goals in a single year. And nobody has ever come close.",
   CAMP, [MESSI(0.5, "flex", "smug")], ("91 GOLES EN UN AÑO", "91 GOALS IN A YEAR"), cam="zoom_in", fx=["flash"], meter=100),
 S("Dos mil doce. Setenta y nueve con el Barça y doce con Argentina, en sesenta y nueve partidos. Un gol cada sesenta y seis minutos.",
   "2012. Seventy-nine for Barça and twelve for Argentina, in sixty-nine games. A goal every sixty-six minutes.",
   CAMP, [MESSI(0.4, "cheer", "happy"), {**MESSI(0.75, "cheer", "happy", t="arg", facing="left"), "id": "messi-arg", "look": {"hair": "#5D4037", "beard": "#5D4037"}}], ("79 + 12", "79 + 12")),
 S("Ese año le hizo cinco goles al Leverkusen en un solo partido de Champions. Y rompió el récord de Gerd Müller: ochenta y cinco goles, que duraba desde mil novecientos setenta y dos.",
   "That year he scored five against Leverkusen in a single Champions League game. And broke Gerd Müller's record: eighty-five goals, standing since 1972.",
   CAMP, [MESSI(0.5, "jump", "happy")], ("CHAU GERD MÜLLER", "BYE GERD MÜLLER"), fx=["shake"]),
 S("El gol noventa y uno lo hizo un veintidós de diciembre, en Valladolid. ¿Alguien va a superar los noventa y uno de Messi? Comentalo.",
   "Goal number ninety-one came on December twenty-second, in Valladolid. Will anyone ever beat Messi's ninety-one? Tell me in the comments.",
   VALLA, [MESSI(0.4, "cheer", "happy"), J("vll", "4", 0.75, "facepalm", "sad", facing="left")], ("22/12/2012", "12/22/2012"), fx=["flash"]),
]
BOL = [
 S("Un nene se hizo una camiseta de Messi con una bolsa de plástico. Y meses después, entró a la cancha de la mano de Messi.",
   "A little boy made a Messi shirt out of a plastic bag. And months later, he walked onto the pitch holding Messi's hand.",
   VILLAGE, [MURTAZA(0.5, "cheer", "happy")], ("CAMISETA DE BOLSA", "A PLASTIC BAG SHIRT"), scene="plains", cam="zoom_in", fx=["flash"]),
 S("Se llamaba Murtaza, tenía cinco años y vivía en Afganistán. Su hermano le hizo la camiseta con una bolsa a rayas celeste y blanca, y le escribió Messi diez con marcador.",
   "His name was Murtaza, he was five and lived in Afghanistan. His brother made the shirt from a blue and white striped bag, and wrote Messi ten on it with a marker.",
   VILLAGE, [MURTAZA(0.45, "wave", "happy"), {**J("bolsa", "", 0.75, "point", "happy", facing="left"), "id": "hermano", "look": {"hair": "#1B1B1B"}}],
   ("MESSI 10 CON MARCADOR", "MESSI 10 IN MARKER"), scene="plains"),
 S("La foto dio la vuelta al mundo. Primero le llegó una camiseta firmada por Messi, y después lo invitaron a conocerlo.",
   "The photo went around the world. First he got a shirt signed by Messi, and then he was invited to meet him.",
   VILLAGE, [MURTAZA(0.5, "jump", "happy")], ("LE LLEGÓ LA FIRMADA", "A SIGNED SHIRT ARRIVED"), scene="plains", meter=100),
 S("En diciembre de dos mil dieciséis, en Doha, salió a la cancha de la mano de su ídolo. ¿Qué harías vos por conocer a tu ídolo? Comentalo.",
   "In December 2016, in Doha, he walked out onto the pitch holding his idol's hand. What would you do to meet your idol? Tell me in the comments.",
   DOHA, [MESSI(0.4, "wave", "happy"), MURTAZA(0.62, "cheer", "happy", facing="left")], ("DE LA MANO DE MESSI", "HAND IN HAND WITH MESSI"), fx=["flash"]),
]

SHORTS = [
 dict(id="2026-12-20-k-cristiano-reagan", title=("A Cristiano le pusieron Ronaldo por un presidente de EE. UU.", "Cristiano Ronaldo Was Named After a US President"),
      hook=("¿POR QUÉ RONALDO?", "WHY RONALDO?"), sdesc=("El papá de Cristiano eligió «Ronaldo» por Ronald Reagan, su actor favorito, que en 1985 ya era presidente de EE. UU.",
             "Cristiano's dad chose «Ronaldo» after Ronald Reagan, his favorite actor, who was US president by 1985."),
      q=("¿Sabías esto? ¿Qué otro dato de Cristiano querés?", "Did you know this? What other Cristiano fact do you want?"), music="carefree",
      segs=short(REA, 1, CR()),
      hs=(["#cristiano", "#cristianoronaldo", "#cr7", "#ronaldo", "#reagan", "#portugal", "#alnassr", "#1000goles"],
          ["#cristiano", "#cristianoronaldo", "#cr7", "#ronaldo", "#reagan", "#portugal", "#alnassr", "#1000goals"]),
      tags=(["por que cristiano se llama ronaldo", "cristiano ronaldo reagan", "nombre de cristiano ronaldo", "cristiano 1000 goles", "datos de cristiano"],
            ["why is cristiano called ronaldo", "cristiano ronaldo reagan", "cristiano ronaldo name origin", "ronaldo 1000 goals", "cristiano facts"])),
 dict(id="2026-12-21-j-messi-91", title=("Messi hizo 91 goles en un año y nadie pudo igualarlo", "Messi Scored 91 Goals in One Year. No One Has Come Close"),
      hook=("91 GOLES EN UN AÑO", "91 GOALS IN A YEAR"), sdesc=("2012: 79 goles con el Barça y 12 con Argentina. Récord Guinness, superó a Gerd Müller. El 91 fue un 22 de diciembre.",
             "2012: 79 goals for Barça and 12 for Argentina. A Guinness record, beating Gerd Müller. Number 91 came on December 22."),
      q=("¿Alguien va a superar los 91 de Messi?", "Will anyone ever beat Messi's 91?"), music="funky-chunk", segs=short(M91, 1, MESSI()),
      hs=(["#messi", "#leomessi", "#barcelona", "#barça", "#91goles", "#records", "#gerdmuller", "#argentina"],
          ["#messi", "#leomessi", "#barcelona", "#91goals", "#records", "#gerdmuller", "#argentina", "#goat"]),
      tags=(["messi 91 goles", "record de goles en un año", "messi 2012", "messi gerd muller", "messi record guinness"],
            ["messi 91 goals", "most goals in a calendar year", "messi 2012", "messi gerd muller record", "messi guinness record"])),
 dict(id="2026-12-22-f-camiseta-bolsa", title=("Se hizo la camiseta de Messi con una bolsa y Messi lo conoció", "He Made a Messi Shirt From a Plastic Bag. Then He Met Messi"),
      hook=("CAMISETA DE BOLSA", "A PLASTIC BAG SHIRT"), sdesc=("Murtaza, 5 años, Afganistán: su camiseta de Messi hecha con una bolsa se hizo viral. En 2016 entró a la cancha de la mano de Messi.",
             "Murtaza, 5, Afghanistan: his plastic bag Messi shirt went viral. In 2016 he walked out holding Messi's hand."),
      q=("¿Qué harías por conocer a tu ídolo?", "What would you do to meet your idol?"), music="bossa-antigua", segs=short(BOL, 1, MESSI()),
      hs=(["#messi", "#murtaza", "#camisetadebolsa", "#historiareal", "#emocionante", "#argentina", "#barcelona", "#idolo"],
          ["#messi", "#murtaza", "#plasticbagshirt", "#truestory", "#emotional", "#argentina", "#barcelona", "#idol"]),
      tags=(["nene camiseta de bolsa messi", "murtaza ahmadi", "messi conoce al nene afgano", "historia emocionante messi", "messi doha 2016"],
            ["plastic bag messi shirt boy", "murtaza ahmadi", "messi meets afghan boy", "emotional messi story", "messi doha 2016"])),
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

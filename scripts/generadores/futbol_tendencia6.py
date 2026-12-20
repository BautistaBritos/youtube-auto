"""Fútbol: Boxing Day 1963, Mbappé-Pelé, Ronaldo 98, Haaland 9, Zlatan-Arsenal, Balón de Oro de Cristiano, Maradona en el barro
(guias/temas-pendientes.md F17, F19-F24)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402
from futbol_tendencia3 import EXTRA  # noqa: E402

M.add_teams({
    "ful": ("#FFFFFF", {"shorts": "#141414", "numcol": "#141414", "socks": "#FFFFFF"}),
    "ips": ("#1C4BA0", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#1C4BA0"}),
    "nor": ("#D8202A", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#1B2A5C"}),
    "mal": ("#7EC8F0", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#7EC8F0"}),
    "aja": ("#FFFFFF", {"pattern": "center", "stripe": "#D2122E", "shorts": "#FFFFFF", "numcol": "#141414"}),
})

FOG63 = "old English football stadium in 1963, foggy winter afternoon, terraces full of fans in coats and scarves, muddy pitch"
KAZAN = "modern World Cup stadium in Russia, sunny afternoon, crowd in blue and light blue, green pitch"
PARIS = "huge stadium near Paris at night in 1998, World Cup final, floodlights, crowd in yellow and blue"
HOTEL = "hotel room in France in 1998, afternoon light, bed, window, worried atmosphere"
POLAND = "small modern football stadium in Poland, sunny day, few spectators, green pitch"
LONDON = "Arsenal style stadium in London, red seats, cloudy day, green pitch"
GALA = "elegant charity gala dinner in a luxury London hotel ballroom, chandeliers, round tables, warm golden light"
MADEIRA = "football museum with golden trophies in glass cases, warm spotlights"
MUD = "muddy rural football field in southern Italy in 1985, puddles, small crowd behind a fence, grey sky"
NAPOLI = "Naples stadium in the 1980s, sunny, crowd in light blue, green pitch"

MBAPPE = lambda x=0.5, do="stand", face="normal", **k: {**J("fra", "10", x, do, face, **k), "id": "mbappe"}
MESSI = lambda x=0.5, do="stand", face="normal", **k: {**J("arg", "10", x, do, face, **k), "id": "messi"}
RONALDO = lambda x=0.5, do="stand", face="normal", **k: {**J("bra", "9", x, do, face, **k), "id": "ronaldo9",
                                                          "look": {"hairstyle": "bald", "hair": "#2B1B12"}}
HAALAND = lambda x=0.5, do="stand", face="normal", **k: {**J("nor", "9", x, do, face, **k), "id": "haaland"}
ZLATAN = lambda x=0.5, do="stand", face="normal", t="mal", n="9", **k: {**J(t, n, x, do, face, **k), "id": "zlatan",
                                                                       "look": {"hair": "#2B1B12", "hairstyle": "long"}}
WENGER = lambda x=0.5, do="stand", face="normal", **k: MAN("#5A5A5A", x, do, face, i="wenger", look={"hair": "#BDBDBD"}, **k)
CR = lambda x=0.5, do="stand", face="normal", t="rma", n="7", **k: {**J(t, n, x, do, face, **k), "id": "cr7"}
DIEGO = lambda x=0.5, do="stand", face="normal", **k: {**J("nap", "10", x, do, face, **k), "id": "diego"}

BOX = [
 S("El veintiséis de diciembre de mil novecientos sesenta y tres hubo sesenta y seis goles... en un solo día.",
   "On December twenty-sixth, 1963, there were sixty-six goals... in a single day.",
   FOG63, [J("ful", "9", 0.5, "cheer", "happy")], ("66 GOLES EN UN DÍA", "66 GOALS IN ONE DAY"), cam="zoom_in", fx=["flash"], meter=100),
 S("Era Boxing Day, el día después de Navidad, y en la primera división inglesa se jugaron diez partidos. Récord absoluto de goles en un día.",
   "It was Boxing Day, and the English First Division played ten games. The all-time record for goals in one day.",
   FOG63, [J("ful", "7", 0.35, "point", "happy"), J("ips", "4", 0.7, "shrug", "shock", facing="left")], ("10 PARTIDOS", "10 GAMES")),
 S("Fulham le ganó diez a uno al Ipswich. Y el Ipswich, casi con los mismos jugadores, había sido campeón de Inglaterra dos años antes.",
   "Fulham beat Ipswich ten to one. And Ipswich, with almost the same players, had been English champions two years earlier.",
   FOG63, [J("ful", "9", 0.35, "jump", "happy"), J("ips", "1", 0.7, "facepalm", "sad", facing="left")], ("FULHAM 10 - 1 IPSWICH", "FULHAM 10 - 1 IPSWICH"),
   fx=["shake"]),
 S("Y este año la Premier vuelve a tener siete partidos en Boxing Day. ¿Cuál fue la goleada más grande que viste? Comentalo.",
   "And this year the Premier League has seven Boxing Day games again. What's the biggest thrashing you've ever seen? Tell me.",
   FOG63, [J("ful", "9", 0.5, "point", "smug")], ("7 PARTIDOS ESTE AÑO", "7 GAMES THIS YEAR")),
]
MBA = [
 S("Mbappé tenía diecinueve años cuando eliminó a Messi... e igualó algo que solo había hecho Pelé.",
   "Mbappé was nineteen when he knocked out Messi... and matched something only Pelé had done.",
   KAZAN, [MBAPPE(0.5, "flex", "smug")], ("19 AÑOS", "AGE 19"), cam="zoom_in", fx=["flash"]),
 S("Mundial dos mil dieciocho, octavos de final, Francia contra Argentina. Mbappé arrancó desde atrás y provocó un penal.",
   "2018 World Cup, round of sixteen, France versus Argentina. Mbappé sprinted from deep and won a penalty.",
   KAZAN, [MBAPPE(0.35, "flee", "happy"), MESSI(0.7, "chase", "shock", facing="left")], ("FRANCIA vs ARGENTINA", "FRANCE vs ARGENTINA")),
 S("Después hizo dos goles en cuatro minutos. Francia ganó cuatro a tres y Messi se fue a casa.",
   "Then he scored twice in four minutes. France won four to three and Messi went home.",
   KAZAN, [MBAPPE(0.35, "cheer", "happy"), MESSI(0.7, "facepalm", "sad", facing="left")], ("2 GOLES EN 4 MINUTOS", "2 GOALS IN 4 MINUTES"),
   fx=["shake"], meter=100),
 S("Fue el primer adolescente en hacer dos goles en un partido de Mundial desde Pelé en mil novecientos cincuenta y ocho. ¿Mbappé va a terminar mejor que Messi? Comentalo.",
   "He was the first teenager to score twice in a World Cup game since Pelé in 1958. Will Mbappé end up better than Messi? Tell me.",
   KAZAN, [MBAPPE(0.4, "point", "smug"), {**J("bra50", "10", 0.72, "wave", "happy", facing="left"), "id": "pele"}], ("COMO PELÉ EN 1958", "LIKE PELÉ IN 1958")),
]
R98 = [
 S("Horas antes de la final del Mundial noventa y ocho, Ronaldo tuvo una convulsión. Y jugó igual.",
   "Hours before the 1998 World Cup final, Ronaldo had a seizure. And he played anyway.",
   HOTEL, [RONALDO(0.5, "lie", "shock")], ("UNA CONVULSIÓN", "A SEIZURE"), scene="night", cam="zoom_in", fx=["flash"]),
 S("Pasó en el hotel de Brasil, después del almuerzo. Sus compañeros se asustaron y los médicos lo dejaron afuera.",
   "It happened in Brazil's hotel, after lunch. His teammates panicked and the doctors left him out.",
   HOTEL, [RONALDO(0.35, "lie", "sad"), {**J("bra", "", 0.7, "scared", "shock", facing="left"), "id": "companero"}], ("LO DEJARON AFUERA", "LEFT OUT"), scene="night"),
 S("La primera planilla que llegó a la FIFA tenía a Edmundo. Minutos después llegó otra... con Ronaldo titular.",
   "The first team sheet handed to FIFA had Edmundo. Minutes later another one arrived... with Ronaldo starting.",
   PARIS, [RONALDO(0.5, "stand", "sad")], ("CAMBIARON LA PLANILLA", "THE TEAM SHEET CHANGED"), fx=["shake"]),
 S("Jugó perdido, Francia ganó tres a cero, y nunca se supo bien qué pasó. ¿Lo tendrían que haber hecho jugar? Comentalo.",
   "He looked lost, France won three to nil, and nobody ever fully explained what happened. Should he have played? Tell me.",
   PARIS, [RONALDO(0.35, "facepalm", "sad"), {**J("fra", "10", 0.7, "cheer", "happy", facing="left"), "id": "zidane"}], ("UN MISTERIO", "A MYSTERY")),
]
HAA = [
 S("Haaland metió nueve goles en un solo partido de un Mundial.",
   "Haaland scored nine goals in a single World Cup game.",
   POLAND, [HAALAND(0.5, "flex", "smug")], ("9 GOLES", "9 GOALS"), cam="zoom_in", fx=["flash"], meter=100),
 S("Fue en el Mundial sub veinte de dos mil diecinueve, en Polonia: Noruega contra Honduras. Cuatro en el primer tiempo, cinco en el segundo.",
   "It was the 2019 Under-20 World Cup in Poland: Norway versus Honduras. Four in the first half, five in the second.",
   POLAND, [HAALAND(0.35, "jump", "happy"), J("hon", "1", 0.7, "facepalm", "sad", facing="left")], ("4 + 5", "4 + 5")),
 S("Noruega ganó doce a cero, la goleada más grande de la historia del torneo. Récord individual: nueve goles.",
   "Norway won twelve to nil, the biggest win in the tournament's history. Individual record: nine goals.",
   POLAND, [HAALAND(0.5, "cheer", "happy")], ("12 - 0", "12 - 0"), fx=["shake"]),
 S("¿Y lo más loco? Noruega quedó eliminada en la fase de grupos igual. ¿Haaland o Mbappé? Comentalo.",
   "The craziest part? Norway still went out in the group stage. Haaland or Mbappé? Tell me.",
   POLAND, [HAALAND(0.4, "shrug", "shock"), MBAPPE(0.72, "point", "smug", facing="left")], ("Y QUEDARON AFUERA", "AND THEY WENT OUT")),
]
ZLA = [
 S("El Arsenal le pidió una prueba a Zlatan. Y él dijo que no.",
   "Arsenal asked Zlatan for a trial. And he said no.",
   LONDON, [ZLATAN(0.5, "flex", "smug")], ("ZLATAN NO HACE PRUEBAS", "ZLATAN DOESN'T DO TRIALS"), cam="zoom_in", fx=["flash"]),
 S("Era un adolescente en el Malmö de Suecia. Arsène Wenger lo quería ver y lo invitó a probarse en Londres.",
   "He was a teenager at Malmö in Sweden. Arsène Wenger wanted a look at him and invited him for a trial in London.",
   LONDON, [WENGER(0.35, "point", "happy"), ZLATAN(0.7, "think", "smug", facing="left")], ("LA INVITACIÓN", "THE INVITATION")),
 S("La respuesta de Zlatan fue, más o menos: Zlatan no hace audiciones. Wenger contó que pensó que estaba loco.",
   "Zlatan's answer was, roughly: Zlatan doesn't do auditions. Wenger said he thought he was crazy.",
   LONDON, [ZLATAN(0.35, "shrug", "smug"), WENGER(0.7, "facepalm", "shock", facing="left")], ("¿«AUDICIONES»?", "\"AUDITIONS\"?"), fx=["shake"]),
 S("Terminó en el Ajax y después en la Juve, el Inter, el Barça y el Milan. ¿Zlatan hizo bien o se equivocó? Comentalo.",
   "He ended up at Ajax, then Juventus, Inter, Barça and Milan. Did Zlatan get it right or wrong? Tell me.",
   LONDON, [ZLATAN(0.5, "cheer", "happy", t="aja", n="9")], ("¿HIZO BIEN?", "RIGHT CALL?")),
]
BAL = [
 S("Cristiano vendió un Balón de Oro. Y no se quedó con un solo euro.",
   "Cristiano sold a Ballon d'Or. And didn't keep a single euro.",
   GALA, [CR(0.5, "hold", "happy", prop="trophy")], ("VENDIÓ SU BALÓN DE ORO", "HE SOLD HIS BALLON D'OR"), scene="night", cam="zoom_in", fx=["flash"]),
 S("En dos mil diecisiete pidió una copia oficial de su Balón de Oro de dos mil trece, para subastarla en una gala benéfica en Londres.",
   "In 2017 he asked for an official copy of his 2013 Ballon d'Or, to auction it at a charity gala in London.",
   GALA, [CR(0.4, "point", "happy"), MAN("#1B1B1B", 0.72, "cheer", "happy", i="subastador", facing="left")], ("UNA SUBASTA", "AN AUCTION"), scene="night"),
 S("Un millonario lo compró por unos seiscientos mil euros. Y todo fue para Make-A-Wish, que cumple deseos de chicos con enfermedades graves.",
   "A billionaire bought it for around six hundred thousand euros. And it all went to Make-A-Wish, which grants wishes to seriously ill kids.",
   GALA, [CR(0.5, "cheer", "happy")], ("600.000 €", "€600,000"), scene="night", fx=["shake"], meter=100),
 S("El original sigue en su museo de Madeira. ¿Vos venderías tu Balón de Oro? Comentalo.",
   "The original is still in his museum in Madeira. Would you sell your Ballon d'Or? Tell me.",
   MADEIRA, [CR(0.5, "wave", "happy", t="por")], ("¿VOS LO VENDERÍAS?", "WOULD YOU SELL IT?"), scene="night"),
]
BAR = [
 S("Maradona jugó en un potrero embarrado, contra la voluntad de su club, para salvar a un nene.",
   "Maradona played on a mud field, against his club's wishes, to save a little boy.",
   MUD, [DIEGO(0.5, "stand", "happy")], ("EN EL BARRO", "IN THE MUD"), scene="plains", cam="zoom_in", fx=["flash"]),
 S("Mil novecientos ochenta y cinco. Un compañero del Napoli le contó que un nene de Acerra necesitaba una operación que la familia no podía pagar.",
   "1985. A Napoli teammate told him a little boy in Acerra needed an operation his family couldn't afford.",
   NAPOLI, [DIEGO(0.35, "think", "sad"), {**J("nap", "", 0.7, "point", "sad", facing="left"), "id": "puzone"}], ("UN NENE ENFERMO", "A SICK CHILD")),
 S("El Napoli se oponía: el seguro no cubría un partido así. Diego fue igual, a una cancha que era puro barro.",
   "Napoli said no: the insurance didn't cover a game like that. Diego went anyway, to a pitch that was pure mud.",
   MUD, [DIEGO(0.5, "walk", "smug")], ("EL CLUB DIJO QUE NO", "THE CLUB SAID NO"), scene="plains", fx=["shake"]),
 S("Jugó, hizo jueguitos en el barro y se juntó la plata para la operación. ¿Qué ídolo de hoy haría esto? Comentalo.",
   "He played, did tricks in the mud and the money for the operation was raised. Which star today would do this? Tell me.",
   MUD, [DIEGO(0.5, "cheer", "happy")], ("SE JUNTÓ LA PLATA", "THE MONEY WAS RAISED"), scene="plains", meter=100),
]

T = lambda es, en: (es, en)
SHORTS = [
 dict(id="2026-12-20-m-haaland-9", title=T("Haaland metió 9 goles en un solo partido de un Mundial", "Haaland Scored 9 Goals in a Single World Cup Game"),
      hook=T("9 GOLES", "9 GOALS"), sdesc=T("Mundial Sub-20 2019: Noruega 12-0 Honduras, con 9 goles de Haaland. Y aun así quedaron afuera en la fase de grupos.",
                                             "2019 U-20 World Cup: Norway 12-0 Honduras, with 9 goals from Haaland. And they still went out in the group stage."),
      q=T("¿Haaland o Mbappé?", "Haaland or Mbappé?"), music="funky-chunk", segs=short(HAA, 1, HAALAND()),
      hs=(["#haaland", "#erlinghaaland", "#noruega", "#mundial", "#sub20", "#manchestercity", "#goles", "#records"],
          ["#haaland", "#erlinghaaland", "#norway", "#worldcup", "#u20", "#mancity", "#goals", "#records"]),
      tags=(["haaland 9 goles", "haaland honduras", "noruega 12 0 honduras", "record de goles mundial sub 20", "haaland o mbappe"],
            ["haaland 9 goals", "haaland honduras", "norway 12 0 honduras", "u20 world cup goal record", "haaland vs mbappe"])),
 dict(id="2026-12-20-n-zlatan-arsenal", title=T("El Arsenal le pidió una prueba a Zlatan y él dijo que no", "Arsenal Wanted Zlatan on Trial. His Answer Was Legendary"),
      hook=T("ZLATAN NO HACE PRUEBAS", "ZLATAN DOESN'T DO TRIALS"), sdesc=T("De adolescente en el Malmö, Wenger lo invitó a probarse en el Arsenal. Zlatan: «Zlatan no hace audiciones».",
                                                                            "As a Malmö teenager, Wenger invited him for an Arsenal trial. Zlatan: «Zlatan doesn't do auditions»."),
      q=T("¿Zlatan hizo bien o se equivocó?", "Did Zlatan get it right or wrong?"), music="sneaky-snitch", segs=short(ZLA, 1, ZLATAN()),
      hs=(["#zlatan", "#ibrahimovic", "#arsenal", "#wenger", "#ajax", "#milan", "#futbol", "#leyenda"],
          ["#zlatan", "#ibrahimovic", "#arsenal", "#wenger", "#ajax", "#acmilan", "#football", "#legend"]),
      tags=(["zlatan arsenal prueba", "zlatan no hace pruebas", "zlatan wenger", "anecdotas de zlatan", "ibrahimovic arsenal"],
            ["zlatan arsenal trial", "zlatan doesnt do auditions", "zlatan wenger", "zlatan stories", "ibrahimovic arsenal"])),
 dict(id="2026-12-20-o-mbappe-pele", title=T("Mbappé tenía 19 años, eliminó a Messi e igualó a Pelé", "Mbappé Was 19 When He Knocked Out Messi Like Pelé"),
      hook=T("19 AÑOS", "AGE 19"), sdesc=T("Mundial 2018: Francia 4-3 Argentina, 2 goles de Mbappé en 4 minutos. El primer adolescente con doblete en un Mundial desde Pelé en 1958.",
                                           "2018 World Cup: France 4-3 Argentina, 2 Mbappé goals in 4 minutes. The first teenager with a World Cup brace since Pelé in 1958."),
      q=T("¿Mbappé va a terminar mejor que Messi?", "Will Mbappé end up better than Messi?"), music="funky-chunk", segs=short(MBA, 1, MBAPPE()),
      hs=(["#mbappe", "#messi", "#pele", "#francia", "#argentina", "#mundial2018", "#realmadrid", "#psg"],
          ["#mbappe", "#messi", "#pele", "#france", "#argentina", "#worldcup2018", "#realmadrid", "#psg"]),
      tags=(["mbappe messi 2018", "francia 4 3 argentina", "mbappe pele record", "mbappe 19 años", "mbappe mejor que messi"],
            ["mbappe messi 2018", "france 4 3 argentina", "mbappe pele record", "mbappe age 19", "mbappe better than messi"])),
 dict(id="2026-12-21-k-ronaldo-98", title=T("Ronaldo convulsionó horas antes de la final del 98... y jugó", "Ronaldo Had a Seizure Hours Before the World Cup Final"),
      hook=T("UNA CONVULSIÓN", "A SEIZURE"), sdesc=T("Final de Francia 98: Ronaldo tuvo una convulsión en el hotel, la primera planilla tenía a Edmundo... y jugó. Francia ganó 3-0.",
                                                    "France 98 final: Ronaldo had a seizure at the hotel, the first team sheet had Edmundo... and he played. France won 3-0."),
      q=T("¿Lo tendrían que haber hecho jugar?", "Should he have played?"), music="sneaky-snitch", segs=short(R98, 1, RONALDO()),
      hs=(["#ronaldo", "#ronaldonazario", "#r9", "#brasil", "#francia98", "#mundial", "#misterio", "#zidane"],
          ["#ronaldo", "#ronaldonazario", "#r9", "#brazil", "#france98", "#worldcup", "#mystery", "#zidane"]),
      tags=(["ronaldo final 98", "ronaldo convulsion", "misterio ronaldo 1998", "brasil francia 1998", "ronaldo nazario historia"],
            ["ronaldo 1998 final", "ronaldo seizure", "ronaldo 1998 mystery", "brazil france 1998", "ronaldo nazario story"])),
 dict(id="2026-12-21-l-maradona-barro", title=T("Maradona jugó en el barro, contra su club, para salvar a un nene", "Maradona Played in a Mud Field to Save a Sick Child"),
      hook=T("EN EL BARRO", "IN THE MUD"), sdesc=T("1985, Acerra: Maradona jugó un partido benéfico en una cancha embarrada para pagar la operación de un nene, aunque el Napoli se oponía.",
                                                  "1985, Acerra: Maradona played a charity game on a mud pitch to pay for a boy's operation, even though Napoli opposed it."),
      q=T("¿Qué ídolo de hoy haría esto?", "Which star today would do this?"), music="bossa-antigua", segs=short(BAR, 1, DIEGO()),
      hs=(["#maradona", "#diego", "#napoli", "#d10s", "#historiareal", "#emocionante", "#argentina", "#idolo"],
          ["#maradona", "#diego", "#napoli", "#legend", "#truestory", "#emotional", "#argentina", "#idol"]),
      tags=(["maradona barro acerra", "maradona partido benefico", "maradona salvo a un nene", "historia de maradona", "maradona napoli 1985"],
            ["maradona mud match", "maradona charity game", "maradona saved a child", "maradona story", "maradona napoli 1985"])),
 dict(id="2026-12-24-a-cristiano-balon", title=T("Cristiano subastó su Balón de Oro para ayudar a chicos enfermos", "Ronaldo Sold His Ballon d'Or and Gave the Money Away"),
      hook=T("VENDIÓ SU BALÓN DE ORO", "HE SOLD HIS BALLON D'OR"), sdesc=T("2017: una copia oficial de su Balón de Oro 2013 se subastó en Londres por unos 600.000 € para Make-A-Wish. El original sigue en Madeira.",
                                                                          "2017: an official copy of his 2013 Ballon d'Or was auctioned in London for about €600,000 for Make-A-Wish. The original is still in Madeira."),
      q=T("¿Vos venderías tu Balón de Oro?", "Would you sell your Ballon d'Or?"), music="bossa-antigua", segs=short(BAL, 1, CR()),
      hs=(["#cristiano", "#cristianoronaldo", "#cr7", "#balondeoro", "#navidad", "#makeawish", "#solidario", "#1000goles"],
          ["#cristiano", "#cristianoronaldo", "#cr7", "#ballondor", "#christmas", "#makeawish", "#charity", "#1000goals"]),
      tags=(["cristiano vendio su balon de oro", "cristiano make a wish", "balon de oro subasta", "cristiano solidario", "cristiano navidad"],
            ["ronaldo sold ballon dor", "ronaldo make a wish", "ballon dor auction", "ronaldo charity", "cristiano christmas"])),
 dict(id="2026-12-25-a-boxing-day-66", title=T("Navidad de 1963: 66 goles en un día y un 10-1 histórico", "66 Goals in One Day: The Craziest Boxing Day Ever"),
      hook=T("66 GOLES EN UN DÍA", "66 GOALS IN ONE DAY"), sdesc=T("26/12/1963: 10 partidos de primera inglesa y 66 goles, récord en un día. Fulham 10-1 Ipswich. Este año vuelven los 7 partidos de Boxing Day.",
                                                                 "26/12/1963: 10 English top-flight games and 66 goals, a one-day record. Fulham 10-1 Ipswich. This year 7 Boxing Day games are back."),
      q=T("¿Cuál fue la goleada más grande que viste?", "What's the biggest thrashing you've ever seen?"), music="carefree", segs=short(BOX, 1, J("ful", "9")),
      hs=(["#boxingday", "#premierleague", "#navidad", "#fulham", "#ipswich", "#futbolingles", "#goles", "#records"],
          ["#boxingday", "#premierleague", "#christmas", "#fulham", "#ipswich", "#englishfootball", "#goals", "#records"]),
      tags=(["boxing day 1963", "66 goles en un dia", "fulham 10 1 ipswich", "boxing day premier league", "futbol en navidad"],
            ["boxing day 1963", "66 goals in one day", "fulham 10 1 ipswich", "boxing day premier league", "football at christmas"])),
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

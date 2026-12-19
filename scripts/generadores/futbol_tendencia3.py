"""Fútbol: Shorts de tendencia y clásicos (guias/temas-pendientes.md F3, F4, F6, F13, F8)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402

M.TEAMS.update({"bay": ("#DC052D", {"shorts": "#FFFFFF"})})

NIGHT = M.NIGHT
STUDIO = "bright photo studio in 2007 with a small blue baby bathtub, soft lights, camera on tripod, white background"
METLIFE = "huge modern American football stadium at night in 2026 World Cup final, floodlights, crowd in blue and red"
GALA = "elegant London theatre stage at night with golden trophy on a pedestal, red curtains, spotlights, audience"
AZTECA = "huge Mexico City football stadium in 1986, sunny afternoon, packed stands, green pitch"
DAEGU = "Korean football stadium in 2002, World Cup third place match, red crowd, sunny day, green pitch"
TRENCH = "snowy World War I no man's land at Christmas 1914, trenches, barbed wire, soldiers playing football, misty morning"

MESSI = lambda x=0.5, do="stand", face="normal", t="bar", n="30", **k: {**J(t, n, x, do, face, **k), "id": "messi"}
LAMINE = lambda x=0.5, do="stand", face="normal", **k: {**J("esp", "19", x, do, face, **k), "id": "lamine"}
KANE = lambda x=0.5, do="stand", face="normal", t="bay", n="9", **k: {**J(t, n, x, do, face, **k), "id": "kane"}
DIEGO = lambda x=0.5, do="stand", face="normal", **k: {**J("arg", "10", x, do, face, **k), "id": "diego"}
HAKAN = lambda x=0.5, do="stand", face="normal", **k: {**J("tur", "9", x, do, face, **k), "id": "hakan"}
TOMMY = lambda x=0.5, do="stand", face="normal", c="#6D5D3B", i="soldado", **k: MAN(c, x, do, face, i=i, **k)

LAM = [
 S("Esta foto es real: Messi bañando a un bebé. Ese bebé es Lamine Yamal.",
   "This photo is real: Messi giving a baby a bath. That baby is Lamine Yamal.",
   STUDIO, [MESSI(0.5, "hold", "happy")], ("ESE BEBÉ ES LAMINE", "THAT BABY IS LAMINE"), scene="plains", cam="zoom_in", fx=["flash"]),
 S("Dos mil siete, un calendario solidario de UNICEF y el Barça. La familia de Lamine ganó la foto en un sorteo. Tenía cinco meses.",
   "2007, a charity calendar for UNICEF and Barça. Lamine's family won the photo in a raffle. He was five months old.",
   STUDIO, [MESSI(0.4, "hold", "happy"), MAN("#5D4037", 0.78, "point", "happy", i="fotografo", facing="left")], ("GANARON UN SORTEO", "THEY WON A RAFFLE"),
   scene="plains"),
 S("Diecinueve años después se cruzaron en la final del Mundial: España contra Argentina.",
   "Nineteen years later they met in the World Cup final: Spain against Argentina.",
   METLIFE, [MESSI(0.3, "point", "angry", t="arg", n="10"), LAMINE(0.7, "flex", "smug", facing="left")], ("19 AÑOS DESPUÉS", "19 YEARS LATER"),
   fx=["shake"], meter=100),
 S("Y ganó el bebé de la bañera. España campeón. ¿Lamine va a superar a Messi? Comentalo.",
   "And the baby from the bathtub won. Spain were champions. Will Lamine ever be better than Messi? Tell me in the comments.",
   METLIFE, [LAMINE(0.4, "cheer", "happy"), MESSI(0.72, "facepalm", "sad", t="arg", n="10", facing="left")], ("GANÓ EL BEBÉ", "THE BABY WON"),
   fx=["flash"]),
]
KAN = [
 S("Harry Kane hizo setenta y tres goles en un año y rompió una maldición inglesa de veinticinco años.",
   "Harry Kane scored seventy-three goals in a year and broke a twenty-five-year English curse.",
   GALA, [KANE(0.5, "flex", "smug")], ("73 GOLES", "73 GOALS"), scene="plains", time="night", cam="zoom_in", fx=["flash"], meter=100),
 S("Ningún inglés ganaba el Balón de Oro desde Michael Owen, en dos mil uno. Y Kane encima nunca había ganado un título hasta irse al Bayern.",
   "No Englishman had won the Ballon d'Or since Michael Owen in 2001. And Kane had never even won a trophy until he joined Bayern.",
   NIGHT, [KANE(0.5, "shrug", "sad", t="eng")], ("DESDE 2001", "SINCE 2001")),
 S("Setenta y tres goles y ocho asistencias en sesenta y cinco partidos. Le ganó a Mbappé y a Lamine Yamal.",
   "Seventy-three goals and eight assists in sixty-five games. He beat Mbappé and Lamine Yamal.",
   NIGHT, [KANE(0.35, "cheer", "happy"), J("fra", "10", 0.62, "facepalm", "sad", facing="left"), LAMINE(0.86, "shrug", "sad", facing="left")],
   ("LE GANÓ A MBAPPÉ", "HE BEAT MBAPPÉ")),
 S("Y lo más loco: la página oficial del Balón de Oro publicó notas con el ganador horas antes de la gala. ¿Lo merecía Kane, Mbappé o Lamine? Comentalo.",
   "And the craziest part: the official Ballon d'Or website posted articles naming the winner hours before the ceremony. Did Kane, Mbappé or Lamine deserve it? Tell me in the comments.",
   GALA, [KANE(0.5, "think", "smug")], ("SE FILTRÓ ANTES", "LEAKED EARLY"), scene="plains", time="night", fx=["shake"]),
]
MAR = [
 S("Maradona hizo trampa... y cuatro minutos después metió el gol del siglo. En el mismo partido.",
   "Maradona cheated... and four minutes later he scored the goal of the century. In the same game.",
   AZTECA, [DIEGO(0.5, "flex", "smug")], ("TRAMPA Y GOLAZO", "CHEAT AND GENIUS"), scene="pitch", cam="zoom_in", fx=["flash"]),
 S("México ochenta y seis, cuartos de final contra Inglaterra. Minuto cincuenta y uno: salta con el arquero y la mete con la mano.",
   "Mexico 1986, quarter-final against England. Minute fifty-one: he jumps with the keeper and puts it in with his hand.",
   AZTECA, [DIEGO(0.4, "cheer", "happy"), J("eng", "1", 0.75, "point", "angry", facing="left")], ("¡CON LA MANO!", "WITH HIS HAND!"),
   scene="pitch", fx=["shake"], meter=100),
 S("Después dijo que fue un poco con su cabeza y otro poco con la mano de Dios.",
   "Afterwards he said it was a little with his head and a little with the hand of God.",
   AZTECA, [DIEGO(0.5, "shrug", "smug")], ("LA MANO DE DIOS", "THE HAND OF GOD"), scene="pitch"),
 S("Y cuatro minutos más tarde agarra la pelota en su campo y deja atrás a medio equipo inglés. Elegido el gol del siglo. ¿Trampa o viveza? Comentalo.",
   "And four minutes later he picks up the ball in his own half and dribbles past half the England team. Voted goal of the century. Cheating or genius? Tell me in the comments.",
   AZTECA, [DIEGO(0.3, "cheer", "happy"), J("eng", "6", 0.6, "scared", "shock"), J("eng", "4", 0.85, "facepalm", "sad")],
   ("EL GOL DEL SIGLO", "GOAL OF THE CENTURY"), scene="pitch", fx=["flash"]),
]
HAK = [
 S("El gol más rápido de la historia de los Mundiales fue a los once segundos. Y nadie lo pudo superar.",
   "The fastest goal in World Cup history came after eleven seconds. And nobody has beaten it.",
   DAEGU, [HAKAN(0.5, "cheer", "happy")], ("11 SEGUNDOS", "11 SECONDS"), scene="pitch", cam="zoom_in", fx=["flash"], clock="0:11"),
 S("Corea dos mil dos, partido por el tercer puesto: Turquía contra Corea del Sur, el local.",
   "Korea 2002, the third-place match: Turkey against hosts South Korea.",
   DAEGU, [HAKAN(0.35, "point", "angry"), J("kor", "10", 0.72, "stand", "normal", facing="left")], ("TURQUÍA VS COREA", "TURKEY VS KOREA"), scene="pitch"),
 S("Mueve Corea, un defensor se equivoca, Hakan Şükür se la roba y la mete. Once segundos.",
   "Korea kick off, a defender makes a mistake, Hakan Şükür steals it and scores. Eleven seconds.",
   DAEGU, [HAKAN(0.4, "jump", "angry"), J("kor", "4", 0.75, "facepalm", "shock", facing="left")], ("¡GOL!", "GOAL!"), scene="pitch",
   fx=["shake", "flash"], meter=100),
 S("Le ganó al récord de quince segundos de mil novecientos sesenta y dos, y ni en el Mundial dos mil veintiséis lo superaron. ¿Cuál es el gol más rápido que viste? Comentalo.",
   "It beat the fifteen-second record from 1962, and not even the 2026 World Cup topped it. What's the fastest goal you've ever seen? Tell me in the comments.",
   DAEGU, [HAKAN(0.5, "flex", "smug")], ("RÉCORD INTACTO", "STILL THE RECORD"), scene="pitch"),
]
TRE = [
 S("En plena guerra, los soldados dejaron las armas... para jugar al fútbol.",
   "In the middle of a war, soldiers put down their weapons... to play football.",
   TRENCH, [TOMMY(0.35, "wave", "happy"), TOMMY(0.7, "wave", "happy", c="#5E6B55", i="aleman", facing="left")], ("PARARON LA GUERRA", "THEY STOPPED THE WAR"),
   scene="ice", cam="zoom_in", fx=["flash"]),
 S("Navidad de mil novecientos catorce, Primera Guerra Mundial. Británicos y alemanes, uno frente al otro en las trincheras.",
   "Christmas 1914, World War One. British and German soldiers facing each other from the trenches.",
   TRENCH, [TOMMY(0.3, "crouch", "scared"), TOMMY(0.75, "crouch", "scared", c="#5E6B55", i="aleman", facing="left")], ("NAVIDAD DE 1914", "CHRISTMAS 1914"),
   scene="ice"),
 S("Y en varios lugares del frente hicieron treguas: cantaron villancicos, se regalaron comida y en la tierra de nadie jugaron partidos improvisados.",
   "And in several places along the front they made truces: they sang carols, swapped food and played improvised matches in no man's land.",
   TRENCH, [TOMMY(0.35, "cheer", "happy"), TOMMY(0.7, "cheer", "happy", c="#5E6B55", i="aleman", facing="left")], ("JUGARON EN LA TIERRA DE NADIE", "MATCHES IN NO MAN'S LAND"),
   scene="ice", fx=["shake"], meter=100),
 S("Nadie se pone de acuerdo en el resultado: unos dicen dos a uno para los ingleses, otros tres a dos para los alemanes. ¿Hoy pasaría algo así? Comentalo.",
   "Nobody agrees on the score: some say two-one to the British, others three-two to the Germans. Could something like this happen today? Tell me in the comments.",
   TRENCH, [TOMMY(0.5, "shrug", "happy")], ("¿2-1 O 3-2?", "2-1 OR 3-2?"), scene="ice"),
]

SHORTS = [
 dict(id="2026-12-19-h-messi-lamine", title=("Messi bañó a Lamine Yamal de bebé (y 19 años después...)", "Messi Bathed Baby Lamine Yamal... 19 Years Later They Met"),
      hook=("ESE BEBÉ ES LAMINE", "THAT BABY IS LAMINE"),
      sdesc=("2007: Messi posó bañando a un bebé para un calendario de UNICEF. Era Lamine Yamal. En 2026 se cruzaron en la final del Mundial.",
             "2007: Messi bathed a baby for a UNICEF calendar. It was Lamine Yamal. In 2026 they met in the World Cup final."),
      q=("¿Lamine va a superar a Messi?", "Will Lamine ever be better than Messi?"), music="carefree", segs=short(LAM, 1, MESSI()),
      hs=(["#messi", "#lamineyamal", "#lamine", "#barcelona", "#barça", "#unicef", "#españa", "#argentina"],
          ["#messi", "#lamineyamal", "#yamal", "#barcelona", "#unicef", "#spain", "#argentina", "#worldcupfinal"]),
      tags=(["messi lamine yamal foto", "messi bañando a lamine", "lamine yamal bebe", "foto messi lamine unicef", "messi lamine final mundial",
             "lamine yamal", "leo messi", "barcelona"],
            ["messi lamine yamal photo", "messi bathing baby lamine", "lamine yamal baby photo", "messi yamal unicef calendar",
             "messi vs yamal world cup final", "lamine yamal", "lionel messi", "barcelona"])),
 dict(id="2026-12-19-i-kane-balon", title=("Kane hizo 73 goles y rompió una maldición inglesa de 25 años", "Kane Scored 73 Goals and Broke England's 25-Year Curse"),
      hook=("73 GOLES", "73 GOALS"),
      sdesc=("Harry Kane, Balón de Oro 2026: el primer inglés desde Michael Owen en 2001. Y la web oficial lo publicó antes de la gala.",
             "Harry Kane, 2026 Ballon d'Or: the first Englishman since Michael Owen in 2001. And the official site leaked it before the ceremony."),
      q=("¿Lo merecía Kane, Mbappé o Lamine?", "Did Kane, Mbappé or Lamine deserve it?"), music="funky-chunk", segs=short(KAN, 1, KANE()),
      hs=(["#kane", "#harrykane", "#balondeoro", "#bayern", "#inglaterra", "#mbappe", "#lamineyamal", "#michaelowen"],
          ["#harrykane", "#kane", "#ballondor", "#bayern", "#england", "#mbappe", "#lamineyamal", "#michaelowen"]),
      tags=(["harry kane balon de oro", "kane 73 goles", "balon de oro 2026", "kane bayern", "primer ingles balon de oro",
             "michael owen balon de oro", "kane mbappe lamine"],
            ["harry kane ballon d'or", "kane 73 goals", "ballon d'or 2026", "kane bayern munich", "first english ballon d'or since owen",
             "ballon d'or leak", "kane mbappe yamal"])),
 dict(id="2026-12-20-d-maradona-mano", title=("Maradona hizo trampa y 4 minutos después, el gol del siglo", "Maradona Cheated... Then Scored the Goal of the Century"),
      hook=("TRAMPA Y GOLAZO", "CHEAT AND GENIUS"),
      sdesc=("México 1986, Argentina-Inglaterra: la mano de Dios y, 4 minutos después, el gol del siglo. El mismo partido, el mismo jugador.",
             "Mexico 1986, Argentina vs England: the hand of God and, 4 minutes later, the goal of the century. Same game, same player."),
      q=("¿La mano de Dios fue trampa o viveza?", "Was the hand of God cheating or genius?"), music="easy-lemon", segs=short(MAR, 1, DIEGO()),
      hs=(["#maradona", "#diegomaradona", "#manodedios", "#goldelsiglo", "#argentina", "#inglaterra", "#mexico86", "#mundial"],
          ["#maradona", "#handofgod", "#goalofthecentury", "#argentina", "#england", "#mexico86", "#worldcup", "#diego"]),
      tags=(["maradona mano de dios", "gol del siglo maradona", "argentina inglaterra 1986", "maradona inglaterra", "mundial mexico 86",
             "la mano de dios", "diego maradona"],
            ["maradona hand of god", "goal of the century maradona", "argentina england 1986", "maradona vs england", "1986 world cup",
             "hand of god goal", "diego maradona"])),
 dict(id="2026-12-21-c-gol-11-segundos", title=("El gol más rápido de los Mundiales fue a los 11 segundos", "The Fastest Goal in World Cup History Took 11 Seconds"),
      hook=("11 SEGUNDOS", "11 SECONDS"),
      sdesc=("Hakan Şükür, Turquía-Corea del Sur, 2002: gol a los 11 segundos. Nadie lo superó, ni en 2026.",
             "Hakan Şükür, Turkey vs South Korea, 2002: a goal after 11 seconds. Nobody has beaten it, not even in 2026."),
      q=("¿Cuál es el gol más rápido que viste?", "What's the fastest goal you've ever seen?"), music="hyperfun", segs=short(HAK, 1, HAKAN()),
      hs=(["#hakansukur", "#turquia", "#corea", "#mundial2002", "#golmasrapido", "#records", "#mundial", "#golazo"],
          ["#hakansukur", "#turkey", "#korea", "#worldcup2002", "#fastestgoal", "#records", "#worldcup", "#goal"]),
      tags=(["gol mas rapido de los mundiales", "hakan sukur 11 segundos", "turquia corea 2002", "record mundial gol rapido",
             "gol mas rapido de la historia", "mundial 2002"],
            ["fastest goal in world cup history", "hakan sukur 11 seconds", "turkey south korea 2002", "fastest world cup goal",
             "fastest goal ever", "world cup 2002"])),
 dict(id="2026-12-23-a-tregua-1914", title=("En plena guerra, dejaron las armas para jugar al fútbol", "In the Middle of a War, They Stopped to Play Football"),
      hook=("PARARON LA GUERRA", "THEY STOPPED THE WAR"),
      sdesc=("Navidad de 1914: británicos y alemanes hicieron treguas en el frente y jugaron partidos improvisados en la tierra de nadie.",
             "Christmas 1914: British and German soldiers made truces on the front and played improvised matches in no man's land."),
      q=("¿Hoy pasaría algo así?", "Could something like this happen today?"), music="bossa-antigua", segs=short(TRE, 1, TOMMY()),
      hs=(["#treguadenavidad", "#navidad", "#1914", "#primeraguerramundial", "#historia", "#futbolehistoria", "#navidad1914", "#paz"],
          ["#christmastruce", "#christmas", "#1914", "#ww1", "#history", "#footballhistory", "#christmas1914", "#peace"]),
      tags=(["tregua de navidad 1914", "partido de futbol primera guerra mundial", "navidad en las trincheras", "futbol en la guerra",
             "tregua de navidad futbol", "historia de navidad"],
            ["christmas truce 1914", "ww1 christmas football match", "christmas in the trenches", "football in the war",
             "christmas truce football", "christmas history"])),
]

EXTRA = {"es": ["futbol internacional", "historias de futbol increibles", "datos de futbol", "sabias que futbol", "futbol viral",
                "shorts de futbol", "anecdotas del futbol"],
         "en": ["football trivia", "amazing football stories", "soccer facts you didn't know", "did you know football", "viral football",
                "football shorts", "soccer history", "football legends"]}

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

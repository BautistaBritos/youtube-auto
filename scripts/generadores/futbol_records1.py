"""Fútbol — serie «Récords imposibles del fútbol» #1-#3 (con loop):
- 149-0: AS Adema vs SO l'Emyrne (Madagascar, 2002): el Emyrne se hizo 149 goles en contra en protesta por un arbitraje.
- 31-0: Australia vs Samoa Americana (eliminatorias 2001): Archie Thompson hizo 13 goles, récord en un partido internacional.
- Klose: 16 goles en Mundiales; pasó a Ronaldo (15) en el 7-1 de Alemania a Brasil, en Brasil (2014).
"""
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
    "ade": ("#1E8E3E", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#1E8E3E"}),
    "emy": ("#D2122E", {"shorts": "#141414", "numcol": "#FFFFFF", "socks": "#D2122E"}),
    "aus": ("#FFCD00", {"shorts": "#00843D", "numcol": "#00843D", "socks": "#FFCD00"}),
    "asm": ("#1B2A5C", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#D2122E"}),
})
M.LOOKS.update({"klose": {"hair": "#5D4037", "hairstyle": "buzz"}, "thompson": {"hair": "#1B1B1B", "hairstyle": "buzz"}})

MADA = "small football stadium in Madagascar in 2002, sunny afternoon, few spectators in concrete stands, dry green pitch"
SYD = "football stadium in Australia in 2001, sunny day, almost empty stands, green pitch, scoreboard"
MINEIRAO = "huge Brazilian World Cup stadium in 2014, crowd in yellow shirts crying, sunny evening, green pitch"
REF = lambda x=0.5, do="stand", face="normal", **k: MAN("#141414", x, do, face, i="arbitro", **k)
KLOSE = lambda x=0.5, do="stand", face="normal", **k: {**J("ger", "11", x, do, face, **k), "id": "klose"}
ARCHIE = lambda x=0.5, do="stand", face="normal", **k: {**J("aus", "9", x, do, face, **k), "id": "thompson"}

R149 = [
 S("Un partido terminó ciento cuarenta y nueve a cero. Y todos los goles fueron en contra.",
   "A match ended 149 to nothing. All own goals.",
   MADA, [J("emy", "4", 0.5, "kick", "angry")], ("149 - 0", "149 - 0"), cam="zoom_in", fx=["flash"], meter=100),
 S("Fue en Madagascar, en dos mil dos. El Stade Olympique l'Emyrne estaba furioso por un penal que le cobraron en contra en el partido anterior.",
   "It happened in Madagascar in 2002. Stade Olympique l'Emyrne were furious about a penalty given against them the game before.",
   MADA, [J("emy", "10", 0.35, "point", "angry"), REF(0.7, "hold", "smug", prop="red", facing="left")], ("UN PENAL POLÉMICO", "A DISPUTED PENALTY")),
 S("Así que, en protesta, desde el saque inicial empezaron a patear la pelota contra su propio arco. Una y otra vez.",
   "So, in protest, from kick-off they started kicking the ball into their own net. Over and over.",
   MADA, [J("emy", "9", 0.35, "kick", "angry"), J("ade", "7", 0.72, "facepalm", "shock", facing="left")], ("EN CONTRA, A PROPÓSITO", "OWN GOALS, ON PURPOSE"),
   fx=["shake"]),
 S("El AS Adema ganó ciento cuarenta y nueve a cero sin hacer casi nada. Y la federación suspendió al técnico y a varios jugadores.",
   "AS Adema won one hundred and forty-nine to nil without doing much at all. And the federation suspended the coach and several players.",
   MADA, [J("ade", "7", 0.4, "shrug", "happy"), REF(0.72, "point", "angry", facing="left")], ("SANCIONADOS", "SUSPENDED")),
 S("Es el resultado más abultado de la historia del fútbol. ¿Vos qué hubieras hecho? Comentalo.",
   "It's the biggest scoreline in football history. What would you have done? Tell me.",
   MADA, [J("emy", "4", 0.5, "shrug", "smug")], ("RÉCORD MUNDIAL", "WORLD RECORD")),
]
R31 = [
 S("Un jugador metió trece goles en un solo partido de eliminatorias para el Mundial.",
   "One player scored thirteen goals in a single World Cup qualifier.",
   SYD, [ARCHIE(0.5, "cheer", "happy")], ("13 GOLES", "13 GOALS"), cam="zoom_in", fx=["flash"], meter=100),
 S("Abril de dos mil uno: Australia contra Samoa Americana. Samoa tenía problemas de pasaportes y jugó con varios chicos de dieciocho años.",
   "April 2001: Australia against American Samoa. Samoa had passport problems and played several eighteen-year-olds.",
   SYD, [ARCHIE(0.35, "point", "smug"), J("asm", "1", 0.72, "scared", "shock", facing="left")], ("AUSTRALIA vs SAMOA", "AUSTRALIA vs SAMOA")),
 S("Terminó treinta y uno a cero, la goleada más grande de la historia en un partido internacional.",
   "It finished thirty-one to nil, the biggest win in international football history.",
   SYD, [ARCHIE(0.4, "jump", "happy"), J("asm", "1", 0.72, "facepalm", "sad", facing="left")], ("31 - 0", "31 - 0"), fx=["shake"]),
 S("Archie Thompson hizo trece de esos goles: récord mundial de goles de un jugador en un partido de selecciones.",
   "Archie Thompson scored thirteen of them: the world record for one player in an international match.",
   SYD, [ARCHIE(0.5, "hold", "happy", prop="trophy")], ("RÉCORD MUNDIAL", "WORLD RECORD")),
 S("¿Y lo más loco? La cuenta oficial primero decía treinta y dos a cero, y la tuvieron que corregir. ¿Cuántos goles hiciste vos en un partido? Comentalo.",
   "The craziest part? The official count first said thirty-two to nil, and it had to be corrected. How many goals have you scored in one game? Tell me.",
   SYD, [ARCHIE(0.5, "shrug", "smug")], ("¿CUÁNTOS HICISTE VOS?", "HOW MANY HAVE YOU SCORED?")),
]
KLO = [
 S("Klose le sacó el récord a Ronaldo en el siete a uno.",
   "Klose stole Ronaldo's record in the seven-one against Brazil.",
   MINEIRAO, [KLOSE(0.5, "jump", "happy")], ("16 GOLES", "16 GOALS"), cam="zoom_in", fx=["flash"], meter=100),
 S("Es Miroslav Klose. Jugó cuatro Mundiales con Alemania y antes de dos mil catorce ya tenía quince goles, igual que el Ronaldo brasileño.",
   "It's Miroslav Klose. He played four World Cups for Germany and before 2014 he already had fifteen goals, level with Brazil's Ronaldo.",
   MINEIRAO, [KLOSE(0.35, "point", "smug"), {**J("bra", "9", 0.72, "smug", "smug", facing="left"), "id": "ronaldo9",
                                             "look": {"hairstyle": "bald", "hair": "#2B1B12"}}], ("15 vs 15", "15 vs 15")),
 S("Semifinal del Mundial en Brasil. Alemania le hizo cinco goles a Brasil en el primer tiempo. Y uno fue de Klose: el gol dieciséis.",
   "A World Cup semi-final in Brazil. Germany scored five against Brazil in the first half. One was Klose's: goal number sixteen.",
   MINEIRAO, [KLOSE(0.4, "kick", "angry"), J("bra", "1", 0.75, "facepalm", "shock", facing="left")], ("EL GOL 16", "GOAL 16"), fx=["shake"]),
 S("Le sacó el récord a Ronaldo en Brasil, contra Brasil, en la peor derrota de su historia: siete a uno.",
   "He took the record from Ronaldo in Brazil, against Brazil, in their worst defeat ever: seven-one.",
   MINEIRAO, [KLOSE(0.35, "cheer", "happy"), J("bra", "10", 0.72, "sit", "sad", facing="left")], ("7 - 1", "7 - 1")),
 S("Y su récord sigue en pie. ¿Messi o Mbappé lo pueden pasar? Comentalo.",
   "And his record still stands. Can Messi or Mbappé beat it? Tell me.",
   MINEIRAO, [KLOSE(0.5, "wave", "happy")], ("¿QUIÉN LO PASA?", "WHO BEATS IT?")),
]

T = lambda es, en: (es, en)
SERIE = ({"name": "Récords imposibles del fútbol"}, {"name": "Impossible Football Records"})
SHORTS = [
 dict(id="2026-12-21-x-149-a-0", n=1, title=T("Terminó 149 a 0... y todos los goles fueron en contra", "It Ended 149-0... and Every Goal Was an Own Goal"),
      hook=T("149 - 0", "149 - 0"),
      sdesc=T("Madagascar, 2002: el SO l'Emyrne se hizo 149 goles en contra en protesta por un penal. El resultado más abultado de la historia.",
              "Madagascar, 2002: SO l'Emyrne scored 149 own goals to protest a penalty. The biggest scoreline in football history."),
      q=T("¿Vos qué hubieras hecho?", "What would you have done?"), loop=T("Y así fue como", "And that's how"),
      music="sneaky-snitch", segs=short(R149, 2, J("ade", "7")),
      hs=(["#records", "#recordsdelfutbol", "#madagascar", "#goleada", "#autogol", "#futbolraro"],
          ["#records", "#footballrecords", "#madagascar", "#thrashing", "#owngoal", "#weirdfootball"]),
      tags=(["149 a 0", "resultado mas abultado de la historia", "149 goles en contra", "adema emyrne", "record de goleada", "autogoles a proposito",
             "futbol de madagascar", "partido mas raro del futbol"],
            ["149 0 match", "biggest scoreline in football history", "149 own goals", "adema emyrne", "biggest win ever", "own goals on purpose",
             "madagascar football", "weirdest football match ever"])),
 dict(id="2026-12-22-d-archie-13", n=2, title=T("Metió 13 goles en un partido de eliminatorias: 31 a 0", "He Scored 13 Goals in One World Cup Qualifier"),
      hook=T("13 GOLES", "13 GOALS"),
      sdesc=T("Abril 2001: Australia 31-0 Samoa Americana, la goleada más grande entre selecciones. Archie Thompson hizo 13, récord mundial.",
              "April 2001: Australia 31-0 American Samoa, the biggest international win ever. Archie Thompson scored 13, a world record."),
      q=T("¿Cuántos goles hiciste vos en un partido?", "How many goals have you scored in one game?"), loop=T("Y todo por esto:", "All because of this:"),
      music="funky-chunk", segs=short(R31, 2, ARCHIE()),
      hs=(["#australia", "#archiethompson", "#records", "#goleada", "#eliminatorias", "#mundial"],
          ["#australia", "#archiethompson", "#records", "#thrashing", "#qualifiers", "#worldcup"]),
      tags=(["australia 31 0 samoa americana", "archie thompson 13 goles", "goleada mas grande de la historia", "record de goles en un partido",
             "samoa americana", "eliminatorias mundial 2002"],
            ["australia 31 0 american samoa", "archie thompson 13 goals", "biggest international win", "most goals in one game",
             "american samoa football", "2002 world cup qualifiers"])),
 dict(id="2026-12-22-e-klose-16", n=3, title=T("Klose le robó el récord a Ronaldo en el 7 a 1 contra Brasil", "Klose Broke Ronaldo's Record in the 7-1 Against Brazil"),
      hook=T("16 GOLES", "16 GOALS"),
      sdesc=T("Miroslav Klose, 16 goles en Mundiales: pasó a Ronaldo (15) en la semifinal de 2014, Alemania 7-1 Brasil, en Brasil.",
              "Miroslav Klose, 16 World Cup goals: he passed Ronaldo (15) in the 2014 semi-final, Germany 7-1 Brazil, in Brazil."),
      q=T("¿Messi o Mbappé pueden pasar a Klose?", "Can Messi or Mbappé beat Klose?"), loop=T("Y por eso dicen que", "That's why they say"),
      music="sneaky-snitch", segs=short(KLO, 2, KLOSE()),
      hs=(["#klose", "#alemania", "#brasil", "#7a1", "#mundial2014", "#ronaldo"],
          ["#klose", "#germany", "#brazil", "#7to1", "#worldcup2014", "#ronaldo"]),
      tags=(["klose 16 goles", "maximo goleador de los mundiales", "alemania 7 1 brasil", "klose ronaldo record", "mineirazo",
             "mundial 2014 semifinal", "mbappe record klose"],
            ["klose 16 goals", "world cup all time top scorer", "germany 7 1 brazil", "klose ronaldo record", "mineirazo",
             "2014 world cup semi final", "mbappe klose record"])),
]

if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "futbol-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li], "description": sh["sdesc"][li],
                 "hashtags": sh["hs"][li] + BASE[lang][0], "tags": sh["tags"][li] + BASE[lang][1] + EXTRA[lang], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "loop": sh["loop"][li], "serie": {**SERIE[li], "n": sh["n"]}, "music": sh["music"],
                             "segments": build(sh["segs"], li)}]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in d["shorts"][0]["segments"]), len(",".join(d["tags"])),
                  len(d["hashtags"]))

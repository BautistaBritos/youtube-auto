"""Fútbol — clásicos muy famosos (con gancho + loop, patada animada):
- Récords imposibles #5: Pelé, el único jugador con tres Mundiales (1958, 1962, 1970). En Suecia 58 tenía 17 años y metió dos goles en
  la final (5-2 a Suecia), el más joven en marcar en una final. En Chile 62 se lesionó en el segundo partido y Brasil salió campeón igual.
  En México 70 hizo de cabeza el primer gol de la final contra Italia (4-1).
- Maradona, «el gol del siglo»: 22/6/1986, cuartos de final contra Inglaterra en el Azteca, cuatro minutos después de la «Mano de Dios».
  Arrancó en su campo, gambeteó a Beardsley, Reid, Butcher, Fenwick y al arquero Shilton: unos 10 segundos y unos 60 metros. En 2002 una
  votación de la FIFA lo eligió el gol del siglo. Relato de Víctor Hugo Morales: «barrilete cósmico».
- Cristiano: 3/4/2018, cuartos de la Champions, Juventus 0-3 Real Madrid en Turín. Chilena de Cristiano a Buffon para el 0-2 y la hinchada
  de la Juve lo aplaudió de pie. Tres meses después (julio 2018) Cristiano firmó con la Juventus.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from mundiales import J, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402
from futbol_tendencia3 import EXTRA  # noqa: E402

SUECIA = "Rasunda stadium in Stockholm in 1958, old black and white era stands full of crowd, sunny day, green pitch"
AZTECA = "Estadio Azteca in Mexico City in 1986, huge packed stands under the sun, green pitch, World Cup atmosphere"
MEXICO70 = "Estadio Azteca in 1970, World Cup final, sunny afternoon, colorful crowd, green pitch"
TURIN = "Juventus stadium in Turin at night, black and white crowd, floodlights, Champions League atmosphere, green pitch"

PELE = lambda x=0.5, do="stand", face="normal", **k: {**J("bra", "10", x, do, face, **k), "id": "pele"}
DIEGO = lambda x=0.5, do="stand", face="normal", **k: {**J("arg", "10", x, do, face, **k), "id": "maradona"}
CR7 = lambda x=0.5, do="stand", face="normal", **k: {**J("rma", "7", x, do, face, **k), "id": "cristiano"}
ENG = lambda num, x, do="stand", face="shock", **k: J("eng", num, x, do, face, **k)

PELE3 = [
 S("Solo un jugador en la historia ganó tres Mundiales. Y no es Messi ni Maradona.",
   "Only one player in history has won three World Cups. And it's not Messi or Maradona.",
   SUECIA, [PELE(0.5, "hold", "happy", prop="trophy")], ("3 MUNDIALES", "3 WORLD CUPS"), cam="zoom_in", fx=["flash"], meter=100),
 S("Es Pelé. En Suecia cincuenta y ocho tenía diecisiete años, y metió dos goles en la final. Terminó llorando de emoción.",
   "It's Pelé. At Sweden 1958 he was seventeen, and scored twice in the final. He ended up crying with joy.",
   SUECIA, [PELE(0.45, "kick", "angry", kick_at=0.5)], ("17 AÑOS", "AGE 17")),
 S("En Chile sesenta y dos se lesionó en el segundo partido. No jugó más, pero Brasil salió campeón igual.",
   "At Chile 1962 he got injured in the second match. He didn't play again, but Brazil won it anyway.",
   SUECIA, [PELE(0.4, "lie", "sad"), J("bra", "7", 0.72, "cheer", "happy", facing="left")], ("LESIONADO", "INJURED")),
 S("Y en México setenta, ya de figura, abrió la final contra Italia de cabeza. Cuatro a uno.",
   "And at Mexico 1970, now a superstar, he opened the scoring in the final against Italy with a header. Four-one.",
   MEXICO70, [PELE(0.4, "jump", "happy"), J("ita", "1", 0.75, "fall", "shock", facing="left")], ("4-1 A ITALIA", "4-1 VS ITALY"), fx=["shake"]),
 S("Tres Mundiales en doce años. Nadie lo pudo igualar. ¿Alguien lo va a lograr? Comentalo.",
   "Three World Cups in twelve years. Nobody has matched it. Will anyone ever do it? Tell me.",
   MEXICO70, [PELE(0.5, "cheer", "happy")], ("NADIE LO IGUALÓ", "NOBODY MATCHED IT")),
]
GOL_SIGLO = [
 S("Maradona gambeteó a medio equipo inglés en diez segundos.",
   "Maradona dribbled past half the England team in ten seconds.",
   AZTECA, [DIEGO(0.5, "run", "angry")], ("10 SEGUNDOS", "10 SECONDS"), cam="zoom_in", fx=["flash"], meter=100),
 S("Mundial ochenta y seis, cuartos de final contra Inglaterra. Cuatro minutos antes, Diego había metido el gol con la mano.",
   "World Cup 1986, quarterfinal against England. Four minutes earlier, Diego had scored with his hand.",
   AZTECA, [DIEGO(0.35, "point", "smug"), ENG("6", 0.72, "facepalm", "angry", facing="left")], ("LA MANO DE DIOS", "THE HAND OF GOD")),
 S("Agarra la pelota en su campo y arranca. Pasa a Beardsley, a Reid, a Butcher, a Fenwick...",
   "He picks up the ball in his own half and goes. Past Beardsley, past Reid, past Butcher, past Fenwick...",
   AZTECA, [DIEGO(0.3, "run", "angry"), ENG("5", 0.7, "fall", "shock", facing="left")], ("¡UNO, DOS, TRES, CUATRO!", "ONE, TWO, THREE, FOUR!")),
 S("Y deja tirado al arquero Shilton. Gol. Sesenta metros y unos diez segundos.",
   "And leaves goalkeeper Shilton on the ground. Goal. Sixty meters in about ten seconds.",
   AZTECA, [DIEGO(0.4, "kick", "angry", kick_at=0.5), ENG("1", 0.78, "fall", "shock", facing="left")], ("¡GOL!", "GOAL!"), fx=["shake"]),
 S("En dos mil dos, una votación de la FIFA lo eligió el gol del siglo. ¿Es el mejor de la historia? Comentalo.",
   "In 2002, a FIFA poll voted it the goal of the century. Is it the best goal ever? Tell me.",
   AZTECA, [DIEGO(0.5, "cheer", "happy")], ("EL GOL DEL SIGLO", "GOAL OF THE CENTURY")),
]
CHILENA = [
 S("La hinchada rival aplaudió de pie a Cristiano. Por un gol en contra.",
   "Juventus fans gave Cristiano a standing ovation... right after he scored against them.",
   TURIN, [CR7(0.5, "cheer", "happy")], ("LO APLAUDIERON", "STANDING OVATION"), cam="zoom_in", fx=["flash"], meter=100),
 S("Abril de dos mil dieciocho, cuartos de la Champions en Turín. El Real Madrid ganaba uno a cero.",
   "April 2018, Champions League quarterfinal in Turin. Real Madrid were up one-nil.",
   TURIN, [CR7(0.35, "point", "smug"), J("juv", "10", 0.72, "think", "normal", facing="left")], ("CHAMPIONS 2018", "CHAMPIONS 2018")),
 S("Llega un centro alto. Cristiano salta, se da vuelta en el aire y le pega de chilena, a más de dos metros de altura.",
   "A high cross comes in. Cristiano leaps, flips in the air and hits a bicycle kick, more than two meters up.",
   TURIN, [CR7(0.42, "jump", "angry")], ("¡DE CHILENA!", "BICYCLE KICK!")),
 S("Buffon ni se movió. Gol. Y todo el estadio de la Juve se paró a aplaudirlo.",
   "Buffon didn't even move. Goal. And the whole Juventus stadium stood up to applaud him.",
   TURIN, [CR7(0.4, "kick", "angry", kick_at=0.4), J("juv", "1", 0.78, "fall", "shock", facing="left")], ("¡GOLAZO!", "WHAT A GOAL!"), fx=["shake"]),
 S("Tres meses después, Cristiano firmó con la Juventus. ¿Fue la mejor chilena de la historia? Comentalo.",
   "Three months later, Cristiano signed for Juventus. Was it the greatest bicycle kick ever? Tell me.",
   TURIN, [{**J("juv", "7", 0.5, "wave", "happy"), "id": "cristiano"}], ("FICHÓ POR LA JUVE", "SIGNED FOR JUVE")),
]

T = lambda es, en: (es, en)
SERIE = ({"name": "Récords imposibles del fútbol"}, {"name": "Impossible Football Records"})
SHORTS = [
 dict(id="2026-12-24-c-pele-3-mundiales", n=5, title=T("El único jugador con 3 Mundiales (y no es Messi ni Maradona)", "The Only Player With 3 World Cups (Not Messi or Maradona)"),
      hook=T("3 MUNDIALES", "3 WORLD CUPS"),
      sdesc=T("Pelé ganó los Mundiales de 1958, 1962 y 1970: con 17 años metió dos goles en la final de Suecia y en México abrió la final de cabeza. Nadie lo igualó.",
              "Pelé won the 1958, 1962 and 1970 World Cups: at 17 he scored twice in the final in Sweden, and in Mexico he headed the opener in the final. Nobody has matched it."),
      q=T("¿Alguien va a ganar tres Mundiales?", "Will anyone ever win three World Cups?"), loop=T("Y por eso hasta hoy", "And that's why to this day"),
      music="funky-chunk", segs=short(PELE3, 2, PELE()),
      hs=(["#pele", "#brasil", "#mundial", "#record", "#futbol", "#mundiales"], ["#pele", "#brazil", "#worldcup", "#record", "#football", "#soccer"]),
      tags=(["pele 3 mundiales", "unico jugador con tres mundiales", "pele mundial 1958", "pele 17 años", "pele mexico 70", "records del futbol",
             "brasil campeon del mundo", "rey pele"],
            ["pele 3 world cups", "only player with three world cups", "pele 1958 world cup", "pele age 17", "pele mexico 1970", "football records",
             "brazil world cup winners", "king pele"])),
 dict(id="2026-12-25-c-gol-del-siglo", n=None, title=T("El gol del siglo: Maradona gambeteó a medio equipo inglés", "Goal of the Century: Maradona Dribbled Past Half of England"),
      hook=T("10 SEGUNDOS", "10 SECONDS"),
      sdesc=T("México 86, Argentina-Inglaterra: cuatro minutos después de la Mano de Dios, Maradona arrancó en su campo y dejó atrás a cinco ingleses y al arquero. La FIFA lo eligió gol del siglo.",
              "Mexico 86, Argentina vs England: four minutes after the Hand of God, Maradona started in his own half and beat five Englishmen and the keeper. FIFA voted it goal of the century."),
      q=T("¿Es el mejor gol de la historia?", "Is it the greatest goal ever?"), loop=T("Y así fue como", "And that's how"),
      music="sneaky-snitch", segs=short(GOL_SIGLO, 2, DIEGO()),
      hs=(["#maradona", "#argentina", "#goldelsiglo", "#mundial86", "#futbol", "#inglaterra"],
          ["#maradona", "#argentina", "#goalofthecentury", "#worldcup", "#football", "#england"]),
      tags=(["gol del siglo maradona", "maradona inglaterra 1986", "barrilete cosmico", "mundial mexico 86", "mano de dios", "maradona gambeta",
             "mejor gol de la historia", "argentina inglaterra"],
            ["maradona goal of the century", "maradona vs england 1986", "hand of god", "world cup 1986", "maradona dribble",
             "greatest goal ever", "argentina vs england", "maradona goal"])),
 dict(id="2026-12-26-d-cristiano-chilena", n=None, title=T("La hinchada de la Juve aplaudió a Cristiano tras su chilena", "Juventus Fans Applauded Cristiano After His Bicycle Kick"),
      hook=T("LO APLAUDIERON", "STANDING OVATION"),
      sdesc=T("Champions 2018 en Turín: chilena de Cristiano a Buffon y la hinchada de la Juventus lo ovacionó. Tres meses después, firmó con la Juve.",
              "2018 Champions League in Turin: Cristiano's bicycle kick past Buffon got a standing ovation from Juventus fans. Three months later, he signed for Juve."),
      q=T("¿Fue la mejor chilena de la historia?", "Was it the greatest bicycle kick ever?"), loop=T("Y todo empezó cuando", "And it all started when"),
      music="funky-chunk", segs=short(CHILENA, 2, CR7()),
      hs=(["#cristiano", "#cr7", "#chilena", "#juventus", "#realmadrid", "#champions"],
          ["#cristiano", "#cr7", "#bicyclekick", "#juventus", "#realmadrid", "#championsleague"]),
      tags=(["chilena de cristiano", "cristiano chilena juventus", "cristiano ovacion turin", "cristiano buffon", "champions 2018", "cr7 juventus",
             "mejores goles de cristiano", "real madrid juventus 3 0"],
            ["cristiano bicycle kick", "ronaldo bicycle kick juventus", "ronaldo standing ovation turin", "ronaldo buffon", "champions league 2018",
             "cr7 juventus", "best ronaldo goals", "real madrid juventus 3 0"])),
]

if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "futbol-" + lang
        for sh in SHORTS:
            sd = {"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                  "loop": sh["loop"][li], "music": sh["music"], "segments": build(sh["segs"], li)}
            if sh["n"]:
                sd["serie"] = {**SERIE[li], "n": sh["n"]}
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li], "description": sh["sdesc"][li],
                 "hashtags": sh["hs"][li] + BASE[lang][0], "tags": sh["tags"][li] + BASE[lang][1] + EXTRA[lang], "segments": [], "shorts": [sd]}
            while len(",".join(d["tags"])) >= 480:
                d["tags"].pop()
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in sd["segments"]), len(",".join(d["tags"])), len(d["hashtags"]))

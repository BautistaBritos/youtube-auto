"""Fútbol — clásicos muy famosos (con gancho + loop, usan la patada animada):
- Récords imposibles #4: la Remontada. Champions 2017: PSG 4-0 en la ida; vuelta en el Camp Nou (8/3/2017): 3-0, gol de Cavani (3-1,
  hacían falta tres más), Neymar de tiro libre (88') y de penal (91'), Sergi Roberto (95') tras centro de Neymar: 6-1. Primera vez que
  se dio vuelta un 4-0 en la Champions. Un sismógrafo cercano registró el festejo del último gol.
- Zidane: final de Champions 15/5/2002 en Glasgow (Hampden Park), Real Madrid-Bayer Leverkusen 1-1; al final del primer tiempo, centro
  de Roberto Carlos y volea de zurda de Zidane al ángulo: 2-1 y la novena Copa de Europa del Madrid.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402
from futbol_tendencia3 import EXTRA  # noqa: E402

M.LOOKS.update({"rcarlos": {"hair": "#1B1B1B", "hairstyle": "bald"}, "sergiroberto": {"hair": "#3E2723", "beard": "#3E2723"},
                "cavani": {"hair": "#1B1B1B", "hairstyle": "long", "beard": "#1B1B1B"}})

CAMPNOU = "Camp Nou stadium in Barcelona at night, packed crowd going wild, blue and red flags, bright floodlights, green pitch"
PARIS = "Parc des Princes stadium in Paris at night, crowd in navy blue celebrating, floodlights, green pitch"
HAMPDEN = "Hampden Park stadium in Glasgow at night in 2002, Champions League final, packed crowd, floodlights, green pitch"

NEY = lambda x=0.5, do="stand", face="normal", **k: {**J("bar", "11", x, do, face, **k), "id": "neymar"}
SERGI = lambda x=0.5, do="stand", face="normal", **k: {**J("bar", "20", x, do, face, **k), "id": "sergiroberto"}
ZIZOU = lambda x=0.5, do="stand", face="normal", **k: {**J("rma", "5", x, do, face, **k), "id": "zidane"}
RC = lambda x=0.5, do="stand", face="normal", **k: {**J("rma", "3", x, do, face, **k), "id": "rcarlos"}

REMONTADA = [
 S("El Barça necesitaba tres goles en siete minutos contra el PSG. Y los hizo.",
   "Barcelona needed three goals in seven minutes against PSG. And they got them.",
   CAMPNOU, [SERGI(0.5, "cheer", "happy")], ("3 GOLES EN 7'", "3 GOALS IN 7'"), cam="zoom_in", fx=["flash"], meter=100),
 S("Champions dos mil diecisiete. En la ida, en París, el PSG le ganó cuatro a cero. Nadie había dado vuelta algo así en la historia de la Champions.",
   "Champions League 2017. In the first leg in Paris, PSG won four-nil. Nobody had ever overturned that in Champions League history.",
   PARIS, [J("psg", "7", 0.35, "cheer", "happy"), {**J("bar", "10", 0.72, "facepalm", "sad", facing="left"), "id": "messi"}], ("4-0 EN LA IDA", "4-0 FIRST LEG")),
 S("En la vuelta el Barça se puso tres a cero. Pero Cavani metió uno para el PSG: ahora necesitaban tres goles más.",
   "In the second leg Barça went three-nil up. But Cavani scored for PSG: now they needed three more.",
   CAMPNOU, [{**J("psg", "9", 0.4, "kick", "angry", kick_at=0.4), "id": "cavani"}, J("bar", "1", 0.75, "facepalm", "shock", facing="left")],
   ("FALTAN 3", "3 MORE NEEDED"), fx=["shake"]),
 S("Minuto ochenta y ocho: tiro libre de Neymar, golazo. Minuto noventa y uno: penal de Neymar, gol.",
   "Minute eighty-eight: Neymar free kick, what a goal. Minute ninety-one: Neymar penalty, goal.",
   CAMPNOU, [NEY(0.45, "kick", "angry", kick_at=0.6)], ("88' · 91'", "88' · 91'")),
 S("Minuto noventa y cinco: Neymar tira el centro y Sergi Roberto la mete. Seis a uno.",
   "Minute ninety-five: Neymar crosses and Sergi Roberto puts it in. Six-one.",
   CAMPNOU, [SERGI(0.4, "kick", "angry", kick_at=0.5), J("psg", "1", 0.78, "fall", "shock", facing="left")], ("¡6-1!", "6-1!"), fx=["shake"]),
 S("El Camp Nou festejó tan fuerte que un sismógrafo cercano lo registró. ¿Viste ese partido? Comentalo.",
   "Camp Nou celebrated so hard that a nearby seismograph picked it up. Did you watch that game? Tell me.",
   CAMPNOU, [SERGI(0.3, "jump", "happy"), NEY(0.7, "cheer", "happy", facing="left")], ("¡TERREMOTO!", "EARTHQUAKE!")),
]
ZIDANE = [
 S("El gol más lindo de una final de Champions lo hizo Zidane... de volea.",
   "The most beautiful goal in a Champions League final was Zidane's... a volley.",
   HAMPDEN, [ZIZOU(0.5, "kick", "angry", kick_at=0.5)], ("LA VOLEA", "THE VOLLEY"), cam="zoom_in", fx=["flash"], meter=100),
 S("Quince de mayo de dos mil dos, Glasgow. Final de la Champions: Real Madrid contra el Bayer Leverkusen, uno a uno.",
   "May fifteenth, 2002, Glasgow. Champions League final: Real Madrid against Bayer Leverkusen, one-one.",
   HAMPDEN, [ZIZOU(0.35, "think", "normal"), RC(0.7, "point", "happy", facing="left")], ("FINAL 2002", "2002 FINAL")),
 S("Último minuto del primer tiempo. Roberto Carlos tira un centro altísimo, casi sin ángulo.",
   "Last minute of the first half. Roberto Carlos sends in a sky-high cross from a tight angle.",
   HAMPDEN, [RC(0.45, "kick", "angry", kick_at=0.4)], ("EL CENTRO", "THE CROSS")),
 S("Zidane espera que baje y le pega de volea, con la zurda, su pierna menos hábil. Al ángulo.",
   "Zidane waits for it to drop and volleys it with his left, his weaker foot. Top corner.",
   HAMPDEN, [ZIZOU(0.4, "kick", "angry", kick_at=0.7)], ("¡CON LA ZURDA!", "WITH HIS LEFT!"), fx=["shake"]),
 S("Fue el dos a uno, y le dio al Real Madrid su novena Copa de Europa.",
   "It made it two-one, and gave Real Madrid their ninth European Cup.",
   HAMPDEN, [ZIZOU(0.5, "hold", "happy", prop="trophy")], ("LA NOVENA", "THE NINTH")),
 S("¿Es el mejor gol de la historia de la Champions? Comentalo.",
   "Is it the greatest goal in Champions League history? Tell me.",
   HAMPDEN, [ZIZOU(0.5, "shrug", "smug")], ("¿EL MEJOR DE LA HISTORIA?", "THE GREATEST EVER?")),
]

T = lambda es, en: (es, en)
SERIE = ({"name": "Récords imposibles del fútbol"}, {"name": "Impossible Football Records"})
SHORTS = [
 dict(id="2026-12-23-d-remontada-6-1", n=4, title=T("Necesitaban 3 goles en 7 minutos: el 6-1 del Barça al PSG", "They Needed 3 Goals in 7 Minutes: Barça 6-1 PSG"),
      hook=T("3 GOLES EN 7'", "3 GOALS IN 7'"),
      sdesc=T("Champions 2017: PSG ganó 4-0 la ida y el Barça lo dio vuelta 6-1 con tres goles al final (Neymar dos y Sergi Roberto al 95'). La primera remontada de un 4-0.",
              "2017 Champions League: PSG won the first leg 4-0 and Barça turned it around 6-1 with three late goals (two from Neymar, Sergi Roberto at 95'). The first comeback from 4-0."),
      q=T("¿Viste ese partido?", "Did you watch that game?"), loop=T("Y todo pasó así:", "And it all went like this:"),
      music="funky-chunk", segs=short(REMONTADA, 2, SERGI()),
      hs=(["#barcelona", "#psg", "#remontada", "#neymar", "#messi", "#champions"],
          ["#barcelona", "#psg", "#remontada", "#neymar", "#messi", "#championsleague"]),
      tags=(["barcelona 6 1 psg", "la remontada", "remontada del barcelona", "sergi roberto gol", "neymar barcelona psg", "champions 2017",
             "mayor remontada de la historia", "camp nou terremoto"],
            ["barcelona 6 1 psg", "la remontada", "greatest comeback ever", "sergi roberto goal", "neymar barcelona psg", "champions league 2017",
             "biggest comeback in champions league", "camp nou earthquake"])),
 dict(id="2026-12-23-e-zidane-volea", n=None, title=T("La volea de Zidane: el gol más lindo de una final de Champions", "Zidane's Volley: The Best Goal Ever in a Champions League Final"),
      hook=T("LA VOLEA", "THE VOLLEY"),
      sdesc=T("Glasgow 2002: centro de Roberto Carlos y volea de zurda de Zidane al ángulo. Real Madrid 2-1 Leverkusen y la novena Copa de Europa.",
              "Glasgow 2002: Roberto Carlos' cross and Zidane's left-footed volley into the top corner. Real Madrid 2-1 Leverkusen and their ninth European Cup."),
      q=T("¿Es el mejor gol de la historia de la Champions?", "Is it the greatest Champions League goal ever?"), loop=T("Por eso todos recuerdan", "That's why everyone remembers"),
      music="sneaky-snitch", segs=short(ZIDANE, 2, ZIZOU()),
      hs=(["#zidane", "#realmadrid", "#champions", "#volea", "#robertocarlos", "#golazo"],
          ["#zidane", "#realmadrid", "#championsleague", "#volley", "#robertocarlos", "#golazo"]),
      tags=(["volea de zidane", "zidane glasgow 2002", "final champions 2002", "la novena real madrid", "zidane leverkusen", "mejor gol de la champions",
             "roberto carlos centro", "goles historicos"],
            ["zidane volley", "zidane glasgow 2002", "2002 champions league final", "real madrid ninth european cup", "zidane leverkusen",
             "best champions league goal", "roberto carlos cross", "iconic goals"])),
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
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in sd["segments"]), len(",".join(d["tags"])), len(d["hashtags"]))

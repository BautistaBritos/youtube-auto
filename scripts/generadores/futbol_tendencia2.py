"""Fútbol Oculto / Football Uncovered: Shorts de tendencia (despedida de Tevez 20/12, el Dibu en la final 2026). Fuentes en guias/temas-pendientes.md (F1, F2)."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build, END_SHORT, MID_SHORT  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
import futbol_estrellas2  # noqa: E402,F401
import perdieron_todo  # noqa: E402,F401  (equipos mci, etc.)

M.TEAMS.update({"gk": ("#2E7D32", {"shorts": "#141414", "numcol": "#FFFFFF"}),
                "boc": ("#0B3D91", {"stripe": "#FFD100", "shorts": "#0B3D91"})})

MANC = "Manchester city center street in 2009 with a giant sky blue billboard on a building, people looking up, cloudy day"
OT = "big English football stadium with red seats at night, floodlights, crowd, green pitch"
BOMBONERA = "steep packed football stadium in Buenos Aires at night, blue and yellow crowd, confetti, floodlights"
METLIFE = "huge modern American football stadium at night in 2026 World Cup final, floodlights, crowd in blue and red"
NIGHT = M.NIGHT

TEVEZ = lambda x=0.5, do="stand", face="normal", t="mun", n="32", **k: {**J(t, n, x, do, face, **k), "id": "tevez"}
FERGIE = lambda x=0.3, do="point", face="angry", **k: MAN("#212121", x, do, face, i="ferguson", **k)
DIBU = lambda x=0.5, do="stand", face="normal", **k: {**J("gk", "23", x, do, face, **k), "id": "dibu"}

TEV = [
 S("El Manchester City le hizo un cartel gigante a Tevez... solo para burlarse del United.",
   "Manchester City put up a giant billboard of Tevez... just to mock United.",
   MANC, [TEVEZ(0.5, "flex", "smug", t="mci")], ("EL CARTEL", "THE BILLBOARD"), scene="plains", cam="zoom_in", fx=["flash"]),
 S("2009. Tevez venía de ganar la Champions con el United, pero no le renovaron. Y se fue al rival de la ciudad, el City.",
   "2009. Tevez had just won the Champions League with United, but they didn't renew him. So he joined their city rivals, City.",
   OT, [TEVEZ(0.4, "wave", "sad"), FERGIE(0.75, facing="left")], ("SE FUE AL RIVAL", "JOINED THE RIVAL"), scene="pitch", time="night"),
 S("El City lo presentó con un cartel celeste enorme en el centro de Manchester. Decía: bienvenido a Manchester. Como diciendo que el United no era de Manchester.",
   "City unveiled him with a huge sky blue billboard in Manchester city center. It said: Welcome to Manchester. As if United weren't really from Manchester.",
   MANC, [TEVEZ(0.5, "cheer", "happy", t="mci")], ("'WELCOME TO MANCHESTER'", "'WELCOME TO MANCHESTER'"), scene="plains",
   fx=["shake"], pop_color="#6CABDD", meter=100),
 S("Ferguson, furioso, dijo que era algo muy pobre. Y los hinchas del United le respondieron con parodias.",
   "Ferguson, furious, called it poor stuff. And United fans answered with parodies.",
   OT, [FERGIE(0.4), TEVEZ(0.7, "shrug", "smug", t="mci", facing="left")], ("FERGUSON, FURIOSO", "FERGUSON FURIOUS"), scene="pitch", time="night"),
 S("Y la idea se copió: años después aparecieron Welcome to Vanchester por Van Gaal, y Welcome to Zlatan por Ibrahimovic.",
   "And the idea got copied: years later came Welcome to Vanchester for Van Gaal, and Welcome to Zlatan for Ibrahimovic.",
   MANC, [TEVEZ(0.5, "think", "smug", t="mci")], ("LO COPIARON", "THEY COPIED IT"), scene="plains"),
 S("Y este veinte de diciembre Tevez se despide en la Bombonera, con Messi entre los invitados. ¿Es más ídolo de Boca, del United o del City? Comentalo.",
   "And on December twentieth Tevez says goodbye at La Bombonera, with Messi among the guests. Is he a bigger idol at Boca, United or City? Tell me in the comments.",
   BOMBONERA, [TEVEZ(0.4, "wave", "happy", t="boc", n="10"), {**J("arg", "10", 0.7, "cheer", "happy", facing="left"), "id": "messi"}],
   ("DESPEDIDA EN LA BOMBONERA", "FAREWELL AT LA BOMBONERA"), scene="pitch", time="night", fx=["flash"]),
]
DIB = [
 S("El Dibu Martínez atajó once tiros en la final del Mundial. Récord absoluto. Y perdió.",
   "Emi Martínez made eleven saves in the World Cup final. An all-time record. And he lost.",
   METLIFE, [DIBU(0.5, "scared", "shock")], ("11 ATAJADAS... Y PERDIÓ", "11 SAVES... AND LOST"), cam="zoom_in", fx=["flash"], meter=100),
 S("Final 2026, España contra Argentina. España atacaba y atacaba, y el Dibu sacaba todo. Y jugaba con un dedo fracturado.",
   "2026 final, Spain against Argentina. Spain attacked again and again, and Martínez stopped everything. With a fractured finger.",
   METLIFE, [DIBU(0.35, "jump", "angry"), J("esp", "9", 0.75, "facepalm", "sad", facing="left")], ("CON UN DEDO FRACTURADO", "WITH A BROKEN FINGER"),
   fx=["shake"]),
 S("Antes no había nada parecido: el récord en una final era de ocho atajadas, de Taffarel en 1994.",
   "Nothing came close before: the record in a final was eight saves, by Taffarel in 1994.",
   METLIFE, [DIBU(0.5, "flex", "smug")], ("RÉCORD: 11", "RECORD: 11"), meter=100),
 S("Pero en el alargue, en el minuto ciento seis, Ferran Torres hizo el uno a cero. España campeón. ¿Fue la mejor actuación de un arquero en una final? Comentalo.",
   "But in extra time, in the hundred and sixth minute, Ferran Torres made it one nil. Spain champions. Was it the best goalkeeping display in a final? Tell me in the comments.",
   METLIFE, [DIBU(0.35, "sit", "sad"), J("esp", "7", 0.7, "cheer", "happy", facing="left")], ("MINUTO 106", "106TH MINUTE"),
   clock="106:00", fx=["flash"]),
]


def short(items, mid_after, actor):
    segs = copy.deepcopy(items)
    sc = segs[mid_after][2]
    segs.insert(mid_after + 1, S(*MID_SHORT, sc["ai"], [{**actor, "do": "cheer", "face": "happy", "x": 0.5}], scene=sc["scene"], cta=True))
    last = segs[-1][2]
    segs.append(S(*END_SHORT, last["ai"], [{**actor, "do": "wave", "face": "happy", "x": 0.5}], scene=last["scene"], cta=True))
    return segs


SHORTS = [
 dict(id="2026-12-18-h-tevez-cartel", title=("El City le hizo un cartel a Tevez para humillar al United", "Man City Put Up a Billboard of Tevez Just to Mock United"),
      hook=("WELCOME TO MANCHESTER", "WELCOME TO MANCHESTER"),
      sdesc=("2009: Tevez deja el United por el City y aparece el cartel 'Welcome to Manchester'. Este 20/12 se despide en la Bombonera.",
             "2009: Tevez leaves United for City and the 'Welcome to Manchester' billboard appears. On Dec 20 he says goodbye at La Bombonera."),
      q=("¿Tevez es más ídolo de Boca, del United o del City?", "Is Tevez a bigger idol at Boca, United or City?"),
      music="sneaky-snitch", segs=short(TEV, 2, TEVEZ(t="mci")),
      hs=(["#tevez", "#carlostevez", "#boca", "#bombonera", "#manchestercity", "#manchesterunited", "#ferguson", "#messi"],
          ["#tevez", "#carlostevez", "#mancity", "#manchesterunited", "#ferguson", "#boca", "#premierleague", "#messi"]),
      tags=(["carlos tevez", "despedida de tevez", "tevez bombonera", "welcome to manchester", "tevez manchester city", "tevez manchester united",
             "ferguson tevez", "messi despedida tevez"],
            ["carlos tevez", "tevez farewell", "welcome to manchester billboard", "tevez man city", "tevez man united", "ferguson tevez",
             "welcome to vanchester", "welcome to zlatan"])),
 dict(id="2026-12-18-i-dibu-11", title=("El Dibu atajó 11 tiros en la final del Mundial... y perdió", "He Made 11 Saves in a World Cup Final... and Still Lost"),
      hook=("11 ATAJADAS", "11 SAVES"),
      sdesc=("Final 2026: récord de atajadas en una final, con un dedo fracturado. Y en el minuto 106, el gol de Ferran Torres.",
             "2026 final: a record number of saves in a final, with a broken finger. Then Ferran Torres in the 106th minute."),
      q=("¿Fue la mejor actuación de un arquero en una final?", "Best goalkeeping display ever in a final?"),
      music="volatile-reaction", segs=short(DIB, 1, DIBU()),
      hs=(["#dibu", "#dibumartinez", "#argentina", "#seleccionargentina", "#mundial2026", "#espana", "#ferrantorres", "#arquero"],
          ["#emimartinez", "#argentina", "#worldcup2026", "#spain", "#ferrantorres", "#goalkeeper", "#worldcupfinal", "#saves"]),
      tags=(["dibu martinez", "dibu 11 atajadas", "final mundial 2026", "argentina españa final", "ferran torres gol final", "record atajadas final",
             "dibu dedo fracturado", "mundial 2026"],
            ["emi martinez", "emiliano martinez 11 saves", "world cup final 2026", "spain argentina final", "ferran torres goal",
             "most saves world cup final", "martinez broken finger", "world cup 2026"])),
]
BASE = {"es": (["#futbol", "#curiosidades", "#datoscuriosos", "#historiadelfutbol", "#futboloculto", "#shorts"],
               ["futbol", "curiosidades del futbol", "historias del futbol", "datos curiosos", "polemicas del futbol", "futbol oculto",
                "futbol argentino", "noticias de futbol"]),
        "en": (["#football", "#soccer", "#facts", "#footballhistory", "#footballuncovered", "#shorts"],
               ["football", "soccer", "football facts", "football stories", "fun facts", "football controversies",
                "football uncovered", "football news"])}

if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "futbol-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li], "description": sh["sdesc"][li],
                 "hashtags": sh["hs"][li] + BASE[lang][0], "tags": sh["tags"][li] + BASE[lang][1], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "music": sh["music"], "segments": build(sh["segs"], li)}]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in d["shorts"][0]["segments"]), len(",".join(d["tags"])))

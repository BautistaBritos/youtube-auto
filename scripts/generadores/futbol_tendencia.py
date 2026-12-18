"""Fútbol: Shorts de tendencia de la semana (dic. 2026). Datos de prensa verificados en varias fuentes."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build, short  # noqa: E402
from futbol_estrellas import CR7, MBAPPE, MESSI, ROOT  # noqa: E402
import futbol_estrellas2  # noqa: E402,F401

M.TEAMS.setdefault("ars", ("#EF0107", {"shorts": "#FFFFFF", "numcol": "#FFFFFF"}))
M.TEAMS.setdefault("mia", ("#F7B5CD", {"shorts": "#141414", "numcol": "#141414"}))
UCL = "huge football stadium at night with a giant starball banner on the pitch, floodlights, crowd"
BERNABEU = "huge modern white football stadium in Madrid at night full of fans, floodlights"
MIAMI = "football stadium in Miami at night with pink lights, palm trees outside, crowd in pink and black"
CAKE = "birthday cake with candles on a table in a dark room, warm light"
MBR = lambda x=0.5, do="stand", face="normal", **k: {**J("rma", "10", x, do, face, **k), "id": "mbappe"}
MES = lambda x=0.5, do="stand", face="normal", **k: {**J("mia", "10", x, do, face, **k), "id": "messi"}

RECORD = [
 S("Mbappé le acaba de robar un récord a Messi y a Cristiano.",
   "Mbappé just stole a record from Messi and Ronaldo.",
   UCL, [MBR(0.5, "flex", "smug")], ("LE ROBÓ EL RÉCORD", "STOLE THE RECORD"), fx=["flash"], meter=100),
 S("Con un doblete contra el Arsenal, llegó a setenta y ocho goles en la Champions... y todavía no cumplió veintiocho años.",
   "With a brace against Arsenal, he reached seventy-eight Champions League goals... and he isn't twenty-eight yet.",
   UCL, [MBR(0.35, "jump", "happy"), J("ars", "", 0.7, "facepalm", "sad", facing="left")], ("78 GOLES", "78 GOALS"), fx=["shake"]),
 S("Antes de los veintiocho, Messi tenía setenta y siete. Cristiano, bastante menos.",
   "Before turning twenty-eight, Messi had seventy-seven. Ronaldo, far fewer.",
   UCL, [{**J("bar", "10", 0.3, "shrug", "sad"), "id": "messi"}, CR7(0.7, "shrug", "shock", t="rma", facing="left")], ("MESSI: 77", "MESSI: 77")),
 S("Y lo hizo días antes de su cumpleaños, el veinte de diciembre. Ahora la pregunta es otra: ¿puede pasar los ciento cuarenta de Cristiano?",
   "And he did it days before his birthday, December twentieth. Now the question is different: can he pass Ronaldo's hundred and forty?",
   CAKE, [MBR(0.5, "think", "happy")], ("¿Y LOS 140 DE CR7?", "CR7'S 140?"), scene="plains", meter=100),
]
MVP = [
 S("Messi tiene treinta y nueve años y lo acaban de elegir el mejor jugador de la liga. Otra vez.",
   "Messi is thirty-nine and he was just named the league's best player. Again.",
   MIAMI, [MES(0.5, "hold", "happy", prop="trophy")], ("MVP OTRA VEZ", "MVP AGAIN"), fx=["flash"], meter=100),
 S("Es el tercer año seguido que gana el premio al mejor jugador de la MLS con el Inter Miami.",
   "It's the third straight year he's won MLS MVP with Inter Miami.",
   MIAMI, [MES(0.5, "flex", "smug")], ("3 SEGUIDOS", "3 IN A ROW")),
 S("En la temporada regular hizo veintiséis goles y dio diecisiete asistencias.",
   "In the regular season he scored twenty-six goals and gave seventeen assists.",
   MIAMI, [MES(0.5, "run", "happy", prop="ball", to=0.7)], ("26 GOLES, 17 ASIST.", "26 GOALS, 17 ASSISTS")),
 S("El Inter Miami quedó afuera en los playoffs. Pero a casi cuarenta años, el mejor de la liga sigue siendo él.",
   "Inter Miami went out in the playoffs. But at almost forty, the league's best is still him.",
   MIAMI, [MES(0.5, "shrug", "smug")], ("A CASI 40", "AT ALMOST 40"), meter=100),
]

SHORTS = [
 ("2026-12-18-c-mbappe-record", RECORD, 1,
  ("Mbappé le robó un récord a Messi y Cristiano", "Mbappé Just Stole a Record From Messi and Ronaldo"),
  ("LE ROBÓ EL RÉCORD", "STOLE THE RECORD"),
  ("78 goles en Champions antes de cumplir 28: más que Messi y que Cristiano a esa edad.",
   "78 Champions League goals before turning 28: more than Messi and Ronaldo at that age."),
  ["#mbappe", "#realmadrid", "#championsleague", "#messi", "#cristiano", "#record", "#futbol", "#arsenal", "#curiosidades", "#datoscuriosos", "#ucl", "#futboloculto", "#shorts"],
  ["#mbappe", "#realmadrid", "#championsleague", "#messi", "#ronaldo", "#record", "#football", "#soccer", "#arsenal", "#facts", "#ucl", "#footballuncovered", "#shorts"],
  ["mbappe record champions", "mbappe supera a messi", "mbappe 78 goles champions", "mbappe arsenal doblete", "mbappe cumpleaños 28", "mbappe vs cristiano", "goles de mbappe en champions", "real madrid arsenal", "record de messi", "mbappe real madrid"],
  ["mbappe champions league record", "mbappe beats messi record", "mbappe 78 ucl goals", "mbappe arsenal brace", "mbappe 28th birthday", "mbappe vs ronaldo", "mbappe ucl goals", "real madrid arsenal", "messi record", "mbappe real madrid"]),
 ("2026-12-18-d-messi-mvp", MVP, 1,
  ("Messi tiene 39 años y volvió a ser el mejor de la liga", "Messi Is 39 and Still the League's Best Player"),
  ("39 AÑOS Y MVP", "39 AND MVP"),
  ("Tercer MVP seguido de la MLS con el Inter Miami: 26 goles y 17 asistencias.",
   "Third straight MLS MVP with Inter Miami: 26 goals and 17 assists."),
  ["#messi", "#intermiami", "#mls", "#mvp", "#leomessi", "#argentina", "#futbol", "#curiosidades", "#datoscuriosos", "#goat", "#record", "#futboloculto", "#shorts"],
  ["#messi", "#intermiami", "#mls", "#mvp", "#leomessi", "#argentina", "#football", "#soccer", "#facts", "#goat", "#record", "#footballuncovered", "#shorts"],
  ["messi mvp", "messi mvp mls 2026", "messi inter miami", "messi 39 años", "messi tercer mvp", "goles de messi 2026", "messi mls", "messi goat", "noticias de messi", "messi record"],
  ["messi mvp", "messi mls mvp 2026", "messi inter miami", "messi age 39", "messi third mvp", "messi goals 2026", "messi mls", "messi goat", "messi news", "messi record"]),
]


def main():
    for li, lang in enumerate(("es", "en")):
        ch = f"futbol-{lang}"
        for sid, segs, mid, title, hook, desc, hes, hen, tes, ten in SHORTS:
            hs = (hes, hen)[li]
            extra = (["curiosidades del futbol", "historias de futbol", "polemicas del futbol", "futbol oculto", "datos del futbol"],
                     ["football facts", "football stories", "football controversies", "football uncovered", "soccer facts"])[li]
            tags = (tes, ten)[li] + extra + [h[1:] for h in hs if h != "#shorts"]
            data = {"id": sid, "channel": ch, "engine": "stickman", "title": title[li], "hook": hook[li],
                    "description": desc[li], "hashtags": hs, "tags": tags,
                    "shorts": [{"title": title[li], "hook": hook[li], "description": desc[li], "music": "volatile-reaction",
                                "segments": build(short(segs, mid), li)}]}
            fn = ROOT / f"{ch}-{sid[11:]}.json"
            fn.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, sum(len(s["text"].split()) for s in data["shorts"][0]["segments"]), len(",".join(tags)))


if __name__ == "__main__":
    main()

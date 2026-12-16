"""Fútbol Oculto / Football Uncovered: 3 Shorts más de estrellas en tendencia (Cristiano, Mbappé, Messi). Datos reales."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build, short  # noqa: E402
from futbol_estrellas import CAMPNOU, CR7, KID, MBAPPE, MESSI_BAR, ROOT  # noqa: E402

M.TEAMS.update({
    "rma": ("#FFFFFF", {"shorts": "#FFFFFF", "numcol": "#1A237E"}),
    "psg": ("#1A2A5A", {"stripe": "#C8102E", "shorts": "#1A2A5A", "numcol": "#FFFFFF"}),
    "alb": ("#FFFFFF", {"shorts": "#141414", "numcol": "#141414"}),
})

HOSPITAL = "quiet hospital room with a bed and a heart monitor, soft daylight from the window"
TRAINING = "youth football training ground in Lisbon with small goals and cones, sunny morning"
MADEIRA = "small village on Madeira island with colorful houses on a green hill above the ocean"
BEDROOM = "teenage boy bedroom in a Paris suburb with football posters on the wall, evening light"
VALDEBEBAS = "modern football training center in Madrid with perfect green pitches, sunny day"
BERNABEU = "huge modern white football stadium in Madrid at night full of fans, floodlights"
PARIS = "big football stadium in Paris at night, floodlights, crowd in dark blue and red"
CHARITY = "bright children's hospital playroom with colorful toys and drawings on the wall"
CAMPNOU05 = "big Barcelona football stadium at night in 2005, floodlights, crowd in blue and red"

MBKID = lambda x=0.5, do="stand", face="normal", **k: {**J("fra", "", x, do, face, **k), "id": "mbappe", "size": 0.8}
RONALDINHO = lambda x=0.5, do="stand", face="normal", **k: {**J("bar", "10", x, do, face, **k), "id": "ronaldinho"}

CORAZON = [
 S("A los quince años, a Cristiano Ronaldo le encontraron un problema en el corazón.",
   "At fifteen, doctors found a problem in Cristiano Ronaldo's heart.",
   HOSPITAL, [CR7(0.5, "scared", "shock", t="spo", n="")], ("¿SU CORAZÓN?", "HIS HEART?"), scene="plains", fx=["flash"], meter=100),
 S("Era un chico de Madeira que se había ido solo a Lisboa, a las inferiores del Sporting.",
   "He was a kid from Madeira who had moved to Lisbon alone, to Sporting's academy.",
   MADEIRA, [{**J("spo", "", 0.5, "wave", "sad"), "id": "cr7", "size": 0.8}], ("SOLO EN LISBOA", "ALONE IN LISBON"), scene="plains"),
 S("En unos chequeos médicos vieron que el corazón le latía demasiado rápido, incluso en reposo.",
   "In medical checks they saw his heart was beating way too fast, even at rest.",
   HOSPITAL, [MAN("#ECEFF1", 0.35, "point", "shock", i="medico"), CR7(0.7, "sit", "sad", t="spo", n="", facing="left")],
   ("TAQUICARDIA", "RACING HEART"), scene="plains", fx=["shake"]),
 S("Su carrera podía terminarse antes de empezar.",
   "His career could have ended before it started.",
   TRAINING, [CR7(0.5, "facepalm", "sad", t="spo", n="")], ("¿SE TERMINABA TODO?", "WAS IT OVER?"), scene="pitch",
   pop_color="#FF3B30"),
 S("Lo operaron con un láser. Según contó su madre, a los pocos días ya estaba entrenando otra vez.",
   "They operated on him with a laser. According to his mother, a few days later he was training again.",
   TRAINING, [CR7(0.5, "run", "happy", t="spo", n="", prop="ball", to=0.7)], ("VOLVIÓ EN DÍAS", "BACK IN DAYS"), scene="pitch"),
 S("Ese chico que casi deja el fútbol terminó siendo el máximo goleador en partidos oficiales de la historia.",
   "That kid who almost quit football became the top scorer in official matches in history.",
   M.NIGHT, [CR7(0.5, "flex", "smug")], ("EL MÁXIMO GOLEADOR", "ALL-TIME TOP SCORER"), fx=["flash"], meter=100),
]

POSTERS = [
 S("Mbappé tenía la pieza llena de pósters de Cristiano Ronaldo.",
   "Mbappé's bedroom was full of Cristiano Ronaldo posters.",
   BEDROOM, [MBAPPE(0.5, "point", "happy")], ("FAN DE CRISTIANO", "RONALDO FAN"), scene="plains", fx=["flash"], meter=100),
 S("Creció en Bondy, en las afueras de París, y su ídolo era CR7.",
   "He grew up in Bondy, outside Paris, and his idol was CR7.",
   BEDROOM, [MBKID(0.5, "cheer", "happy")], ("SU ÍDOLO", "HIS IDOL"), scene="plains"),
 S("A los catorce años, el Real Madrid lo invitó a conocer el club. Y ahí estaba él: Cristiano.",
   "At fourteen, Real Madrid invited him to visit the club. And there he was: Cristiano.",
   VALDEBEBAS, [MBKID(0.35, "jump", "happy"), CR7(0.7, "wave", "happy", t="rma", facing="left")],
   ("¡CONOCIÓ A CR7!", "HE MET CR7!"), scene="pitch", fx=["flash"]),
 S("Se sacó una foto con él. Pero no firmó: se quedó en Francia, en el Mónaco.",
   "He took a photo with him. But he didn't sign: he stayed in France, at Monaco.",
   VALDEBEBAS, [MBKID(0.35, "hold", "happy"), CR7(0.7, "point", "smug", t="rma", facing="left")],
   ("NO FIRMÓ", "HE DIDN'T SIGN"), scene="pitch"),
 S("Después fue campeón del mundo, figura del PSG... y le dijo que no al Madrid más de una vez.",
   "Then he became a world champion, PSG's star... and said no to Madrid more than once.",
   PARIS, [{**J("psg", "7", 0.5, "shrug", "smug"), "id": "mbappe"}], ("LE DIJO QUE NO", "HE SAID NO"), fx=["shake"]),
 S("Hasta 2024. Ese chico de los pósters se puso por fin la camiseta blanca, la misma que usaba su ídolo.",
   "Until 2024. The kid with the posters finally put on the white shirt, the same one his idol wore.",
   BERNABEU, [{**J("rma", "9", 0.5, "cheer", "happy"), "id": "mbappe"}], ("CUMPLIÓ SU SUEÑO", "DREAM COME TRUE"), fx=["flash"], meter=100),
]

PRIMER_GOL = [
 S("El primer gol de Messi en el Barcelona se lo anularon.",
   "Messi's first goal for Barcelona was disallowed.",
   CAMPNOU05, [MESSI_BAR(0.5, "facepalm", "sad")], ("¡ANULADO!", "DISALLOWED!"), fx=["flash"], meter=100),
 S("Mayo de 2005, contra el Albacete. Messi tenía diecisiete años y entró en el final del partido.",
   "May 2005, against Albacete. Messi was seventeen and came on near the end.",
   CAMPNOU05, [MESSI_BAR(0.5, "run", "happy", to=0.6)], ("17 AÑOS", "AGE 17"), clock="88:00"),
 S("Ronaldinho le tiró un pase por arriba, Messi la picó por encima del arquero... y el juez de línea levantó la bandera. Offside.",
   "Ronaldinho played a ball over the top, Messi chipped the keeper... and the linesman raised the flag. Offside.",
   CAMPNOU05, [RONALDINHO(0.3, "point", "happy"), MESSI_BAR(0.7, "scared", "shock", facing="left")], ("OFFSIDE", "OFFSIDE"),
   fx=["shake"], pop_color="#FF3B30"),
 S("Un minuto después, Ronaldinho le volvió a hacer el mismo pase. Y Messi la volvió a picar igual.",
   "A minute later, Ronaldinho played him the exact same pass. And Messi chipped it exactly the same way.",
   CAMPNOU05, [RONALDINHO(0.3, "point", "smug"), MESSI_BAR(0.7, "run", "happy", prop="ball", facing="left")], ("EL MISMO PASE", "SAME PASS")),
 S("Esta vez valió. Y Ronaldinho lo festejó cargándolo en la espalda.",
   "This time it counted. And Ronaldinho celebrated by carrying him on his back.",
   CAMPNOU05, [RONALDINHO(0.4, "cheer", "happy"), MESSI_BAR(0.6, "jump", "happy")], ("¡GOOOL!", "GOAL!"), fx=["flash"]),
 S("Fue el primero de más de seiscientos goles con el Barcelona.",
   "It was the first of more than six hundred goals for Barcelona.",
   CAMPNOU, [MESSI_BAR(0.5, "hold", "happy", prop="trophy")], ("+600 GOLES", "600+ GOALS"), meter=100),
]

SHORTS = [
 ("2026-12-18-b-cristiano-corazon", CORAZON, 2,
  ("A Cristiano casi le cuesta la carrera su corazón", "Ronaldo's Heart Almost Ended His Career at 15"),
  ("SU CORAZÓN CASI LO FRENA", "HIS HEART ALMOST STOPPED IT"),
  ("A los 15 años le encontraron taquicardia. Lo operaron con láser y a los días volvió a entrenar.",
   "At 15 he was diagnosed with a racing heart. Laser surgery, and days later he was training again."),
  ["#cristiano", "#cristianoronaldo", "#cr7", "#sporting", "#madeira", "#futbol", "#historiadelfutbol", "#curiosidades", "#datoscuriosos", "#superacion", "#portugal", "#futboloculto", "#shorts"],
  ["#ronaldo", "#cristianoronaldo", "#cr7", "#sporting", "#madeira", "#football", "#soccer", "#footballhistory", "#facts", "#motivation", "#portugal", "#footballuncovered", "#shorts"],
  ["cristiano corazon", "cristiano taquicardia", "cristiano operacion 15 años", "cristiano sporting", "cristiano madeira", "cristiano infancia", "historia de cristiano ronaldo", "curiosidades de cristiano", "cristiano maximo goleador", "cr7"],
  ["ronaldo heart", "ronaldo racing heart", "ronaldo surgery age 15", "ronaldo sporting", "ronaldo madeira", "ronaldo childhood", "cristiano ronaldo story", "ronaldo facts", "ronaldo top scorer", "cr7"]),
 ("2026-12-19-a-mbappe-posters", POSTERS, 2,
  ("Mbappé tenía la pieza llena de pósters de Cristiano", "Mbappé's Room Was Full of Ronaldo Posters"),
  ("SU ÍDOLO ERA CR7", "HIS IDOL WAS CR7"),
  ("A los 14 conoció a Cristiano en el Real Madrid, dijo que no varias veces y en 2024 cumplió el sueño.",
   "At 14 he met Ronaldo at Real Madrid, said no several times, and in 2024 he made the dream real."),
  ["#mbappe", "#cristiano", "#cr7", "#realmadrid", "#psg", "#francia", "#futbol", "#curiosidades", "#datoscuriosos", "#historiadelfutbol", "#idolo", "#futboloculto", "#shorts"],
  ["#mbappe", "#ronaldo", "#cr7", "#realmadrid", "#psg", "#france", "#football", "#soccer", "#facts", "#funfacts", "#footballhistory", "#footballuncovered", "#shorts"],
  ["mbappe cristiano", "mbappe posters cristiano", "mbappe idolo", "mbappe real madrid", "mbappe 14 años", "mbappe bondy", "mbappe psg", "curiosidades de mbappe", "historia de mbappe", "mbappe cr7 foto"],
  ["mbappe ronaldo", "mbappe ronaldo posters", "mbappe idol", "mbappe real madrid", "mbappe age 14", "mbappe bondy", "mbappe psg", "mbappe facts", "mbappe story", "mbappe cr7 photo"]),
 ("2026-12-19-b-messi-primer-gol", PRIMER_GOL, 2,
  ("El primer gol de Messi en el Barça se lo anularon", "Messi's First Barça Goal Was Disallowed"),
  ("SE LO ANULARON", "IT GOT DISALLOWED"),
  ("Albacete 2005: Ronaldinho le dio el mismo pase dos veces. La primera fue offside, la segunda hizo historia.",
   "Albacete 2005: Ronaldinho gave him the same pass twice. The first was offside, the second made history."),
  ["#messi", "#ronaldinho", "#barcelona", "#barça", "#primergol", "#futbol", "#historiadelfutbol", "#curiosidades", "#datoscuriosos", "#leomessi", "#argentina", "#futboloculto", "#shorts"],
  ["#messi", "#ronaldinho", "#barcelona", "#barca", "#firstgoal", "#football", "#soccer", "#footballhistory", "#facts", "#leomessi", "#argentina", "#footballuncovered", "#shorts"],
  ["primer gol de messi", "messi albacete", "messi ronaldinho", "messi 2005", "gol anulado messi", "messi 17 años", "messi barcelona", "curiosidades de messi", "historia de messi", "ronaldinho messi a caballito"],
  ["messi first goal", "messi albacete", "messi ronaldinho", "messi 2005", "messi disallowed goal", "messi age 17", "messi barcelona", "messi facts", "messi story", "ronaldinho carries messi"]),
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

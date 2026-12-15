"""Fútbol Oculto: Short de tendencia — Cristiano y los 1000 goles: ¿Pelé y Romário ya llegaron? (polémico, datos reales)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from mundiales import J, MAN, S, NIGHT, MARACANA, NEWS, build  # noqa: E402

ROOT = Path(__file__).resolve().parents[1] / "pruebas"
TEAMS_EXTRA = None
POR = dict(cloth="#C8102E")
CR = lambda x=0.5, do="stand", face="normal", **k: {**J("eng", "7", x, do, face, **k), "id": "cr7", "cloth": "#C8102E",
                                                      "kit": {"shorts": "#1E6B3A", "num": "7", "numcol": "#FFD400"}}
OLD = "1960s Brazilian football stadium by the sea, sunny day, crowd, green pitch"
RIO = "1990s Rio de Janeiro beach football field with palm trees, sunny day"

SEGS = [
 S("Cristiano Ronaldo está a muy poquitos goles de los mil. Pero hay dos jugadores que dicen que llegaron antes.",
   "Cristiano Ronaldo is just a handful of goals away from one thousand. But two players claim they got there first.",
   NIGHT, [CR(0.5, "cheer", "happy")], ("¿1000 GOLES?", "1000 GOALS?"), fx=["flash"], meter=100),
 S("El primero: Pelé. Siempre dijo que hizo más de mil doscientos goles.",
   "The first one: Pelé. He always said he scored more than twelve hundred goals.",
   OLD, [J("bra", "10", 0.5, "flex", "smug")], ("PELÉ: +1200", "PELÉ: 1200+"), scene="pitch"),
 S("El detalle: en esa cuenta entran amistosos, giras y partidos de exhibición.",
   "The catch: that count includes friendlies, tours and exhibition matches.",
   NEWS, [J("bra", "10", 0.5, "shrug", "smug")], ("CON AMISTOSOS", "WITH FRIENDLIES"), scene="plains", pop_color="#FF3B30"),
 S("El segundo: Romário. En 2007 festejó su gol mil... contando goles de juveniles y partidos no oficiales.",
   "The second one: Romário. In 2007 he celebrated his thousandth goal... counting youth goals and unofficial matches.",
   RIO, [J("bra", "11", 0.5, "cheer", "happy")], ("ROMÁRIO: 1000", "ROMÁRIO: 1000"), scene="pitch"),
 S("Cristiano, en cambio, cuenta solo partidos oficiales. Y ya es el máximo goleador de la historia en esos partidos.",
   "Cristiano, on the other hand, counts only official matches. And he's already the all-time top scorer in those.",
   NIGHT, [CR(0.5, "flex", "smug")], ("SOLO OFICIALES", "OFFICIAL ONLY")),
 S("También es el que más goles hizo con su selección y en la Champions League.",
   "He's also the top scorer in men's international football and in the Champions League.",
   NIGHT, [CR(0.45, "hold", "happy", prop="trophy")], ("RÉCORD TRAS RÉCORD", "RECORD AFTER RECORD")),
 S("Entonces, ¿quién es el verdadero rey del gol? ¿El que hizo más, o el que hizo más en serio?",
   "So who's the real king of goals? The one who scored the most, or the one who scored the most when it counted?",
   MARACANA, [J("bra", "10", 0.3, "point", "angry"), CR(0.7, "point", "angry", facing="left")], ("¿QUIÉN ES EL REY?", "WHO'S THE KING?"),
   scene="pitch", fx=["shake"], meter=90),
 S("Comentá: ¿Pelé o Cristiano? Dale like, compartilo y suscribite a Fútbol Oculto.",
   "Comment: Pelé or Cristiano? Hit like, share it and subscribe for more football secrets.",
   NIGHT, [J("bra", "10", 0.3, "wave", "happy"), CR(0.7, "wave", "happy", facing="left")], cta=True),
]
SEGS.insert(4, S("¡Suscribite para más secretos del fútbol!", "Subscribe for more football secrets!", NIGHT,
                 [J("arg", "10", 0.5, "cheer", "happy")], cta=True))
META = {
 "es": ("futbol-es", "Cristiano y los 1000 goles: Pelé y Romário dicen que llegaron antes", "¿QUIÉN LLEGÓ A 1000 GOLES?",
        "Pelé, Romário y Cristiano: tres formas de contar mil goles. ¿Quién es el verdadero rey del gol?",
        ["#cristiano", "#cristianoronaldo", "#cr7", "#pele", "#romario", "#1000goles", "#futbol", "#goles", "#polemica", "#records", "#curiosidades", "#futboloculto", "#shorts"]),
 "en": ("futbol-en", "Ronaldo's 1000 Goals: Pelé and Romário Say They Got There First", "WHO REALLY HIT 1000 GOALS?",
        "Pelé, Romário and Cristiano: three ways to count a thousand goals. Who is the real king of goals?",
        ["#ronaldo", "#cristianoronaldo", "#cr7", "#pele", "#romario", "#1000goals", "#football", "#soccer", "#goals", "#records", "#facts", "#footballuncovered", "#shorts"]),
}
EXTRA = {
 "es": ["cristiano 1000 goles", "cuantos goles tiene cristiano", "pele 1283 goles", "romario gol 1000", "maximo goleador de la historia",
        "rey del gol", "pele vs cristiano", "messi vs cristiano", "records de cristiano", "goles oficiales", "datos curiosos del futbol"],
 "en": ["ronaldo 1000 goals", "how many goals does ronaldo have", "pele 1283 goals", "romario 1000th goal", "all time top scorer",
        "king of goals", "pele vs ronaldo", "messi vs ronaldo", "ronaldo records", "official goals", "football facts"],
}
for li, lang in enumerate(("es", "en")):
    ch, title, hook, desc, tags = META[lang]
    data = {"id": "2026-12-16-mil-goles", "channel": ch, "engine": "stickman", "title": title, "hook": hook,
            "description": desc, "hashtags": tags, "tags": [t[1:] for t in tags] + EXTRA[lang],
            "shorts": [{"title": title, "hook": hook, "description": desc, "music": "volatile-reaction", "segments": build(SEGS, li)}]}
    fn = ROOT / f"{ch}-mil-goles.json"
    fn.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(fn.name, sum(len(s["text"].split()) for s in data["shorts"][0]["segments"]))

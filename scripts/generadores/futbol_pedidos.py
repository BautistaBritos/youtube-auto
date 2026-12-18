"""Fútbol: Shorts pedidos por el público en los comentarios (ver data/comentarios/latest.md).

Elijah Just (pedido «do Elijah Just please»). Fuentes: TSN/AP (2 goles a Irán, 2-2), 1News (nominado a mejor gol del Mundial,
primer neozelandés), Wikipedia (3 goles en el Mundial 2026; Motherwell, Horsens, St. Pölten, Helsingør).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402

M.TEAMS.update({"nzl": ("#FFFFFF", {"shorts": "#141414", "numcol": "#141414"}),
                "irn": ("#D32F2F", {"shorts": "#FFFFFF"}),
                "bel": ("#C8102E", {"shorts": "#141414"}),
                "mot": ("#FFB300", {"stripe": "#8B1E3F", "shorts": "#8B1E3F"})})

WC = "huge modern stadium at night during the 2026 World Cup, floodlights, crowd with white New Zealand flags, green pitch"
SCOT = "small rainy Scottish football stadium, wet green pitch, grey sky, few fans in amber and claret scarves"
VOLLEY = "football player hitting a spectacular volley, ball flying into the top corner of the net, stadium lights, motion blur"

JUST = lambda x=0.5, do="stand", face="normal", t="nzl", n="11", **k: {**J(t, n, x, do, face, **k), "id": "just"}

EJ = [
 S("Me pidieron en los comentarios que hable de Elijah Just. Y tienen razón: casi nadie lo conocía... hasta el Mundial.",
   "You asked in the comments for Elijah Just. And you're right: almost nobody knew him... until the World Cup.",
   WC, [JUST(0.5, "wave", "happy")], ("ME LO PIDIERON", "YOU ASKED FOR IT"), cam="zoom_in", fx=["flash"]),
 S("Nació en Nueva Zelanda, un país donde el fútbol no es ni el deporte principal, y jugaba en clubes chicos de Dinamarca, Austria y Escocia.",
   "He's from New Zealand, where football isn't even the main sport, and he played for small clubs in Denmark, Austria and Scotland.",
   SCOT, [JUST(0.5, "shrug", "normal", t="mot")], ("CLUBES CHICOS", "SMALL CLUBS"), scene="plains"),
 S("Mundial 2026, contra Irán: a los seis minutos la levanta y le pega de volea. Golazo. Y después hizo otro. Dos goles en un partido del Mundial.",
   "2026 World Cup, against Iran: six minutes in, he flicks it up and hits a volley. What a goal. Then he scored another. Two goals in a World Cup game.",
   VOLLEY, [JUST(0.4, "jump", "angry"), J("irn", "1", 0.78, "scared", "shock", facing="left")], ("¡DOBLETE!", "TWO GOALS!"),
   fx=["flash", "shake"], meter=100),
 S("Esa volea quedó nominada a mejor gol del Mundial. Ningún neozelandés lo había logrado nunca.",
   "That volley was nominated for goal of the tournament. No New Zealander had ever done that.",
   VOLLEY, [JUST(0.5, "cheer", "happy")], ("NOMINADO A MEJOR GOL", "GOAL OF THE TOURNAMENT NOMINEE"), fx=["flash"]),
 S("Y le hizo otro a Bélgica. Tres goles en un Mundial. ¿Lo conocías antes del Mundial? Comentalo.",
   "And he scored again against Belgium. Three goals at one World Cup. Did you know him before the World Cup? Tell me in the comments.",
   WC, [JUST(0.4, "flex", "smug"), J("bel", "7", 0.75, "facepalm", "sad", facing="left")], ("3 GOLES EN EL MUNDIAL", "3 WORLD CUP GOALS")),
]

SHORTS = [
 dict(id="2026-12-19-g-elijah-just", title=("Nadie conocía a Elijah Just... hasta sus 3 goles en el Mundial",
                                            "Nobody Knew Elijah Just... Until He Scored 3 World Cup Goals"),
      hook=("¿QUIÉN ES ELIJAH JUST?", "WHO IS ELIJAH JUST?"),
      sdesc=("Nos lo pidieron en los comentarios: el neozelandés que le hizo 2 a Irán, quedó nominado a mejor gol del Mundial 2026 y le marcó a Bélgica.",
             "You asked for it in the comments: the New Zealander who scored twice against Iran, got a goal of the tournament nomination and scored against Belgium."),
      q=("¿Lo conocías antes del Mundial?", "Did you know him before the World Cup?"), music="sneaky-snitch", segs=short(EJ, 2, JUST()),
      hs=(["#elijahjust", "#nuevazelanda", "#mundial2026", "#irán", "#golazo", "#volea", "#motherwell", "#bélgica"],
          ["#elijahjust", "#newzealand", "#allwhites", "#worldcup2026", "#iran", "#volley", "#motherwell", "#belgium"]),
      tags=(["elijah just", "elijah just gol", "nueva zelanda mundial 2026", "nueva zelanda iran", "mejor gol del mundial 2026",
             "elijah just volea", "chris wood", "motherwell"],
            ["elijah just", "elijah just goal", "new zealand world cup 2026", "new zealand vs iran", "goal of the tournament 2026",
             "elijah just volley", "all whites", "chris wood", "motherwell"])),
]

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
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in d["shorts"][0]["segments"]))

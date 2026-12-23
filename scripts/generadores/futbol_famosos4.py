"""Fútbol — clásicos famosos (gancho + loop, patada animada):
- Ronaldinho a Inglaterra: cuartos de final del Mundial 2002 (Shizuoka, 21/6), Inglaterra 1-0 con gol de Owen; empata Rivaldo tras jugada
  de Ronaldinho; al minuto 50, tiro libre de Ronaldinho desde unos 35 metros por encima de Seaman: 2-1. Al 57' lo echan por una plancha a
  Danny Mills; Brasil aguantó con diez y terminó campeón del mundo. Debate eterno: ¿centro o tiro? (FIFA).
- Récords imposibles #6: Messi ganó 4 Balones de Oro seguidos (2009, 2010, 2011 y 2012; entregado el 7/1/2013). Antes el récord era 3
  seguidos, de Michel Platini (1983-85). Hoy Messi tiene 8 en total (UEFA).
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from mundiales import J, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402
from futbol_tendencia3 import EXTRA  # noqa: E402

SHIZUOKA = "Shizuoka stadium in Japan in 2002 World Cup, sunny afternoon, crowd in yellow and white, green pitch"
GALA = "elegant awards gala hall in Zurich with golden lights, red carpet and a stage with a golden ball trophy"
CAMPNOU = "Camp Nou stadium in Barcelona at night, packed crowd, floodlights, green pitch"

DINHO = lambda x=0.5, do="stand", face="normal", **k: {**J("bra", "11", x, do, face, **k), "id": "ronaldinho"}
MESSI = lambda x=0.5, do="stand", face="normal", **k: {**J("bar", "10", x, do, face, **k), "id": "messi"}

DINHO_ENG = [
 S("¿Ronaldinho le hizo este gol a Inglaterra a propósito? Nadie lo sabe.",
   "Ronaldinho scored against England at a World Cup... and nobody knows if he meant it.",
   SHIZUOKA, [DINHO(0.5, "kick", "happy", kick_at=0.5)], ("¿A PROPÓSITO?", "ON PURPOSE?"), cam="zoom_in", fx=["flash"], meter=100),
 S("Mundial dos mil dos, cuartos de final. Inglaterra ganaba uno a cero, y empató Rivaldo después de una jugada de Ronaldinho.",
   "World Cup 2002, quarterfinal. England were up one-nil, and Rivaldo equalized after a run by Ronaldinho.",
   SHIZUOKA, [DINHO(0.35, "run", "happy"), J("eng", "1", 0.75, "facepalm", "shock", facing="left")], ("1-1", "1-1")),
 S("Minuto cincuenta: tiro libre desde unos treinta y cinco metros. Ronaldinho le pega por arriba del arquero Seaman... y se mete.",
   "Minute fifty: a free kick from about thirty-five meters. Ronaldinho lifts it over goalkeeper Seaman... and it goes in.",
   SHIZUOKA, [DINHO(0.4, "kick", "angry", kick_at=0.5), J("eng", "1", 0.78, "fall", "shock", facing="left")], ("¡GOL! 2-1", "GOAL! 2-1"), fx=["shake"]),
 S("Siete minutos después lo echaron por una plancha. Brasil jugó con diez... y terminó campeón del mundo.",
   "Seven minutes later he was sent off for a reckless tackle. Brazil played with ten... and went on to win the World Cup.",
   SHIZUOKA, [J("ref", "", 0.35, "hold", "smug", prop="red"), DINHO(0.7, "facepalm", "sad", facing="left")], ("ROJA", "RED CARD")),
 S("Él dijo que la quiso tirar por arriba. Beckham jura que fue un centro. ¿Vos qué decís: centro o golazo? Comentalo.",
   "He said he meant to go over the keeper. Beckham swears it was a cross. What do you think: cross or wonder goal? Tell me.",
   SHIZUOKA, [DINHO(0.5, "shrug", "smug")], ("¿CENTRO O GOLAZO?", "CROSS OR GOLAZO?")),
]
MESSI4 = [
 S("Messi ganó cuatro Balones de Oro seguidos. Nadie más lo logró.",
   "Messi won four Ballon d'Ors in a row. Nobody else has ever done it.",
   GALA, [MESSI(0.5, "hold", "happy", prop="trophy")], ("4 SEGUIDOS", "4 IN A ROW"), cam="zoom_in", fx=["flash"], meter=100),
 S("Antes, el récord era tres seguidos, de Michel Platini, en los años ochenta. Parecía imposible de superar.",
   "Before that, the record was three in a row, by Michel Platini, in the eighties. It looked impossible to beat.",
   GALA, [J("fra", "10", 0.35, "cross", "smug"), MESSI(0.7, "think", "normal", facing="left")], ("PLATINI: 3", "PLATINI: 3")),
 S("Messi ganó en dos mil nueve, dos mil diez, dos mil once... y en dos mil doce, el año de los noventa y un goles.",
   "Messi won in 2009, 2010, 2011... and in 2012, the year of his ninety-one goals.",
   CAMPNOU, [MESSI(0.42, "kick", "angry", kick_at=0.5)], ("91 GOLES", "91 GOALS"), fx=["shake"]),
 S("El cuarto se lo dieron en enero de dos mil trece, en Zúrich. Y con los años llegó a ocho en total.",
   "He got the fourth one in January 2013, in Zurich. And over the years he reached eight in total.",
   GALA, [MESSI(0.5, "hold", "happy", prop="trophy")], ("8 EN TOTAL", "8 IN TOTAL")),
 S("¿Alguien va a ganar cuatro seguidos otra vez? Comentalo.",
   "Will anyone ever win four in a row again? Tell me.",
   GALA, [MESSI(0.5, "cheer", "happy")], ("¿ALGUIEN MÁS?", "ANYONE ELSE?")),
]

T = lambda es, en: (es, en)
SERIE = ({"name": "Récords imposibles del fútbol"}, {"name": "Impossible Football Records"})
SHORTS = [
 dict(id="2026-12-26-e-ronaldinho-inglaterra", n=None, title=T("Ronaldinho eliminó a Inglaterra de tiro libre... y lo echaron", "Ronaldinho Knocked Out England With a Free Kick... Then a Red"),
      hook=T("¿A PROPÓSITO?", "ON PURPOSE?"),
      sdesc=T("Mundial 2002: tiro libre de Ronaldinho desde 35 metros por encima de Seaman, 2-1 a Inglaterra, roja 7 minutos después y Brasil campeón. ¿Centro o golazo?",
              "2002 World Cup: Ronaldinho's 35-meter free kick over Seaman, 2-1 against England, a red card seven minutes later and Brazil won it all. Cross or wonder goal?"),
      q=T("¿Centro o golazo?", "Cross or wonder goal?"), loop=T("Y hasta hoy se discute", "And people still argue"),
      music="funky-chunk", segs=short(DINHO_ENG, 2, DINHO()),
      hs=(["#ronaldinho", "#brasil", "#mundial2002", "#inglaterra", "#tirolibre", "#golazo"], ["#ronaldinho", "#brazil", "#worldcup2002", "#england", "#freekick", "#golazo"]),
      tags=(["ronaldinho inglaterra 2002", "tiro libre de ronaldinho", "ronaldinho seaman", "brasil inglaterra mundial 2002", "ronaldinho roja", "brasil campeon 2002",
             "centro o gol ronaldinho", "goles de ronaldinho"],
            ["ronaldinho england 2002", "ronaldinho free kick", "ronaldinho seaman", "brazil vs england 2002 world cup", "ronaldinho red card", "brazil 2002 champions",
             "ronaldinho cross or shot", "ronaldinho goals"])),
 dict(id="2026-12-27-b-messi-4-balones", n=6, title=T("Messi ganó 4 Balones de Oro seguidos y nadie volvió a hacerlo", "Messi Won 4 Ballon d'Ors in a Row. No One Else Ever Has"),
      hook=T("4 SEGUIDOS", "4 IN A ROW"),
      sdesc=T("2009, 2010, 2011 y 2012: Messi ganó cuatro Balones de Oro seguidos. El récord anterior era tres, de Platini. Hoy tiene ocho.",
              "2009, 2010, 2011 and 2012: Messi won four Ballon d'Ors in a row. The previous record was three, by Platini. He now has eight."),
      q=T("¿Alguien va a ganar 4 seguidos otra vez?", "Will anyone win 4 in a row again?"), loop=T("Y por eso hasta hoy", "And that's why to this day"),
      music="sneaky-snitch", segs=short(MESSI4, 2, MESSI()),
      hs=(["#messi", "#balondeoro", "#record", "#barcelona", "#argentina", "#futbol"], ["#messi", "#ballondor", "#record", "#barcelona", "#argentina", "#football"]),
      tags=(["messi 4 balones de oro seguidos", "balon de oro messi", "record balon de oro", "platini 3 balones de oro", "messi 8 balones de oro", "messi 91 goles",
             "records del futbol", "messi barcelona"],
            ["messi 4 ballon dor in a row", "messi ballon dor", "ballon dor record", "platini three ballon dor", "messi 8 ballon dor", "messi 91 goals",
             "football records", "messi barcelona"])),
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

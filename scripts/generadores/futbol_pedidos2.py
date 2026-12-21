"""Fútbol: pedidos del público (Taremi, Andy Najar) con loop al arranque."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402
from futbol_tendencia3 import EXTRA  # noqa: E402
import futbol_pedidos  # noqa: E402,F401  (equipo irn)

M.add_teams({
    "fcp": ("#FFFFFF", {"stripe": "#0047AB", "shorts": "#0047AB", "numcol": "#0047AB", "socks": "#FFFFFF"}),
    "dcu": ("#141414", {"shorts": "#141414", "numcol": "#D2122E", "socks": "#141414"}),
    "hon": ("#FFFFFF", {"shorts": "#0F47AF", "numcol": "#0F47AF"}),
    "usa": ("#FFFFFF", {"shorts": "#1B2A5C", "numcol": "#1B2A5C", "socks": "#FFFFFF"}),
})
M.LOOKS.update({"taremi": {"hair": "#1B1B1B", "hairstyle": "slick", "beard": "#1B1B1B"},
                "najar": {"hair": "#1B1B1B", "hairstyle": "buzz"}})

SEV = "Seville stadium at night in 2021, empty stands, floodlights, green pitch"
DC = "MLS stadium in Washington D.C., sunny evening, fans in black and red, green pitch"
TGU = "Honduras national stadium full of fans in blue and white, sunny afternoon"
GALA = "elegant football awards gala stage with screens, spotlights, audience in suits"

TAREMI = lambda x=0.5, do="stand", face="normal", t="fcp", n="9", **k: {**J(t, n, x, do, face, **k), "id": "taremi"}
NAJAR = lambda x=0.5, do="stand", face="normal", t="dcu", n="14", **k: {**J(t, n, x, do, face, **k), "id": "najar"}

TAR = [
 S("Taremi hizo una chilena al noventa y cuatro en la Champions... y quedó afuera.",
   "Taremi scored a 94th-minute bicycle kick in the Champions League... and still went out.",
   SEV, [TAREMI(0.5, "jump", "happy")], ("CHILENA AL 94'", "BICYCLE KICK 94'"), cam="zoom_in", fx=["flash"]),
 S("Cuartos de final de dos mil veintiuno, Porto contra Chelsea. Por la pandemia, los dos partidos se jugaron en Sevilla, sin público.",
   "2021 quarter-final, Porto against Chelsea. Because of the pandemic, both legs were played in Seville, with no fans.",
   SEV, [TAREMI(0.35, "point", "normal"), J("che", "7", 0.7, "smug", "smug", facing="left")], ("PORTO vs CHELSEA", "PORTO vs CHELSEA")),
 S("El Chelsea había ganado la ida dos a cero. En la vuelta, en el último minuto, Taremi se tiró de espaldas y la clavó en el ángulo.",
   "Chelsea had won the first leg two-nil. In the second leg, in the last minute, Taremi threw himself backwards and buried it in the top corner.",
   SEV, [TAREMI(0.4, "kick", "angry"), {**J("che", "1", 0.75, "scared", "shock", facing="left"), "id": "mendy"}], ("¡GOLAZO!", "WHAT A GOAL!"),
   fx=["shake"], meter=100),
 S("Porto ganó uno a cero, pero no alcanzó: el Chelsea pasó y después fue campeón de Europa.",
   "Porto won one-nil, but it wasn't enough: Chelsea went through and then won the whole thing.",
   SEV, [TAREMI(0.35, "facepalm", "sad"), J("che", "7", 0.7, "cheer", "happy", facing="left")], ("Y QUEDÓ AFUERA", "AND HE WENT OUT")),
 S("Ese gol quedó entre los tres finalistas del premio Puskás, el del mejor gol del año. Ganó Lamela con una rabona. ¿Cuál era más lindo? Comentalo.",
   "That goal made the final three for the Puskás Award, the goal of the year. Lamela won with a rabona. Which one was better? Tell me.",
   GALA, [TAREMI(0.5, "shrug", "smug", t="irn")], ("FINALISTA DEL PUSKÁS", "PUSKÁS FINALIST"), scene="gala"),
]
NAJ = [
 S("A los diecisiete años fue el mejor novato de toda la MLS.",
   "At seventeen, he was the best rookie in all of MLS.",
   DC, [NAJAR(0.5, "cheer", "happy")], ("A LOS 17 AÑOS", "AT 17"), cam="zoom_in", fx=["flash"]),
 S("Es Andy Najar. Nació en Honduras y de chico se fue a vivir a Washington con su familia.",
   "This is Andy Najar. Born in Honduras, he moved to Washington with his family as a kid.",
   DC, [NAJAR(0.5, "walk", "normal", t="hon", n="")], ("ANDY NAJAR", "ANDY NAJAR")),
 S("Lo vieron jugar, entró a las inferiores del D.C. United y en dos mil diez ganó el premio al novato del año de la MLS.",
   "Scouts saw him play, he joined D.C. United's academy, and in 2010 he won MLS Rookie of the Year.",
   DC, [NAJAR(0.5, "hold", "happy", prop="trophy")], ("NOVATO DEL AÑO", "ROOKIE OF THE YEAR"), fx=["shake"], meter=100),
 S("En Estados Unidos querían que jugara para su selección. Pero él eligió Honduras, el país donde nació.",
   "The US wanted him for their national team. But he chose Honduras, the country where he was born.",
   TGU, [J("usa", "10", 0.3, "point", "sad"), NAJAR(0.7, "shrug", "smug", t="hon", facing="left")], ("ELIGIÓ HONDURAS", "HE CHOSE HONDURAS")),
 S("Después jugó años en el Anderlecht de Bélgica y en la selección de Honduras. ¿Hizo bien en elegir Honduras? Comentalo.",
   "Later he spent years at Anderlecht in Belgium and played for Honduras. Did he make the right choice? Tell me.",
   TGU, [NAJAR(0.5, "wave", "happy", t="hon")], ("¿HIZO BIEN?", "RIGHT CHOICE?")),
]

T = lambda es, en: (es, en)
SHORTS = [
 dict(id="2026-12-21-v-taremi-chilena", title=T("Taremi hizo una chilena al 94' en la Champions y quedó afuera", "Taremi Scored a 94th-Minute Bicycle Kick... and Still Lost"),
      hook=T("CHILENA AL 94'", "BICYCLE KICK 94'"),
      sdesc=T("Cuartos de la Champions 2021 en Sevilla: Porto 1-0 Chelsea con chilena de Taremi al 94'. No alcanzó (ida 0-2) y el Chelsea fue campeón. Finalista del Puskás 2021.",
              "2021 Champions League quarter-final in Seville: Porto 1-0 Chelsea, Taremi bicycle kick in the 94th. Not enough (0-2 first leg) and Chelsea won it all. 2021 Puskás finalist."),
      q=T("¿Chilena de Taremi o rabona de Lamela?", "Taremi's bicycle kick or Lamela's rabona?"),
      loop=T("Y lo más loco es que", "And the craziest part is that"),
      music="funky-chunk", segs=short(TAR, 2, TAREMI()),
      hs=(["#taremi", "#mehditaremi", "#porto", "#chelsea", "#championsleague", "#chilena", "#puskas", "#iran"],
          ["#taremi", "#mehditaremi", "#porto", "#chelsea", "#championsleague", "#bicyclekick", "#puskas", "#iran"]),
      tags=(["taremi chilena chelsea", "gol de taremi", "porto chelsea 2021", "premio puskas 2021", "mehdi taremi", "mejores chilenas de la historia", "taremi inter", "goles de chilena champions", "porto champions 2021"],
            ["taremi bicycle kick chelsea", "taremi goal", "porto chelsea 2021", "puskas award 2021", "mehdi taremi", "best bicycle kicks ever", "taremi inter", "champions league bicycle kick", "porto champions league 2021"])),
 dict(id="2026-12-21-w-andy-najar", title=T("Llegó a EE.UU. de chico y a los 17 fue el mejor novato de la MLS", "He Moved to the US as a Kid. At 17 He Was MLS's Best Rookie"),
      hook=T("A LOS 17 AÑOS", "AT 17"),
      sdesc=T("Andy Najar: de Honduras a Washington, novato del año de la MLS 2010 con el D.C. United, y eligió jugar para Honduras y no para Estados Unidos.",
              "Andy Najar: from Honduras to Washington, 2010 MLS Rookie of the Year with D.C. United, and he chose Honduras over the USA."),
      q=T("¿Hizo bien en elegir Honduras?", "Did he make the right choice?"),
      loop=T("Y todo empezó así:", "And it all started like this:"),
      music="carefree", segs=short(NAJ, 2, NAJAR()),
      hs=(["#andynajar", "#najar", "#honduras", "#dcunited", "#mls", "#anderlecht", "#historiareal", "#latinos"],
          ["#andynajar", "#najar", "#honduras", "#dcunited", "#mls", "#anderlecht", "#truestory", "#usmnt"]),
      tags=(["andy najar", "andy najar historia", "najar dc united", "novato del año mls", "najar honduras", "futbolistas hondureños", "najar anderlecht", "latinos en la mls", "seleccion de honduras"],
            ["andy najar", "andy najar story", "najar dc united", "mls rookie of the year 2010", "najar honduras or usa", "honduran footballers", "najar anderlecht", "latinos in mls", "honduras national team"])),
]

if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "futbol-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li], "description": sh["sdesc"][li],
                 "hashtags": sh["hs"][li] + BASE[lang][0], "tags": sh["tags"][li] + BASE[lang][1] + EXTRA[lang], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "loop": sh["loop"][li], "music": sh["music"], "segments": build(sh["segs"], li)}]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in d["shorts"][0]["segments"]), len(",".join(d["tags"])))

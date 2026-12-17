"""Fútbol Oculto / Football Uncovered: 3 Shorts más (Mbappé, Cristiano, Messi). Datos reales."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build, short  # noqa: E402
from futbol_estrellas import CR7, MBAPPE, MESSI_BAR, ROOT  # noqa: E402
import futbol_estrellas2  # noqa: E402,F401  (equipos rma/psg)

MOSCOW = "big football stadium in Moscow in 2018, night, floodlights, confetti, crowd in blue"
CHARITY = "bright children's sports club playroom with colorful balls and drawings on the wall, daylight"
CLINIC = "clean blood donation room with a reclining chair and a blood bag, soft light"
GYM = "modern football training ground in Madrid, sunny day, cones and balls on the grass"
TATTOO = "tattoo studio with a chair and ink bottles, dim warm light"
SUPERCOPA = "big football stadium in Seville at night, floodlights, crowd in red and white"
CAMPNOU = "huge football stadium in Barcelona at night, floodlights, crowd in blue and red"

DONO = [
 S("Mbappé ganó el Mundial 2018... y donó todo lo que cobró.",
   "Mbappé won the 2018 World Cup... and gave away every cent he earned.",
   MOSCOW, [MBAPPE(0.5, "hold", "happy", prop="trophy")], ("DONÓ TODO", "GAVE IT ALL"), fx=["flash"], meter=100),
 S("Tenía diecinueve años, hizo cuatro goles en el torneo y uno en la final contra Croacia.",
   "He was nineteen, scored four goals in the tournament and one in the final against Croatia.",
   MOSCOW, [MBAPPE(0.5, "jump", "happy")], ("19 AÑOS", "AGE 19")),
 S("Cada jugador cobraba un premio por partido y por salir campeón. A él le tocaba una fortuna.",
   "Every player got a bonus per match and for winning. His share was a fortune.",
   MOSCOW, [MBAPPE(0.5, "point", "smug")], ("UNA FORTUNA", "A FORTUNE")),
 S("Y la donó entera a una fundación que hace deporte con chicos enfermos o con discapacidad.",
   "And he gave all of it to a charity that does sports with sick and disabled kids.",
   CHARITY, [MBAPPE(0.5, "cheer", "happy")], ("A CHICOS ENFERMOS", "TO SICK KIDS"), scene="plains", fx=["flash"]),
 S("Según contaron, ya lo hacía desde antes: todo lo que cobraba por jugar en la selección de Francia, lo donaba.",
   "Reportedly he'd been doing it already: everything he earned playing for France, he donated.",
   CHARITY, [MBAPPE(0.5, "wave", "happy")], ("SIEMPRE LO HIZO", "HE ALWAYS DID"), scene="plains"),
 S("Decía que jugar para su país era un honor, y que no tenía que cobrar por eso.",
   "He said playing for his country was an honor, and he shouldn't be paid for it.",
   MOSCOW, [MBAPPE(0.5, "flex", "happy")], ("UN HONOR", "AN HONOR"), meter=100),
]

SANGRE = [
 S("Cristiano Ronaldo no tiene ni un tatuaje. Y la razón te va a sorprender.",
   "Cristiano Ronaldo doesn't have a single tattoo. And the reason will surprise you.",
   TATTOO, [CR7(0.5, "shrug", "smug", t="rma")], ("CERO TATUAJES", "ZERO TATTOOS"), scene="plains", fx=["flash"], meter=100),
 S("Casi todos los futbolistas tienen los brazos llenos de tinta. Él no.",
   "Almost every footballer has arms full of ink. Not him.",
   GYM, [J("rma", "4", 0.3, "flex", "smug"), CR7(0.7, "stand", "normal", t="rma", facing="left")], ("ÉL NO", "NOT HIM"), scene="pitch"),
 S("Él mismo explicó que no se tatúa porque dona sangre varias veces por año.",
   "He himself explained he doesn't get tattoos because he donates blood several times a year.",
   CLINIC, [CR7(0.5, "sit", "happy", t="rma")], ("DONA SANGRE", "HE DONATES BLOOD"), scene="plains"),
 S("Y después de hacerte un tatuaje, en muchos países tenés que esperar meses para poder donar.",
   "And after getting a tattoo, in many countries you have to wait months before you can donate.",
   TATTOO, [CR7(0.5, "point", "normal", t="rma")], ("HAY QUE ESPERAR", "YOU MUST WAIT"), scene="plains"),
 S("También se anotó como donante de médula ósea y pagó operaciones de chicos enfermos que necesitaban ayuda.",
   "He also signed up as a bone marrow donor and paid for surgeries for sick kids who needed help.",
   CLINIC, [CR7(0.5, "wave", "happy", t="rma")], ("MÉDULA ÓSEA", "BONE MARROW"), scene="plains"),
 S("Así que la próxima vez que veas a CR7 sin tatuajes, ya sabés por qué.",
   "So next time you see CR7 with no tattoos, now you know why.",
   M.NIGHT, [CR7(0.5, "flex", "smug")], ("YA SABÉS POR QUÉ", "NOW YOU KNOW"), meter=100),
]

M.TEAMS.setdefault("ath", ("#EE2523", {"stripe": "#FFFFFF", "shorts": "#141414", "numcol": "#141414"}))

M10 = lambda x=0.5, do="stand", face="normal", **k: {**J("bar", "10", x, do, face, **k), "id": "messi"}
ROJA_BARSA = [
 S("Messi jugó setecientos cincuenta partidos en el Barcelona sin ver una sola roja.",
   "Messi played seven hundred and fifty games for Barcelona without a single red card.",
   CAMPNOU, [M10(0.5, "flex", "smug")], ("750 PARTIDOS SIN ROJA", "750 GAMES, NO RED"), fx=["flash"], meter=100),
 S("Le pegaban, lo agarraban, lo pateaban en todas las canchas. Y él nunca se iba expulsado.",
   "He got kicked, grabbed and hacked on every pitch. And he never got sent off.",
   CAMPNOU, [M10(0.35, "run", "happy", prop="ball"), J("rma", "4", 0.65, "fall", "shock", facing="left")], ("NUNCA", "NEVER"),
   fx=["shake"]),
 S("Hasta enero de 2021. Final de la Supercopa de España, contra el Athletic de Bilbao, en Sevilla.",
   "Until January 2021. Spanish Super Cup final, against Athletic Bilbao, in Seville.",
   SUPERCOPA, [M10(0.5, "stand", "angry")], ("SUPERCOPA 2021", "SUPER CUP 2021"), clock="120:00"),
 S("En el último minuto del alargue, perdiendo, le dio un manotazo a un rival que lo frenaba.",
   "In the last minute of extra time, losing, he swiped at an opponent who was blocking him.",
   SUPERCOPA, [M10(0.35, "point", "angry"), J("ath", "", 0.65, "fall", "shock", facing="left")], ("¡MANOTAZO!", "SWIPE!"),
   fx=["shake"]),
 S("El árbitro miró el VAR... y le sacó la primera roja de su carrera en el Barcelona.",
   "The referee checked VAR... and showed him the first red card of his Barcelona career.",
   SUPERCOPA, [{**J("ref", "", 0.35, "hold", "angry", prop="red"), "id": "ref"}, M10(0.7, "facepalm", "sad", facing="left")],
   ("PRIMERA ROJA", "FIRST RED"), fx=["flash"], pop_color="#FF3B30"),
 S("Ese mismo año se fue del club, llorando, sin haber vuelto a ver otra roja con esa camiseta.",
   "That same year he left the club, in tears, without ever seeing another red in that shirt.",
   CAMPNOU, [M10(0.5, "sit", "sad")], ("SOLO UNA", "JUST ONE"), meter=100),
]


SHORTS = [
 ("2026-12-20-a-mbappe-dono", DONO, 2,
  ("Mbappé ganó el Mundial y donó todo lo que cobró", "Mbappé Won the World Cup and Gave Away His Pay"),
  ("DONÓ TODO", "HE GAVE IT ALL"),
  ("Rusia 2018: campeón a los 19 y el premio entero a una fundación para chicos enfermos.",
   "Russia 2018: world champion at 19, and his whole bonus to a charity for sick kids."),
  ["#mbappe", "#mundial2018", "#francia", "#donacion", "#solidaridad", "#futbol", "#curiosidades", "#datoscuriosos", "#historiadelfutbol", "#realmadrid", "#psg", "#futboloculto", "#shorts"],
  ["#mbappe", "#worldcup2018", "#france", "#charity", "#kindness", "#football", "#soccer", "#facts", "#footballhistory", "#realmadrid", "#psg", "#footballuncovered", "#shorts"],
  ["mbappe dono", "mbappe donacion mundial", "mbappe 2018", "mbappe premios caridad", "mbappe premiers de cordee", "mbappe francia campeon", "mbappe 19 años", "curiosidades de mbappe", "historia de mbappe", "mbappe solidario"],
  ["mbappe donated", "mbappe world cup bonus charity", "mbappe 2018", "mbappe charity", "mbappe premiers de cordee", "mbappe world champion", "mbappe age 19", "mbappe facts", "mbappe story", "mbappe kindness"]),
 ("2026-12-20-b-cristiano-tatuajes", SANGRE, 2,
  ("Por qué Cristiano Ronaldo no tiene ni un tatuaje", "Why Cristiano Ronaldo Has Zero Tattoos"),
  ("CERO TATUAJES", "ZERO TATTOOS"),
  ("Casi todos los futbolistas están tatuados. CR7 no, y la razón es donar sangre.",
   "Almost every footballer is inked. Not CR7, and the reason is giving blood."),
  ["#cristiano", "#cristianoronaldo", "#cr7", "#tatuajes", "#donarsangre", "#futbol", "#curiosidades", "#datoscuriosos", "#historiadelfutbol", "#realmadrid", "#portugal", "#futboloculto", "#shorts"],
  ["#ronaldo", "#cristianoronaldo", "#cr7", "#tattoos", "#blooddonation", "#football", "#soccer", "#facts", "#funfacts", "#realmadrid", "#portugal", "#footballuncovered", "#shorts"],
  ["cristiano tatuajes", "por que cristiano no tiene tatuajes", "cristiano dona sangre", "cr7 sin tatuajes", "cristiano medula osea", "cristiano solidario", "curiosidades de cristiano", "datos de cristiano ronaldo", "historia de cristiano", "cristiano ronaldo"],
  ["ronaldo tattoos", "why ronaldo has no tattoos", "ronaldo donates blood", "cr7 no tattoos", "ronaldo bone marrow", "ronaldo charity", "ronaldo facts", "cristiano ronaldo facts", "ronaldo story", "cristiano ronaldo"]),
 ("2026-12-21-a-messi-roja-barsa", ROJA_BARSA, 2,
  ("La única roja de Messi en el Barcelona", "Messi's Only Red Card at Barcelona"),
  ("750 PARTIDOS Y UNA ROJA", "750 GAMES, ONE RED"),
  ("Supercopa 2021 contra el Athletic: el manotazo, el VAR y la única expulsión de Messi con el Barça.",
   "2021 Super Cup vs Athletic: the swipe, VAR and Messi's only sending-off for Barça."),
  ["#messi", "#barcelona", "#barça", "#tarjetaroja", "#supercopa", "#athletic", "#futbol", "#polemica", "#curiosidades", "#datoscuriosos", "#leomessi", "#futboloculto", "#shorts"],
  ["#messi", "#barcelona", "#barca", "#redcard", "#supercup", "#athletic", "#football", "#soccer", "#controversy", "#facts", "#leomessi", "#footballuncovered", "#shorts"],
  ["messi roja barcelona", "primera roja de messi", "messi expulsado supercopa", "messi athletic 2021", "messi villalibre", "messi 750 partidos", "polemica messi", "curiosidades de messi", "messi barcelona", "historia de messi"],
  ["messi red card barcelona", "messi first red card", "messi sent off super cup", "messi athletic 2021", "messi villalibre", "messi 750 games", "messi controversy", "messi facts", "messi barcelona", "messi story"]),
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

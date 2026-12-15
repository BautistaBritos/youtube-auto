"""Fútbol Oculto / Football Uncovered: 5 Shorts de estrellas en tendencia (Messi, Ronaldo, Mbappé). Datos reales."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, REF, S, NIGHT, build, short  # noqa: E402

M.TEAMS.update({
    "por": ("#C8102E", {"shorts": "#1E6B3A", "numcol": "#FFD400"}),
    "mun": ("#DA291C", {"shorts": "#FFFFFF", "numcol": "#FFFFFF"}),
    "spo": ("#00A651", {"stripe": "#FFFFFF", "shorts": "#141414"}),
    "bar": ("#A50044", {"stripe": "#004D98", "shorts": "#004D98", "numcol": "#FFD400"}),
    "hun": ("#FFFFFF", {"shorts": "#1E8C3A", "numcol": "#C8102E"}),
    "esp": ("#C60B1E", {"shorts": "#1A237E", "numcol": "#FFD400"}),
})
ROOT = Path(__file__).resolve().parents[1] / "pruebas"

CLUB = "small Spanish tennis club restaurant terrace in Barcelona in the year 2000, tables with white tablecloths, sunny"
NAPKIN = "close up of a white paper napkin with handwriting on a restaurant table, a pen next to it, warm light"
ROSARIO = "quiet street in Rosario Argentina with low houses and a small dirt football field, afternoon"
CAMPNOU = "huge football stadium in Barcelona at night, floodlights, crowd in blue and red"
AUCTION = M.AUCTION
MADRID = "Spanish football federation office with a big desk, flags and trophies, 2004"
BAIRES = "small football stadium in Buenos Aires at night, floodlights, crowd in light blue and white"
BUDAPEST = "old football stadium in Budapest at dusk, floodlights, crowd in the stands"
LOCKER = "football locker room with wooden benches and hanging shirts, dim light"
LISBON = "new football stadium in Lisbon in 2003, green seats, sunny day, green pitch"
PLANE = "inside a private airplane cabin with leather seats, window showing clouds"
OLDTRAFFORD = "big English football stadium with red seats, cloudy day, crowd, green pitch"
LUSAIL = "giant modern golden football stadium in Qatar at night, floodlights, crowd"
MOSCOW = "big football stadium in Moscow in 2018 under heavy rain, floodlights, crowd"

MESSI = lambda x=0.5, do="stand", face="normal", i="messi", **k: {**J("arg", "10", x, do, face, **k), "id": i}
MESSI_BAR = lambda x=0.5, do="stand", face="normal", **k: {**J("bar", "30", x, do, face, **k), "id": "messi"}
KID = lambda x=0.5, do="stand", face="normal", **k: {**J("bar", "", x, do, face, **k), "id": "messi", "size": 0.8}
CR7 = lambda x=0.5, do="stand", face="normal", t="por", n="7", **k: {**J(t, n, x, do, face, **k), "id": "cr7"}
MBAPPE = lambda x=0.5, do="stand", face="normal", **k: {**J("fra", "10", x, do, face, **k), "id": "mbappe"}

SERVILLETA = [
 S("Messi firmó su primer contrato con el Barcelona... en una servilleta.",
   "Messi signed his first contract with Barcelona... on a napkin.",
   NAPKIN, [KID(0.5, "hold", "happy")], ("¿EN UNA SERVILLETA?", "ON A NAPKIN?"), scene="plains", fx=["flash"], meter=100),
 S("Tenía trece años, era bajito y necesitaba un tratamiento de hormonas de crecimiento muy caro.",
   "He was thirteen, very small, and needed an expensive growth hormone treatment.",
   ROSARIO, [KID(0.5, "think", "sad")], ("13 AÑOS", "AGE 13"), scene="plains"),
 S("Varios clubes dudaban. Y el Barcelona tardaba en decidir.",
   "Several clubs hesitated. And Barcelona was taking too long to decide.",
   CLUB, [KID(0.35, "shrug", "sad"), MAN("#37474F", 0.7, "think", facing="left", i="rexach")], ("NADIE SE DECIDÍA", "NOBODY DECIDED"), scene="plains"),
 S("En diciembre del 2000, en el bar de un club de tenis, los representantes le pusieron un ultimátum al director deportivo, Charly Rexach.",
   "In December 2000, at a tennis club bar, his agents gave Barça's sporting director, Charly Rexach, an ultimatum.",
   CLUB, [MAN("#5D4037", 0.3, "point", "angry", i="agente"), MAN("#37474F", 0.7, "scared", "shock", facing="left", i="rexach")],
   ("ULTIMÁTUM", "ULTIMATUM"), scene="plains", fx=["shake"]),
 S("Rexach agarró lo que tenía a mano, una servilleta de papel, y escribió el compromiso ahí mismo.",
   "Rexach grabbed what was at hand, a paper napkin, and wrote the commitment right there.",
   NAPKIN, [MAN("#37474F", 0.5, "hold", "happy", i="rexach")], ("¡FIRMADO!", "SIGNED!"), scene="plains", fx=["flash"]),
 S("El Barça se hizo cargo del tratamiento. Y ese chico bajito terminó ganando ocho Balones de Oro.",
   "Barça paid for the treatment. And that small kid went on to win eight Ballon d'Or awards.",
   CAMPNOU, [MESSI_BAR(0.5, "hold", "happy", prop="trophy")], ("8 BALONES DE ORO", "8 BALLON D'ORS")),
 S("¿Y la servilleta? En 2024 se subastó por casi un millón de dólares.",
   "And the napkin? In 2024 it sold at auction for almost a million dollars.",
   AUCTION, [MAN("#212121", 0.5, "point", "shock", i="subasta")], ("CASI 1 MILLÓN", "ALMOST $1 MILLION"), scene="plains", fx=["flash"]),
]

ESPANA = [
 S("Messi pudo haber jugado para España. Y casi pasa.",
   "Messi could have played for Spain. And it almost happened.",
   CAMPNOU, [{**J("esp", "10", 0.35, "think", "normal"), "id": "messi"}, MESSI(0.7, "think", facing="left", i="messi2")],
   ("¿MESSI ESPAÑOL?", "MESSI FOR SPAIN?"), fx=["flash"], meter=100),
 S("Vivía en Barcelona desde los trece años y tenía la nacionalidad española.",
   "He had lived in Barcelona since he was thirteen and had Spanish citizenship.",
   CAMPNOU, [MESSI_BAR(0.5, "shrug", "normal")], ("TENÍA PASAPORTE ESPAÑOL", "SPANISH PASSPORT")),
 S("En 2004, la federación española empezó a moverse para llevarlo a sus selecciones juveniles.",
   "In 2004, Spain's federation started moving to bring him into its youth teams.",
   MADRID, [MAN("#C60B1E", 0.45, "point", "smug", i="fed")], ("ESPAÑA LO QUERÍA", "SPAIN WANTED HIM"), scene="plains"),
 S("En Argentina se enteraron y entraron en pánico.",
   "Argentina found out and panicked.",
   BAIRES, [MAN("#75AADB", 0.45, "scared", "shock", i="afa")], ("¡PÁNICO!", "PANIC!"), scene="plains", fx=["shake"]),
 S("Así que armaron a las apuradas un amistoso juvenil contra Paraguay en Buenos Aires, solo para que se pusiera la celeste y blanca.",
   "So they quickly set up a youth friendly against Paraguay in Buenos Aires, just to get him in the sky blue and white.",
   BAIRES, [MESSI(0.5, "cheer", "happy")], ("AMISTOSO EXPRESS", "RUSHED FRIENDLY")),
 S("Messi eligió Argentina. Perdió tres finales seguidas... y después ganó la Copa América y el Mundial.",
   "Messi chose Argentina. He lost three finals in a row... then won the Copa América and the World Cup.",
   M.NIGHT, [MESSI(0.5, "hold", "happy", prop="trophy")], ("ELIGIÓ ARGENTINA", "HE CHOSE ARGENTINA"), fx=["flash"]),
 S("Pensalo: si decía que sí, España tenía a Messi y a Xavi e Iniesta juntos en la selección. ¿Quién los paraba?",
   "Think about it: if he said yes, Spain would have had Messi with Xavi and Iniesta. Who could stop them?",
   CAMPNOU, [{**J("esp", "10", 0.5, "flex", "smug"), "id": "messi"}], ("¿QUIÉN LOS PARABA?", "WHO STOPS THAT?"), meter=95),
]

ROJA = [
 S("El debut de Messi con la selección argentina duró... menos de un minuto.",
   "Messi's debut for Argentina lasted... less than a minute.",
   BUDAPEST, [MESSI(0.5, "run", "happy", to=0.6)], ("MENOS DE 1 MINUTO", "UNDER 1 MINUTE"), fx=["flash"], meter=100),
 S("Agosto de 2005, amistoso contra Hungría en Budapest. Tenía dieciocho años y entró en el segundo tiempo.",
   "August 2005, a friendly against Hungary in Budapest. He was eighteen and came on in the second half.",
   BUDAPEST, [MESSI(0.5, "wave", "happy")], ("HUNGRÍA 2005", "HUNGARY 2005"), clock="63:00"),
 S("Agarró la pelota, un defensor lo agarró de la camiseta, y Messi sacudió el brazo para soltarse.",
   "He got the ball, a defender grabbed his shirt, and Messi swung his arm to break free.",
   BUDAPEST, [MESSI(0.35, "run", "angry", prop="ball"), J("hun", "5", 0.65, "scared", "shock", facing="left")], ("¡LO AGARRARON!", "GRABBED!"),
   fx=["shake"]),
 S("El árbitro dijo que fue un codazo... y le mostró la roja directa.",
   "The referee called it an elbow... and showed him a straight red card.",
   BUDAPEST, [REF(0.35, "hold", "angry", prop="red"), MESSI(0.7, "scared", "shock", facing="left")], ("ROJA DIRECTA", "STRAIGHT RED"),
   fx=["flash"], pop_color="#FF3B30"),
 S("Según contaron sus compañeros, Messi se fue llorando al vestuario.",
   "According to his teammates, Messi went to the locker room in tears.",
   LOCKER, [MESSI(0.5, "sit", "sad")], ("LLORANDO", "IN TEARS"), scene="plains"),
 S("Ese chico que se fue expulsado en su debut terminó siendo el jugador con más partidos en la historia de Argentina.",
   "The kid sent off on his debut ended up as the most capped player in Argentina's history.",
   M.NIGHT, [MESSI(0.5, "hold", "happy", prop="trophy")], ("EL QUE MÁS JUGÓ", "MOST CAPPED"), meter=100),
]

CR7_UNITED = [
 S("Cristiano llegó al Manchester United por humillar a sus defensores en un amistoso.",
   "Cristiano joined Manchester United because he humiliated their defenders in a friendly.",
   LISBON, [CR7(0.5, "flex", "smug", t="spo", n="28")], ("POR HUMILLARLOS", "HE HUMILIATED THEM"), scene="pitch", fx=["flash"], meter=100),
 S("Agosto de 2003, Lisboa. El Sporting inauguraba su estadio nuevo, contra el Manchester United.",
   "August 2003, Lisbon. Sporting was opening its new stadium, against Manchester United.",
   LISBON, [CR7(0.3, "stand", "normal", t="spo", n="28"), J("mun", "6", 0.7, "stand", facing="left")], ("LISBOA 2003", "LISBON 2003"), scene="pitch"),
 S("Un chico de dieciocho años, Cristiano Ronaldo, se cansó de gambetear a los defensores ingleses.",
   "An eighteen year old, Cristiano Ronaldo, kept dribbling past the English defenders.",
   LISBON, [CR7(0.3, "run", "happy", t="spo", n="28", to=0.75), J("mun", "6", 0.6, "fall", "shock", facing="left")],
   ("GAMBETA TRAS GAMBETA", "SKILL AFTER SKILL"), scene="pitch", fx=["shake"]),
 S("Según contaron después, en el vestuario y en el avión de vuelta los jugadores del United le insistían a Ferguson: hay que traerlo.",
   "As they later told it, in the locker room and on the flight home United's players kept telling Ferguson: sign him.",
   PLANE, [MAN("#212121", 0.35, "think", i="ferguson"), J("mun", "5", 0.7, "point", "shock", facing="left")], ("¡FICHALO!", "SIGN HIM!"), scene="plains"),
 S("A los pocos días, Cristiano ya era jugador del Manchester United.",
   "A few days later, Cristiano was a Manchester United player.",
   OLDTRAFFORD, [CR7(0.5, "cheer", "happy", t="mun", n="7")], ("FICHADO", "SIGNED"), scene="pitch", fx=["flash"]),
 S("Él pidió el número veintiocho, como en el Sporting. Ferguson le dio el siete, el de las leyendas del club.",
   "He asked for number twenty-eight, like at Sporting. Ferguson gave him the seven, the club's legends' number.",
   OLDTRAFFORD, [CR7(0.5, "hold", "shock", t="mun", n="7")], ("EL 7", "THE 7"), scene="pitch"),
 S("Y así nació CR7.",
   "And that's how CR7 was born.",
   M.NIGHT, [CR7(0.5, "flex", "smug")], ("NACIÓ CR7", "CR7 WAS BORN"), fx=["flash"], meter=100),
]

MBAPPE_FINAL = [
 S("Mbappé hizo tres goles en una final del Mundial... y perdió.",
   "Mbappé scored three goals in a World Cup final... and lost.",
   LUSAIL, [MBAPPE(0.5, "facepalm", "sad")], ("3 GOLES Y PERDIÓ", "3 GOALS AND LOST"), fx=["flash"], meter=100),
 S("Qatar 2022. Argentina le ganaba dos a cero a Francia. Parecía terminado.",
   "Qatar 2022. Argentina led France two to zero. It looked over.",
   LUSAIL, [MESSI(0.35, "cheer", "happy"), MBAPPE(0.7, "facepalm", "sad", facing="left")], ("ARG 2 - 0 FRA", "ARG 2 - 0 FRA")),
 S("Y en menos de dos minutos, Mbappé hizo dos goles. Dos a dos.",
   "Then, in less than two minutes, Mbappé scored twice. Two all.",
   LUSAIL, [MBAPPE(0.5, "jump", "happy")], ("2 - 2", "2 - 2"), fx=["shake", "flash"]),
 S("En el alargue, Messi puso el tres a dos. Y Mbappé, de penal, otra vez: tres a tres.",
   "In extra time, Messi made it three to two. And Mbappé, from the spot, again: three all.",
   LUSAIL, [MESSI(0.3, "point", "happy"), MBAPPE(0.7, "point", "angry", facing="left")], ("3 - 3", "3 - 3"), fx=["flash"]),
 S("Fue el primer hat-trick en una final del Mundial desde Geoff Hurst en 1966.",
   "It was the first hat-trick in a World Cup final since Geoff Hurst in 1966.",
   M.WEMBLEY, [MBAPPE(0.5, "flex", "smug")], ("COMO EN 1966", "LIKE IN 1966"), scene="pitch"),
 S("Pero en los penales ganó Argentina. Y Mbappé se llevó el Botín de Oro... sin la copa.",
   "But Argentina won on penalties. And Mbappé took the Golden Boot... without the trophy.",
   LUSAIL, [MESSI(0.3, "hold", "happy", prop="trophy"), MBAPPE(0.7, "sit", "sad", facing="left")], ("SIN LA COPA", "NO TROPHY"),
   pop_color="#FF3B30"),
 S("Y un dato: cuatro años antes, con diecinueve, ya había hecho un gol en otra final. El único adolescente en lograrlo además de Pelé.",
   "And a fact: four years earlier, at nineteen, he had already scored in another final. The only teenager to do it besides Pelé.",
   MOSCOW, [MBAPPE(0.5, "hold", "happy", prop="trophy")], ("COMO PELÉ", "LIKE PELÉ"), meter=100),
]

SHORTS = [
 ("2026-12-16-c-messi-servilleta", SERVILLETA, 2,
  ("Messi firmó con el Barcelona en una servilleta", "Messi Signed With Barcelona on a Napkin"),
  ("FIRMÓ EN UNA SERVILLETA", "SIGNED ON A NAPKIN"),
  ("Tenía 13 años, necesitaba un tratamiento carísimo y nadie se decidía. Hasta que apareció una servilleta.",
   "He was 13, needed an expensive treatment and nobody would commit. Until a napkin showed up."),
  ["#messi", "#leomessi", "#barcelona", "#barça", "#servilleta", "#futbol", "#historiadelfutbol", "#curiosidades", "#datoscuriosos", "#balondeoro", "#argentina", "#futboloculto", "#shorts"],
  ["#messi", "#leomessi", "#barcelona", "#barca", "#napkin", "#football", "#soccer", "#footballhistory", "#facts", "#ballondor", "#argentina", "#footballuncovered", "#shorts"],
  ["messi servilleta", "contrato de messi", "messi barcelona", "messi 13 años", "charly rexach", "messi hormona de crecimiento", "historia de messi", "messi balon de oro", "curiosidades de messi", "datos de messi"],
  ["messi napkin", "messi contract", "messi barcelona", "messi age 13", "charly rexach", "messi growth hormone", "messi story", "messi ballon dor", "messi facts", "messi fun facts"]),
 ("2026-12-17-a-messi-espana", ESPANA, 2,
  ("Messi pudo jugar para España (y casi pasa)", "Messi Almost Played for Spain"),
  ("¿MESSI PARA ESPAÑA?", "MESSI FOR SPAIN?"),
  ("España lo quería, Argentina entró en pánico y armó un amistoso de urgencia. La historia real.",
   "Spain wanted him, Argentina panicked and set up an emergency friendly. The true story."),
  ["#messi", "#argentina", "#españa", "#seleccion", "#polemica", "#futbol", "#mundial", "#copaamerica", "#curiosidades", "#datoscuriosos", "#historiadelfutbol", "#futboloculto", "#shorts"],
  ["#messi", "#argentina", "#spain", "#nationalteam", "#controversy", "#football", "#soccer", "#worldcup", "#facts", "#funfacts", "#footballhistory", "#footballuncovered", "#shorts"],
  ["messi españa", "messi pudo jugar para españa", "messi seleccion española", "messi nacionalidad", "messi argentina", "messi paraguay sub 20", "polemica messi", "messi mundial", "curiosidades de messi", "historia de messi"],
  ["messi spain", "messi could have played for spain", "messi spanish national team", "messi citizenship", "messi argentina", "messi paraguay u20", "messi controversy", "messi world cup", "messi facts", "messi story"]),
 ("2026-12-17-b-messi-roja", ROJA, 2,
  ("El debut de Messi con Argentina duró menos de 1 minuto", "Messi's Argentina Debut Lasted Under 1 Minute"),
  ("EXPULSADO EN SU DEBUT", "SENT OFF ON DEBUT"),
  ("Hungría 2005: entró, lo agarraron de la camiseta y vio la roja. Y lloró en el vestuario.",
   "Hungary 2005: he came on, got grabbed by the shirt and saw red. And he cried in the locker room."),
  ["#messi", "#argentina", "#tarjetaroja", "#debut", "#hungria", "#futbol", "#polemica", "#curiosidades", "#datoscuriosos", "#historiadelfutbol", "#seleccionargentina", "#futboloculto", "#shorts"],
  ["#messi", "#argentina", "#redcard", "#debut", "#hungary", "#football", "#soccer", "#controversy", "#facts", "#funfacts", "#footballhistory", "#footballuncovered", "#shorts"],
  ["debut de messi", "messi expulsado", "messi roja hungria", "messi 2005", "messi primer partido seleccion", "messi lloro", "polemica messi", "curiosidades de messi", "messi argentina", "historia de messi"],
  ["messi debut", "messi red card", "messi sent off hungary", "messi 2005", "messi first argentina game", "messi cried", "messi controversy", "messi facts", "messi argentina", "messi story"]),
 ("2026-12-17-c-cristiano-united", CR7_UNITED, 2,
  ("Cristiano llegó al United por humillar a sus defensores", "Ronaldo Joined United by Humiliating Their Defenders"),
  ("LOS HUMILLÓ Y LO FICHARON", "HE TORCHED THEM, THEY SIGNED HIM"),
  ("Lisboa 2003: un chico de 18 años destrozó al Manchester United en un amistoso. Días después era su jugador.",
   "Lisbon 2003: an 18 year old destroyed Manchester United in a friendly. Days later he was their player."),
  ["#cristiano", "#cristianoronaldo", "#cr7", "#manchesterunited", "#sporting", "#ferguson", "#futbol", "#curiosidades", "#datoscuriosos", "#historiadelfutbol", "#portugal", "#futboloculto", "#shorts"],
  ["#ronaldo", "#cristianoronaldo", "#cr7", "#manchesterunited", "#sporting", "#ferguson", "#football", "#soccer", "#facts", "#funfacts", "#footballhistory", "#footballuncovered", "#shorts"],
  ["cristiano manchester united", "cristiano sporting 2003", "como llego cristiano al united", "cristiano ferguson", "cristiano numero 7", "cr7 origen", "cristiano 18 años", "curiosidades de cristiano", "historia de cristiano ronaldo", "cristiano ronaldo"],
  ["ronaldo manchester united", "ronaldo sporting 2003", "how ronaldo joined united", "ronaldo ferguson", "ronaldo number 7", "cr7 origin", "ronaldo age 18", "ronaldo facts", "cristiano ronaldo story", "cristiano ronaldo"]),
 ("2026-12-18-a-mbappe-final", MBAPPE_FINAL, 2,
  ("Mbappé hizo 3 goles en la final del Mundial y perdió", "Mbappé Scored a Hat-Trick in the Final and Lost"),
  ("3 GOLES Y PERDIÓ", "HAT-TRICK AND LOST"),
  ("Qatar 2022: el hat-trick de Mbappé, el gol de Messi y los penales. La final más loca de la historia.",
   "Qatar 2022: Mbappé's hat-trick, Messi's goal and the penalties. The craziest final ever."),
  ["#mbappe", "#messi", "#qatar2022", "#mundial", "#final", "#argentina", "#francia", "#futbol", "#curiosidades", "#datoscuriosos", "#historiadelfutbol", "#futboloculto", "#shorts"],
  ["#mbappe", "#messi", "#qatar2022", "#worldcup", "#final", "#argentina", "#france", "#football", "#soccer", "#facts", "#footballhistory", "#footballuncovered", "#shorts"],
  ["mbappe hat trick final", "final qatar 2022", "argentina francia final", "mbappe messi", "mbappe 3 goles", "geoff hurst", "mbappe pele", "mundial 2022", "curiosidades del mundial", "mbappe real madrid"],
  ["mbappe hat trick final", "qatar 2022 final", "argentina france final", "mbappe messi", "mbappe three goals", "geoff hurst", "mbappe pele", "world cup 2022", "world cup facts", "mbappe real madrid"]),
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

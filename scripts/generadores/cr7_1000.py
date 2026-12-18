"""Fútbol Oculto / Football Uncovered: Cristiano a 9 goles de los 1000 (largo + 3 Shorts). Datos reales (dic. 2026: 991 goles)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build, short  # noqa: E402
from futbol_estrellas import CR7, KID, ROOT  # noqa: E402
import futbol_estrellas2  # noqa: E402,F401  (equipos rma/psg)

M.TEAMS.update({
    "juv": ("#FFFFFF", {"stripe": "#141414", "shorts": "#141414", "numcol": "#141414"}),
    "ans": ("#FFD200", {"shorts": "#1C3F94", "numcol": "#1C3F94"}),
    "and": ("#1E88E5", {"stripe": "#FFFFFF", "shorts": "#FFFFFF"}),
    "irl": ("#169B62", {"shorts": "#FFFFFF", "numcol": "#FFFFFF"}),
})

NIGHT = M.NIGHT
MADEIRA = "small village on Madeira island with colorful houses on a green hill above the ocean, sunny day"
STREET = "narrow street in a poor neighborhood of Funchal, Madeira, kids playing football, afternoon"
LISBON = "new football stadium in Lisbon in 2002, green seats, night, floodlights, green pitch"
OT = "big English football stadium with red seats, rainy night, floodlights, crowd, green pitch"
MOSCOW = "big football stadium in Moscow in 2008 under heavy rain at night, floodlights, crowd"
BERNABEU = "huge white football stadium in Madrid at night full of fans, floodlights"
TURIN = "modern football stadium in Turin at night, black and white crowd, floodlights"
PARIS16 = "big football stadium in Paris at night in 2016, crowd in red and green, fireworks smoke"
DUBLIN = "football stadium in Portugal at night, red and green crowd, rain, floodlights"
RIYADH = "modern football stadium in Riyadh at night, yellow and blue crowd, palm trees outside, floodlights"
TROPHIES = "dark trophy room with five golden balls on pedestals under spotlights"
COUNTER = "giant digital scoreboard in a stadium at night showing the number 991 in glowing yellow digits"
DALLAS = "huge modern football stadium in Dallas at night in 2026, floodlights, crowd in red and green"

RONALDO = lambda x=0.5, do="stand", face="normal", t="por", n="7", **k: CR7(x, do, face, t=t, n=n, **k)
YOUNG = lambda x=0.5, do="stand", face="normal", **k: {**J("and", "", x, do, face, **k), "id": "cr7", "size": 0.8}

HOOK = [
 S("Cristiano Ronaldo tiene novecientos noventa y un goles oficiales. Le faltan nueve para algo que ningún jugador logró jamás: mil.",
   "Cristiano Ronaldo has nine hundred and ninety-one official goals. He's nine away from something no player has ever done: a thousand.",
   COUNTER, [RONALDO(0.5, "flex", "smug", t="ans")], ("991 GOLES", "991 GOALS"), cam="zoom_in", fx=["flash"], meter=100),
 S("Pero el camino hasta acá tiene cosas que casi nadie cuenta: un corazón que casi lo deja afuera, un amistoso que le cambió la vida y un gol de chilena que aplaudió el estadio rival.",
   "But the road here has things almost nobody tells: a heart that almost ended it, a friendly that changed his life and a bicycle kick the rival stadium applauded.",
   NIGHT, [RONALDO(0.5, "point", "happy")], ("LO QUE NADIE CUENTA", "WHAT NOBODY TELLS")),
 S("Y quedate hasta el final, porque hay una polémica enorme: hay gente que dice que los mil goles ya los hicieron otros antes.",
   "And stay until the end, because there's a huge controversy: some say others already scored a thousand before him.",
   NIGHT, [RONALDO(0.5, "think", "normal")], ("¿YA LO HICIERON?", "ALREADY DONE?"), pop_color="#FF3B30"),
]
INFANCIA = [
 S("Nació en 1985 en Madeira, una isla portuguesa en medio del océano Atlántico. Su familia era muy humilde.",
   "He was born in 1985 on Madeira, a Portuguese island in the middle of the Atlantic. His family was very poor.",
   MADEIRA, [YOUNG(0.5, "wave", "happy")], ("MADEIRA, 1985", "MADEIRA, 1985"), scene="plains"),
 S("¿Y por qué se llama Ronaldo? Por Ronald Reagan, el actor que después fue presidente de Estados Unidos. Era el favorito de su papá.",
   "And why is he called Ronaldo? After Ronald Reagan, the actor who later became US president. He was his dad's favorite.",
   MADEIRA, [YOUNG(0.5, "shrug", "shock")], ("POR RONALD REAGAN", "AFTER RONALD REAGAN"), scene="plains", fx=["flash"]),
 S("Jugaba en la calle todo el día. Era flaquito, rapidísimo, y cuando perdía o no le pasaban la pelota, lloraba. Lo apodaban llorón.",
   "He played in the street all day. He was skinny, super fast, and when he lost or didn't get the ball, he cried. They called him crybaby.",
   STREET, [YOUNG(0.5, "facepalm", "sad", prop="ball")], ("EL LLORÓN", "THE CRYBABY"), scene="plains"),
 S("A los doce años se fue solo a Lisboa, a las inferiores del Sporting. Lejos de su familia, extrañaba tanto que llamaba llorando.",
   "At twelve he moved alone to Lisbon, to Sporting's academy. Far from his family, he missed them so much he called home crying.",
   LISBON, [{**J("spo", "", 0.5, "sit", "sad"), "id": "cr7", "size": 0.85}], ("SOLO, A LOS 12", "ALONE, AT 12"), scene="pitch"),
 S("Y a los quince le encontraron un problema en el corazón: le latía demasiado rápido. Lo operaron con láser, y en pocos días volvió a entrenar.",
   "And at fifteen doctors found a heart problem: it beat too fast. He had laser surgery, and in a few days he was training again.",
   LISBON, [{**J("spo", "", 0.5, "run", "happy", to=0.7), "id": "cr7"}], ("EL CORAZÓN", "THE HEART"), scene="pitch", meter=80),
]
SPORTING = [
 S("Octubre de 2002. Con diecisiete años, hace sus dos primeros goles oficiales, contra el Moreirense. Uno de ellos, gambeteando a medio equipo.",
   "October 2002. At seventeen, he scores his first two official goals, against Moreirense. One of them after dribbling past half the team.",
   LISBON, [RONALDO(0.5, "jump", "happy", t="spo", n="28")], ("GOLES 1 Y 2", "GOALS 1 AND 2"), scene="pitch", fx=["flash"]),
 S("Agosto de 2003. El Sporting inaugura su estadio con un amistoso contra el Manchester United. Y Cristiano los destroza.",
   "August 2003. Sporting opens its stadium with a friendly against Manchester United. And Cristiano tears them apart.",
   LISBON, [RONALDO(0.3, "run", "happy", t="spo", n="28", to=0.7), J("mun", "6", 0.6, "fall", "shock", facing="left")],
   ("LOS DESTROZÓ", "TORE THEM APART"), scene="pitch", fx=["shake"]),
 S("Los jugadores del United le insistieron a Ferguson para que lo comprara. Pagaron unos doce millones de libras, una fortuna por un chico de dieciocho.",
   "United's players urged Ferguson to sign him. They paid around twelve million pounds, a fortune for an eighteen year old.",
   OT, [MAN("#212121", 0.35, "point", "happy", i="ferguson"), RONALDO(0.7, "hold", "shock", t="mun", facing="left")],
   ("12 MILLONES", "12 MILLION"), scene="pitch"),
 S("Él pidió el veintiocho. Ferguson le dio el siete, el de Best, Cantona y Beckham. Así nació CR7.",
   "He asked for twenty-eight. Ferguson gave him seven, the number of Best, Cantona and Beckham. That's how CR7 was born.",
   OT, [RONALDO(0.5, "flex", "smug", t="mun")], ("NACE CR7", "CR7 IS BORN"), scene="pitch", fx=["flash"]),
]
UNITED = [
 S("Al principio en Inglaterra se burlaban: decían que hacía demasiadas bicicletas y se tiraba mucho.",
   "At first in England they mocked him: they said he did too many step-overs and dived a lot.",
   OT, [RONALDO(0.5, "shrug", "sad", t="mun")], ("SE BURLABAN", "THEY MOCKED HIM"), scene="pitch"),
 S("Así que se metió al gimnasio. Ganó músculo, practicó tiros libres hasta de noche y se volvió una máquina.",
   "So he hit the gym. He built muscle, practiced free kicks until night and became a machine.",
   OT, [RONALDO(0.5, "flex", "angry", t="mun")], ("UNA MÁQUINA", "A MACHINE"), scene="pitch", time="night"),
 S("En la temporada 2007-2008 hizo cuarenta y dos goles. Ganó la Premier, la Champions en Moscú bajo la lluvia, y su primer Balón de Oro.",
   "In the 2007-08 season he scored forty-two goals. He won the Premier League, the Champions League in rainy Moscow, and his first Ballon d'Or.",
   MOSCOW, [RONALDO(0.5, "hold", "happy", t="mun", prop="trophy")], ("42 GOLES Y BALÓN DE ORO", "42 GOALS + BALLON D'OR"), fx=["flash"], meter=90),
 S("Y en 2009 el Real Madrid pagó por él ochenta millones de libras, el pase más caro del mundo en ese momento.",
   "And in 2009 Real Madrid paid eighty million pounds for him, the most expensive transfer in the world at the time.",
   BERNABEU, [RONALDO(0.5, "wave", "happy", t="rma", n="9")], ("EL MÁS CARO DEL MUNDO", "WORLD RECORD FEE")),
]
MIDCTA = S("¡Ey! Si te está gustando, suscribite a Fútbol Oculto y dale like: falta lo mejor, y la polémica de los mil.",
           "Hey! If you're enjoying this, subscribe and hit like: the best part is still coming, and the 1,000 goal controversy.",
           NIGHT, [RONALDO(0.3, "cheer", "happy")], cta=True)
MADRID = [
 S("En el Madrid pasó algo que no tiene sentido: hizo cuatrocientos cincuenta goles en cuatrocientos treinta y ocho partidos. Más de un gol por partido, durante nueve años.",
   "At Madrid something absurd happened: he scored four hundred and fifty goals in four hundred and thirty-eight games. More than a goal a game, for nine years.",
   BERNABEU, [RONALDO(0.5, "flex", "smug", t="rma")], ("450 GOLES EN 438", "450 IN 438 GAMES"), fx=["flash"], meter=100),
 S("Ganó cuatro Champions con el Madrid, y es el máximo goleador de la historia de la Champions, con ciento cuarenta goles.",
   "He won four Champions Leagues with Madrid, and he's the all-time top scorer in Champions League history, with one hundred and forty goals.",
   BERNABEU, [RONALDO(0.5, "hold", "happy", t="rma", prop="trophy")], ("140 EN CHAMPIONS", "140 UCL GOALS")),
 S("Y en 2018, en Turín, hizo un gol de chilena contra la Juventus. Y pasó algo rarísimo: los hinchas de la Juve, los rivales, lo aplaudieron de pie.",
   "And in 2018, in Turin, he scored a bicycle kick against Juventus. And something very rare happened: the Juve fans, the rivals, gave him a standing ovation.",
   TURIN, [RONALDO(0.5, "jump", "happy", t="rma")], ("¡LA CHILENA!", "THE BICYCLE KICK!"), fx=["flash", "shake"]),
 S("Ese mismo verano... se fue a jugar a la Juventus. El estadio que lo aplaudió terminó siendo su casa. Ahí hizo ciento un goles.",
   "That same summer... he joined Juventus. The stadium that applauded him became his home. He scored one hundred and one goals there.",
   TURIN, [RONALDO(0.5, "wave", "happy", t="juv")], ("101 EN LA JUVE", "101 AT JUVE")),
]
PORTUGAL = [
 S("Con Portugal le costó mucho más. Hasta que en 2016, en la final de la Euro contra Francia, en París, se lesionó a los veinticinco minutos y salió llorando.",
   "With Portugal it was much harder. Until 2016, in the Euro final against France, in Paris, he got injured after twenty-five minutes and left in tears.",
   PARIS16, [RONALDO(0.5, "sit", "sad")], ("SALIÓ LLORANDO", "LEFT IN TEARS"), meter=40),
 S("Y lo que hizo después se volvió leyenda: se paró al lado del técnico, en el borde de la cancha, a gritar y dirigir como un entrenador más. Portugal ganó uno a cero.",
   "And what he did next became legend: he stood next to the coach on the touchline, shouting and directing like another manager. Portugal won one to nil.",
   PARIS16, [MAN("#37474F", 0.3, "think", i="santos"), RONALDO(0.65, "point", "angry", facing="left")], ("DT POR UN RATO", "COACH FOR A NIGHT"),
   fx=["shake"]),
 S("En 2021 superó el récord de goles con selecciones de Ali Daei. Y lo hizo con dos cabezazos contra Irlanda, en los últimos minutos, cuando Portugal perdía.",
   "In 2021 he broke Ali Daei's international scoring record. He did it with two headers against Ireland, in the last minutes, with Portugal losing.",
   DUBLIN, [RONALDO(0.5, "jump", "happy"), J("irl", "", 0.8, "facepalm", "sad", facing="left")], ("2 CABEZAZOS AL FINAL", "2 LATE HEADERS"),
   fx=["flash"], clock="90:00"),
 S("Y en 2026 se convirtió en el primer jugador en marcar en seis Mundiales distintos. Pero España lo eliminó en octavos y se despidió de los Mundiales llorando.",
   "And in 2026 he became the first player to score in six different World Cups. But Spain knocked him out in the round of sixteen and he said goodbye to the World Cup in tears.",
   DALLAS, [RONALDO(0.5, "sit", "sad")], ("6 MUNDIALES CON GOL", "6 WORLD CUPS SCORING"), pop_color="#FF3B30"),
]
ARABIA = [
 S("En 2023, con treinta y siete años, se fue a Arabia Saudita, al Al Nassr. Muchos dijeron que era el final de su carrera.",
   "In 2023, at thirty-seven, he moved to Saudi Arabia, to Al Nassr. Many said it was the end of his career.",
   RIYADH, [RONALDO(0.5, "wave", "happy", t="ans")], ("¿EL FINAL?", "THE END?")),
 S("No fue el final. Siguió haciendo goles todas las temporadas. El gol novecientos lo hizo en 2024, con Portugal, contra Croacia, y se tiró al piso llorando.",
   "It wasn't. He kept scoring every season. Goal number nine hundred came in 2024, for Portugal, against Croatia, and he dropped to the ground in tears.",
   RIYADH, [RONALDO(0.5, "sit", "happy")], ("GOL 900", "GOAL 900"), fx=["flash"]),
 S("Y en diciembre de 2026, con un doblete contra el Al Fayha, llegó a novecientos noventa y uno. Tiene casi cuarenta y dos años.",
   "And in December 2026, with a brace against Al Fayha, he reached nine hundred and ninety-one. He's almost forty-two.",
   COUNTER, [RONALDO(0.5, "flex", "smug", t="ans")], ("991", "991"), fx=["flash"], meter=100),
]
POLEMICA = [
 S("Y ahora la polémica. ¿Cristiano va a ser el primero en llegar a mil? Depende de a quién le preguntes.",
   "And now the controversy. Will Cristiano be the first to reach a thousand? Depends who you ask.",
   NIGHT, [RONALDO(0.5, "think", "normal")], ("¿EL PRIMERO?", "THE FIRST?"), pop_color="#FF3B30"),
 S("Pelé decía que había hecho más de mil doscientos goles. Y Romário festejó su gol mil en 2007.",
   "Pelé said he scored more than twelve hundred goals. And Romário celebrated his thousandth goal in 2007.",
   NIGHT, [J("bra", "10", 0.35, "cheer", "happy"), J("bra", "11", 0.65, "cheer", "happy", facing="left")], ("PELÉ Y ROMÁRIO", "PELÉ AND ROMÁRIO")),
 S("Pero en esas cuentas entran amistosos, partidos de exhibición y hasta goles en juveniles. Contando solo partidos oficiales, nadie llegó a mil.",
   "But those counts include friendlies, exhibition games and even youth goals. Counting only official matches, nobody has reached a thousand.",
   NIGHT, [{**J("ref", "", 0.5, "point", "smug"), "id": "ref"}], ("SOLO OFICIALES", "OFFICIAL ONLY")),
 S("Así que si Cristiano llega, va a ser el primero en hacer mil goles oficiales. Y le faltan nueve.",
   "So if Cristiano gets there, he'll be the first to score a thousand official goals. And he needs nine more.",
   COUNTER, [RONALDO(0.5, "point", "smug", t="ans")], ("FALTAN 9", "9 TO GO"), fx=["flash"], meter=100),
]
FINAL = [
 S("Cinco Balones de Oro, cinco Champions, una Euro, dos Ligas de Naciones y casi mil goles. Y todo empezó con un chico llorón en una isla.",
   "Five Ballon d'Ors, five Champions Leagues, a Euro, two Nations Leagues and almost a thousand goals. And it all started with a crybaby kid on an island.",
   TROPHIES, [RONALDO(0.5, "hold", "happy", prop="trophy")], ("TODO ESO", "ALL OF THAT"), scene="plains"),
 S("¿Llega a los mil? ¿Y es el más grande de la historia o es Messi? Dejalo en los comentarios, que acá se arma.",
   "Will he reach a thousand? And is he the greatest ever, or is it Messi? Tell me in the comments, this one gets heated.",
   NIGHT, [RONALDO(0.35, "flex", "smug"), J("arg", "10", 0.65, "shrug", "smug", facing="left")], ("¿CR7 O MESSI?", "CR7 OR MESSI?"), fx=["shake"]),
 S("¡Dale like, compartilo con tu amigo más fanático de Cristiano y suscribite a Fútbol Oculto: cuando llegue al gol mil, lo contamos acá!",
   "Hit like, share it with your biggest Ronaldo fan friend and subscribe: when he hits a thousand, we'll cover it here!",
   NIGHT, [RONALDO(0.3, "wave", "happy")], cta=True),
]

RIVAL = [
 S("Y en el Madrid apareció el rival de su vida: Messi, en el Barcelona. Durante nueve años, cada clásico era Cristiano contra Messi.",
   "And at Madrid he met the rival of his life: Messi, at Barcelona. For nine years, every Clásico was Cristiano versus Messi.",
   M.NIGHT, [RONALDO(0.35, "point", "angry", t="rma"), {**J("bar", "10", 0.65, "point", "smug", facing="left"), "id": "messi"}],
   ("CR7 VS MESSI", "CR7 VS MESSI"), fx=["shake"], meter=100),
 S("Entre los dos se repartieron casi todos los Balones de Oro durante una década. Si uno metía tres goles, el otro contestaba con tres la semana siguiente.",
   "Between them they shared almost every Ballon d'Or for a decade. If one scored three, the other answered with three the next week.",
   TROPHIES, [RONALDO(0.35, "hold", "smug", t="rma", prop="trophy"), {**J("bar", "10", 0.65, "hold", "smug", prop="trophy", facing="left"), "id": "messi"}],
   ("UNA DÉCADA DE DUELO", "A DECADE-LONG DUEL"), scene="plains"),
 S("En 2012, en plena temporada, dijo en una conferencia que estaba triste. El mundo del fútbol no entendía nada: era el mejor pagado y el más famoso.",
   "In 2012, mid-season, he said at a press conference that he was sad. The football world couldn't understand: he was the best paid and most famous.",
   BERNABEU, [RONALDO(0.5, "sit", "sad", t="rma")], ("'ESTOY TRISTE'", "'I'M SAD'")),
 S("Y en 2013, en un amistoso de pretemporada, festejó por primera vez con un salto y un grito que hoy imita todo el planeta: el Siuuu.",
   "And in 2013, in a preseason friendly, he celebrated for the first time with a jump and a shout the whole planet imitates today: the Siuuu.",
   M.NIGHT, [RONALDO(0.5, "jump", "happy", t="rma")], ("¡SIUUU!", "SIUUU!"), fx=["flash", "shake"]),
]
RECORDS = [
 S("En el Mundial 2018 le hizo tres goles a España. El último, de tiro libre en el minuto ochenta y ocho, para el tres a tres.",
   "At the 2018 World Cup he scored three against Spain. The last one, a free kick in the eighty-eighth minute, to make it three all.",
   MOSCOW, [RONALDO(0.5, "flex", "smug")], ("HAT-TRICK A ESPAÑA", "HAT-TRICK VS SPAIN"), clock="88:00", fx=["flash"]),
 S("Fue el primer jugador en marcar en cinco Eurocopas distintas. Y es el jugador con más partidos con su selección en la historia del fútbol masculino.",
   "He was the first player to score at five different Euros. And he's the most capped player in men's international football history.",
   DUBLIN, [RONALDO(0.5, "hold", "happy", prop="trophy")], ("5 EUROCOPAS CON GOL", "SCORED AT 5 EUROS")),
 S("Pero no todo fue bueno. En 2021 volvió al Manchester United, y un año después dio una entrevista criticando al club. A los pocos días, el contrato se terminó.",
   "But not everything went well. In 2021 he returned to Manchester United, and a year later gave an interview criticizing the club. Days later, the contract was ended.",
   OT, [RONALDO(0.5, "facepalm", "angry", t="mun")], ("LA ENTREVISTA", "THE INTERVIEW"), scene="pitch", time="night", pop_color="#FF3B30"),
 S("Muchos pensaron que se retiraba. Tenía treinta y siete años y ningún gran club de Europa lo quería.",
   "Many thought he'd retire. He was thirty-seven and no big European club wanted him.",
   OT, [RONALDO(0.5, "sit", "sad", t="mun")], ("¿RETIRO?", "RETIREMENT?"), scene="pitch", time="night", meter=40),
]

LONG = (HOOK + INFANCIA + SPORTING + UNITED + MADRID[:2] + [MIDCTA] + RIVAL + MADRID[2:] + PORTUGAL[:3] + RECORDS + PORTUGAL[3:]
        + ARABIA + POLEMICA + FINAL)

SHORTS = [
 dict(title=("Cristiano está a 9 goles de algo que nadie logró", "Ronaldo Is 9 Goals From Something No One Has Done"),
      hook=("A 9 GOLES DE LA HISTORIA", "9 GOALS FROM HISTORY"),
      sdesc=("991 goles oficiales. Pelé y Romário dicen que llegaron a mil, pero contando amistosos. La cuenta real.",
             "991 official goals. Pelé and Romário claimed a thousand, but counting friendlies. The real count."),
      music="volatile-reaction",
      segs=short([HOOK[0], ARABIA[2], POLEMICA[1], POLEMICA[2], POLEMICA[3]], 1)),
 dict(title=("Los hinchas rivales aplaudieron este gol de Cristiano", "Rival Fans Gave Ronaldo a Standing Ovation"),
      hook=("LO APLAUDIÓ EL RIVAL", "RIVALS APPLAUDED"),
      sdesc=("Turín, 2018: la chilena contra la Juventus. Y ese verano, se fue a la Juventus.",
             "Turin, 2018: the bicycle kick against Juventus. And that summer, he joined Juventus."),
      music="jaunty-gumption",
      segs=short([MADRID[2], MADRID[3], MADRID[0]], 1,
                 first=("Los hinchas de la Juventus aplaudieron de pie un gol que les hizo Cristiano.",
                        "Juventus fans gave a standing ovation to a goal Ronaldo scored against them."))),
 dict(title=("Cristiano dirigió a Portugal desde afuera y ganaron", "Ronaldo Coached Portugal From the Touchline and Won"),
      hook=("DT POR UNA NOCHE", "COACH FOR A NIGHT"),
      sdesc=("Final de la Euro 2016: se lesionó, salió llorando y terminó dirigiendo al lado del técnico.",
             "Euro 2016 final: injured, left in tears, and ended up coaching next to the manager."),
      music="sneaky-snitch",
      segs=short([PORTUGAL[0], PORTUGAL[1]], 0,
                 first=("Cristiano se lesionó en una final y terminó dirigiendo a Portugal desde afuera.",
                        "Ronaldo got injured in a final and ended up coaching Portugal from the touchline."))),
]

HASH_ES = ["#cristiano", "#cristianoronaldo", "#cr7", "#1000goles", "#futbol", "#alnassr", "#realmadrid", "#manchesterunited",
           "#portugal", "#messi", "#historiadelfutbol", "#curiosidades", "#datoscuriosos", "#futboloculto"]
HASH_EN = ["#ronaldo", "#cristianoronaldo", "#cr7", "#1000goals", "#football", "#soccer", "#alnassr", "#realmadrid",
           "#manchesterunited", "#portugal", "#messi", "#footballhistory", "#facts", "#footballuncovered"]
META = {
 "es": dict(id="2026-12-18-cr7-1000", channel="futbol-es", title="Cristiano a 9 goles de los 1000: la historia que nadie cuenta",
            hook="A 9 GOLES DE LOS 1000", thumbnail_text="¡FALTAN 9!", thumb_text=["991", "FALTAN 9"],
            description=("Cristiano Ronaldo llegó a 991 goles oficiales y está a 9 de algo que nadie logró. El chico llorón de Madeira, "
                         "el corazón operado a los 15, el amistoso que lo llevó al United, los 450 goles en el Madrid, la chilena que aplaudió la Juve, "
                         "la Euro dirigiendo desde afuera y la polémica de Pelé y Romário.\n\n¿Llega a los mil? Comentalo."),
            hashtags=HASH_ES,
            tags=["cristiano ronaldo", "cristiano 1000 goles", "cuantos goles tiene cristiano", "cristiano 991 goles", "cr7", "cristiano al nassr",
                  "historia de cristiano ronaldo", "cristiano real madrid", "cristiano manchester united", "cristiano juventus", "chilena de cristiano",
                  "cristiano euro 2016", "cristiano ali daei", "cristiano mundial 2026", "pele 1000 goles", "romario 1000 goles",
                  "cristiano vs messi", "maximo goleador de la historia", "curiosidades de cristiano", "futbol oculto"]),
 "en": dict(id="2026-12-18-cr7-1000", channel="futbol-en", title="Ronaldo Is 9 Goals From 1,000: The Story Nobody Tells",
            hook="9 GOALS FROM 1,000", thumbnail_text="9 TO GO!", thumb_text=["991", "9 TO GO"],
            description=("Cristiano Ronaldo has reached 991 official goals and is 9 away from something no one has done. The crybaby kid from Madeira, "
                         "heart surgery at 15, the friendly that took him to United, 450 goals at Madrid, the bicycle kick Juventus applauded, "
                         "coaching Portugal from the touchline at Euro 2016 and the Pelé and Romário controversy.\n\nWill he reach a thousand? Comment below."),
            hashtags=HASH_EN,
            tags=["cristiano ronaldo", "ronaldo 1000 goals", "how many goals does ronaldo have", "ronaldo 991 goals", "cr7", "ronaldo al nassr",
                  "cristiano ronaldo story", "ronaldo real madrid", "ronaldo manchester united", "ronaldo juventus", "ronaldo bicycle kick",
                  "ronaldo euro 2016", "ronaldo ali daei", "ronaldo world cup 2026", "pele 1000 goals", "romario 1000 goals",
                  "ronaldo vs messi", "all time top scorer", "ronaldo facts", "football uncovered"]),
}


def main():
    for li, lang in enumerate(("es", "en")):
        m = META[lang]
        segs = build(LONG, li)
        d = {"id": m["id"], "channel": m["channel"], "engine": "stickman", "title": m["title"], "hook": m["hook"],
             "thumbnail_text": m["thumbnail_text"], "music": "volatile-reaction", "voice_rate": "+4%" if lang == "es" else "+0%",
             "stick_thumb": {"scene": "stadium", "text": m["thumb_text"], "actors": [RONALDO(0.75, "flex", "smug", t="ans")]},
             "description": m["description"], "hashtags": m["hashtags"], "tags": m["tags"], "segments": segs, "shorts": []}
        for sh in SHORTS:
            d["shorts"].append({"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li],
                                "music": sh["music"], "segments": build(sh["segs"], li)})
        fn = ROOT / f"{m['channel']}-cr7-1000.json"
        fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, len(segs), sum(len(s["text"].split()) for s in segs), [len(s["segments"]) for s in d["shorts"]],
              len({s["ai"] for s in segs}), "fondos", len(",".join(m["tags"])))


if __name__ == "__main__":
    main()

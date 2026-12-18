"""Stickman vs la Historia: ¿Sobrevivirías en la Edad Media? (video largo + 3 Shorts). Datos reales; mitos aclarados."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "pruebas"

VILLAGE = "medieval European peasant village with thatched roof houses, muddy road and fields, morning"
FIELDS = "medieval farm fields with plowed rows of soil, a wooden fence and a stone castle on a distant hill, sunny day"
CASTLE = "big medieval stone castle with towers and flags on a green hill, blue sky"
HALL = "inside a medieval castle great hall with a long wooden table, banners and a big fireplace"
CHURCH = "small medieval stone church with a bell tower in a village square, cloudy day"
TOWN = "crowded medieval town street with timber framed houses and market stalls, daytime"
BATH = "medieval public bathhouse with big wooden tubs and steam, warm light, stone walls"
HUT = "inside a poor medieval peasant hut with a straw bed, a cooking pot over a fire and a wooden table, night"
COURT = "medieval courtroom with a wooden judge bench, stone walls and tall windows"
PORT = "medieval Mediterranean harbor with wooden sailing ships and stone buildings, sunset"
PLAGUE = "empty medieval town street at dusk, closed wooden doors, foggy and gloomy atmosphere"
MONK = "medieval monastery library with wooden desks, candles and old illuminated books"
TOURNEY = "medieval jousting tournament field with colorful tents, flags and wooden stands, sunny day"
MOB = "huge muddy medieval field between two villages, crowd in the distance, cloudy day"
RIVER = "medieval village by a river with a wooden water mill, sunny day"


def P(**k):
    return {"id": "palito", "type": "stickman", "outfit": "tunic", "cloth": "#8D6E4E", **k}


def X(i, cloth, **k):
    return {"id": i, "type": "stickman", "outfit": "tunic", "band": "none", "cloth": cloth, **k}


def LORD(**k):
    return X("senor", "#6A1B9A", **k)


def KNIGHT(**k):
    return X("caballero", "#90A4AE", **k)


def S(es, en, ai, pop=None, do="stand", face="normal", x=0.45, **k):
    actors = k.pop("actors", None) or [P(x=x, do=do, face=face, **k.pop("pk", {}))]
    d = dict(ai=ai, scene=k.pop("scene", "plains"), cam=k.pop("cam", "close"), actors=actors, **k)
    if pop:
        d["pop"] = pop
    return (es, en, d)


LLEGADA = [
 S("Una máquina del tiempo te deja en un pueblito de Europa, en el año 1300. Bienvenido a la Edad Media.",
   "A time machine drops you in a small European village, in the year 1300. Welcome to the Middle Ages.",
   VILLAGE, ("¿SOBREVIVIRÍAS EN LA EDAD MEDIA?", "COULD YOU SURVIVE THE MIDDLE AGES?"), "jump", "happy", cam="zoom_in",
   clock="06:00", meter=100, fx=["flash"], pk={"hops": 1}),
 S("La Edad Media duró casi mil años. Y te tocó la parte justo antes de la peor catástrofe de todas.",
   "The Middle Ages lasted almost a thousand years. And you landed right before the worst disaster of all.",
   VILLAGE, ("1.000 AÑOS", "1,000 YEARS"), "think", "normal", pk={"icon": "?"}),
 S("Primera mala noticia: casi nueve de cada diez personas eran campesinos. Así que vos también.",
   "First bad news: almost nine out of ten people were peasants. So you are too.",
   FIELDS, ("SOS CAMPESINO", "YOU'RE A PEASANT"), "facepalm", "sad", meter=80),
 S("Y muchos eran siervos: no podías irte del pueblo sin permiso del señor feudal.",
   "And many were serfs: you couldn't leave the village without your lord's permission.",
   CASTLE, ("NO PODÉS IRTE", "YOU CAN'T LEAVE"), "scared", "shock",
   actors=[P(x=0.3, do="scared", face="shock"), LORD(x=0.68, do="point", face="angry", facing="left")]),
]
TRABAJO = [
 S("Tu día empieza con el sol. No hay relojes: te guían las campanas de la iglesia.",
   "Your day starts at sunrise. There are no clocks: church bells tell you the time.",
   CHURCH, ("LAS CAMPANAS", "THE BELLS"), "wave", "normal", clock="05:30"),
 S("Trabajás tu tierra... pero también algunos días por semana la del señor, gratis.",
   "You work your land... but also a few days a week on your lord's land, for free.",
   FIELDS, ("TRABAJO GRATIS", "FREE LABOR"), "hold", "sad", pk={"prop": "stick"}, meter=70),
 S("Y encima le dabas a la Iglesia la décima parte de lo que producías. Se llamaba diezmo.",
   "And on top of that, you gave the Church a tenth of what you produced. It was called the tithe.",
   CHURCH, ("EL DIEZMO: 10%", "THE TITHE: 10%"), "shrug", "sad"),
 S("Querés moler tu trigo? Tenías que usar el molino del señor. Y pagarle por usarlo.",
   "Want to grind your wheat? You had to use the lord's mill. And pay him to use it.",
   RIVER, ("PAGÁ EL MOLINO", "PAY FOR THE MILL"), "facepalm", "angry"),
 S("Dato loco: en Inglaterra, algunos alquileres se pagaban con anguilas. Miles de anguilas.",
   "Crazy fact: in England, some rents were paid in eels. Thousands of eels.",
   RIVER, ("¡CON ANGUILAS!", "IN EELS!"), "hold", "shock", pk={"prop": "meat"}),
 S("Los chicos trabajaban desde muy chicos: cuidando animales, juntando leña o espantando pájaros del sembrado.",
   "Kids worked from a very young age: herding animals, gathering firewood or scaring birds off the crops.",
   FIELDS, ("A TRABAJAR", "BACK TO WORK"), "wave", "normal"),
]
COMIDA = [
 S("¿Y qué comés? Pan, pan y más pan. Era la base de todo.",
   "And what do you eat? Bread, bread and more bread. It was the base of everything.",
   HUT, ("PAN, PAN Y PAN", "BREAD, BREAD, BREAD"), "eat", "eat", pk={"prop": "berries"}, time="night"),
 S("Y un guiso espeso de verduras y granos que quedaba siempre en la olla, al fuego.",
   "And a thick stew of vegetables and grains that stayed in the pot, over the fire.",
   HUT, ("EL GUISO ETERNO", "THE ENDLESS STEW"), "think", "happy", time="night"),
 S("¿Carne? Poca. Un campesino comía carne de vez en cuando, en fiestas o si mataban un cerdo.",
   "Meat? Not much. A peasant ate meat now and then, on holidays or when a pig was slaughtered.",
   HUT, ("CARNE: A VECES", "MEAT: SOMETIMES"), "hold", "happy", pk={"prop": "meat"}, time="night"),
 S("Mito: que tomaban cerveza porque el agua estaba sucia. Tomaban agua. Pero la cerveza suave era una bebida de todos los días, también para comer.",
   "Myth: that they drank beer because water was dirty. They drank water. But weak ale was an everyday drink, almost like food.",
   TOWN, ("MITO", "MYTH"), "shrug", "smug", pop_color="#FF3B30"),
 S("Y a la noche, algo que hoy nos parece rarísimo: dormías en dos turnos.",
   "And at night, something that seems really weird today: you slept in two shifts.",
   HUT, ("DOS SUEÑOS", "TWO SLEEPS"), "sleep", "sleep", time="night"),
 S("Te acostabas al anochecer, te despertabas a la madrugada una hora para rezar, charlar o hacer cosas... y volvías a dormir.",
   "You went to bed at dusk, woke up for an hour in the middle of the night to pray, chat or do chores... and went back to sleep.",
   HUT, ("EL 'PRIMER SUEÑO'", "THE 'FIRST SLEEP'"), "think", "normal", time="night", clock="02:00"),
]
MIDCTA = S("¡Ey! Si te está gustando, suscribite para no perderte ningún viaje de Palito. ¡Y dale like!",
           "Hey! If you're enjoying this, subscribe so you never miss a Stickman trip. And hit like!",
           VILLAGE, None, "cheer", "happy", cta=True, x=0.3)
MITOS = [
 S("Ahora, los mitos. Mito uno: que en la Edad Media nadie se bañaba.",
   "Now, the myths. Myth one: that nobody in the Middle Ages took a bath.",
   BATH, ("¿NO SE BAÑABAN?", "NO BATHS?"), "think", "normal", pk={"icon": "?"}),
 S("Falso. En las ciudades había baños públicos, con tinas de agua caliente. Eran un lugar para charlar, como un club.",
   "False. Cities had public bathhouses with tubs of hot water. They were places to hang out, like a club.",
   BATH, ("BAÑOS PÚBLICOS", "PUBLIC BATHS"), "cheer", "happy"),
 S("Los que cerraron fueron más tarde, por miedo a las enfermedades. Y ahí sí, la higiene empeoró.",
   "Many closed later on, out of fear of disease. And that's when hygiene really got worse.",
   BATH, ("CERRARON DESPUÉS", "CLOSED LATER"), "facepalm", "sad"),
 S("Mito dos: que creían que la Tierra era plana. Los que estudiaban sabían perfectamente que era redonda.",
   "Myth two: that they thought the Earth was flat. Educated people knew perfectly well it was round.",
   MONK, ("LA TIERRA ERA REDONDA", "THE EARTH WAS ROUND"), "point", "smug", pk={"icon": "idea"}),
 S("Hasta los reyes aparecen en cuadros con una esfera en la mano: el orbe, que representa al mundo.",
   "Kings even appear in paintings holding a sphere: the orb, which represents the world.",
   HALL, ("EL ORBE", "THE ORB"), "hold", "happy", pk={"prop": "rock"}),
 S("Mito tres: la quema de brujas. La gran caza de brujas no fue en la Edad Media, sino después, entre los años 1500 y 1700.",
   "Myth three: witch burnings. The great witch hunts weren't in the Middle Ages, but later, between 1500 and 1700.",
   TOWN, ("FUE DESPUÉS", "IT WAS LATER"), "shrug", "shock", pop_color="#FF3B30"),
 S("Y mito cuatro: que todos morían a los treinta. El promedio era bajo porque morían muchísimos bebés.",
   "And myth four: that everyone died at thirty. The average was low because so many babies died.",
   CHURCH, ("¿MORÍAN A LOS 30?", "DEAD AT 30?"), "think", "sad"),
 S("Pero si sobrevivías la infancia, podías llegar tranquilamente a los cincuenta o sesenta.",
   "But if you survived childhood, you could easily reach fifty or sixty.",
   VILLAGE, ("LLEGABAN A 60", "THEY REACHED 60"), "flex", "happy", meter=75),
]
CASTILLO = [
 S("Ahora imaginá que te ascienden y te vas a vivir al castillo. ¿Mejor? Más o menos.",
   "Now imagine you get promoted and move into the castle. Better? Sort of.",
   CASTLE, ("AL CASTILLO", "TO THE CASTLE"), "walk", "happy", x=0.25, pk={"to": 0.55}),
 S("Los castillos eran fríos y oscuros: las ventanas eran chiquitas y el vidrio era carísimo.",
   "Castles were cold and dark: windows were tiny and glass was very expensive.",
   HALL, ("FRÍO Y OSCURO", "COLD AND DARK"), "shiver", "cold", time="night"),
 S("El baño era un agujero en la pared que caía directo al foso. Por eso nadie quería nadar en el foso.",
   "The toilet was a hole in the wall that dropped straight into the moat. That's why nobody wanted to swim in it.",
   CASTLE, ("EL BAÑO DEL CASTILLO", "THE CASTLE TOILET"), "facepalm", "shock"),
 S("En los banquetes había platos locos, como pavos reales cocinados y vueltos a vestir con sus propias plumas.",
   "Banquets had crazy dishes, like roast peacocks dressed back up in their own feathers.",
   HALL, ("PAVO REAL VESTIDO", "DRESSED PEACOCK"), "hold", "happy", pk={"prop": "meat"}),
 S("Y los caballeros? Mito: que necesitaban una grúa para subir al caballo por la armadura.",
   "And the knights? Myth: that they needed a crane to get on their horse because of the armor.",
   TOURNEY, ("¿UNA GRÚA?", "A CRANE?"), "think", "normal",
   actors=[P(x=0.28, do="think", face="normal"), KNIGHT(x=0.68, do="flex", face="smug", facing="left", prop="spear")]),
 S("Una armadura completa pesaba unos veinte o veinticinco kilos, repartidos en todo el cuerpo. Podían correr, saltar y subir solos.",
   "A full suit of armor weighed around twenty to twenty-five kilos, spread over the whole body. Knights could run, jump and mount on their own.",
   TOURNEY, ("20-25 KILOS", "20-25 KG"), "point", "shock",
   actors=[P(x=0.28, do="point", face="shock"), KNIGHT(x=0.66, do="jump", face="happy", facing="left")]),
 S("Lo de la grúa salió de una película de 1944. No de la historia.",
   "The crane thing came from a 1944 movie. Not from history.",
   TOURNEY, ("ERA UNA PELÍCULA", "IT WAS A MOVIE"), "shrug", "smug", pop_color="#FF3B30"),
]
JUSTICIA = [
 S("Cuidado con meterte en problemas. Porque la justicia medieval era... creativa.",
   "Be careful not to get in trouble. Because medieval justice was... creative.",
   COURT, ("JUSTICIA MEDIEVAL", "MEDIEVAL JUSTICE"), "scared", "scared"),
 S("Existían las ordalías: te hacían agarrar un hierro caliente, y si la herida sanaba bien, eras inocente.",
   "There were trials by ordeal: you had to hold a hot iron, and if the wound healed well, you were innocent.",
   COURT, ("LA ORDALÍA", "TRIAL BY ORDEAL"), "scared", "shock", fx=["shake"]),
 S("La Iglesia le prohibió a los curas participar en eso en el año 1215. Y las ordalías se fueron apagando.",
   "In 1215 the Church banned priests from taking part. And ordeals slowly died out.",
   CHURCH, ("PROHIBIDAS EN 1215", "BANNED IN 1215"), "cheer", "happy"),
 S("Pero lo más loco: también se juzgaba a animales. Con abogado y todo.",
   "But the craziest part: animals were put on trial too. With lawyers and everything.",
   COURT, ("JUICIO A ANIMALES", "ANIMAL TRIALS"), "facepalm", "shock", fx=["flash"]),
 S("En 1386, en el pueblo francés de Falaise, una cerda fue condenada por atacar a un bebé.",
   "In 1386, in the French town of Falaise, a sow was convicted of attacking a baby.",
   COURT, ("FALAISE, 1386", "FALAISE, 1386"), "point", "shock"),
 S("Según los registros, la vistieron con ropa de persona para la ejecución. Y hasta pagaron al verdugo por el trabajo.",
   "According to records, she was dressed in human clothes for the execution. And the executioner even got paid for the job.",
   TOWN, ("CON ROPA DE PERSONA", "IN HUMAN CLOTHES"), "facepalm", "sad"),
]
FUTBOL = [
 S("¿Y para divertirte? Fiestas, ferias, torneos... y un deporte salvaje: el fútbol medieval.",
   "And for fun? Festivals, fairs, tournaments... and a wild sport: medieval football.",
   MOB, ("FÚTBOL MEDIEVAL", "MEDIEVAL FOOTBALL"), "cheer", "happy", pk={"prop": "ball"}),
 S("Jugaban pueblo contra pueblo, cientos de personas, y el arco podía estar a kilómetros.",
   "It was village against village, hundreds of people, and the goal could be miles away.",
   MOB, ("PUEBLO vs PUEBLO", "VILLAGE vs VILLAGE"), "run", "happy", x=0.2, pk={"to": 0.75}, cam="zoom_out"),
 S("Casi no había reglas. Había huesos rotos, peleas, y a veces hasta muertos.",
   "There were almost no rules. There were broken bones, fights, and sometimes even deaths.",
   MOB, ("SIN REGLAS", "NO RULES"), "scared", "shock", fx=["shake"]),
 S("Fue tan caótico que en 1314 se prohibió en Londres en nombre del rey Eduardo segundo.",
   "It was so chaotic that in 1314 it was banned in London in the name of King Edward the Second.",
   TOWN, ("PROHIBIDO EN 1314", "BANNED IN 1314"), "facepalm", "sad", pop_color="#FF3B30"),
 S("Y otros reyes lo volvieron a prohibir, porque querían que la gente practicara tiro con arco en vez de patear una pelota.",
   "And other kings banned it again, because they wanted people practicing archery instead of kicking a ball.",
   CASTLE, ("¡A PRACTICAR ARCO!", "GO PRACTICE ARCHERY!"), "shrug", "angry",
   actors=[P(x=0.3, do="hold", face="sad", prop="ball"), LORD(x=0.68, do="point", face="angry", facing="left")]),
 S("No funcionó. Siglos después, de ese caos nació el fútbol que conocemos hoy.",
   "It didn't work. Centuries later, that chaos gave birth to the football we know today.",
   MOB, ("NO FUNCIONÓ", "IT DIDN'T WORK"), "cheer", "happy", pk={"prop": "ball"}),
 S("Y un dato para nerds: los monjes que copiaban libros dibujaban en los márgenes caballeros peleando contra caracoles gigantes.",
   "And a nerdy fact: monks who copied books drew knights fighting giant snails in the margins.",
   MONK, ("CABALLEROS vs CARACOLES", "KNIGHTS vs SNAILS"), "point", "happy", pk={"icon": "?"}),
 S("Hay cientos de dibujos así. Y hasta hoy los historiadores discuten qué significaban.",
   "There are hundreds of drawings like that. And historians still argue about what they meant.",
   MONK, ("NADIE SABE POR QUÉ", "NOBODY KNOWS WHY"), "shrug", "smug"),
]
PESTE = [
 S("Pero ahora viene la peor parte. Año 1347. Unos barcos llegan al puerto de Mesina, en Sicilia.",
   "But now comes the worst part. The year 1347. Some ships arrive at the port of Messina, in Sicily.",
   PORT, ("MESINA, 1347", "MESSINA, 1347"), "think", "normal", time="sunset", meter=60),
 S("Muchos de los marineros venían enfermos o muertos. Había llegado la peste negra.",
   "Many of the sailors were sick or dead. The Black Death had arrived.",
   PORT, ("LA PESTE NEGRA", "THE BLACK DEATH"), "scared", "shock", fx=["flash"], time="sunset", meter=40, pop_color="#FF3B30"),
 S("La causaba una bacteria. La llevaban las pulgas de las ratas, y probablemente también pasaba de persona a persona.",
   "It was caused by a bacterium. Rat fleas carried it, and it probably also spread from person to person.",
   PLAGUE, ("PULGAS Y RATAS", "FLEAS AND RATS"), "scared", "scared"),
 S("En unos cuatro años mató a entre un tercio y la mitad de toda la gente de Europa.",
   "In about four years it killed between a third and half of everyone in Europe.",
   PLAGUE, ("1 DE CADA 3", "1 IN 3"), "facepalm", "sad", meter=20, pop_color="#FF3B30"),
 S("Pueblos enteros quedaron vacíos. Y nadie entendía de dónde venía.",
   "Entire villages were left empty. And nobody understood where it came from.",
   PLAGUE, ("PUEBLOS VACÍOS", "EMPTY VILLAGES"), "stand", "sad"),
 S("Mito: el médico con la máscara de pico de pájaro. Esa máscara se inventó casi trescientos años después.",
   "Myth: the doctor with the bird beak mask. That mask was invented almost three hundred years later.",
   PLAGUE, ("LA MÁSCARA ES DE 1600", "THE MASK IS FROM 1600s"), "point", "shock", pk={"icon": "!"}),
 S("Y lo inesperado: como faltaban trabajadores, los campesinos que sobrevivieron empezaron a pedir mejores pagos.",
   "And the unexpected part: with so few workers left, surviving peasants started demanding better pay.",
   FIELDS, ("MEJORES PAGOS", "BETTER PAY"), "flex", "smug", meter=55),
 S("La peste fue un desastre. Pero también ayudó a que el sistema feudal empezara a derrumbarse.",
   "The plague was a disaster. But it also helped the feudal system start to fall apart.",
   CASTLE, ("ADIÓS FEUDALISMO", "BYE FEUDALISM"), "cheer", "happy"),
]
VEREDICTO = [
 S("Entonces, ¿sobrevivías? Si eras campesino y te agarraba la peste, era muy difícil.",
   "So, would you survive? If you were a peasant and caught the plague, it was really hard.",
   PLAGUE, ("¿SOBREVIVÍAS?", "WOULD YOU SURVIVE?"), "think", "sad", meter=30),
 S("Pero si pasabas la infancia, evitabas al juez y a la peste, y no jugabas al fútbol medieval... capaz llegabas a viejo.",
   "But if you made it through childhood, avoided the judge, the plague, and medieval football... you might grow old.",
   VILLAGE, ("TENÍAS CHANCES", "YOU HAD A CHANCE"), "shrug", "happy", meter=60),
 S("¿Y vos? ¿Campesino, caballero o monje dibujando caracoles? Dejalo en los comentarios.",
   "What about you? Peasant, knight or monk drawing snails? Tell me in the comments.",
   MONK, None, "think", "happy", pk={"icon": "?"}),
 S("¡Dale like, compartilo con tu amigo más medieval, y suscribite: el próximo viaje es todavía más loco!",
   "Smash like, share it with your most medieval friend, and subscribe: the next trip is even crazier!",
   VILLAGE, None, "wave", "happy", cta=True, x=0.3),
]

MEDICO = "medieval barber surgeon shop with jars, a chair, candles and herbs hanging from the ceiling"
MEDICINA = [
 S("¿Y si te enfermabas? El médico creía en los cuatro humores: sangre, flema, bilis amarilla y bilis negra.",
   "And if you got sick? The doctor believed in the four humors: blood, phlegm, yellow bile and black bile.",
   MEDICO, ("LOS 4 HUMORES", "THE 4 HUMORS"), "think", "sad", pk={"icon": "?"}),
 S("Para equilibrarlos te hacían sangrías: te sacaban sangre, a veces con sanguijuelas.",
   "To balance them, they bled you: they drained your blood, sometimes with leeches.",
   MEDICO, ("SANGUIJUELAS", "LEECHES"), "scared", "shock", fx=["shake"]),
 S("¿Y quién te operaba? Muchas veces, el barbero. Te cortaba el pelo, te sacaba una muela y te hacía una sangría.",
   "And who did surgery? Often, the barber. He'd cut your hair, pull a tooth and bleed you.",
   MEDICO, ("EL BARBERO CIRUJANO", "THE BARBER SURGEON"), "facepalm", "shock"),
 S("Según la tradición, por eso el poste de los barberos es rojo y blanco: la sangre y las vendas.",
   "According to tradition, that's why the barber pole is red and white: blood and bandages.",
   TOWN, ("ROJO Y BLANCO", "RED AND WHITE"), "point", "happy", pk={"icon": "idea"}),
 S("Y si te dolía una muela, mucha gente creía que adentro había un gusano comiéndose el diente.",
   "And if you had a toothache, many people believed a worm inside was eating your tooth.",
   MEDICO, ("EL GUSANO DE MUELAS", "THE TOOTH WORM"), "scared", "sad"),
]
CIUDAD = [
 S("Ahora, un plan para escapar: irte a la ciudad. En muchas regiones había un dicho: el aire de la ciudad te hace libre.",
   "Now, an escape plan: run away to the city. In many regions there was a saying: city air makes you free.",
   TOWN, ("A LA CIUDAD", "TO THE CITY"), "run", "happy", x=0.2, pk={"to": 0.6}),
 S("En varias ciudades, si un siervo vivía ahí un año y un día sin que lo reclamaran, quedaba libre.",
   "In several cities, if a serf lived there for a year and a day without being claimed, he became free.",
   TOWN, ("UN AÑO Y UN DÍA", "A YEAR AND A DAY"), "cheer", "happy", meter=80),
 S("Pero ojo: tu ropa decía quién eras. Los colores fuertes, como el rojo intenso o el violeta, eran carísimos.",
   "But careful: your clothes said who you were. Strong colors, like deep red or purple, were very expensive.",
   TOWN, ("COLORES DE RICOS", "RICH COLORS"), "shrug", "normal"),
 S("Y en muchos lugares había leyes que decían qué ropa podía usar cada clase social. Se llamaban leyes suntuarias.",
   "And many places had laws saying what clothes each social class could wear. They were called sumptuary laws.",
   COURT, ("LEYES DE ROPA", "CLOTHING LAWS"), "facepalm", "angry"),
 S("Y a la noche había toque de queda: cerraban las puertas de la ciudad y había que tapar el fuego.",
   "And at night there was a curfew: city gates were shut and you had to cover your fire.",
   TOWN, ("TOQUE DE QUEDA", "CURFEW"), "sleep", "sleep", time="night"),
 S("De ahí viene la palabra en inglés curfew: del francés 'cubrí el fuego'. Las casas eran de madera, y un incendio podía quemar todo.",
   "That's where the word curfew comes from: old French for 'cover the fire'. Houses were wooden, and one fire could burn everything.",
   TOWN, ("'CUBRÍ EL FUEGO'", "'COVER THE FIRE'"), "point", "shock", time="night", pk={"icon": "idea"}),
 S("Lo bueno: había decenas de días de fiesta religiosa al año, además de los domingos. Y en esas fiestas no se trabajaba.",
   "The good news: there were dozens of religious holidays a year, besides Sundays. And on those days, nobody worked.",
   VILLAGE, ("DÍAS DE FIESTA", "HOLIDAYS"), "cheer", "happy"),
 S("Y en algunas fiestas el mundo se daba vuelta: elegían a un chico como obispo por un día, o a un rey de los locos.",
   "And at some festivals the world turned upside down: they'd pick a boy as bishop for a day, or a king of fools.",
   CHURCH, ("REY DE LOS LOCOS", "KING OF FOOLS"), "jump", "happy"),
]
FLAGELANTES = [
 S("Desesperados, algunos grupos, los flagelantes, iban de pueblo en pueblo azotándose en público para pedir perdón.",
   "In desperation, some groups, the flagellants, went from town to town whipping themselves in public to beg forgiveness.",
   PLAGUE, ("LOS FLAGELANTES", "THE FLAGELLANTS"), "scared", "shock"),
 S("Y otro mito: la canción infantil inglesa de la ronda, Ring around the Rosie, no habla de la peste. Esa teoría es un invento moderno.",
   "And another myth: the nursery rhyme Ring around the Rosie isn't about the plague. That theory is a modern invention.",
   VILLAGE, ("MITO", "MYTH"), "shrug", "smug", pop_color="#FF3B30"),
]

SITIO = [
 S("Y si atacaban el castillo, había asedios que podían durar meses. La idea era dejar a todos sin comida.",
   "And if the castle was attacked, sieges could last for months. The idea was to starve everyone inside.",
   CASTLE, ("EL ASEDIO", "THE SIEGE"), "scared", "scared", meter=50),
 S("Las máquinas más temidas eran las catapultas gigantes, los trebuchets. Tiraban piedras de más de cien kilos.",
   "The most feared machines were giant catapults called trebuchets. They hurled stones weighing over a hundred kilos.",
   CASTLE, ("TREBUCHET", "TREBUCHET"), "point", "shock", fx=["shake"]),
 S("Y no solo piedras. Un cronista cuenta que en 1346, en la ciudad de Caffa, los atacantes lanzaron cuerpos de enfermos de peste por arriba de las murallas.",
   "And not just stones. A chronicler says that in 1346, at the city of Caffa, attackers catapulted the bodies of plague victims over the walls.",
   CASTLE, ("CAFFA, 1346", "CAFFA, 1346"), "facepalm", "shock", time="sunset", pop_color="#FF3B30"),
 S("Muchos historiadores creen que desde ahí la peste viajó en barco hacia Europa. Y eso nos lleva a la peor parte.",
   "Many historians think the plague then traveled by ship to Europe. And that brings us to the worst part.",
   PORT, ("RUMBO A EUROPA", "HEADED TO EUROPE"), "scared", "scared", time="sunset"),
]

LONG = (LLEGADA + TRABAJO + COMIDA + MEDICINA + MITOS[:3] + [MIDCTA] + MITOS[3:] + CIUDAD + CASTILLO + JUSTICIA + FUTBOL
        + SITIO + PESTE[:5] + FLAGELANTES + PESTE[5:] + VEREDICTO)

END_SHORT = ("¿Vos sobrevivías? Contámelo en los comentarios, dale like y suscribite: el video completo está en el canal.",
             "Would you survive? Tell me in the comments, hit like and subscribe: the full video is on the channel.")
MID_SHORT = ("Si te está gustando, dale like y suscribite, que lo mejor viene ahora.",
             "If you're enjoying this, hit like and subscribe, because the best part is coming.")


def short(items, mid_after, first=None):
    segs = copy.deepcopy(items)
    if first:
        segs[0] = (first[0], first[1], segs[0][2])
    segs.insert(mid_after + 1, S(*MID_SHORT, segs[mid_after][2]["ai"], do="cheer", face="happy", cta=True))
    segs.append(S(*END_SHORT, segs[-1][2]["ai"], do="wave", face="happy", cta=True))
    return segs


SHORTS = [
 dict(title=("Los mitos de la Edad Media que todos creen", "Middle Ages Myths Everyone Believes"),
      hook=("TODO LO QUE CREÉS ES FALSO", "EVERYTHING YOU KNOW IS WRONG"),
      sdesc=("Baños, Tierra plana, brujas y la máscara de pico: lo que de verdad pasaba.",
             "Baths, a flat Earth, witches and the beak mask: what really happened."),
      music="sneaky-snitch",
      segs=short([MITOS[0], MITOS[1], MITOS[3], MITOS[5], PESTE[5], CASTILLO[4], CASTILLO[5], CASTILLO[6]], 2,
                 first=("Mito uno de la Edad Media: que nadie se bañaba.", "Middle Ages myth one: that nobody took a bath."))),
 dict(title=("En la Edad Media juzgaban a los animales", "In the Middle Ages, Animals Went on Trial"),
      hook=("UN CERDO EN EL TRIBUNAL", "A PIG ON TRIAL"),
      sdesc=("Ordalías, hierro caliente y una cerda juzgada en Falaise en 1386. Todo real.",
             "Trial by ordeal, hot irons and a sow put on trial in Falaise in 1386. All real."),
      music="jaunty-gumption",
      segs=short([JUSTICIA[3], JUSTICIA[4], JUSTICIA[5], JUSTICIA[1], JUSTICIA[2]], 1,
                 first=("En la Edad Media juzgaban a los animales. Con abogado y todo.",
                        "In the Middle Ages, animals were put on trial. With lawyers and everything."))),
 dict(title=("El fútbol que prohibió el rey de Inglaterra", "The Football the King of England Banned"),
      hook=("EL REY PROHIBIÓ EL FÚTBOL", "THE KING BANNED FOOTBALL"),
      sdesc=("Pueblo contra pueblo, sin reglas y con arcos a kilómetros: el fútbol medieval.",
             "Village against village, no rules and goals miles apart: medieval football."),
      music="volatile-reaction",
      segs=short(FUTBOL[:6], 2,
                 first=("En la Edad Media el fútbol era tan violento que el rey lo prohibió.",
                        "In the Middle Ages, football was so violent that the king banned it."))),
]
META = {
 "es": dict(id="2026-12-18-edad-media", channel="stickman-es", title="¿Sobrevivirías en la Edad Media?",
            hook="¿SOBREVIVIRÍAS EN LA EDAD MEDIA?", thumbnail_text="¿SOBREVIVÍAS?", thumb_text=["¿SOBRE-", "VIVÍAS?"],
            description="Palito viaja a un pueblo de Europa en el año 1300: trabajo gratis para el señor feudal, pan y guiso, el doble sueño, baños públicos, juicios a animales, el fútbol que prohibió el rey y la peste negra. Con los mitos aclarados.\n\n¿Qué hubieras sido: campesino, caballero o monje? Comentalo.",
            hashtags=["#stickman", "#edadmedia", "#medieval", "#historia", "#pestenegra", "#caballeros", "#castillos", "#curiosidades", "#datoscuriosos", "#mitos", "#sobrevivir", "#animacion", "#feudalismo", "#shorts"],
            tags=["stickman", "edad media", "medieval", "sobrevivirías en la edad media", "vida en la edad media", "peste negra", "campesinos", "siervos", "señor feudal", "feudalismo", "castillos", "caballeros", "armadura", "juicio a animales", "cerda de falaise", "ordalías", "fútbol medieval", "mitos de la edad media", "tierra plana", "baños medievales", "historia", "curiosidades", "datos curiosos", "stickman vs la historia", "animación", "máquina del tiempo"]),
 "en": dict(id="2026-12-18-middle-ages", channel="stickman-en", title="Could You Survive the Middle Ages?",
            hook="COULD YOU SURVIVE THE MIDDLE AGES?", thumbnail_text="WOULD YOU SURVIVE?", thumb_text=["WOULD YOU", "SURVIVE?"],
            description="Stickman travels to a European village in the year 1300: free labor for the lord, bread and stew, the two sleeps, public bathhouses, animal trials, the football a king banned and the Black Death. With the myths busted.\n\nWhat would you have been: peasant, knight or monk? Tell me in the comments.",
            hashtags=["#stickman", "#middleages", "#medieval", "#history", "#blackdeath", "#knights", "#castles", "#facts", "#funfacts", "#myths", "#survival", "#animation", "#feudalism", "#shorts"],
            tags=["stickman", "middle ages", "medieval", "could you survive the middle ages", "medieval life", "black death", "peasants", "serfs", "feudal lord", "feudalism", "castles", "knights", "armor", "animal trials", "falaise pig", "trial by ordeal", "medieval football", "middle ages myths", "flat earth myth", "medieval baths", "history", "history facts", "fun facts", "stickman vs history", "animation", "time machine"]),
}


def build(items, li):
    out = []
    for es, en, k in items:
        s = {"text": (es, en)[li]}
        for kk, v in k.items():
            s[kk] = v[li] if kk == "pop" else copy.deepcopy(v)
        out.append(s)
    return out


if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        m = META[lang]
        segs = build(LONG, li)
        d = {"id": m["id"], "channel": m["channel"], "engine": "stickman", "title": m["title"], "hook": m["hook"],
             "thumbnail_text": m["thumbnail_text"], "music": "volatile-reaction", "voice_rate": "+2%" if lang == "es" else "-3%",
             "stick_thumb": {"scene": "plains", "text": m["thumb_text"], "actors": [
                 KNIGHT(x=0.95, do="point", face="angry", facing="left", prop="spear"),
                 P(x=0.6, do="scared", face="shock", prop="ball")]},
             "description": m["description"], "hashtags": m["hashtags"], "tags": m["tags"], "segments": segs, "shorts": []}
        for sh in SHORTS:
            d["shorts"].append({"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li],
                                "music": sh["music"], "segments": build(sh["segs"], li)})
        fn = ROOT / f"{m['channel']}-edad-media.json"
        fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, len(segs), sum(len(s["text"].split()) for s in segs), [len(s["segments"]) for s in d["shorts"]],
              len({s["ai"] for s in segs}), "fondos")

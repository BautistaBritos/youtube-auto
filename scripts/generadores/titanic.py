"""Guion stickman: ¿Sobrevivirías al Titanic? (video largo + 3 Shorts). Genera scripts/pruebas/stickman-*-titanic*.json"""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "pruebas"
DAY = ["calm sea horizon", "ocean horizon"]


def P(**k):
    return {"id": "palito", **k}


def npc(i, **k):
    return {"id": i, "type": "stickman", "outfit": "suit", "band": "none", **k}


def S(es, en, scene="deck", pop=None, do="stand", face="normal", x=0.45, **k):
    actors = k.pop("actors", None) or [P(x=x, do=do, face=face, **k.pop("pk", {}))]
    d = dict(scene=scene, cam=k.pop("cam", "close"), actors=actors, **k)
    if pop:
        d["pop"] = pop
    return (es, en, d)


def boat(x=0.3):
    return [{"type": "lifeboat", "x": x}]


# ------------------------------------------------------------------ bloques (cada uno puede ir a un Short)
EMBARQUE = [
 S("Una máquina del tiempo te deja en Southampton, Inglaterra, el diez de abril de mil novecientos doce. Tenés boleto para el Titanic.",
   "A time machine drops you in Southampton, England, on April tenth, nineteen twelve. You have a ticket for the Titanic.",
   "deck", ("¿SOBREVIVIRÍAS AL TITANIC?", "COULD YOU SURVIVE THE TITANIC?"), "jump", "happy", time="day", bg=DAY, cam="zoom_in",
   clock="12:00", meter=100, fx=["flash"], pk={"type": "stickman", "outfit": "suit", "hops": 1}),
 S("Era el objeto móvil más grande jamás construido: doscientos sesenta y nueve metros de largo.",
   "It was the largest moving object ever built: eight hundred eighty-two feet long.",
   "deck", ("269 METROS", "882 FEET"), "point", "shock", time="day", bg=DAY, cam="zoom_out", x=0.25,
   props=[{"type": "ship", "x": 0.68, "dy": -300, "scale": 0.9}]),
 S("A bordo van unas dos mil doscientas personas, entre pasajeros y tripulación.",
   "There are about two thousand two hundred people on board, passengers and crew.",
   "deck", ("2.200 A BORDO", "2,200 ON BOARD"), "wave", "happy", time="day", bg=DAY, meter=100),
 S("En primera clase había pileta climatizada, baño turco, gimnasio y hasta una cancha de squash.",
   "First class had a heated pool, a Turkish bath, a gym and even a squash court.",
   "deck", ("PILETA Y BAÑO TURCO", "POOL & TURKISH BATH"), "flex", "smug", time="day", bg=DAY),
 S("Un pasaje en la mejor suite costaba más de lo que un obrero ganaba en toda su vida.",
   "A ticket for the best suite cost more than a worker earned in a lifetime.",
   "deck", ("UNA VIDA DE SUELDO", "A LIFETIME OF WAGES"), "shrug", "shock", time="day", bg=DAY),
 S("Y la cocina cargó, entre otras cosas, unos cuarenta mil huevos frescos.",
   "And the kitchen loaded, among other things, about forty thousand fresh eggs.",
   "deck", ("40.000 HUEVOS", "40,000 EGGS"), "eat", "eat", time="day", bg=DAY, pk={"prop": "meat"}),
 S("Pero hay un detalle: solo hay veinte botes salvavidas. Lugar para mil ciento setenta y ocho personas.",
   "But there's a catch: there are only twenty lifeboats. Room for one thousand one hundred seventy-eight people.",
   "deck", ("BOTES PARA LA MITAD", "BOATS FOR HALF"), "point", "shock", time="day", bg=DAY, props=boat(0.68), pop_color="#FF3B30",
   meter=90, x=0.3),
 S("¿Ilegal? No: las reglas de la época pedían todavía menos. Y el barco igual llevaba más de los obligatorios.",
   "Illegal? No: the rules back then required even fewer. The ship actually carried more than required.",
   "deck", ("ERA LEGAL", "IT WAS LEGAL"), "facepalm", "sad", time="day", bg=DAY, props=boat(0.68), x=0.3),
]
ERRORES = [
 S("Catorce de abril. Durante el día, el Titanic recibe varios avisos de hielo de otros barcos.",
   "April fourteenth. During the day, the Titanic receives several ice warnings from other ships.",
   "deck", ("AVISOS DE HIELO", "ICE WARNINGS"), "think", "normal", time="sunset", bg=DAY, clock="13:00", meter=85, cam="zoom_in"),
 S("Esa noche, un barco cercano avisa que está rodeado de hielo. El operador de radio, tapado de trabajo, le corta.",
   "That night, a nearby ship warns it's surrounded by ice. The swamped radio operator cuts it off.",
   "deck", ("¡CALLATE, ESTOY OCUPADO!", "SHUT UP, I'M BUSY!"), "facepalm", "angry", clock="22:40", meter=75,
   actors=[npc("phillips", x=0.6, do="facepalm", face="angry", facing="left"), P(x=0.25, do="scared", face="shock")]),
 S("Los vigías, arriba del mástil, no tienen binoculares: la llave del armario quedó con un oficial que bajó antes del viaje.",
   "The lookouts up the mast have no binoculars: the locker key stayed with an officer who left before the voyage.",
   "deck", ("SIN BINOCULARES", "NO BINOCULARS"), "shrug", "sad", meter=65, cam="zoom_in"),
 S("Y el mar está planchado, sin luna y sin olas. Parece bueno, pero sin espuma rompiendo, el hielo no se ve.",
   "And the sea is dead calm, no moon, no waves. Sounds nice, but with no breaking foam, the ice is invisible.",
   "deck", ("MAR SIN OLAS", "NO WAVES"), "think", "scared", meter=60),
 S("Y encima, el barco va casi a toda velocidad: unos cuarenta kilómetros por hora.",
   "And on top of that, the ship is going almost full speed: about twenty-two knots.",
   "deck", ("CASI A FONDO", "NEAR FULL SPEED"), "scared", "shock", meter=55, cam="pan_left"),
]
CHOQUE = [
 S("Veintitrés cuarenta. ¡Iceberg adelante! Lo ven apenas unos treinta y siete segundos antes.",
   "Eleven forty p.m. Iceberg, right ahead! They spot it only about thirty-seven seconds before.",
   "iceberg", ("¡ICEBERG!", "ICEBERG!"), "scared", "shock", clock="23:40", meter=45, fx=["flash", "shake"], cam="zoom_in",
   pop_color="#FF3B30", pk={"icon": "!"}),
 S("El oficial Murdoch ordena girar y dar marcha atrás. Casi lo esquiva... pero lo roza por el costado.",
   "Officer Murdoch orders a hard turn and full astern. It almost dodges it... but scrapes along the side.",
   "iceberg", None, "stand", "normal", meter=40, fx=["shake"],
   actors=[npc("murdoch", cloth="#1F2A44", x=0.6, do="point", face="angry", facing="right"), P(x=0.3, do="scared", face="scared")]),
 S("El golpe casi no se siente. Algunos pasajeros juegan con los pedazos de hielo que cayeron en la cubierta.",
   "The impact is barely felt. Some passengers play with chunks of ice that fell on the deck.",
   "deck", ("JUGANDO CON EL HIELO", "PLAYING WITH THE ICE"), "cheer", "happy", meter=40, props=[{"type": "rock", "x": 0.7}]),
 S("Pero abajo, el agua entra en cinco compartimentos. El barco aguantaba cuatro inundados. Con cinco, se hunde.",
   "But below, water floods five compartments. The ship could survive four. With five, it sinks.",
   "deck", ("5 DE 4 POSIBLES", "5 OF 4 ALLOWED"), "scared", "shock", meter=30, pop_color="#FF3B30", cam="zoom_in"),
 S("El diseñador del barco, Thomas Andrews, hace la cuenta: quedan una o dos horas.",
   "The ship's designer, Thomas Andrews, does the math: one or two hours left.",
   "deck", ("1 O 2 HORAS", "1 OR 2 HOURS"), "stand", "sad", clock="00:00", meter=25,
   actors=[npc("andrews", cloth="#4A3B2A", x=0.62, do="think", face="sad", facing="left"), P(x=0.3, do="scared", face="shock")]),
]
MIDCTA = S("¡Ey! Si te está gustando, suscribite para no perderte ningún viaje de Palito. ¡Y dale like!",
           "Hey! If you're enjoying this, subscribe so you never miss a Stickman trip. And hit like!",
           "deck", None, "cheer", "happy", cta=True, x=0.3)
BOTES = [
 S("Medianoche y cinco: ordenan preparar los botes. Primero mujeres y niños.",
   "Twelve oh five: lifeboats are uncovered. Women and children first.",
   "deck", ("MUJERES Y NIÑOS PRIMERO", "WOMEN & CHILDREN FIRST"), "point", "normal", clock="00:05", meter=30, props=boat(0.65), x=0.3,
   pk={"outfit": "lifejacket"}),
 S("Pero casi nadie quiere subir. El Titanic parece más seguro que un botecito en el mar helado.",
   "But almost nobody wants to get in. The Titanic seems safer than a little boat on the freezing sea.",
   "deck", ("NADIE QUIERE SUBIR", "NOBODY GETS IN"), "shrug", "smug", props=boat(0.65), x=0.3),
 S("El primer bote baja con veintiocho personas. Tenía lugar para sesenta y cinco.",
   "The first lifeboat goes down with twenty-eight people. It had room for sixty-five.",
   "deck", ("28 DE 65", "28 OUT OF 65"), "facepalm", "sad", clock="00:45", meter=35, props=boat(0.65), x=0.3, pop_color="#FF3B30"),
 S("Truco para sobrevivir: andá al lado derecho. Ahí el oficial Murdoch dejaba subir también a hombres.",
   "Survival trick: go to the right side. Over there, Officer Murdoch let men in too.",
   "deck", ("ESTRIBOR: SUBEN HOMBRES", "STARBOARD: MEN ALLOWED"), "point", "happy", meter=55, props=boat(0.65), x=0.3,
   pop_color="#34C759", cam="pan_right"),
 S("Del lado izquierdo, el oficial Lightoller era estricto: solo mujeres y niños.",
   "On the left side, Officer Lightoller was strict: women and children only.",
   "deck", ("BABOR: SOLO MUJERES Y NIÑOS", "PORT: WOMEN & KIDS ONLY"), "facepalm", "sad", meter=50, props=boat(0.65), x=0.3),
 S("Mientras tanto, la radio pide auxilio con CQD y con una señal nueva: SOS. Fue de los primeros usos famosos.",
   "Meanwhile, the radio calls for help with CQD and a new signal: SOS. One of its first famous uses.",
   "deck", ("S.O.S.", "S.O.S."), "scared", "shock", meter=50, cam="zoom_in"),
 S("Un barco cercano, el Californian, ve las bengalas... pero su radio está apagada y no hace nada.",
   "A nearby ship, the Californian, sees the flares... but its radio is off and it does nothing.",
   "deck", ("¡ESTABA CERCA!", "IT WAS CLOSE!"), "facepalm", "angry", x=0.3, fx=["flash"],
   props=[{"type": "ship", "x": 0.75, "dy": -300, "scale": 0.45}]),
 S("El que sí viene es el Carpathia, a noventa kilómetros. Apaga hasta la calefacción para ir más rápido.",
   "The one that does come is the Carpathia, fifty-eight miles away. It even shuts off the heating to go faster.",
   "deck", ("A TODA MÁQUINA", "FULL STEAM"), "cheer", "happy", x=0.3, meter=55,
   props=[{"type": "ship", "x": 0.7, "dy": -300, "scale": 0.55}]),
 S("En cubierta, la orquesta sigue tocando para calmar a la gente. Tocaron hasta el final.",
   "On deck, the band keeps playing to calm people down. They played until the end.",
   "deck", ("LA ORQUESTA NO PARÓ", "THE BAND PLAYED ON"), "stand", "sad", meter=45,
   actors=[npc("violin", x=0.65, do="hold", face="sleep", facing="left"), npc("cello", x=0.82, do="hold", face="sleep", facing="left"),
           P(x=0.3, do="think", face="sad")]),
 S("Ojo con los números: sobrevivió más de la mitad de la primera clase, pero solo uno de cada cuatro en tercera.",
   "Look at the numbers: more than half of first class survived, but only one in four in third class.",
   "deck", ("1ª: +60% · 3ª: 25%", "1ST: 60%+ · 3RD: 25%"), "shrug", "sad", meter=45),
]
HUNDIMIENTO = [
 S("Dos y cuarto de la madrugada. La proa se hunde y la popa se levanta en el aire.",
   "Two fifteen a.m. The bow goes under and the stern rises into the air.",
   "deck", ("¡SE HUNDE!", "IT'S SINKING!"), "flee", "scared", clock="02:15", meter=20, tilt=-12, tilt0=-5, fx=["shake"],
   cam="pan_left", x=0.6, pk={"to": 0.2}),
 S("Las luces se apagan, y el barco se parte en dos.",
   "The lights go out, and the ship breaks in two.",
   "sea", ("SE PARTIÓ EN DOS", "IT BROKE IN TWO"), "scared", "shock", clock="02:17", meter=15, fx=["shake"], x=0.3,
   props=[{"type": "ship", "x": 0.7, "dy": -280, "scale": 0.8, "rot": -30, "rot0": -12}]),
 S("Dos y veinte: el Titanic desaparece. Más de mil quinientas personas quedan en el agua.",
   "Two twenty: the Titanic is gone. More than fifteen hundred people are left in the water.",
   "sea", ("+1.500 EN EL AGUA", "1,500+ IN THE WATER"), "shiver", "cold", clock="02:20", meter=10, pop_color="#FF3B30"),
 S("El agua está a dos grados bajo cero. Ahí, la mayoría no aguanta más de quince o treinta minutos.",
   "The water is twenty-eight degrees Fahrenheit. Most people can't last more than fifteen to thirty minutes.",
   "sea", ("AGUA A -2 °C", "28 °F WATER"), "shiver", "cold", meter=5, cam="zoom_in"),
 S("De los botes medio vacíos, solo uno vuelve a buscar gente.",
   "Of the half-empty lifeboats, only one goes back for people.",
   "sea", ("SOLO 1 BOTE VOLVIÓ", "ONLY 1 BOAT WENT BACK"), "scared", "sad", meter=5, x=0.3),
]
JOUGHIN = [
 S("Pero hubo un caso increíble: Charles Joughin, el jefe de panaderos.",
   "But there was an incredible case: Charles Joughin, the chief baker.",
   "deck", ("CHARLES JOUGHIN", "CHARLES JOUGHIN"), "stand", "smug", clock="01:30",
   actors=[npc("joughin", cloth="#F2F2F2", x=0.55, do="flex", face="smug"), P(x=0.25, do="think", face="normal")]),
 S("Mientras el barco se hundía, tiró sillas de cubierta al mar para que la gente flotara.",
   "As the ship sank, he threw deck chairs into the sea so people could float.",
   "deck", ("TIRÓ SILLAS AL MAR", "HE THREW CHAIRS OVERBOARD"), "stand", "normal", tilt=-6,
   actors=[{"id": "joughin", "x": 0.55, "do": "dig", "face": "angry"}]),
 S("Y según contó, se tomó unos buenos tragos de whisky.",
   "And by his own account, he had a few good drinks of whisky.",
   "deck", ("WHISKY", "WHISKY"), "stand", "normal", tilt=-8, actors=[{"id": "joughin", "x": 0.5, "do": "eat", "face": "happy"}]),
 S("Cuando la popa se hundió, bajó como en un ascensor. Dijo que casi ni se mojó la cabeza.",
   "When the stern went down, he rode it like an elevator. He said his head barely got wet.",
   "deck", ("COMO UN ASCENSOR", "LIKE AN ELEVATOR"), "stand", "normal", tilt=-14, tilt0=-9,
   actors=[{"id": "joughin", "x": 0.5, "do": "stand", "face": "smug"}]),
 S("Y aguantó unas dos horas en el agua helada, hasta que lo subieron a un bote. Sobrevivió.",
   "And he lasted about two hours in the freezing water until a boat pulled him in. He survived.",
   "sea", ("¡2 HORAS EN EL AGUA!", "2 HOURS IN THE WATER!"), "stand", "normal", pop_color="#34C759",
   actors=[{"id": "joughin", "x": 0.45, "do": "shiver", "face": "cold"}]),
 S("¿Fue el whisky? Probablemente no: el alcohol hace perder calor. Más bien tuvo una suerte enorme.",
   "Was it the whisky? Probably not: alcohol makes you lose heat. More likely, he was incredibly lucky.",
   "sea", ("¿EL WHISKY? NO", "THE WHISKY? NO"), "shrug", "smug", x=0.45),
 S("Y otra sobreviviente, Violet Jessop, estuvo en tres desastres de barcos hermanos... y sobrevivió a los tres.",
   "And another survivor, Violet Jessop, was on three sister-ship disasters... and survived all three.",
   "deck", ("'LA INHUNDIBLE'", "'MISS UNSINKABLE'"), "cheer", "happy",
   actors=[npc("violet", outfit="tunic", cloth="#E9E2F2", x=0.6, do="wave", face="happy", facing="left"), P(x=0.3, do="scared", face="shock")]),
]
RESCATE = [
 S("Cuatro y diez de la mañana: llega el Carpathia. Rescata a unas setecientas personas de los botes.",
   "Four ten a.m.: the Carpathia arrives. It rescues about seven hundred people from the lifeboats.",
   "sea", ("¡RESCATE!", "RESCUE!"), "cheer", "happy", time="dawn", clock="04:10", meter=60, x=0.3, pop_color="#34C759",
   props=[{"type": "ship", "x": 0.7, "dy": -300, "scale": 0.6}]),
 S("Murieron más de mil quinientas personas. Después de esto, la ley obligó a llevar botes para todos.",
   "More than fifteen hundred people died. After this, the law required lifeboats for everyone.",
   "deck", ("BOTES PARA TODOS", "BOATS FOR EVERYONE"), "stand", "sad", time="dawn", bg=DAY, props=boat(0.65), x=0.3),
 S("Y también nació una patrulla internacional que vigila icebergs en el Atlántico Norte. Sigue funcionando hoy.",
   "And an international patrol was created to watch for icebergs in the North Atlantic. It still runs today.",
   "iceberg", ("PATRULLA DE HIELO", "ICE PATROL"), "point", "happy", time="day", bg=["iceberg ocean", "iceberg"]),
 S("El barco quedó a casi cuatro kilómetros de profundidad. Lo encontraron recién en mil novecientos ochenta y cinco.",
   "The wreck lay almost two and a half miles deep. It wasn't found until nineteen eighty-five.",
   "sea", ("ENCONTRADO EN 1985", "FOUND IN 1985"), "point", "shock", x=0.3, bg=["deep ocean", "underwater dark"]),
 S("Y hoy unas bacterias se lo están comiendo de a poco. Algún día, el Titanic va a desaparecer.",
   "And today bacteria are slowly eating it. Someday, the Titanic will be gone.",
   "sea", ("BACTERIAS COMEHIERRO", "IRON-EATING BACTERIA"), "facepalm", "sad", bg=["deep ocean", "underwater dark"]),
]
FINAL = [
 S("¿Y vos? ¿Subías al primer bote o te quedabas en el barco? Dejalo en los comentarios.",
   "What about you? Would you take the first boat or stay on the ship? Tell me in the comments.",
   "deck", None, "think", "happy", time="dawn", bg=DAY, pk={"icon": "?"}),
 S("¡Dale like, compartilo con alguien que no se subiría al bote, y suscribite: el próximo viaje es al Coliseo romano!",
   "Smash like, share it with someone who wouldn't get in the boat, and subscribe: next trip is the Roman Colosseum!",
   "deck", None, "wave", "happy", time="dawn", bg=DAY, cta=True, x=0.3),
]

LONG = EMBARQUE + ERRORES + CHOQUE + [MIDCTA] + BOTES + HUNDIMIENTO + JOUGHIN + RESCATE + FINAL

# ------------------------------------------------------------------ datos extra (solo video largo)
EMBARQUE_X = [
 S("Lo construyeron en Belfast, Irlanda: miles de obreros trabajaron unos tres años.",
   "It was built in Belfast, Ireland: thousands of workers spent about three years on it.",
   "deck", ("HECHO EN BELFAST", "MADE IN BELFAST"), "flex", "happy", time="day", bg=DAY),
 S("Tenía cuatro chimeneas, pero la cuarta era casi decorativa: servía de ventilación y para verse más imponente.",
   "It had four funnels, but the fourth was mostly for show: it was for ventilation and to look more impressive.",
   "deck", ("LA 4ª CHIMENEA: DE ADORNO", "4TH FUNNEL: FOR SHOW"), "point", "smug", time="day", bg=DAY, x=0.25,
   props=[{"type": "ship", "x": 0.68, "dy": -300, "scale": 0.9}]),
 S("Una revista lo describió como prácticamente insumergible. Y la frase quedó.",
   "A magazine described it as practically unsinkable. And the phrase stuck.",
   "deck", ("'PRÁCTICAMENTE INSUMERGIBLE'", "'PRACTICALLY UNSINKABLE'"), "flex", "smug", time="day", bg=DAY),
 S("Viajaban algunos de los hombres más ricos del mundo, y en tercera, familias que emigraban a América.",
   "Some of the richest men in the world were aboard, and in third class, families emigrating to America.",
   "deck", None, "wave", "happy", time="day", bg=DAY,
   actors=[npc("rico", cloth="#1A1A1A", x=0.68, do="flex", face="smug", facing="left"), P(x=0.3, do="wave", face="happy")]),
 S("Y para moverse, quemaba más de seiscientas toneladas de carbón por día.",
   "And to move, it burned more than six hundred tons of coal a day.",
   "deck", ("600 TONELADAS DE CARBÓN", "600 TONS OF COAL"), "scared", "shock", time="day", bg=DAY),
 S("Al salir, casi choca con otro barco, el New York, que se soltó por la succión de sus hélices. Primer susto.",
   "Leaving port, it nearly hit another ship, the New York, pulled loose by its propellers' suction. First scare.",
   "deck", ("CASI CHOCA AL SALIR", "NEAR MISS AT DEPARTURE"), "scared", "shock", time="day", bg=DAY, x=0.25,
   props=[{"type": "ship", "x": 0.7, "dy": -300, "scale": 0.7}]),
]
ERRORES_X = [
 S("Ese domingo, el simulacro de botes salvavidas se suspendió. Casi nadie sabía qué bote le tocaba.",
   "That Sunday, the lifeboat drill was cancelled. Almost nobody knew which boat was theirs.",
   "deck", ("SIN SIMULACRO", "NO LIFEBOAT DRILL"), "shrug", "smug", time="sunset", bg=DAY, props=boat(0.68), x=0.3),
 S("Y un mito: no iban rápido para batir un récord. El Titanic no estaba hecho para ganarle a nadie en velocidad.",
   "And a myth: they weren't racing for a record. The Titanic wasn't built to beat anyone on speed.",
   "deck", ("MITO: EL RÉCORD", "MYTH: THE RECORD"), "facepalm", "smug", time="sunset", bg=DAY),
 S("A la noche, la temperatura baja casi a cero. Hace un frío terrible en cubierta.",
   "At night, the temperature drops to almost freezing. It's bitterly cold on deck.",
   "deck", ("CASI 0 °C", "NEAR FREEZING"), "shiver", "cold", clock="21:00", meter=70),
]
CHOQUE_X = [
 S("Y ojo: del iceberg se ve solo una parte. Cerca del noventa por ciento del hielo queda bajo el agua.",
   "And remember: you only see part of an iceberg. About ninety percent of the ice is underwater.",
   "iceberg", ("90% BAJO EL AGUA", "90% UNDERWATER"), "point", "shock", cam="zoom_out"),
 S("No fue un tajo gigante: fueron aberturas finitas que, todas juntas, sumaban más o menos un metro cuadrado.",
   "It wasn't a giant gash: it was thin openings that, all together, added up to about twelve square feet.",
   "deck", ("ABERTURAS FINITAS", "THIN OPENINGS"), "think", "shock", cam="zoom_in"),
 S("En las salas de calderas, el agua entraba tan rápido que los fogoneros tuvieron que escapar trepando.",
   "In the boiler rooms, water rushed in so fast the stokers had to climb out to escape.",
   "deck", ("EL AGUA ENTRA", "WATER RUSHING IN"), "flee", "scared", x=0.7, pk={"to": 0.2}, cam="pan_left"),
]
BOTES_X = [
 S("Te ponés el chaleco salvavidas. Era de corcho, duro e incómodo, y mucha gente no se lo quería poner.",
   "You put on your life jacket. It was made of cork, stiff and uncomfortable, and many didn't want to wear it.",
   "deck", ("CHALECO DE CORCHO", "CORK LIFE JACKET"), "flex", "happy", pk={"outfit": "lifejacket"}),
 S("Desde cubierta disparan ocho bengalas blancas al cielo.",
   "From the deck, they fire eight white distress rockets into the sky.",
   "deck", ("8 BENGALAS", "8 ROCKETS"), "point", "shock", fx=["flash"], cam="zoom_out"),
 S("Isidor e Ida Straus, dueños de una tienda famosa, se negaron a separarse. Se quedaron juntos en el barco.",
   "Isidor and Ida Straus, owners of a famous department store, refused to be separated. They stayed on board together.",
   "deck", ("JUNTOS HASTA EL FINAL", "TOGETHER TO THE END"), "stand", "sad",
   actors=[npc("isidor", x=0.6, do="stand", face="sad", facing="left"), npc("ida", outfit="tunic", cloth="#6B4C7A", x=0.72, do="stand", face="sad", facing="left"),
           P(x=0.3, do="stand", face="sad")]),
 S("Y el capitán Edward Smith se quedó en el barco hasta el final.",
   "And Captain Edward Smith stayed with his ship until the end.",
   "deck", ("EL CAPITÁN SE QUEDÓ", "THE CAPTAIN STAYED"), "stand", "sad",
   actors=[npc("smith", cloth="#1F2A44", x=0.55, do="stand", face="sad")]),
]
HUNDIMIENTO_X = [
 S("Mucha gente murió con el chaleco puesto: no se ahogaron, se congelaron.",
   "Many died wearing life jackets: they didn't drown, they froze.",
   "sea", ("EL FRÍO, NO EL AGUA", "THE COLD, NOT THE WATER"), "shiver", "cold", meter=5),
]
RESCATE_X = [
 S("Llegaron a Nueva York tres días después. En el puerto los esperaban decenas de miles de personas.",
   "They reached New York three days later. Tens of thousands of people were waiting at the docks.",
   "deck", ("NUEVA YORK", "NEW YORK"), "wave", "happy", time="day", bg=DAY),
 S("Dato curioso: también sobrevivieron tres perros. Dos pomeranias y un pequinés.",
   "Fun fact: three dogs survived too. Two Pomeranians and a Pekingese.",
   "deck", ("3 PERROS SOBREVIVIERON", "3 DOGS SURVIVED"), "cheer", "happy", time="day", bg=DAY),
 S("La última sobreviviente, Millvina Dean, tenía dos meses cuando viajó. Vivió hasta dos mil nueve.",
   "The last survivor, Millvina Dean, was two months old on the voyage. She lived until two thousand nine.",
   "deck", ("ÚLTIMA SOBREVIVIENTE", "LAST SURVIVOR"), "stand", "happy", time="day", bg=DAY),
]
GUIA = [
 S("Resumen: cómo sobrevivir al Titanic, paso a paso.",
   "Recap: how to survive the Titanic, step by step.",
   "deck", ("CÓMO SOBREVIVIR", "HOW TO SURVIVE"), "flex", "smug", time="dawn", bg=DAY, cam="zoom_in", meter=100, clock="24:00"),
 S("Uno: pasaje de primera clase. Suena injusto, pero cambiaba muchísimo tus chances.",
   "One: a first-class ticket. Sounds unfair, but it changed your odds a lot.",
   "deck", ("1. PRIMERA CLASE", "1. FIRST CLASS"), "point", "smug", time="dawn", bg=DAY),
 S("Dos: apenas sentís el golpe, abrigate con todo lo que tengas y ponete el chaleco.",
   "Two: the moment you feel the bump, put on every warm thing you own, plus the life jacket.",
   "deck", ("2. ABRIGATE", "2. BUNDLE UP"), "shiver", "cold", time="dawn", bg=DAY, pk={"outfit": "lifejacket"}),
 S("Tres: no esperes. Los primeros botes se fueron casi vacíos.",
   "Three: don't wait. The first lifeboats left almost empty.",
   "deck", ("3. NO ESPERES", "3. DON'T WAIT"), "flee", "scared", time="dawn", bg=DAY, x=0.7, pk={"to": 0.3}, props=boat(0.2)),
 S("Cuatro: andá a estribor, el lado derecho, donde dejaban subir a hombres.",
   "Four: head to starboard, the right side, where men were allowed in.",
   "deck", ("4. ESTRIBOR", "4. STARBOARD"), "point", "happy", time="dawn", bg=DAY, props=boat(0.68), x=0.3),
 S("Y cinco: si caés al agua, subite a algo que flote. Unos treinta hombres se salvaron arriba de un bote plegable dado vuelta.",
   "And five: if you end up in the water, climb onto anything that floats. About thirty men survived on an overturned collapsible boat.",
   "sea", ("5. SUBITE A ALGO", "5. GET ON SOMETHING"), "shiver", "cold", time="dawn", x=0.4),
]
LONG = EMBARQUE + EMBARQUE_X + ERRORES[:1] + ERRORES_X[:2] + ERRORES[1:] + ERRORES_X[2:] + CHOQUE[:1] + CHOQUE_X[:1] + CHOQUE[1:3] \
    + CHOQUE_X[1:] + CHOQUE[3:] + [MIDCTA] + BOTES[:2] + BOTES_X[:1] + BOTES[2:6] + BOTES_X[1:2] + BOTES[6:9] + BOTES_X[2:] \
    + BOTES[9:] + HUNDIMIENTO + HUNDIMIENTO_X + JOUGHIN + RESCATE[:2] + RESCATE_X + RESCATE[2:] + GUIA + FINAL

MAS_EMB = [
 S("Su nombre completo era RMS Titanic: Royal Mail Ship. También llevaba el correo entre Europa y América.",
   "Its full name was RMS Titanic: Royal Mail Ship. It also carried mail between Europe and America.",
   "deck", ("RMS = BARCO DEL CORREO", "RMS = ROYAL MAIL SHIP"), "hold", "happy", time="day", bg=DAY),
 S("Tenía médico, biblioteca, peluquería y hasta una central de teléfonos interna.",
   "It had a doctor, a library, a barber shop and even an internal telephone switchboard.",
   "deck", ("¡TELÉFONOS EN 1912!", "PHONES IN 1912!"), "think", "happy", time="day", bg=DAY, pk={"icon": "idea"}),
 S("Y tenía hermanos: el Olympic navegó más de veinte años. El Britannic se hundió en la Primera Guerra Mundial.",
   "And it had sisters: the Olympic sailed for over twenty years. The Britannic sank in World War One.",
   "deck", ("3 BARCOS HERMANOS", "3 SISTER SHIPS"), "point", "normal", time="day", bg=DAY, x=0.25,
   props=[{"type": "ship", "x": 0.7, "dy": -300, "scale": 0.7}]),
]
MAS_ERR = [
 S("Los operadores de radio ni siquiera eran tripulación: trabajaban para la empresa Marconi.",
   "The radio operators weren't even crew: they worked for the Marconi company.",
   "deck", ("OPERADORES DE MARCONI", "MARCONI OPERATORS"), "think", "normal", clock="20:00"),
 S("Y esa noche estaban tapados de mensajes privados de pasajeros ricos que querían mandar telegramas.",
   "And that night they were buried in private telegrams from wealthy passengers.",
   "deck", ("TAPADOS DE TELEGRAMAS", "BURIED IN TELEGRAMS"), "facepalm", "sad"),
]
MAS_CHO = [
 S("El vigía Frederick Fleet toca la campana tres veces y llama al puente: ¡Iceberg adelante!",
   "Lookout Frederick Fleet rings the bell three times and calls the bridge: Iceberg, right ahead!",
   "iceberg", ("3 CAMPANADAS", "3 BELLS"), "scared", "shock", fx=["shake"], cam="zoom_in"),
]
MAS_BOT = [
 S("Abajo, muchos pasajeros de tercera se pierden: el barco era un laberinto de pasillos y escaleras.",
   "Below, many third-class passengers get lost: the ship was a maze of corridors and stairs.",
   "deck", ("UN LABERINTO", "A MAZE"), "think", "scared", pk={"icon": "?"}),
 S("Los últimos botes eran plegables, con costados de lona. El último bajó a las dos y cinco.",
   "The last boats were collapsibles, with canvas sides. The last one went down at two oh five.",
   "deck", ("ÚLTIMO BOTE: 2:05", "LAST BOAT: 2:05"), "scared", "shock", clock="02:05", props=boat(0.65), x=0.3),
 S("Las luces siguieron prendidas casi hasta el final: los ingenieros se quedaron abajo con los generadores.",
   "The lights stayed on almost to the end: the engineers stayed below with the generators.",
   "deck", ("LOS INGENIEROS SE QUEDARON", "THE ENGINEERS STAYED"), "stand", "sad", tilt=-6),
 S("Ninguno de ellos sobrevivió. Gracias a ellos, la radio pudo pedir ayuda hasta el último minuto.",
   "None of them survived. Thanks to them, the radio could call for help until the last minute.",
   "deck", ("HÉROES", "HEROES"), "stand", "sad", tilt=-7),
]
LONG = EMBARQUE[:6] + MAS_EMB + EMBARQUE[6:] + EMBARQUE_X + ERRORES[:1] + ERRORES_X[:2] + MAS_ERR + ERRORES[1:] + ERRORES_X[2:] \
    + CHOQUE[:1] + MAS_CHO + CHOQUE_X[:1] + CHOQUE[1:3] + CHOQUE_X[1:] + CHOQUE[3:] + [MIDCTA] + BOTES[:2] + BOTES_X[:1] \
    + BOTES[2:6] + BOTES_X[1:2] + BOTES[6:9] + MAS_BOT[:2] + BOTES_X[2:] + BOTES[9:] + MAS_BOT[2:] + HUNDIMIENTO \
    + HUNDIMIENTO_X + JOUGHIN + RESCATE[:2] + RESCATE_X + RESCATE[2:] + GUIA + FINAL


END_SHORT = ("¿Vos sobrevivías? ¡Dale like, compartilo y suscribite! El video completo está en el canal.",
             "Would you survive? Smash like, share it and subscribe! The full video is on the channel.")
MID_SHORT = ("¡Suscribite para más videos y no te pierdas nada de este canal!",
             "Subscribe for more videos and don't miss anything on this channel!")


def short(items, mid_after, first=None):
    segs = copy.deepcopy(items)
    if first:
        segs[0] = (first[0], first[1], segs[0][2])
    m = S(*MID_SHORT, scene=segs[mid_after][2]["scene"], do="cheer", face="happy", cta=True)
    for k in ("bg", "time"):
        if segs[mid_after][2].get(k):
            m[2][k] = segs[mid_after][2][k]
    segs.insert(mid_after + 1, m)
    e = S(*END_SHORT, scene=segs[-1][2]["scene"], do="wave", face="happy", cta=True)
    for k in ("bg", "time"):
        if segs[-1][2].get(k):
            e[2][k] = segs[-1][2][k]
    segs.append(e)
    return segs


SHORTS = [
 dict(title=("¿Sobrevivirías al Titanic?", "Could You Survive the Titanic?"),
      hook=("¿SOBREVIVIRÍAS AL TITANIC?", "COULD YOU SURVIVE THE TITANIC?"),
      sdesc=("Iceberg, botes para la mitad y agua a -2 °C. El truco que te salvaba es real.",
             "An iceberg, boats for half and 28 °F water. The trick that saved you is real."),
      music="volatile-reaction",
      segs=short([CHOQUE[0], CHOQUE[3], BOTES[2], BOTES[3], BOTES[4], HUNDIMIENTO[0], HUNDIMIENTO[3], RESCATE[0]], 3,
                 first=("Una máquina del tiempo te deja en el Titanic. Veintitrés cuarenta: ¡iceberg adelante!",
                        "A time machine drops you on the Titanic. Eleven forty p.m.: iceberg, right ahead!"))),
 dict(title=("El panadero que sobrevivió al Titanic con whisky", "The Baker Who Survived the Titanic on Whisky"),
      hook=("SOBREVIVIÓ 2 HORAS EN EL AGUA HELADA", "HE SURVIVED 2 HOURS IN ICY WATER"),
      sdesc=("Charles Joughin, jefe de panaderos del Titanic, y la mujer que sobrevivió a tres naufragios.",
             "Charles Joughin, the Titanic's chief baker, and the woman who survived three shipwrecks."),
      music="sneaky-snitch",
      segs=short([HUNDIMIENTO[3]] + JOUGHIN, 3,
                 first=("En el Titanic, el agua estaba a dos grados bajo cero. La mayoría no aguantó ni media hora.",
                        "When the Titanic sank, the water was twenty-eight degrees. Most didn't last half an hour."))),
 dict(title=("Los errores que hundieron al Titanic", "The Mistakes That Sank the Titanic"),
      hook=("LOS ERRORES QUE HUNDIERON AL TITANIC", "THE MISTAKES THAT SANK THE TITANIC"),
      sdesc=("Avisos ignorados, vigías sin binoculares y botes para la mitad. Todo real.",
             "Ignored warnings, lookouts without binoculars and boats for half. All real."),
      music="sneaky-snitch",
      segs=short([EMBARQUE[6]] + ERRORES[1:] + [CHOQUE[0]], 2,
                 first=("El Titanic llevaba solo veinte botes salvavidas: lugar para la mitad de la gente.",
                        "The Titanic carried only twenty lifeboats: room for half the people."))),
]
META = {
 "es": dict(id="2026-12-16-titanic", channel="stickman-es", title="¿Sobrevivirías al Titanic? Minuto a minuto",
            hook="¿SOBREVIVIRÍAS AL TITANIC?", thumbnail_text="¿TE SALVABAS?", thumb_text=["¿TE", "SALVABAS?"],
            description="Palito sube al Titanic en 1912 y tiene que sobrevivir a la noche del iceberg, minuto a minuto: los avisos ignorados, los vigías sin binoculares, los botes para la mitad, el truco del lado de estribor y el panadero que aguantó dos horas en el agua helada. Todo con datos reales.\n\n¿Subías al primer bote o te quedabas? Comentalo.",
            hashtags=["#stickman", "#titanic", "#historia", "#curiosidades", "#sobrevivir", "#datoscuriosos", "#animacion", "#iceberg", "#1912", "#naufragio", "#historiareal", "#misterios", "#barcos", "#shorts"],
            tags=["stickman", "titanic", "sobrevivirías al titanic", "hundimiento del titanic", "iceberg", "1912", "botes salvavidas", "charles joughin", "violet jessop", "carpathia", "californian", "sos", "historia", "curiosidades", "datos curiosos", "stickman vs la historia", "animación", "minuto a minuto", "qué pasaría si", "máquina del tiempo", "naufragio", "historia real", "titanic 1912", "cómo sobrevivir", "capitán smith", "isidor straus", "millvina dean", "thomas andrews", "insumergible"]),
 "en": dict(id="2026-12-16-titanic", channel="stickman-en", title="Could You Survive the Titanic? Minute by Minute",
            hook="COULD YOU SURVIVE THE TITANIC?", thumbnail_text="WOULD YOU MAKE IT?", thumb_text=["WOULD YOU", "MAKE IT?"],
            description="Stickman boards the Titanic in 1912 and has to survive the night of the iceberg, minute by minute: ignored warnings, lookouts without binoculars, lifeboats for half, the starboard-side trick and the baker who lasted two hours in icy water. All real facts.\n\nWould you take the first boat or stay? Tell me in the comments.",
            hashtags=["#stickman", "#titanic", "#history", "#facts", "#survival", "#funfacts", "#animation", "#iceberg", "#1912", "#shipwreck", "#truestory", "#mystery", "#ships", "#shorts"],
            tags=["stickman", "titanic", "could you survive the titanic", "titanic sinking", "iceberg", "1912", "lifeboats", "charles joughin", "violet jessop", "carpathia", "californian", "sos", "history", "history facts", "fun facts", "stickman vs history", "animation", "minute by minute", "what if", "time machine", "shipwreck", "true story", "titanic 1912", "how to survive", "captain smith", "isidor straus", "millvina dean", "thomas andrews", "unsinkable"]),
}


def build(items, li):
    out = []
    for es, en, k in items:
        s = {"text": (es, en)[li]}
        for kk, v in k.items():
            s[kk] = v[li] if kk == "pop" else copy.deepcopy(v)
        out.append(s)
    return out


for li, lang in enumerate(("es", "en")):
    m = META[lang]
    segs = build(LONG, li)
    d = {"id": m["id"], "channel": m["channel"], "engine": "stickman", "title": m["title"], "hook": m["hook"],
         "thumbnail_text": m["thumbnail_text"], "music": "volatile-reaction", "voice_rate": "+6%",
         "stick_thumb": {"scene": "iceberg", "text": m["thumb_text"], "actors": [
             {"type": "stickman", "outfit": "lifejacket", "x": 0.62, "do": "scared", "face": "shock"}]},
         "description": m["description"], "hashtags": m["hashtags"], "tags": m["tags"], "segments": segs, "shorts": []}
    for sh in SHORTS:
        d["shorts"].append({"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li],
                            "music": sh["music"], "segments": build(sh["segs"], li)})
    fn = ROOT / f"{m['channel']}-titanic.json"
    fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print(fn.name, len(segs), sum(len(s["text"].split()) for s in segs), [len(s["segments"]) for s in d["shorts"]])

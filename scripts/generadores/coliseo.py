"""Guion stickman: ¿Sobrevivirías como gladiador en el Coliseo? (video largo + 3 Shorts)."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "pruebas"
COL = ["colosseum rome", "colosseum"]
ROME = ["roman forum ruins", "ancient rome ruins", "roman ruins"]
UNDER = ["colosseum underground", "colosseum hypogeum", "ancient tunnel"]


def P(**k):
    return {"id": "palito", "type": "stickman", "outfit": "tunic", **k}


def glad(i, **k):
    return {"id": i, "type": "stickman", "outfit": "tunic", "band": "none", "cloth": "#8E2B2B", **k}


def S(es, en, scene="arena", pop=None, do="stand", face="normal", x=0.45, **k):
    actors = k.pop("actors", None) or [P(x=x, do=do, face=face, **k.pop("pk", {}))]
    d = dict(scene=scene, cam=k.pop("cam", "close"), actors=actors, **k)
    if pop:
        d["pop"] = pop
    if "bg" not in d and scene == "arena":
        d["bg"] = COL
    if d.get("bg") is None and scene == "rome":
        d["bg"] = ROME
    if d.get("bg") is None and scene == "cave":
        d["bg"] = UNDER
        d.setdefault("ai", "underground stone tunnels beneath the Roman Colosseum with wooden lifts, animal cages and torches")
    if scene == "sea":
        d.setdefault("ai", "the Roman Colosseum arena flooded with water for a naval battle, small Roman ships, crowd in the stands")
    return (es, en, d)


LLEGADA = [
 S("Una máquina del tiempo te deja en Roma, en el año ochenta. Están inaugurando el Coliseo.",
   "A time machine drops you in Rome, in the year eighty. The Colosseum is opening.",
   "rome", ("¿SOBREVIVIRÍAS COMO GLADIADOR?", "COULD YOU SURVIVE AS A GLADIATOR?"), "jump", "happy", cam="zoom_in",
   clock="08:00", meter=100, fx=["flash"], pk={"type": "stickman", "outfit": "tunic", "cloth": "#C9A46A", "hops": 1}),
 S("El emperador Tito organiza cien días de juegos para celebrarlo.",
   "Emperor Titus throws one hundred days of games to celebrate.",
   "rome", ("100 DÍAS DE JUEGOS", "100 DAYS OF GAMES"), "cheer", "happy"),
 S("Entraban unas cincuenta mil personas. Y la entrada era gratis: la pagaba el emperador.",
   "About fifty thousand people fit inside. And entry was free: the emperor paid.",
   "arena", ("50.000 PERSONAS", "50,000 PEOPLE"), "point", "shock", cam="zoom_out"),
 S("Tu entrada tenía número de puerta, de sector y de fila. Había ochenta entradas numeradas.",
   "Your ticket had a gate, section and row number. There were eighty numbered entrances.",
   "rome", ("80 ENTRADAS", "80 ENTRANCES"), "think", "happy", pk={"icon": "idea"}),
 S("Y si había mucho sol, marineros de la flota desplegaban un toldo gigante sobre el público: el velario.",
   "And if it was too sunny, sailors from the navy rolled out a giant awning over the crowd: the velarium.",
   "arena", ("TECHO RETRÁCTIL", "RETRACTABLE ROOF"), "shrug", "smug"),
 S("Lo construyeron en unos diez años, con miles de trabajadores y prisioneros de guerra.",
   "It was built in about ten years, by thousands of workers and prisoners of war.",
   "rome", ("10 AÑOS", "10 YEARS"), "facepalm", "sad"),
]
PROGRAMA = [
 S("Un día de juegos tenía programa. A la mañana: cacerías de animales.",
   "A day at the games had a schedule. In the morning: animal hunts.",
   "arena", ("MAÑANA: ANIMALES", "MORNING: ANIMALS"), "scared", "shock", clock="09:00",
   actors=[P(x=0.25, do="scared", face="shock"), {"id": "leo", "type": "lion", "x": 0.72, "do": "roar", "facing": "left"}]),
 S("Traían leones, leopardos, osos, elefantes y hasta hipopótamos y cocodrilos.",
   "They brought lions, leopards, bears, elephants and even hippos and crocodiles.",
   "arena", ("¡HIPOPÓTAMOS!", "HIPPOS!"), "point", "shock",
   actors=[P(x=0.25, do="point", face="shock"), {"id": "leo", "x": 0.72, "do": "idle", "facing": "left"}]),
 S("Solo en los juegos de inauguración murieron unos nueve mil animales.",
   "In the opening games alone, about nine thousand animals died.",
   "arena", ("9.000 ANIMALES", "9,000 ANIMALS"), "stand", "sad", pop_color="#FF3B30"),
 S("Dato extra: el piso de madera estaba cubierto de arena para absorber la sangre. En latín, arena se decía 'harena'. De ahí viene la palabra.",
   "Bonus fact: the wooden floor was covered in sand to soak up blood. In Latin, sand was 'harena'. That's where the word arena comes from.",
   "arena", ("ARENA = 'HARENA'", "ARENA = 'SAND'"), "think", "happy", pk={"icon": "idea"}),
 S("Al mediodía, ejecuciones. Y a la tarde, lo que todos esperaban: los gladiadores.",
   "At midday, executions. And in the afternoon, what everyone came for: the gladiators.",
   "arena", ("TARDE: GLADIADORES", "AFTERNOON: GLADIATORS"), "flex", "angry", clock="14:00", pk={"prop": "spear"}),
 S("Según los cronistas, al principio hasta inundaban la arena para hacer batallas navales.",
   "According to ancient writers, at first they even flooded the arena for naval battles.",
   "sea", ("¡BATALLAS NAVALES!", "NAVAL BATTLES!"), "shiver", "shock", time="day", bg=COL),
]
ESCUELA = [
 S("Pero vos no viniste a mirar. Te anotaron en una escuela de gladiadores: el Ludus Magnus.",
   "But you're not here to watch. You've been signed up at a gladiator school: the Ludus Magnus.",
   "rome", ("LUDUS MAGNUS", "LUDUS MAGNUS"), "scared", "shock", clock="10:00", meter=80, pk={"outfit": "tunic", "cloth": "#8E2B2B"}),
 S("Estaba pegada al Coliseo, y un túnel la conectaba directo con la arena.",
   "It was right next to the Colosseum, and a tunnel led straight into the arena.",
   "cave", ("TÚNEL A LA ARENA", "TUNNEL TO THE ARENA"), "walk", "scared", x=0.7, pk={"to": 0.3}),
 S("La mayoría de los gladiadores eran esclavos o prisioneros. Pero algunos eran voluntarios que firmaban por plata y fama.",
   "Most gladiators were slaves or prisoners. But some were volunteers who signed up for money and fame.",
   "rome", ("ALGUNOS ERAN VOLUNTARIOS", "SOME VOLUNTEERED"), "think", "normal"),
 S("Te entrenan con una espada de madera. Y te dan de comer... cebada y porotos.",
   "They train you with a wooden sword. And they feed you... barley and beans.",
   "rome", ("CEBADA Y POROTOS", "BARLEY AND BEANS"), "hold", "sad", pk={"prop": "stick"}),
 S("Los análisis de huesos de gladiadores muestran que comían casi solo plantas. Les decían 'los hombres de cebada'.",
   "Bone analysis of gladiators shows they ate mostly plants. They were called 'barley men'.",
   "rome", ("'HOMBRES DE CEBADA'", "'BARLEY MEN'"), "eat", "eat", pk={"prop": "berries"}),
 S("¿Por qué? Un poco de grasa protegía los órganos de los cortes. Ser flaco no convenía.",
   "Why? A layer of fat protected their organs from cuts. Being skinny was a bad idea.",
   "rome", ("LA GRASA PROTEGÍA", "FAT PROTECTED THEM"), "flex", "smug"),
 S("Y para los huesos tomaban una bebida asquerosa: ceniza de plantas mezclada con agua.",
   "And for their bones they drank something gross: plant ash mixed with water.",
   "rome", ("BEBIDA DE CENIZA", "ASH DRINK"), "facepalm", "sad"),
]
MIDCTA = S("¡Ey! Si te está gustando, suscribite para no perderte ningún viaje de Palito. ¡Y dale like!",
           "Hey! If you're enjoying this, subscribe so you never miss a Stickman trip. And hit like!",
           "rome", None, "cheer", "happy", cta=True, x=0.3)
TIPOS = [
 S("Ahora elegí tu tipo de gladiador. Había más de diez estilos distintos.",
   "Now pick your gladiator type. There were more than ten different styles.",
   "rome", ("+10 ESTILOS", "10+ STYLES"), "think", "happy", meter=80, pk={"icon": "?"}),
 S("El reciario peleaba casi sin armadura: solo con una red y un tridente.",
   "The retiarius fought with almost no armor: just a net and a trident.",
   "arena", ("RECIARIO: RED Y TRIDENTE", "RETIARIUS: NET & TRIDENT"), "hold", "smug", pk={"prop": "spear"}),
 S("Y su rival típico era el secutor, con un casco liso y redondo para que la red resbalara.",
   "And his usual rival was the secutor, with a smooth, round helmet so the net would slip off.",
   "arena", ("SECUTOR: CASCO LISO", "SECUTOR: SMOOTH HELMET"), "stand", "normal",
   actors=[P(x=0.3, do="hold", face="smug", prop="spear"), glad("secutor", x=0.7, do="flex", face="angry", facing="left")]),
 S("Elegís reciario: sos más rápido. Pero si perdés la red, estás en problemas.",
   "You pick retiarius: you're faster. But if you lose the net, you're in trouble.",
   "arena", None, "point", "happy", meter=75, pk={"prop": "spear"}),
]
COMBATE = [
 S("Llega el día. Suena la música: había cuernos y hasta un órgano de agua.",
   "Fight day. The music starts: horns, and even a water organ.",
   "arena", ("¡ÓRGANO DE AGUA!", "A WATER ORGAN!"), "scared", "shock", clock="15:00", meter=70, cam="zoom_out"),
 S("Subís a la arena por un ascensor. Abajo del Coliseo había un laberinto de túneles con montacargas.",
   "You come up into the arena on an elevator. Under the Colosseum was a maze of tunnels with lifts.",
   "cave", ("¡ASCENSORES!", "ELEVATORS!"), "jump", "shock", pk={"hops": 1}),
 S("Por esos mismos montacargas aparecían de golpe los animales, por trampas en el piso.",
   "Through those same lifts, animals suddenly popped up through trapdoors in the floor.",
   "arena", ("TRAMPAS EN EL PISO", "TRAPDOORS"), "scared", "scared", fx=["shake"],
   actors=[P(x=0.25, do="scared", face="scared"), {"id": "leo", "type": "lion", "x": 0.75, "do": "roar", "facing": "left"}]),
 S("Cincuenta mil personas gritan. Y en la pelea hay árbitro: sí, los gladiadores tenían árbitro.",
   "Fifty thousand people scream. And there's a referee: yes, gladiators had referees.",
   "arena", ("HABÍA ÁRBITRO", "THERE WAS A REFEREE"), "stand", "normal",
   actors=[P(x=0.25, do="hold", face="scared", prop="spear"), {"id": "arbitro", "type": "stickman", "outfit": "tunic", "cloth": "#FFFFFF", "band": "none",
           "x": 0.5, "do": "point", "face": "angry"}, glad("secutor", x=0.78, do="flex", face="angry", facing="left")]),
 S("Pelean. Tirás la red... ¡y la esquiva!",
   "You fight. You throw the net... and he dodges it!",
   "arena", None, "throw", "angry", fx=["shake"],
   actors=[P(x=0.3, do="throw", face="angry", prop="rock"), glad("secutor", x=0.75, do="jump", face="angry", facing="left", hops=1)]),
 S("Ahora él ataca. Corrés en círculos: el reciario sobrevivía moviéndose.",
   "Now he attacks. You run in circles: a retiarius survived by moving.",
   "arena", ("¡MOVETE!", "KEEP MOVING!"), "flee", "scared", cam="pan_left", meter=40,
   actors=[P(x=0.6, to=-0.2, do="flee"), glad("secutor", x=1.1, to=0.35, do="chase", facing="left")]),
 S("Te caés. Se termina. El público decide.",
   "You fall. It's over. The crowd decides.",
   "arena", ("EL PÚBLICO DECIDE", "THE CROWD DECIDES"), "trip", "shock", meter=20, pop_color="#FF3B30"),
]
MITOS = [
 S("Y acá un mito: el pulgar para abajo. Hoy no sabemos bien qué gesto pedía la muerte.",
   "And here's a myth: the thumbs down. Today we don't really know which gesture meant death.",
   "arena", ("MITO: EL PULGAR", "MYTH: THE THUMB"), "lie", "shock"),
 S("Y otro: la mayoría de las peleas no terminaban en muerte. Un gladiador entrenado costaba muchísimo.",
   "And another: most fights didn't end in death. A trained gladiator was very expensive.",
   "arena", ("NO SIEMPRE MORÍAN", "NOT ALWAYS TO THE DEATH"), "stand", "happy", pop_color="#34C759"),
 S("Peleaste bien, así que el público grita '¡missus!': te perdonan. ¡Sobrevivís!",
   "You fought well, so the crowd shouts 'missus!': you're spared. You survive!",
   "arena", ("¡MISSUS! PERDONADO", "MISSUS! SPARED"), "cheer", "happy", meter=70, pop_color="#34C759"),
 S("Los gladiadores eran ídolos. En Pompeya hay grafitis que dicen que uno volvía locas a las chicas.",
   "Gladiators were celebrities. In Pompeii, graffiti says one made all the girls swoon.",
   "rome", ("ÍDOLOS DE ROMA", "ROME'S CELEBRITIES"), "flex", "smug"),
 S("Hasta un emperador, Cómodo, bajaba a la arena a pelear como gladiador.",
   "Even an emperor, Commodus, came down to fight in the arena as a gladiator.",
   "arena", ("UN EMPERADOR GLADIADOR", "AN EMPEROR GLADIATOR"), "scared", "shock"),
 S("Y un dato raro: algunos romanos creían que la sangre de gladiador curaba enfermedades.",
   "And a weird fact: some Romans believed gladiator blood could cure illness.",
   "rome", ("SANGRE 'MEDICINAL'", "'HEALING' BLOOD"), "facepalm", "sad"),
 S("Si ganabas muchas veces, podías recibir la espada de madera, el rudis. Significaba libertad.",
   "If you won enough times, you could receive the wooden sword, the rudis. It meant freedom.",
   "arena", ("RUDIS = LIBERTAD", "RUDIS = FREEDOM"), "cheer", "happy", pk={"prop": "stick"}, pop_color="#34C759"),
 S("Pero la mayoría de los gladiadores no llegaba a los treinta años.",
   "But most gladiators didn't make it to thirty.",
   "rome", ("POCOS LLEGABAN A 30", "FEW REACHED 30"), "stand", "sad"),
]
DESPUES = [
 S("Los combates de gladiadores dejaron de hacerse a comienzos del siglo cinco.",
   "Gladiator fights stopped in the early fifth century.",
   "arena", ("FIN: SIGLO V", "THE END: 5TH CENTURY"), "think", "normal", time="sunset", clock="20:00"),
 S("Después, terremotos lo dañaron y durante siglos lo usaron como cantera: sus piedras están en otros edificios de Roma.",
   "Later, earthquakes damaged it, and for centuries it was used as a quarry: its stones are in other Roman buildings.",
   "arena", ("USADO COMO CANTERA", "USED AS A QUARRY"), "facepalm", "sad", time="sunset"),
 S("¿Ves esos agujeros en las paredes? Son de cuando arrancaron las grampas de metal que unían las piedras.",
   "See those holes in the walls? They're from when people pried out the metal clamps holding the stones together.",
   "arena", ("AGUJEROS DE GRAMPAS", "CLAMP HOLES"), "point", "shock", time="sunset"),
 S("Hoy es una de las siete maravillas del mundo moderno, y lo visitan millones de personas por año.",
   "Today it's one of the New Seven Wonders of the World, visited by millions every year.",
   "arena", ("MARAVILLA DEL MUNDO", "WORLD WONDER"), "wave", "happy", time="day"),
]
GUIA = [
 S("Resumen: cómo sobrevivir como gladiador.",
   "Recap: how to survive as a gladiator.",
   "rome", ("CÓMO SOBREVIVIR", "HOW TO SURVIVE"), "flex", "smug", meter=100, clock="24:00", cam="zoom_in"),
 S("Uno: entrená y comé bien. Ser caro de reemplazar era tu mejor seguro de vida.",
   "One: train and eat well. Being expensive to replace was your best life insurance.",
   "rome", ("1. SÉ VALIOSO", "1. BE VALUABLE"), "flex", "happy"),
 S("Dos: dale show al público. Si te querían, te perdonaban.",
   "Two: give the crowd a show. If they loved you, they spared you.",
   "arena", ("2. DALE SHOW", "2. PUT ON A SHOW"), "cheer", "happy"),
 S("Y tres: no te pelees con un emperador. Nunca.",
   "And three: never fight an emperor. Ever.",
   "arena", ("3. NUNCA AL EMPERADOR", "3. NEVER THE EMPEROR"), "shrug", "smug"),
]
FINAL = [
 S("¿Y vos? ¿Qué gladiador hubieras sido? Dejalo en los comentarios.",
   "What about you? Which gladiator would you have been? Tell me in the comments.",
   "arena", None, "think", "happy", pk={"icon": "?"}),
 S("¡Dale like, compartilo con tu amigo más gladiador, y suscribite: el próximo viaje es a la Edad Media!",
   "Smash like, share it with your most gladiator friend, and subscribe: next trip is the Middle Ages!",
   "arena", None, "wave", "happy", cta=True, x=0.3),
]

ORIGEN = [
 S("Dato uno: el Coliseo se construyó donde antes estaba el lago privado de Nerón, en el jardín de su palacio.",
   "Fact one: the Colosseum was built where Nero's private lake used to be, in the garden of his palace.",
   "rome", ("EL LAGO DE NERÓN", "NERO'S LAKE"), "point", "shock"),
 S("Al lado había una estatua gigante de Nerón, el Coloso. Y de ahí viene, probablemente, el nombre Coliseo.",
   "Next to it stood a giant statue of Nero, the Colossus. That's probably where the name Colosseum comes from.",
   "rome", ("EL COLOSO", "THE COLOSSUS"), "think", "happy", pk={"icon": "idea"}),
 S("Y se pagó, en buena parte, con el botín que Roma trajo de su guerra en Judea.",
   "And it was paid for, largely, with the loot Rome brought back from its war in Judea.",
   "rome", ("PAGADO CON UN BOTÍN", "PAID WITH WAR LOOT"), "shrug", "smug"),
 S("Pero su nombre real era Anfiteatro Flavio, por la familia del emperador.",
   "But its real name was the Flavian Amphitheatre, after the emperor's family.",
   "arena", ("ANFITEATRO FLAVIO", "FLAVIAN AMPHITHEATRE"), "stand", "smug"),
 S("Medía casi cincuenta metros de alto: como un edificio de quince pisos, hecho con piedra, ladrillo y hormigón romano.",
   "It was almost fifty meters tall: like a fifteen-story building, made of stone, brick and Roman concrete.",
   "arena", ("15 PISOS", "15 STORIES"), "jump", "shock", cam="zoom_out", pk={"hops": 1}),
]
PUBLICO = [
 S("Ahora, ¿dónde te sentás? Eso dependía de quién eras.",
   "Now, where do you sit? That depended on who you were.",
   "rome", ("¿DÓNDE TE SENTÁS?", "WHERE DO YOU SIT?"), "think", "normal", pk={"icon": "?"}),
 S("Abajo, cerca de la arena, los senadores, con sus nombres grabados en los asientos.",
   "Down front, near the arena, the senators, with their names carved into the seats.",
   "arena", ("SENADORES ADELANTE", "SENATORS UP FRONT"), "point", "smug"),
 S("Y arriba de todo, lejísimos y parados, los más pobres, los esclavos y las mujeres.",
   "And at the very top, far away and often standing, the poorest, the slaves and the women.",
   "arena", ("LOS POBRES, ARRIBA", "THE POOR, AT THE TOP"), "facepalm", "sad"),
 S("A veces el emperador hacía tirar regalos al público: comida, monedas o fichas para premios.",
   "Sometimes the emperor had gifts thrown to the crowd: food, coins or tokens for prizes.",
   "arena", ("¡REGALOS AL PÚBLICO!", "FREE GIFTS!"), "cheer", "happy", fx=["flash"]),
 S("Y la gente apostaba plata a qué gladiador iba a ganar. Las apuestas ya existían hace dos mil años.",
   "And people bet money on which gladiator would win. Betting already existed two thousand years ago.",
   "rome", ("APUESTAS", "BETTING"), "shrug", "smug"),
]
VIDA = [
 S("Antes de pelear, los gladiadores hacían un juramento: aceptaban ser quemados, encadenados, golpeados o morir por la espada.",
   "Before fighting, gladiators swore an oath: they accepted being burned, chained, beaten or killed by the sword.",
   "rome", ("EL JURAMENTO", "THE OATH"), "scared", "scared"),
 S("Pero también tenían médicos. Galeno, uno de los médicos más famosos de la historia, empezó curando gladiadores.",
   "But they also had doctors. Galen, one of history's most famous doctors, started out treating gladiators.",
   "rome", ("MÉDICO DE GLADIADORES", "GLADIATOR DOCTOR"), "think", "happy"),
 S("En Éfeso encontraron un cementerio de gladiadores: muchos huesos tenían heridas curadas. Los cuidaban bien.",
   "In Ephesus, archaeologists found a gladiator cemetery: many bones had healed wounds. They were well cared for.",
   "rome", ("HERIDAS CURADAS", "HEALED WOUNDS"), "stand", "shock"),
 S("Y no todos eran hombres: también hubo gladiadoras, hasta que un emperador las prohibió alrededor del año doscientos.",
   "And not all were men: there were female gladiators too, until an emperor banned them around the year two hundred.",
   "arena", ("¡GLADIADORAS!", "FEMALE GLADIATORS!"), "point", "shock"),
 S("El más famoso de todos, Espartaco, escapó de una escuela de gladiadores y armó un ejército de miles de esclavos.",
   "The most famous of all, Spartacus, escaped from a gladiator school and built an army of thousands of slaves.",
   "rome", ("ESPARTACO", "SPARTACUS"), "flee", "angry", x=0.7, pk={"to": 0.2}, cam="pan_left"),
 S("Pero eso fue antes del Coliseo, y terminó mal: Roma lo derrotó.",
   "But that was before the Colosseum, and it ended badly: Rome defeated him.",
   "rome", None, "facepalm", "sad"),
]
MAS_TIPOS = [
 S("También estaba el mirmillón, con escudo grande, espada corta y un casco con forma de pez.",
   "There was also the murmillo, with a big shield, a short sword and a fish-shaped helmet.",
   "arena", ("MIRMILLÓN", "MURMILLO"), "hold", "angry", pk={"prop": "stick"}),
 S("Y el tracio, con escudo chiquito y una espada curva. Cada tipo tenía sus fans, como los equipos de fútbol.",
   "And the thraex, with a tiny shield and a curved sword. Each type had its fans, like sports teams.",
   "arena", ("COMO EQUIPOS DE FÚTBOL", "LIKE SPORTS TEAMS"), "cheer", "happy"),
]
MAS_MITOS = [
 S("¿Y los cristianos tirados a los leones en el Coliseo? Pasó en el Imperio, pero en el Coliseo no hay pruebas firmes.",
   "And Christians thrown to the lions in the Colosseum? It happened in the empire, but for the Colosseum there's no solid proof.",
   "arena", ("¿MITO O VERDAD?", "MYTH OR TRUTH?"), "shrug", "normal",
   actors=[P(x=0.3, do="shrug", face="normal"), {"id": "leo", "type": "lion", "x": 0.75, "do": "idle", "facing": "left"}]),
 S("Y la frase 'Ave César, los que van a morir te saludan' aparece una sola vez en los textos antiguos, y no en el Coliseo.",
   "And the line 'Hail Caesar, those about to die salute you' appears only once in ancient texts, and not at the Colosseum.",
   "arena", ("FRASE CASI INVENTADA", "A MOSTLY MADE-UP LINE"), "wave", "smug"),
]

SNACKS = [
 S("¿Y para comer? En las cloacas del Coliseo encontraron restos de lo que comía el público.",
   "And snacks? In the Colosseum's drains, archaeologists found leftovers from what the crowd ate.",
   "rome", ("¿QUÉ COMÍA EL PÚBLICO?", "WHAT DID THE CROWD EAT?"), "think", "happy", pk={"icon": "?"}),
 S("Aceitunas, higos, duraznos, uvas, nueces y huesos de pollo y de cerdo. Básicamente, comida de cancha.",
   "Olives, figs, peaches, grapes, nuts, and chicken and pork bones. Basically, stadium food.",
   "rome", ("COMIDA DE CANCHA", "STADIUM FOOD"), "eat", "eat", pk={"prop": "berries"}),
 S("Y había fuentes de agua y baños repartidos por todo el edificio.",
   "And there were water fountains and toilets all around the building.",
   "rome", ("¡TENÍA BAÑOS!", "IT HAD TOILETS!"), "shrug", "smug"),
]
CAZA = [
 S("Los que peleaban contra animales no eran gladiadores: eran los venatores, cazadores entrenados.",
   "The ones who fought animals weren't gladiators: they were venatores, trained hunters.",
   "arena", ("VENATORES", "VENATORES"), "hold", "angry", pk={"prop": "spear"},
   actors=[P(x=0.28, do="hold", face="angry", prop="spear"), {"id": "leo", "type": "lion", "x": 0.75, "do": "idle", "facing": "left"}]),
 S("Los animales venían de todo el Imperio: leones del norte de África, osos de Europa, tigres de Asia.",
   "The animals came from all over the empire: lions from North Africa, bears from Europe, tigers from Asia.",
   "arena", ("DE TODO EL IMPERIO", "FROM ALL OVER THE EMPIRE"), "point", "shock"),
 S("Capturaron tantos que algunos animales desaparecieron de ciertas regiones del norte de África.",
   "They captured so many that some animals vanished from parts of North Africa.",
   "arena", ("ANIMALES EXTINTOS", "WIPED OUT"), "stand", "sad", pop_color="#FF3B30"),
 S("Y a veces el público se ponía del lado de los animales: con unos elefantes, en otra arena, la gente lloró y pidió que pararan.",
   "And sometimes the crowd sided with the animals: once, with some elephants in another arena, people cried and begged them to stop.",
   "arena", ("EL PÚBLICO LLORÓ", "THE CROWD CRIED"), "stand", "sad"),
]
HIPOGEO = [
 S("Unos años después, el emperador Domiciano le agregó el hipogeo: dos pisos de túneles debajo de la arena.",
   "A few years later, Emperor Domitian added the hypogeum: two levels of tunnels under the arena.",
   "cave", ("EL HIPOGEO", "THE HYPOGEUM"), "walk", "shock", x=0.25, pk={"to": 0.6}),
 S("Ahí abajo había jaulas, decenas de montacargas movidos a mano con poleas, y cientos de trabajadores.",
   "Down there were cages, dozens of hand-powered lifts with pulleys, and hundreds of workers.",
   "cave", ("POLEAS Y JAULAS", "PULLEYS AND CAGES"), "dig", "normal"),
 S("Era como el detrás de escena de un show: decorados, animales y gladiadores esperando su turno a oscuras.",
   "It was like the backstage of a show: scenery, animals and gladiators waiting their turn in the dark.",
   "cave", ("EL BACKSTAGE", "BACKSTAGE"), "scared", "scared",
   actors=[P(x=0.3, do="scared", face="scared"), {"id": "leo", "type": "lion", "x": 0.75, "do": "roar", "facing": "left"}]),
]
COMODO = [
 S("Sobre Cómodo hay una historia increíble. Un senador que estaba ahí, Casio Dion, la contó.",
   "There's an incredible story about Commodus. A senator who was there, Cassius Dio, wrote it down.",
   "arena", ("TESTIGO DIRECTO", "EYEWITNESS"), "think", "normal"),
 S("Cómodo le cortó la cabeza a un avestruz y se acercó a los senadores mostrándola, como amenaza.",
   "Commodus cut off an ostrich's head and walked up to the senators holding it, as a threat.",
   "arena", ("LA CABEZA DEL AVESTRUZ", "THE OSTRICH HEAD"), "scared", "shock", fx=["shake"]),
 S("Y Dion confiesa que mordía hojas de laurel de su corona para que no lo vieran reírse. Si se reía, lo mataban.",
   "And Dio admits he chewed laurel leaves from his wreath so nobody would see him laugh. Laughing could get him killed.",
   "arena", ("NO TE RÍAS", "DON'T LAUGH"), "facepalm", "happy"),
]

MEDIEVO = [
 S("En la Edad Media el Coliseo se convirtió en un barrio: adentro había casas, talleres y hasta establos.",
   "In the Middle Ages, the Colosseum became a neighborhood: inside there were houses, workshops and even stables.",
   "rome", ("UN BARRIO ADENTRO", "A NEIGHBORHOOD INSIDE"), "shrug", "shock", time="day"),
 S("Una familia noble, los Frangipane, lo usó como fortaleza.",
   "A noble family, the Frangipane, used it as a fortress.",
   "rome", ("FORTALEZA", "FORTRESS"), "flex", "smug"),
 S("Y en el año 1349 un terremoto tiró abajo toda una parte. Por eso hoy se ve 'mordido'.",
   "And in 1349 an earthquake brought down a whole section. That's why it looks 'bitten' today.",
   "arena", ("TERREMOTO DE 1349", "1349 EARTHQUAKE"), "scared", "shock", fx=["shake"], time="sunset"),
 S("Y un dato lindo para terminar: hoy el Coliseo se ilumina cuando algún país del mundo abolió la pena de muerte.",
   "And a nice fact to finish: today the Colosseum lights up when a country abolishes the death penalty.",
   "arena", ("SE ILUMINA", "IT LIGHTS UP"), "cheer", "happy", time="night", pop_color="#34C759"),
 S("El lugar donde morían gladiadores ahora celebra la vida. Bastante épico, ¿no?",
   "The place where gladiators died now celebrates life. Pretty epic, right?",
   "arena", None, "wave", "happy", time="night"),
]

VEREDICTO = [
 S("Entonces, ¿sobrevivías? Si eras voluntario, entrenado y famoso, tenías bastantes chances.",
   "So, would you survive? If you were a trained, famous volunteer, your chances were pretty good.",
   "arena", ("¿SOBREVIVÍAS?", "WOULD YOU SURVIVE?"), "think", "normal", meter=70),
 S("Si eras un prisionero tirado a la arena sin entrenamiento, casi ninguna.",
   "If you were a prisoner thrown into the arena with no training, almost none.",
   "arena", ("CASI NINGUNA", "ALMOST NONE"), "scared", "sad", meter=20, pop_color="#FF3B30"),
 S("Y si eras del público, el mayor peligro era quedarte sin asiento... o apostar al gladiador equivocado.",
   "And if you were in the crowd, the biggest danger was losing your seat... or betting on the wrong gladiator.",
   "arena", None, "shrug", "smug", meter=100),
]

LONG = LLEGADA[:2] + ORIGEN + LLEGADA[2:] + PUBLICO + SNACKS + PROGRAMA[:3] + CAZA + PROGRAMA[3:] + ESCUELA[:4] + [MIDCTA] + ESCUELA[4:] + VIDA + HIPOGEO + TIPOS[:3] + MAS_TIPOS + TIPOS[3:] + COMBATE + MITOS[:2] + MAS_MITOS + MITOS[2:5] + COMODO + MITOS[5:] + DESPUES[:3] + MEDIEVO + DESPUES[3:] + VEREDICTO + GUIA + FINAL

END_SHORT = ("¿Vos sobrevivías? ¡Dale like, compartilo y suscribite! El video completo está en el canal.",
             "Would you survive? Smash like, share it and subscribe! The full video is on the channel.")
MID_SHORT = ("¡Suscribite para más videos y no te pierdas nada de este canal!",
             "Subscribe for more videos and don't miss anything on this channel!")


def short(items, mid_after, first=None):
    segs = copy.deepcopy(items)
    if first:
        segs[0] = (first[0], first[1], segs[0][2])
    m = S(*MID_SHORT, scene=segs[mid_after][2]["scene"], do="cheer", face="happy", cta=True)
    segs.insert(mid_after + 1, m)
    segs.append(S(*END_SHORT, scene=segs[-1][2]["scene"], do="wave", face="happy", cta=True))
    return segs


SHORTS = [
 dict(title=("¿Sobrevivirías como gladiador?", "Could You Survive as a Gladiator?"),
      hook=("¿SOBREVIVIRÍAS COMO GLADIADOR?", "COULD YOU SURVIVE AS A GLADIATOR?"),
      sdesc=("Escuela, cebada, árbitro y la decisión del público. Todo real.", "Training, barley, a referee and the crowd's verdict. All real."),
      music="volatile-reaction",
      segs=short([ESCUELA[0], ESCUELA[3], ESCUELA[5], COMBATE[1], COMBATE[3], COMBATE[5], COMBATE[6], MITOS[2]], 2,
                 first=("Una máquina del tiempo te deja en Roma, año ochenta. Te anotaron en una escuela de gladiadores.",
                        "A time machine drops you in Rome, year eighty. You've been signed up at a gladiator school."))),
 dict(title=("Los mitos de los gladiadores que todos creen", "Gladiator Myths Everyone Believes"),
      hook=("MITOS DE GLADIADORES", "GLADIATOR MYTHS"),
      sdesc=("El pulgar abajo, las peleas a muerte y la dieta: lo que de verdad pasaba.", "Thumbs down, fights to the death and their diet: what really happened."),
      music="sneaky-snitch",
      segs=short([MITOS[0], MITOS[1], ESCUELA[4], ESCUELA[5], COMBATE[3], MITOS[3], MITOS[4]], 2,
                 first=("Mito uno: el pulgar para abajo. Hoy no sabemos bien qué gesto pedía la muerte.",
                        "Myth one: the thumbs down. Today we don't really know which gesture meant death."))),
 dict(title=("El Coliseo tenía ascensores y techo retráctil", "The Colosseum Had Elevators and a Retractable Roof"),
      hook=("EL COLISEO ERA DEMASIADO MODERNO", "THE COLOSSEUM WAS TOO MODERN"),
      sdesc=("Entradas numeradas, toldo retráctil, ascensores y batallas navales. Hace casi 2.000 años.",
             "Numbered tickets, a retractable awning, elevators and naval battles. Almost 2,000 years ago."),
      music="jaunty-gumption",
      segs=short([LLEGADA[2], LLEGADA[3], LLEGADA[4], COMBATE[1], COMBATE[2], PROGRAMA[4], DESPUES[2]], 2,
                 first=("El Coliseo, hace casi dos mil años: entraban cincuenta mil personas, y gratis.",
                        "The Colosseum, almost two thousand years ago: fifty thousand people got in, for free."))),
]
META = {
 "es": dict(id="2026-12-16-coliseo", channel="stickman-es", title="¿Sobrevivirías como Gladiador en el Coliseo?",
            hook="¿SOBREVIVIRÍAS COMO GLADIADOR?", thumbnail_text="¿SOBREVIVÍAS?", thumb_text=["¿SOBRE-", "VIVÍAS?"],
            description="Palito viaja a la inauguración del Coliseo en el año 80 y termina en una escuela de gladiadores: la dieta de cebada, el árbitro, los ascensores bajo la arena, el mito del pulgar y cómo te perdonaba el público. Todo con datos reales.\n\n¿Qué gladiador hubieras sido? Comentalo.",
            hashtags=["#stickman", "#coliseo", "#gladiador", "#roma", "#historia", "#curiosidades", "#imperioromano", "#datoscuriosos", "#animacion", "#sobrevivir", "#historiaantigua", "#antiguaroma", "#mitos", "#shorts"],
            tags=["stickman", "coliseo", "gladiador", "gladiadores", "coliseo romano", "antigua roma", "imperio romano", "sobrevivirías", "cómo sobrevivir", "ludus magnus", "reciario", "secutor", "pulgar abajo", "cómodo", "tito", "hipogeo", "velario", "historia", "curiosidades", "datos curiosos", "stickman vs la historia", "animación", "historia antigua", "mitos de roma", "máquina del tiempo", "qué pasaría si"]),
 "en": dict(id="2026-12-16-colosseum", channel="stickman-en", title="Could You Survive as a Gladiator in the Colosseum?",
            hook="COULD YOU SURVIVE AS A GLADIATOR?", thumbnail_text="WOULD YOU SURVIVE?", thumb_text=["WOULD YOU", "SURVIVE?"],
            description="Stickman travels to the Colosseum's opening in the year 80 and ends up in gladiator school: the barley diet, the referees, the elevators under the arena, the thumbs-down myth and how the crowd could spare you. All real facts.\n\nWhich gladiator would you have been? Tell me in the comments.",
            hashtags=["#stickman", "#colosseum", "#gladiator", "#rome", "#history", "#facts", "#romanempire", "#funfacts", "#animation", "#survival", "#ancienthistory", "#ancientrome", "#myths", "#shorts"],
            tags=["stickman", "colosseum", "gladiator", "gladiators", "roman colosseum", "ancient rome", "roman empire", "could you survive", "how to survive", "ludus magnus", "retiarius", "secutor", "thumbs down", "commodus", "titus", "hypogeum", "velarium", "history", "history facts", "fun facts", "stickman vs history", "animation", "ancient history", "roman myths", "time machine", "what if"]),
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
         "thumbnail_text": m["thumbnail_text"], "music": "volatile-reaction", "voice_rate": "+6%" if lang == "es" else "+0%",
         "stick_thumb": {"scene": "arena", "text": m["thumb_text"], "actors": [
             {"type": "lion", "x": 0.95, "do": "roar", "facing": "left", "size": 1.1},
             {"type": "stickman", "outfit": "tunic", "cloth": "#8E2B2B", "x": 0.6, "do": "scared", "face": "shock", "prop": "spear"}]},
         "description": m["description"], "hashtags": m["hashtags"], "tags": m["tags"], "segments": segs, "shorts": []}
    for sh in SHORTS:
        d["shorts"].append({"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li],
                            "music": sh["music"], "segments": build(sh["segs"], li)})
    fn = ROOT / f"{m['channel']}-coliseo.json"
    fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    print(fn.name, len(segs), sum(len(s["text"].split()) for s in segs), [len(s["segments"]) for s in d["shorts"]])

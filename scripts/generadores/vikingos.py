"""Stickman vs la Historia: ¿Sobrevivirías como vikingo? (video largo + 3 Shorts). Datos reales; mitos aclarados."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import MID_SHORT, END_SHORT, P, X, S, build, short  # noqa: E402,F401

ROOT = Path(__file__).resolve().parents[1] / "pruebas"

FJORD = "Norwegian fjord with steep green mountains and a small Viking village of wooden longhouses by the water, morning mist"
LONGHOUSE = "inside a Viking longhouse with a long central fire, wooden pillars, benches with furs and shields on the walls, warm light"
FARM = "Viking farm with a turf roof longhouse, sheep and barley fields by the sea, cloudy day"
SHIP = "Viking longship with a dragon head and a striped square sail on a stormy North Sea, big waves"
SHIPCALM = "Viking longship with a striped sail sailing up a calm river through green forest, sunny day"
MONASTERY = "small stone monastery on a rocky island coast in England with a little church, grey sky, year 793"
PARIS = "medieval Paris on a river island with wooden walls and a stone bridge, Viking ships on the river, sunset"
THING = "Viking assembly on a green plain between rocky cliffs in Iceland, people gathered around a stone, sunny"
FORGE = "Viking blacksmith forge with an anvil, glowing coals and swords hanging on the wall, dark"
BATTLE = "misty battlefield with wooden round shields and spears on the ground, dark clouds"
VINLAND = "wild green coast of Newfoundland with grassy hills and a few turf huts by the sea, year 1000"
ICE = "Greenland coast with icebergs and a small Viking turf house on the shore, cold blue light"
CONSTANT = "inside the huge Hagia Sophia church in Constantinople with golden mosaics and marble columns, light beams"
FUNERAL = "Viking ship burning on the sea at night with fire and sparks, dark water"
MARKET = "Viking trading town with wooden houses and a busy harbor market with furs and silver, daytime"


def V(i="vikingo", cloth="#5D4037", **k):
    return X(i, cloth, **k)


LLEGADA = [
 S("Una máquina del tiempo te deja en Noruega, en el año 900. Te despertás entre vikingos.",
   "A time machine drops you in Norway, in the year 900. You wake up among Vikings.",
   FJORD, ("¿SOBREVIVIRÍAS COMO VIKINGO?", "COULD YOU SURVIVE AS A VIKING?"), "jump", "happy", cam="zoom_in",
   clock="06:00", meter=100, fx=["flash"], pk={"hops": 1}),
 S("Seguro te los imaginás como en la serie Vikings: Ragnar, hachas, cascos con cuernos y saqueos todos los días.",
   "You probably picture them like in the show Vikings: Ragnar, axes, horned helmets and raids every single day.",
   FJORD, ("COMO EN LA SERIE", "LIKE THE TV SHOW"), "think", "normal", pk={"icon": "?"}),
 S("Bueno, quedate hasta el final, porque casi todo eso es mentira. Y lo que era verdad es todavía más loco.",
   "Well, stay until the end, because almost all of that is false. And what was true is even crazier.",
   FJORD, ("CASI TODO ES MENTIRA", "MOSTLY FALSE"), "point", "smug", pop_color="#FF3B30"),
 S("Primera sorpresa: vikingo no era un pueblo. Era algo que hacías. Irse de vikingo era salir en barco a comerciar o a saquear.",
   "First surprise: Viking wasn't a people. It was something you did. Going viking meant sailing off to trade or to raid.",
   FJORD, ("IR DE VIKINGO", "GOING VIKING"), "point", "happy", pk={"icon": "idea"}),
 S("La mayoría de los escandinavos eran granjeros. Así que lo más probable es que te toque... cuidar ovejas.",
   "Most Scandinavians were farmers. So the most likely thing is that you get... to herd sheep.",
   FARM, ("SOS GRANJERO", "YOU'RE A FARMER"), "facepalm", "sad", meter=85),
]
CASA = [
 S("Vivís en una casa larga: una sola habitación enorme, de madera y techo de pasto, con un fuego en el medio.",
   "You live in a longhouse: one huge room, made of wood with a turf roof, and a fire in the middle.",
   LONGHOUSE, ("LA CASA LARGA", "THE LONGHOUSE"), "walk", "happy", x=0.25, pk={"to": 0.55}),
 S("Ahí adentro duerme toda la familia, los abuelos, los sirvientes... y en invierno, a veces, también los animales.",
   "The whole family sleeps in there, grandparents, servants... and in winter, sometimes the animals too.",
   LONGHOUSE, ("¡CON LAS VACAS!", "WITH THE COWS!"), "shrug", "shock", time="night"),
 S("No hay chimenea: el humo sale por un agujero en el techo. Así que todo, incluido vos, huele a humo.",
   "There's no chimney: the smoke goes out through a hole in the roof. So everything, including you, smells of smoke.",
   LONGHOUSE, ("TODO HUELE A HUMO", "EVERYTHING SMELLS OF SMOKE"), "facepalm", "sad", time="night"),
 S("Comés dos veces por día: una comida a la mañana y otra a la noche. Pescado seco, gachas de cebada, pan y, si hay suerte, carne.",
   "You eat twice a day: one meal in the morning and one at night. Dried fish, barley porridge, bread and, if you're lucky, meat.",
   LONGHOUSE, ("2 COMIDAS AL DÍA", "2 MEALS A DAY"), "eat", "eat", pk={"prop": "meat"}, time="night"),
 S("Y para tomar, cerveza y aguamiel, una bebida de miel fermentada que tomaban en las fiestas.",
   "And to drink, ale and mead, a fermented honey drink they had at feasts.",
   LONGHOUSE, ("AGUAMIEL", "MEAD"), "cheer", "happy", time="night"),
]
HIGIENE = [
 S("Ahora un mito: que los vikingos eran sucios y salvajes. Era al revés.",
   "Now a myth: that Vikings were dirty savages. It was the opposite.",
   FJORD, ("¿SUCIOS?", "DIRTY?"), "think", "normal", pk={"icon": "?"}),
 S("En las excavaciones aparecen peines por todos lados, pinzas y hasta cucharitas para limpiarse las orejas.",
   "Excavations turn up combs everywhere, tweezers and even little spoons for cleaning ears.",
   MARKET, ("PEINES Y PINZAS", "COMBS AND TWEEZERS"), "hold", "happy", pk={"prop": "stick"}),
 S("Un cronista inglés, Juan de Wallingford, se quejaba de que los daneses se bañaban todos los sábados y se peinaban para conquistar a las inglesas.",
   "An English chronicler, John of Wallingford, complained that the Danes bathed every Saturday and combed their hair to win over English women.",
   MARKET, ("¡SE BAÑABAN LOS SÁBADOS!", "BATH EVERY SATURDAY!"), "flex", "smug"),
 S("Por eso, en los idiomas escandinavos, el sábado se llama 'día de lavarse': lördag, en sueco.",
   "That's why, in Scandinavian languages, Saturday is called 'washing day': lördag, in Swedish.",
   FJORD, ("SÁBADO = LAVARSE", "SATURDAY = WASH DAY"), "point", "happy", pk={"icon": "idea"}),
 S("Y algunos hombres se teñían el pelo y la barba de rubio con un jabón muy fuerte. Que de paso mataba los piojos.",
   "And some men bleached their hair and beards blond with a very strong soap. Which also killed lice.",
   FJORD, ("RUBIOS TEÑIDOS", "BLEACHED BLOND"), "shrug", "smug"),
]
CUERNOS = [
 S("Y el mito más grande de todos: los cascos con cuernos. Nunca existieron.",
   "And the biggest myth of all: horned helmets. They never existed.",
   BATTLE, ("SIN CUERNOS", "NO HORNS"), "shrug", "shock", fx=["flash"], pop_color="#FF3B30"),
 S("El único casco vikingo casi completo que se encontró, en Noruega en 1943, es redondo y liso. Sin un solo cuerno.",
   "The only nearly complete Viking helmet ever found, in Norway in 1943, is round and smooth. Not a single horn.",
   FORGE, ("EL CASCO REAL", "THE REAL HELMET"), "hold", "normal", pk={"prop": "rock"}),
 S("Los cuernos los inventó un diseñador de vestuario en 1876, para una ópera de Wagner en Alemania. Y quedaron para siempre.",
   "The horns were invented by a costume designer in 1876, for a Wagner opera in Germany. And they stuck forever.",
   FJORD, ("UNA ÓPERA, 1876", "AN OPERA, 1876"), "facepalm", "shock"),
 S("Pensalo: unos cuernos en el casco serían un manijazo perfecto para que tu enemigo te agarre la cabeza.",
   "Think about it: horns on a helmet would be the perfect handle for your enemy to grab your head.",
   BATTLE, ("PÉSIMA IDEA", "TERRIBLE IDEA"), "scared", "shock",
   actors=[P(x=0.35, do="scared", face="shock"), V(x=0.68, do="point", face="smug", facing="left", prop="spear")]),
]
BARCO = [
 S("Ahora sí: te subís al barco. El drakkar, el barco largo vikingo, era la mejor tecnología de su época.",
   "Now, you board the ship. The longship was the best technology of its time.",
   SHIPCALM, ("EL DRAKKAR", "THE LONGSHIP"), "cheer", "happy", scene="coast"),
 S("Era tan liviano y tan plano que podía cruzar el mar... y también subir por los ríos, hasta el medio de un país.",
   "It was so light and so flat it could cross the sea... and also sail up rivers, deep into a country.",
   SHIPCALM, ("MAR Y RÍOS", "SEA AND RIVERS"), "point", "happy", scene="coast"),
 S("Y cuando el río se terminaba, a veces lo cargaban por tierra hasta el próximo río.",
   "And when the river ended, they sometimes carried it overland to the next river.",
   SHIPCALM, ("¡A UPA!", "CARRY IT!"), "hold", "shock", scene="coast"),
 S("Pero en alta mar no hay techo. Remás, te mojás, dormís bajo una manta de cuero y rezás para que no llegue una tormenta.",
   "But on the open sea there's no roof. You row, you get soaked, you sleep under a leather blanket and pray no storm comes.",
   SHIP, ("SIN TECHO", "NO ROOF"), "shiver", "cold", scene="coast", time="night", fx=["shake"], meter=60),
 S("¿Cómo se orientaban? Con el sol, las estrellas, las aves y las ballenas. Y hay una teoría de que usaban un cristal para ubicar el sol entre las nubes.",
   "How did they navigate? By the sun, the stars, birds and whales. And there's a theory they used a crystal to find the sun through clouds.",
   SHIP, ("LA PIEDRA SOLAR", "THE SUNSTONE"), "hold", "happy", scene="coast", pk={"prop": "rock", "icon": "idea"}),
]
MIDCTA = S("¡Ey! Si te está gustando, suscribite para no perderte ningún viaje de Palito. ¡Y dale like!",
           "Hey! If you're enjoying this, subscribe so you never miss a Stickman trip. And hit like!",
           FJORD, None, "cheer", "happy", cta=True, x=0.3)
SAQUEO = [
 S("Año 793. Los vikingos atacan un monasterio en una isla de Inglaterra, Lindisfarne. Para muchos, ahí empieza la era vikinga.",
   "The year 793. Vikings attack a monastery on an English island, Lindisfarne. For many, that's where the Viking Age begins.",
   MONASTERY, ("LINDISFARNE, 793", "LINDISFARNE, 793"), "scared", "shock", scene="coast", fx=["shake"],
   actors=[P(x=0.3, do="scared", face="shock"), V(x=0.7, do="chase", face="angry", facing="left", prop="spear")]),
 S("¿Por qué monasterios? Porque estaban llenos de oro y plata... y los monjes no tenían armas.",
   "Why monasteries? Because they were full of gold and silver... and the monks had no weapons.",
   MONASTERY, ("ORO Y SIN GUARDIAS", "GOLD, NO GUARDS"), "point", "smug", scene="coast"),
 S("En el año 845 llegaron con más de cien barcos hasta París. El rey de Francia les pagó siete mil libras de plata para que se fueran.",
   "In the year 845 they sailed up to Paris with more than a hundred ships. The king of France paid them seven thousand pounds of silver to leave.",
   PARIS, ("7.000 LIBRAS DE PLATA", "7,000 POUNDS OF SILVER"), "flex", "smug", time="sunset", meter=70),
 S("¿Y qué aprendieron los vikingos? Que si amenazaban, les pagaban. Así que volvieron. Muchas veces.",
   "And what did the Vikings learn? That if they threatened, they'd get paid. So they came back. Many times.",
   PARIS, ("Y VOLVIERON", "AND CAME BACK"), "cheer", "smug", time="sunset"),
]
GUERRA = [
 S("¿Y si te toca pelear? Lo más común era una lanza, un escudo redondo de madera y un hacha. Las espadas eran carísimas.",
   "And if you have to fight? Most common was a spear, a round wooden shield and an axe. Swords were very expensive.",
   FORGE, ("LANZA Y ESCUDO", "SPEAR AND SHIELD"), "hold", "normal", pk={"prop": "spear"}),
 S("Las mejores espadas tenían grabado un nombre: Ulfberht. Eran de un acero tan bueno que había falsificaciones. Sí, espadas truchas.",
   "The best swords had a name engraved: Ulfberht. Their steel was so good there were knockoffs. Yes, fake swords.",
   FORGE, ("ESPADAS TRUCHAS", "FAKE SWORDS"), "point", "shock", pk={"icon": "!"}),
 S("Y los más temidos eran los berserkers: guerreros que peleaban como en trance, según las sagas, sin miedo a nada.",
   "And the most feared were the berserkers: warriors who fought as if in a trance, according to the sagas, fearing nothing.",
   BATTLE, ("BERSERKERS", "BERSERKERS"), "scared", "scared", fx=["shake"],
   actors=[P(x=0.3, do="scared", face="scared"), V("berserker", "#3E2723", x=0.7, do="roar", face="angry", facing="left")]),
 S("Hay piezas de ajedrez vikingas, las de la isla de Lewis, que muestran guerreros mordiendo su propio escudo.",
   "There are Viking-era chess pieces, the Lewis chessmen, showing warriors biting their own shields.",
   BATTLE, ("¡MORDÍAN EL ESCUDO!", "BITING THEIR SHIELDS!"), "facepalm", "shock"),
]
VIAJES = [
 S("Pero los vikingos no solo saqueaban. Eran comerciantes y exploradores increíbles.",
   "But the Vikings didn't just raid. They were incredible traders and explorers.",
   MARKET, ("COMERCIANTES", "TRADERS"), "walk", "happy", x=0.25, pk={"to": 0.55}),
 S("Llegaron a Constantinopla, la ciudad más rica del mundo. Y el emperador los contrató como guardaespaldas: la Guardia Varega.",
   "They reached Constantinople, the richest city in the world. And the emperor hired them as bodyguards: the Varangian Guard.",
   CONSTANT, ("LA GUARDIA VAREGA", "THE VARANGIAN GUARD"), "flex", "happy"),
 S("Y en la gran iglesia de Santa Sofía, alguien grabó en runas en una baranda: Halfdan estuvo aquí. Un grafiti vikingo de mil años.",
   "And in the great Hagia Sophia church, someone carved in runes on a railing: Halfdan was here. A thousand-year-old Viking graffiti.",
   CONSTANT, ("'HALFDAN ESTUVO AQUÍ'", "'HALFDAN WAS HERE'"), "point", "smug", pk={"icon": "idea"}),
 S("Hacia el oeste colonizaron Islandia y Groenlandia. Y alrededor del año mil, Leif Erikson llegó a América.",
   "To the west they settled Iceland and Greenland. And around the year 1000, Leif Erikson reached America.",
   ICE, ("GROENLANDIA", "GREENLAND"), "shiver", "cold", scene="ice"),
 S("Quinientos años antes que Colón. En los años sesenta encontraron sus casas en Canadá, en Terranova.",
   "Five hundred years before Columbus. In the 1960s their houses were found in Canada, in Newfoundland.",
   VINLAND, ("500 AÑOS ANTES QUE COLÓN", "500 YEARS BEFORE COLUMBUS"), "jump", "happy", scene="coast", fx=["flash"]),
 S("Y en 2021, estudiando la madera cortada ahí, pudieron fecharla con precisión: el año 1021.",
   "And in 2021, by studying wood cut there, scientists dated it precisely: the year 1021.",
   VINLAND, ("AÑO 1021", "THE YEAR 1021"), "point", "happy", scene="coast"),
]
LEYES = [
 S("Otra sorpresa: los vikingos tenían asambleas para votar leyes y resolver peleas. Se llamaban thing.",
   "Another surprise: Vikings had assemblies to vote on laws and settle disputes. They were called things.",
   THING, ("EL THING", "THE THING"), "point", "happy"),
 S("La de Islandia, el Althing, empezó en el año 930 y todavía existe. Es uno de los parlamentos más antiguos del mundo.",
   "Iceland's, the Althing, started in the year 930 and still exists. It's one of the oldest parliaments in the world.",
   THING, ("DESDE EL AÑO 930", "SINCE 930"), "cheer", "happy", meter=70),
 S("Y las mujeres tenían más derechos que en otros lugares de Europa: podían heredar, tener tierras y divorciarse.",
   "And women had more rights than elsewhere in Europe: they could inherit, own land and get divorced.",
   LONGHOUSE, ("PODÍAN DIVORCIARSE", "THEY COULD DIVORCE"), "shrug", "smug", time="night"),
 S("Y te dejaron palabras: en inglés, el jueves es el día de Thor, y el miércoles, el de Odín. Thursday y Wednesday.",
   "And they left you words: Thursday is Thor's day, and Wednesday is Woden's, the English name for Odin.",
   FJORD, ("THOR = JUEVES", "THOR = THURSDAY"), "point", "happy", pk={"icon": "idea"}),
]
FINAL = [
 S("¿Y cómo terminaba un vikingo importante? A veces, enterrado o quemado dentro de su propio barco.",
   "And how did an important Viking end up? Sometimes buried or burned inside his own ship.",
   FUNERAL, ("EL ÚLTIMO VIAJE", "THE LAST VOYAGE"), "think", "sad", time="night"),
 S("Un viajero árabe, Ibn Fadlán, vio uno de esos funerales en el año 922 y lo dejó escrito con todos los detalles.",
   "An Arab traveler, Ibn Fadlan, saw one of those funerals in the year 922 and wrote it all down in detail.",
   FUNERAL, ("IBN FADLÁN, 922", "IBN FADLAN, 922"), "hold", "shock", time="night", pk={"prop": "torch"}),
 S("La era vikinga se suele dar por terminada en 1066, cuando su último gran rey guerrero murió invadiendo Inglaterra.",
   "The Viking Age is usually said to end in 1066, when its last great warrior king died invading England.",
   BATTLE, ("1066: EL FIN", "1066: THE END"), "facepalm", "sad"),
]
VEREDICTO = [
 S("Entonces, ¿sobrevivías como vikingo? Si te tocaba la granja y el invierno, era duro, pero posible.",
   "So, would you survive as a Viking? If you got the farm and the winter, it was hard, but doable.",
   FARM, ("¿SOBREVIVÍAS?", "WOULD YOU SURVIVE?"), "think", "normal", meter=60),
 S("Si te subías al barco... dependía del mar, de la suerte y de no cruzarte con un berserker.",
   "If you got on the ship... it depended on the sea, on luck and on not running into a berserker.",
   SHIP, ("DEPENDE", "IT DEPENDS"), "shrug", "smug", scene="coast", meter=40),
 S("¿Y vos? ¿Granjero, comerciante, explorador o berserker? Dejalo en los comentarios.",
   "What about you? Farmer, trader, explorer or berserker? Tell me in the comments.",
   FJORD, None, "think", "happy", pk={"icon": "?"}),
 S("¡Dale like, compartilo con tu amigo más vikingo, y suscribite: el próximo viaje es todavía más loco!",
   "Smash like, share it with your most Viking friend, and subscribe: the next trip is even crazier!",
   FJORD, None, "wave", "happy", cta=True, x=0.3),
]

INVIERNO = [
 S("Y llega el invierno. En Noruega, en diciembre, el sol sale apenas unas horas. El resto es noche y frío.",
   "And winter comes. In Norway, in December, the sun is up for just a few hours. The rest is night and cold.",
   ICE, ("NOCHE ETERNA", "ENDLESS NIGHT"), "shiver", "cold", scene="ice", time="night", meter=55),
 S("Así que todo el verano lo pasás juntando: pescado seco, carne salada, queso, heno para los animales.",
   "So you spend the whole summer stockpiling: dried fish, salted meat, cheese, hay for the animals.",
   FARM, ("A JUNTAR COMIDA", "STOCK UP"), "hold", "normal", pk={"prop": "meat"}),
 S("Y para no aburrirse, jugaban. Tenían un juego de tablero de estrategia, el hnefatafl, donde un rey tiene que escapar rodeado de enemigos.",
   "And to fight boredom, they played. They had a strategy board game, hnefatafl, where a king has to escape surrounded by enemies.",
   LONGHOUSE, ("EL AJEDREZ VIKINGO", "VIKING CHESS"), "think", "happy", time="night", pk={"icon": "idea"}),
 S("Y patinaban sobre el hielo con patines hechos de hueso de caballo atados a los pies.",
   "And they skated on ice with skates made from horse bones tied to their feet.",
   ICE, ("PATINES DE HUESO", "BONE SKATES"), "run", "happy", scene="ice", pk={"to": 0.7}),
 S("Y en pleno invierno hacían una gran fiesta, el Yule, con comida, cerveza y sacrificios. De ahí viene una palabra que todavía se usa para la Navidad en inglés: Yule.",
   "And in the depth of winter they held a big feast, Yule, with food, ale and sacrifices. That's where a word still used for Christmas in English comes from: Yule.",
   LONGHOUSE, ("YULE", "YULE"), "cheer", "happy", time="night"),
]
DIOSES = [
 S("¿Y a quién le rezás? Los vikingos tenían muchos dioses. Odín, el sabio, que dio un ojo a cambio de conocimiento.",
   "And who do you pray to? Vikings had many gods. Odin, the wise one, who gave an eye in exchange for knowledge.",
   FJORD, ("ODÍN", "ODIN"), "think", "normal", time="sunset", pk={"icon": "?"}),
 S("Thor, el del martillo y los truenos, el más popular entre la gente común. Muchos llevaban un martillito colgado del cuello.",
   "Thor, with the hammer and thunder, the most popular among ordinary people. Many wore a little hammer around their neck.",
   FJORD, ("THOR", "THOR"), "flex", "happy", time="sunset", fx=["flash"]),
 S("Y creían que los guerreros que morían en batalla iban al Valhalla, el salón de Odín, a pelear de día y festejar de noche.",
   "And they believed warriors who died in battle went to Valhalla, Odin's hall, to fight by day and feast by night.",
   LONGHOUSE, ("EL VALHALLA", "VALHALLA"), "cheer", "happy", time="night"),
 S("Pero no todos iban ahí. La mayoría, según las creencias, terminaba en otros mundos más tranquilos... o más tristes.",
   "But not everyone went there. Most people, according to the beliefs, ended up in other worlds, calmer... or sadder.",
   FJORD, ("NO TODOS", "NOT EVERYONE"), "shrug", "sad", time="sunset"),
 S("Y todo iba a terminar en el Ragnarok: una batalla final en la que hasta los dioses morían. Sí, ese Ragnarok, el de la película de Thor.",
   "And it would all end in Ragnarok: a final battle where even the gods would die. Yes, that Ragnarok, like in the Thor movie.",
   BATTLE, ("RAGNAROK", "RAGNAROK"), "scared", "shock", fx=["shake"], pop_color="#FF3B30"),
]
RAGNAR = [
 S("¿Y Ragnar Lothbrok, el de la serie? Acá viene lo polémico: no se sabe si existió.",
   "And Ragnar Lothbrok, from the show? Here's the controversial part: nobody knows if he existed.",
   FJORD, ("¿RAGNAR EXISTIÓ?", "WAS RAGNAR REAL?"), "think", "shock", pk={"icon": "?"}),
 S("Las historias de Ragnar se escribieron siglos después, y mezclan a varios jefes vikingos con leyendas.",
   "Ragnar's stories were written centuries later, and they mix several Viking chiefs with legends.",
   FJORD, ("MITAD LEYENDA", "HALF LEGEND"), "shrug", "smug"),
 S("Pero sus hijos, o los que la tradición llama sus hijos, sí existieron. Como Ivar el Deshuesado.",
   "But his sons, or the men tradition calls his sons, were real. Like Ivar the Boneless.",
   BATTLE, ("IVAR, REAL", "IVAR, REAL"), "point", "shock",
   actors=[P(x=0.3, do="point", face="shock"), V("ivar", "#263238", x=0.7, do="flex", face="smug", facing="left")]),
 S("En el año 865 llegó a Inglaterra un ejército enorme, el Gran Ejército Pagano, y conquistó casi media isla.",
   "In the year 865 a huge army arrived in England, the Great Heathen Army, and conquered almost half the island.",
   BATTLE, ("EL GRAN EJÉRCITO", "THE GREAT ARMY"), "scared", "scared", fx=["shake"], meter=45),
 S("Y no se fueron: se quedaron a vivir. Por eso el inglés tiene tantas palabras vikingas, como sky, egg o knife.",
   "And they didn't leave: they stayed. That's why English has so many Viking words, like sky, egg or knife.",
   FARM, ("SKY, EGG, KNIFE", "SKY, EGG, KNIFE"), "point", "happy", pk={"icon": "idea"}),
 S("Hasta window, ventana, viene del vikingo: significaba 'ojo del viento', el agujero del techo por donde salía el humo.",
   "Even window comes from Old Norse: it meant 'wind eye', the hole in the roof where smoke went out.",
   LONGHOUSE, ("'OJO DEL VIENTO'", "'WIND EYE'"), "cheer", "happy", time="night"),
]

LONG = (LLEGADA + CASA + HIGIENE + CUERNOS + INVIERNO + BARCO[:3] + [MIDCTA] + BARCO[3:] + SAQUEO + GUERRA + DIOSES + RAGNAR
        + VIAJES + LEYES + FINAL + VEREDICTO)

SHORTS = [
 dict(title=("Los vikingos nunca usaron cascos con cuernos", "Vikings Never Wore Horned Helmets"),
      hook=("LOS CUERNOS SON MENTIRA", "THE HORNS ARE FAKE"),
      sdesc=("El único casco vikingo completo no tiene cuernos. Los inventó una ópera en 1876.",
             "The only complete Viking helmet has no horns. An opera invented them in 1876."),
      music="sneaky-snitch",
      segs=short([CUERNOS[0], CUERNOS[1], CUERNOS[2], CUERNOS[3]], 1,
                 first=("Los vikingos nunca usaron cascos con cuernos. Y te lo puedo probar.",
                        "Vikings never wore horned helmets. And I can prove it."))),
 dict(title=("Los vikingos llegaron a América 500 años antes que Colón", "Vikings Reached America 500 Years Before Columbus"),
      hook=("ANTES QUE COLÓN", "BEFORE COLUMBUS"),
      sdesc=("Leif Erikson, Groenlandia y unas casas en Terranova fechadas en el año 1021.",
             "Leif Erikson, Greenland and houses in Newfoundland dated to the year 1021."),
      music="jaunty-gumption",
      segs=short([VIAJES[3], VIAJES[4], VIAJES[5], VIAJES[1], VIAJES[2]], 2,
                 first=("Los vikingos llegaron a América quinientos años antes que Colón.",
                        "Vikings reached America five hundred years before Columbus."))),
 dict(title=("Los vikingos se bañaban más que los ingleses", "Vikings Bathed More Than the English"),
      hook=("SE BAÑABAN LOS SÁBADOS", "SATURDAY BATH DAY"),
      sdesc=("Peines, pinzas, tinte rubio y un cronista inglés furioso. Los vikingos no eran sucios.",
             "Combs, tweezers, blond dye and a furious English chronicler. Vikings weren't dirty."),
      music="volatile-reaction",
      segs=short([HIGIENE[0], HIGIENE[1], HIGIENE[2], HIGIENE[3], HIGIENE[4]], 1,
                 first=("Los vikingos se bañaban más que los ingleses. Y a los ingleses les daba bronca.",
                        "Vikings bathed more than the English. And the English hated it."))),
]

META = {
 "es": dict(id="2026-12-19-vikingos", channel="stickman-es", title="¿Sobrevivirías como Vikingo? (lo que la serie no te mostró)",
            hook="¿SOBREVIVIRÍAS COMO VIKINGO?", thumbnail_text="¿SOBREVIVÍAS?", thumb_text=["¿VIKINGO?", "SIN CUERNOS"],
            description="Palito despierta en Noruega en el año 900: la casa larga, el baño de los sábados, los cascos sin cuernos, el drakkar, el saqueo de Lindisfarne, los berserkers, el grafiti vikingo en Santa Sofía y la llegada a América 500 años antes que Colón. Con los mitos de la serie Vikings aclarados.\n\n¿Qué hubieras sido: granjero, comerciante, explorador o berserker? Comentalo.",
            hashtags=["#stickman", "#vikingos", "#vikings", "#ragnar", "#historia", "#mitos", "#curiosidades", "#datoscuriosos", "#berserker",
                      "#edadmedia", "#nordicos", "#sobrevivir", "#animacion", "#shorts"],
            tags=["stickman", "vikingos", "sobrevivirías como vikingo", "vida de los vikingos", "serie vikings", "ragnar lothbrok", "cascos con cuernos",
                  "mitos vikingos", "drakkar", "berserker", "lindisfarne", "leif erikson", "vikingos en america", "guardia varega",
                  "espadas ulfberht", "althing", "historia vikinga", "edad media", "curiosidades", "datos curiosos", "stickman vs la historia",
                  "animación", "máquina del tiempo", "historia nórdica", "valhalla", "ragnarok", "ivar el deshuesado", "odin y thor"]),
 "en": dict(id="2026-12-19-vikings", channel="stickman-en", title="Could You Survive as a Viking? (What the Show Didn't Show)",
            hook="COULD YOU SURVIVE AS A VIKING?", thumbnail_text="WOULD YOU SURVIVE?", thumb_text=["VIKING?", "NO HORNS"],
            description="Stickman wakes up in Norway in the year 900: the longhouse, Saturday bath day, helmets without horns, the longship, the Lindisfarne raid, berserkers, Viking graffiti in Hagia Sophia and reaching America 500 years before Columbus. With the myths from the show Vikings busted.\n\nWhat would you have been: farmer, trader, explorer or berserker? Tell me in the comments.",
            hashtags=["#stickman", "#vikings", "#viking", "#ragnar", "#history", "#myths", "#facts", "#funfacts", "#berserker",
                      "#middleages", "#norse", "#survival", "#animation", "#shorts"],
            tags=["stickman", "vikings", "could you survive as a viking", "viking life", "vikings show", "ragnar lothbrok", "horned helmets",
                  "viking myths", "longship", "berserker", "lindisfarne", "leif erikson", "vikings in america", "varangian guard",
                  "ulfberht sword", "althing", "viking history", "middle ages", "history facts", "fun facts", "stickman vs history",
                  "animation", "time machine", "norse history", "valhalla", "ragnarok", "ivar the boneless", "odin and thor", "viking facts"]),
}


if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        m = META[lang]
        segs = build(LONG, li)
        d = {"id": m["id"], "channel": m["channel"], "engine": "stickman", "title": m["title"], "hook": m["hook"],
             "thumbnail_text": m["thumbnail_text"], "music": "volatile-reaction", "voice_rate": "+2%" if lang == "es" else "-3%",
             "stick_thumb": {"scene": "plains", "text": m["thumb_text"], "actors": [
                 V(x=0.95, do="roar", face="angry", facing="left", prop="spear"),
                 P(x=0.6, do="scared", face="shock")]},
             "description": m["description"], "hashtags": m["hashtags"], "tags": m["tags"], "segments": segs, "shorts": []}
        for sh in SHORTS:
            d["shorts"].append({"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li],
                                "music": sh["music"], "segments": build(sh["segs"], li)})
        fn = ROOT / f"{m['channel']}-vikingos.json"
        fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, len(segs), sum(len(s["text"].split()) for s in segs), [len(s["segments"]) for s in d["shorts"]],
              len({s["ai"] for s in segs}), "fondos", len(",".join(m["tags"])))

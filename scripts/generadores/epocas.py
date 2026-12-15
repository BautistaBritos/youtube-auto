import json, copy
ROOT = str(__import__("pathlib").Path(__file__).resolve().parents[1] / "pruebas") + "/"
P = lambda **k: {"id": "palito", **k}
def npc(i, **k): return {"id": i, "type": "stickman", "outfit": "tunic", "band": "none", **k}
def seg(es, en, **k): return (es, en, k)
ICE = ["glacier snow mountains", "snow landscape"]
EGY = ["egypt pyramids desert", "pyramids giza", "desert sand dunes"]
MED = ["medieval village", "medieval town", "medieval castle"]

INTRO = [
 seg("¿Cuánto durarías en cada época de la historia? Palito viaja a cinco, y tiene que sobrevivir en todas.",
     "How long would you last in every era of history? Stickman travels to five, and has to survive them all.",
     scene="jungle", cam="zoom_in", fx=["flash"], actors=[P(type="stickman", x=0.45, do="jump", hops=1, face="shock", icon="?")]),
 seg("Dinosaurios, Edad de Hielo, Egipto, Pompeya y la peste negra. Y cada una es peor que la anterior.",
     "Dinosaurs, the Ice Age, Egypt, Pompeii and the Black Death. And each one is worse than the last.",
     scene="jungle", cam="close", pop=("5 ÉPOCAS, 24 H CADA UNA", "5 ERAS, 24 H EACH"), actors=[P(x=0.45, do="flex", face="smug")]),
]

def load(fn, first_es, first_en):
    out = []
    es = json.load(open(ROOT + fn[0]))["shorts"][0]["segments"]
    en = json.load(open(ROOT + fn[1]))["shorts"][0]["segments"]
    for a, b in zip(es, en):
        if a.get("cta"):
            continue
        k = {x: y for x, y in a.items() if x != "text"}
        if "pop" in k:
            k["pop"] = (a["pop"], b["pop"])
        out.append((a["text"], b["text"], k))
    out[0] = (first_es, first_en, out[0][2])
    return out

DINO = load(("stickman-es-dinosaurios-24h.json", "stickman-en-dinosaurs-24h.json"),
            "Primera parada: hace 68 millones de años, con dinosaurios. Misión: sobrevivir 24 horas.",
            "First stop: 68 million years ago, with dinosaurs. Mission: survive 24 hours.")
DINO[0][2]["pop"] = ("ÉPOCA 1: DINOSAURIOS", "ERA 1: DINOSAURS")
DINO[0][2]["fx"] = ["flash"]

ICEAGE = [
 seg("Época dos: la Edad de Hielo, hace veinte mil años. Hacía tanto frío que el mar estaba ciento veinte metros más bajo.",
     "Era two: the Ice Age, twenty thousand years ago. It was so cold the sea was about four hundred feet lower.",
     scene="ice", cam="zoom_in", clock="00:00", meter=100, fx=["flash", "snow"], pop=("ÉPOCA 2: EDAD DE HIELO", "ERA 2: ICE AGE"),
     actors=[P(type="stickman", outfit="caveman", x=0.45, do="shiver", face="cold")]),
 seg("Buena noticia: acá ya hay humanos como vos. Cazan, pintan cuevas y cosen ropa con agujas de hueso.",
     "Good news: there are already humans like you. They hunt, paint caves and sew clothes with bone needles.",
     scene="cave", cam="close", meter=95, pop=("AGUJAS DE HUESO", "BONE NEEDLES"), actors=[P(x=0.45, do="think", face="happy", icon="idea")]),
 seg("En América vivía el Smilodon, un felino con colmillos de casi treinta centímetros.",
     "In the Americas lived Smilodon, a cat with fangs almost a foot long.",
     scene="ice", cam="zoom_in", focus="smilo", meter=70, fx=["snow"], pop=("COLMILLOS DE 30 CM", "FOOT-LONG FANGS"), pop_color="#FF3B30",
     actors=[P(x=0.2, do="scared", scale=0.8), {"id": "smilo", "type": "sabercat", "x": 0.72, "do": "roar", "facing": "left"}]),
 seg("Te mira. Lo mirás. ¡Corré!", "It looks at you. You look at it. Run!",
     scene="ice", cam="pan_left", meter=50, fx=["snow"],
     actors=[P(x=0.45, to=-0.25, do="flee", until=0.95, scale=0.8), {"id": "smilo", "x": 1.2, "to": 0.35, "do": "chase", "facing": "left"}]),
 seg("Te salvás trepando una roca: el Smilodon cazaba al acecho y no corría distancias largas.",
     "You're saved by climbing a rock: Smilodon was an ambush hunter, not a long-distance runner.",
     scene="ice", cam="zoom_in", meter=55, pop=("CAZADOR AL ACECHO", "AMBUSH HUNTER"), props=[{"type": "bigrock", "x": 0.4}],
     actors=[P(x=0.4, do="cheer", face="happy", lift=170), {"id": "smilo", "x": 0.75, "do": "idle", "facing": "left", "icon": "?"}]),
 seg("Hora seis: una manada de mamuts lanudos. Tres metros de alto y casi diez centímetros de grasa bajo la piel.",
     "Hour six: a herd of woolly mammoths. Ten feet tall, with almost four inches of fat under the skin.",
     scene="ice", cam="zoom_out", clock="06:00", meter=60, pop=("3 METROS DE ALTO", "10 FEET TALL"),
     actors=[P(x=0.2, do="point", face="shock", scale=0.8), {"id": "mamut", "type": "mammoth", "x": 1.3, "to": 0.65, "do": "walk", "facing": "left"}]),
 seg("Cazar uno era trabajo en equipo, y se aprovechaba todo: carne, piel y huesos.",
     "Hunting one was teamwork, and nothing was wasted: meat, fur and bones.",
     scene="ice", cam="close", meter=65, actors=[P(x=0.45, do="hold", prop="spear", face="angry")]),
 seg("Con huesos de mamut hasta se hacían casas: en Ucrania hay chozas armadas con cientos de huesos.",
     "People even built houses from mammoth bones: in Ukraine there are huts made of hundreds of them.",
     scene="ice", cam="zoom_in", meter=70, pop=("CASAS DE HUESO", "BONE HOUSES"), props=[{"type": "bones", "x": 0.7}, {"type": "hut", "x": 0.25}],
     actors=[P(x=0.5, do="wave", face="happy")]),
 seg("De noche, el fuego es vida: con veinte grados bajo cero, sin él no llegás a la mañana.",
     "At night, fire is life: at minus four Fahrenheit, without it you won't see morning.",
     scene="night", cam="zoom_in", clock="20:00", meter=40, fx=["snow"], props=[{"type": "fire", "x": 0.58}],
     actors=[P(x=0.4, do="sit", face="cold")]),
 seg("Y un dato loco: los últimos mamuts vivieron hasta hace cuatro mil años, cuando ya existían las pirámides.",
     "And a wild fact: the last mammoths lived until four thousand years ago, when the pyramids already existed.",
     scene="ice", cam="zoom_out", clock="24:00", meter=70, pop=("MAMUTS + PIRÁMIDES", "MAMMOTHS + PYRAMIDS"), pop_color="#34C759",
     actors=[P(x=0.3, do="shock" if False else "scared", face="shock", icon="!"), {"id": "mamut", "x": 0.72, "do": "idle", "facing": "left"}]),
]
EGYPT = [
 seg("Hablando de pirámides: época tres, Egipto, hace cuatro mil quinientos años.",
     "Speaking of pyramids: era three, Egypt, four and a half thousand years ago.",
     scene="plains", bg=EGY, time="day", cam="zoom_in", clock="00:00", meter=100, fx=["flash"], pop=("ÉPOCA 3: EGIPTO", "ERA 3: EGYPT"),
     actors=[P(type="stickman", outfit="tunic", cloth="#F2EBD9", x=0.45, do="jump", hops=1, face="happy")]),
 seg("Te toca trabajar en la Gran Pirámide: más de dos millones de bloques de piedra.",
     "You're put to work on the Great Pyramid: over two million stone blocks.",
     scene="plains", bg=EGY, cam="close", meter=90, pop=("+2.000.000 BLOQUES", "2,000,000+ BLOCKS"),
     actors=[P(x=0.45, do="facepalm", face="sad", sweat=True)]),
 seg("Pero tranqui: no la hicieron esclavos. Eran trabajadores con paga, comida y hasta atención médica.",
     "But relax: it wasn't built by slaves. They were paid workers, with food and even medical care.",
     scene="plains", bg=EGY, cam="pan_right", meter=95, pop=("NO ERAN ESCLAVOS", "NOT SLAVES"), pop_color="#34C759",
     actors=[P(x=0.3, do="cheer", face="happy"), npc("obrero", cloth="#E8DCC0", x=0.7, do="wave", face="happy", facing="left")]),
 seg("¿La paga? Pan y cerveza. Unos cuatro o cinco litros por día.",
     "The pay? Bread and beer. About a gallon a day.",
     scene="plains", bg=EGY, cam="zoom_in", meter=100, pop=("5 LITROS DE CERVEZA", "A GALLON OF BEER"),
     actors=[P(x=0.45, do="eat", face="eat", prop="meat")]),
 seg("Ojo: era una cerveza espesa y suave, casi como una sopa.",
     "Careful: it was a thick, mild beer, almost like soup.",
     scene="plains", bg=EGY, cam="close", meter=100, actors=[P(x=0.45, do="shrug", face="smug")]),
 seg("El trabajo es durísimo: bloques de más de dos toneladas, arrastrados en trineos sobre arena mojada.",
     "The work is brutal: blocks over two tons, dragged on sleds across wet sand.",
     scene="plains", bg=EGY, cam="pan_left", clock="06:00", meter=70, pop=("ARENA MOJADA", "WET SAND"),
     props=[{"type": "bigrock", "x": 0.55}], actors=[P(x=0.75, to=0.68, do="hold", face="angry", sweat=True)]),
 seg("Hora diez: te lastimás. Por suerte, los médicos egipcios ya curaban heridas con miel.",
     "Hour ten: you get hurt. Luckily, Egyptian doctors already treated wounds with honey.",
     scene="plains", bg=EGY, cam="zoom_in", clock="10:00", meter=60, pop=("MIEL COMO REMEDIO", "HONEY AS MEDICINE"),
     actors=[P(x=0.4, do="sit", face="sad"), npc("medico", cloth="#FFFFFF", x=0.68, do="point", face="happy", facing="left")]),
 seg("Y un dato que rompe la cabeza: Cleopatra vivió más cerca de la llegada a la Luna que de esta pirámide.",
     "And a mind-blowing fact: Cleopatra lived closer to the Moon landing than to the building of this pyramid.",
     scene="sunset", bg=EGY, cam="zoom_out", clock="24:00", meter=90, pop=("CLEOPATRA → LUNA", "CLEOPATRA → MOON"),
     actors=[P(x=0.45, do="scared", face="shock", icon="!")]),
]
MIDCTA = seg("¡Ey! Si te está gustando, suscribite para no perderte ningún viaje de Palito. ¡Y dale like!",
             "Hey! If you're enjoying this, subscribe so you never miss a Stickman trip. And hit like!",
             scene="plains", bg=EGY, cam="close", cta=True, actors=[P(x=0.3, do="cheer", face="happy")])
POMP = load(("stickman-es-pompeya-24h.json", "stickman-en-pompeii-24h.json"),
            "Época cuatro: Pompeya, en el año 79, al pie de un volcán dormido.",
            "Era four: Pompeii, in the year 79, at the foot of a sleeping volcano.")
POMP[0][2]["pop"] = ("ÉPOCA 4: POMPEYA", "ERA 4: POMPEII")
PLAGUE = [
 seg("Última época, la más peligrosa: Europa, año 1348. Llega la peste negra.",
     "Last era, the deadliest: Europe, 1348. The Black Death arrives.",
     scene="plains", bg=MED, time="storm", cam="zoom_in", clock="00:00", meter=100, fx=["flash"], pop=("ÉPOCA 5: PESTE NEGRA", "ERA 5: BLACK DEATH"),
     actors=[P(type="stickman", outfit="tunic", cloth="#7A5C3E", x=0.45, do="scared", face="shock")]),
 seg("Mató a entre un tercio y la mitad de los europeos en solo unos años.",
     "It killed between a third and half of all Europeans in just a few years.",
     scene="plains", bg=MED, time="storm", cam="close", meter=80, pop=("1 DE CADA 3", "1 IN 3"), pop_color="#FF3B30",
     actors=[P(x=0.45, do="stand", face="sad", icon="skull")]),
 seg("La causa: una bacteria, Yersinia pestis, que viajaba en las pulgas de las ratas.",
     "The cause: a bacterium, Yersinia pestis, carried by fleas on rats.",
     scene="plains", bg=MED, time="storm", cam="zoom_in", meter=75, pop=("PULGAS DE RATA", "RAT FLEAS"),
     actors=[P(x=0.45, do="crouch", face="scared", sweat=True)]),
 seg("Pero nadie lo sabía. Los médicos creían que la culpa era del aire podrido.",
     "But nobody knew. Doctors blamed rotten air.",
     scene="plains", bg=MED, time="storm", cam="pan_right", meter=70, pop=("¿AIRE PODRIDO?", "ROTTEN AIR?"),
     actors=[P(x=0.3, do="think", face="normal", icon="?"), npc("doctor", cloth="#2E2E2E", x=0.7, do="point", face="smug", facing="left")]),
 seg("¿Los remedios? Oler flores, sangrías y vinagre. No servían.",
     "The cures? Sniffing flowers, bloodletting and vinegar. None worked.",
     scene="plains", bg=MED, time="storm", cam="close", meter=60, actors=[P(x=0.45, do="facepalm", face="sad")]),
 seg("Y la famosa máscara de pájaro llegó tres siglos después, recién en el mil seiscientos.",
     "And the famous bird mask came three centuries later, in the sixteen hundreds.",
     scene="plains", bg=MED, time="storm", cam="zoom_in", meter=60, pop=("LA MÁSCARA: 1600s", "THE MASK: 1600s"),
     actors=[P(x=0.45, do="shrug", face="smug")]),
 seg("Hora ocho: alguien tose al lado tuyo. Mala señal: una forma de la peste atacaba los pulmones y se contagiaba así.",
     "Hour eight: someone coughs next to you. Bad sign: one form of the plague hit the lungs and spread that way.",
     scene="plains", bg=MED, time="storm", cam="close", clock="08:00", meter=30, pop=("PESTE NEUMÓNICA", "PNEUMONIC PLAGUE"), pop_color="#FF3B30",
     actors=[P(x=0.35, do="scared", face="shock", icon="!"), npc("tos", cloth="#6B5B4B", x=0.68, do="facepalm", face="sad", facing="left")]),
 seg("¿Cómo sobrevivir? Alejarte de todos. De ahí viene la cuarentena: cuarenta días de aislamiento.",
     "How to survive? Stay away from everyone. That's where quarantine comes from: forty days of isolation.",
     scene="plains", bg=MED, time="storm", cam="pan_left", meter=55, pop=("40 DÍAS = CUARENTENA", "40 DAYS = QUARANTINE"), pop_color="#34C759",
     actors=[P(x=0.6, to=0.15, do="walk", face="normal")]),
 seg("Si llegás a la hora veinticuatro sano, ganaste... y sobreviviste a las cinco épocas.",
     "Make it to hour twenty-four healthy and you win... and you've survived all five eras.",
     scene="sunset", bg=MED, cam="zoom_out", clock="24:00", meter=80, pop=("¡SOBREVIVISTE!", "YOU SURVIVED!"), pop_color="#34C759",
     actors=[P(x=0.45, do="cheer", face="happy")]),
]
OUTRO = [
 seg("¿Cuál fue la peor época para vos? Dejalo en los comentarios.",
     "Which era was the worst for you? Tell me in the comments.",
     scene="plains", bg=MED, cam="close", actors=[P(x=0.45, do="think", face="happy", icon="?")]),
 seg("¡Dale like, compartilo con alguien que no duraría ni una hora, y suscribite: el próximo viaje es al Titanic!",
     "Smash like, share it with someone who wouldn't last an hour, and subscribe: the next trip is the Titanic!",
     scene="plains", bg=MED, cam="close", cta=True, actors=[P(x=0.3, do="wave", face="happy")]),
]
SHORT_END = {
 "ice": ("¿Vos sobrevivías? ¡Dale like, compartilo y suscribite! El video completo, en el canal.",
         "Would you survive? Smash like, share it and subscribe! Full video on the channel."),
}
def short_from(era, hook, title, sdesc, music, mid_after=4, first=None):
    segs = copy.deepcopy(era)
    if first:
        segs[0] = (first[0], first[1], segs[0][2])
        segs[0][2].pop("pop", None)
    mid = seg("¡Suscribite para más videos y no te pierdas nada de este canal!",
              "Subscribe for more videos and don't miss anything on this channel!",
              scene=segs[mid_after][2]["scene"], cam="close", cta=True, actors=[P(x=0.5, do="cheer", face="happy")])
    if segs[mid_after][2].get("bg"):
        mid[2]["bg"] = segs[mid_after][2]["bg"]
    segs.insert(mid_after + 1, mid)
    end = seg(*SHORT_END["ice"], scene=segs[-1][2]["scene"], cam="close", cta=True, actors=[P(x=0.5, do="wave", face="happy")])
    if segs[-1][2].get("bg"):
        end[2]["bg"] = segs[-1][2]["bg"]
    segs.append(end)
    return dict(hook=hook, title=title, sdesc=sdesc, music=music, segs=segs)

SHORTS = [
 short_from(ICEAGE, ("¿SOBREVIVIRÍAS 24 H EN LA EDAD DE HIELO?", "COULD YOU SURVIVE 24 H IN THE ICE AGE?"),
            ("¿Sobrevivirías 24 horas en la Edad de Hielo?", "Could You Survive 24 Hours in the Ice Age?"),
            ("Mamuts, dientes de sable y veinte bajo cero. ¿Llegás a la hora 24?", "Mammoths, saber-tooths and brutal cold. Can you make it to hour 24?"),
            "fluffing-a-duck",
            first=("Una máquina del tiempo te deja en la Edad de Hielo, hace veinte mil años. El mar estaba ciento veinte metros más bajo.",
                   "A time machine drops you in the Ice Age, twenty thousand years ago. The sea was about four hundred feet lower.")),
 short_from(EGYPT, ("¿SOBREVIVIRÍAS CONSTRUYENDO LAS PIRÁMIDES?", "COULD YOU SURVIVE BUILDING THE PYRAMIDS?"),
            ("¿Sobrevivirías un día construyendo las pirámides?", "Could You Survive a Day Building the Pyramids?"),
            ("Dos millones de bloques, cerveza como sueldo y miel como remedio. Todo real.", "Two million blocks, beer as pay and honey as medicine. All real."),
            "jaunty-gumption", mid_after=3,
            first=("Una máquina del tiempo te deja en Egipto, hace cuatro mil quinientos años. Te toca la Gran Pirámide.",
                   "A time machine drops you in Egypt, four and a half thousand years ago. You're on Great Pyramid duty.")),
 short_from(PLAGUE, ("¿SOBREVIVIRÍAS A LA PESTE NEGRA?", "COULD YOU SURVIVE THE BLACK DEATH?"),
            ("¿Sobrevivirías 24 horas durante la peste negra?", "Could You Survive 24 Hours in the Black Death?"),
            ("Europa, 1348: mató a uno de cada tres. ¿Cómo sobrevivías?", "Europe, 1348: it killed one in three. How would you survive?"),
            "volatile-reaction", mid_after=3,
            first=("Una máquina del tiempo te deja en Europa, año 1348. Llega la peste negra.",
                   "A time machine drops you in Europe, 1348. The Black Death arrives.")),
]
# ---------------- datos extra sólo para el video largo ----------------
def ins(lst, extra):
    lst = copy.deepcopy(lst)
    for pos, items in sorted(extra.items(), reverse=True):
        for it in reversed(items):
            lst.insert(pos + 1, it)
    return lst
def fact(es, en, scene, pop=None, bg=None, do="think", face="happy", **k):
    d = dict(scene=scene, cam=k.pop("cam", "close"), actors=[P(x=k.pop("x", 0.45), do=do, face=face, **k.pop("pk", {}))], **k)
    if pop: d["pop"] = pop
    if bg: d["bg"] = bg
    return seg(es, en, **d)
DINO_X = {
 1: [fact("Y ojo con el reloj: el día duraba media hora menos. El año tenía unos trescientos setenta y dos días.",
          "And watch the clock: a day was half an hour shorter. A year had about three hundred seventy-two days.",
          "jungle", ("DÍAS DE 23 H Y MEDIA", "23.5-HOUR DAYS"), do="shrug", face="smug")],
 5: [fact("Los huevos de algunos dinosaurios tardaban de tres a seis meses en nacer. Mucho más que los de un ave.",
          "Some dinosaur eggs took three to six months to hatch. Way longer than a bird's.",
          "plains", ("HUEVOS: 3 A 6 MESES", "EGGS: 3-6 MONTHS"), props=[{"type": "nest", "x": 0.7}], do="point")],
 7: [fact("Dato loco: el T-rex vivió más cerca en el tiempo de nosotros que del Stegosaurus.",
          "Wild fact: T. rex lived closer in time to us than to Stegosaurus.",
          "jungle", ("T-REX MÁS CERCA DE VOS", "T. REX IS CLOSER TO YOU"), do="scared", face="shock", cam="zoom_in"),
     fact("Y muchos dinosaurios tenían plumas. Hasta algunos parientes del T-rex.",
          "And many dinosaurs had feathers. Even some T. rex relatives.",
          "jungle", ("DINOSAURIOS CON PLUMAS", "FEATHERED DINOSAURS"), do="shrug", face="smug")],
 10: [fact("Para despegar, el Quetzalcoatlus se impulsaba con los brazos, como un salto con garrocha.",
           "To take off, Quetzalcoatlus vaulted with its arms, like a pole vaulter.",
           "sunset", ("DESPEGUE CON LOS BRAZOS", "ARM-POWERED TAKEOFF"), do="cheer", face="shock")],
 11: [fact("Y algo para pensar en la oscuridad: las aves de hoy son dinosaurios. La gallina es pariente del T-rex.",
           "Something to think about in the dark: today's birds are dinosaurs. Chickens are T. rex relatives.",
           "night", ("LA GALLINA: PARIENTE DEL T-REX", "CHICKENS: T. REX RELATIVES"), do="think", face="smug", icon="idea")],
}
ICE_X = {
 0: [fact("Casi un cuarto de la tierra firme estaba bajo hielo, y se podía caminar de Asia a América por un puente de tierra.",
          "Almost a quarter of the land was under ice, and you could walk from Asia to America over a land bridge.",
          "ice", ("PUENTE DE ASIA A AMÉRICA", "ASIA-AMERICA LAND BRIDGE"), do="point", fx=["snow"])],
 1: [fact("Los neandertales ya se habían extinguido. Ahora solo quedan humanos como vos.",
          "Neanderthals were already extinct. Only humans like you are left.",
          "cave", ("ADIÓS, NEANDERTALES", "BYE, NEANDERTHALS"), do="stand", face="sad"),
     fact("Y las pinturas de la cueva de Chauvet, en Francia, ya tenían más de quince mil años de antigüedad.",
          "And the paintings in France's Chauvet Cave were already over fifteen thousand years old.",
          "cave", ("ARTE DE 36.000 AÑOS", "36,000-YEAR-OLD ART"), do="point", face="happy", cam="zoom_in")],
 5: [fact("Los colmillos de un mamut podían pasar los cuatro metros de largo.",
          "A mammoth's tusks could grow over thirteen feet long.",
          "ice", ("COLMILLOS DE 4 METROS", "13-FOOT TUSKS"), do="scared", face="shock", fx=["snow"]),
     fact("También había rinocerontes lanudos y ciervos gigantes con astas de más de tres metros.",
          "There were also woolly rhinos and giant deer with antlers over ten feet wide.",
          "ice", ("ASTAS DE 3 METROS", "10-FOOT ANTLERS"), do="shrug", face="shock", fx=["snow"])],
}
EGY_X = {
 1: [fact("Trabajaban entre veinte y treinta mil personas, organizadas en equipos con nombres como 'Los amigos de Keops'.",
          "Twenty to thirty thousand people worked there, in crews with names like 'Friends of Khufu'.",
          "plains", ("'LOS AMIGOS DE KEOPS'", "'FRIENDS OF KHUFU'"), bg=EGY, do="cheer")],
 5: [fact("La Gran Pirámide fue el edificio más alto del mundo durante unos tres mil ochocientos años.",
          "The Great Pyramid was the tallest building in the world for about three thousand eight hundred years.",
          "plains", ("RÉCORD: 3.800 AÑOS", "RECORD: 3,800 YEARS"), bg=EGY, do="point", cam="zoom_out"),
     fact("Y no era color arena: estaba cubierta de piedra caliza blanca y pulida que brillaba al sol.",
          "And it wasn't sand-colored: it was covered in polished white limestone that shone in the sun.",
          "plains", ("ERA BLANCA Y BRILLANTE", "IT WAS SHINY WHITE"), bg=EGY, do="shock" if False else "scared", face="shock")],
 6: [fact("El maquillaje negro de los ojos, el kohl, además protegía del sol y de algunas infecciones.",
          "The black eye makeup, kohl, also helped protect against the sun and some infections.",
          "plains", ("MAQUILLAJE QUE CURA", "MAKEUP AS MEDICINE"), bg=EGY, do="flex", face="smug"),
     fact("Y cuidado con los gatos: eran sagrados, y matar uno podía costarte la vida.",
          "And careful with cats: they were sacred, and killing one could cost you your life.",
          "plains", ("GATOS SAGRADOS", "SACRED CATS"), bg=EGY, do="scared", face="scared", sweat=True)],
}
POMP_X = {
 0: [fact("Era una ciudad rica de unos once mil habitantes, con un anfiteatro para veinte mil personas.",
          "It was a rich city of about eleven thousand people, with an amphitheater for twenty thousand.",
          "roman", ("ANFITEATRO: 20.000", "ARENA FOR 20,000"), bg=["pompeii ruins vesuvius", "pompeii ruins", "roman ruins"], do="wave")],
 3: [fact("Las calles tenían piedras altas para cruzar sin pisar el agua sucia: las primeras sendas peatonales.",
          "Streets had raised stepping stones so you could cross without stepping in dirty water: early crosswalks.",
          "roman", ("SENDAS PEATONALES", "ANCIENT CROSSWALKS"), bg=["pompeii ruins vesuvius", "pompeii ruins", "roman ruins"], do="walk", face="happy"),
     fact("Y en algunas puertas había mosaicos que decían 'Cave canem': cuidado con el perro.",
          "And some doorways had mosaics reading 'Cave canem': beware of the dog.",
          "roman", ("'CUIDADO CON EL PERRO'", "'BEWARE OF THE DOG'"), bg=["pompeii ruins vesuvius", "pompeii ruins", "roman ruins"], do="scared", face="scared")],
 12: [fact("La ciudad quedó enterrada y olvidada hasta que empezaron a excavarla en mil setecientos cuarenta y ocho.",
           "The city stayed buried and forgotten until excavations began in seventeen forty-eight.",
           "roman", ("REDESCUBIERTA EN 1748", "REDISCOVERED IN 1748"), bg=["pompeii ruins vesuvius", "pompeii ruins", "roman ruins"], do="point", cam="zoom_out")],
}
PLAGUE_X = {
 0: [fact("Llegó en barcos al puerto de Mesina, en Sicilia, a fines de mil trescientos cuarenta y siete.",
          "It arrived on ships at the port of Messina, in Sicily, in late thirteen forty-seven.",
          "plains", ("MESINA, 1347", "MESSINA, 1347"), bg=MED, time="storm", do="point", face="scared")],
 2: [fact("El síntoma clásico: bultos negros e hinchados llamados bubones. De ahí, 'peste bubónica'.",
          "The classic symptom: swollen black lumps called buboes. Hence, 'bubonic plague'.",
          "plains", ("BUBONES", "BUBOES"), bg=MED, time="storm", do="facepalm", face="sad")],
 5: [fact("Las ciudades eran sucias: la basura y los desechos terminaban en la calle. Paraíso para ratas.",
          "Cities were filthy: trash and waste ended up in the street. Paradise for rats.",
          "plains", ("PARAÍSO PARA RATAS", "RAT PARADISE"), bg=MED, time="storm", do="facepalm", face="sad"),
     fact("Algunos creían que era un castigo divino y se azotaban en procesión: los flagelantes.",
          "Some thought it was divine punishment and whipped themselves in processions: the flagellants.",
          "plains", ("LOS FLAGELANTES", "THE FLAGELLANTS"), bg=MED, time="storm", do="scared", face="shock")],
 7: [fact("Después de la peste faltaba gente para trabajar, y los sueldos subieron muchísimo.",
          "After the plague there weren't enough workers, and wages shot up.",
          "plains", ("SUELDOS POR LAS NUBES", "WAGES SKYROCKETED"), bg=MED, do="cheer", face="happy"),
     fact("Y la mejor noticia: hoy la peste se cura con antibióticos.",
          "And the best news: today the plague is cured with antibiotics.",
          "plains", ("HOY: ANTIBIÓTICOS", "TODAY: ANTIBIOTICS"), bg=MED, do="flex", face="happy", pop_color="#34C759")],
}

LONG = INTRO + ins(DINO, DINO_X) + ins(ICEAGE, ICE_X) + ins(EGYPT, EGY_X) + [MIDCTA] + ins(POMP, POMP_X) + ins(PLAGUE, PLAGUE_X) + OUTRO
META = {
 "es": dict(id="2026-12-15-cinco-epocas", channel="stickman-es",
   title="¿Cuánto Durarías en Cada Época de la Historia?",
   hook="¿CUÁNTO DURARÍAS EN CADA ÉPOCA?", thumbnail_text="¿DURARÍAS 1 DÍA?",
   description="Palito viaja a cinco épocas de la historia y tiene que sobrevivir 24 horas en cada una: dinosaurios, Edad de Hielo, la Gran Pirámide de Egipto, Pompeya y la peste negra. Todo con datos reales.\n\n¿Cuál fue la peor para vos? Comentalo.",
   hashtags=["#stickman","#historia","#curiosidades","#dinosaurios","#edaddehielo","#egipto","#pompeya","#pestenegra","#sobrevivir","#datoscuriosos","#animacion","#historiauniversal","#piramides","#mamut"],
   tags=["stickman","historia","sobrevivir 24 horas","sobrevivirías","cuánto durarías","épocas de la historia","dinosaurios","edad de hielo","mamut","dientes de sable","egipto","pirámides","gran pirámide","cleopatra","pompeya","vesubio","peste negra","edad media","cuarentena","curiosidades","datos curiosos","stickman vs la historia","animación","historia universal","qué pasaría si","máquina del tiempo"]),
 "en": dict(id="2026-12-15-five-eras", channel="stickman-en",
   title="How Long Would You Last in Every Era of History?",
   hook="HOW LONG WOULD YOU LAST IN EVERY ERA?", thumbnail_text="COULD YOU LAST 1 DAY?",
   description="Stickman travels to five eras of history and has to survive 24 hours in each: dinosaurs, the Ice Age, Egypt's Great Pyramid, Pompeii and the Black Death. All real facts.\n\nWhich era was the worst for you? Tell me in the comments.",
   hashtags=["#stickman","#history","#facts","#dinosaurs","#iceage","#egypt","#pompeii","#blackdeath","#survival","#funfacts","#animation","#worldhistory","#pyramids","#mammoth"],
   tags=["stickman","history","survive 24 hours","could you survive","how long would you last","eras of history","dinosaurs","ice age","woolly mammoth","saber tooth","ancient egypt","pyramids","great pyramid","cleopatra","pompeii","vesuvius","black death","middle ages","quarantine","history facts","fun facts","stickman vs history","animation","world history","what if","time machine"]),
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
    thumb = next(i for i, s in enumerate(segs) if any(a.get("do") == "roar" and a.get("type") == "trex" for a in s.get("actors", [])))
    d = {"id": m["id"], "channel": m["channel"], "engine": "stickman", "title": m["title"], "hook": m["hook"],
         "thumbnail_text": m["thumbnail_text"], "thumb_segment": thumb,
         "stick_thumb": {"scene": "jungle", "text": m["thumbnail_text"].replace("1 DÍA", "\n1 DÍA").replace("LAST", "\nLAST").split("\n"),
                         "actors": [{"type": "trex", "x": 0.97, "do": "roar", "facing": "left", "size": 1.05},
                                    {"type": "stickman", "x": 0.62, "do": "scared", "face": "shock"}]}, "music": "monkeys-spinning-monkeys",
         "description": m["description"], "hashtags": m["hashtags"], "tags": m["tags"], "segments": segs, "shorts": []}
    for sh in SHORTS:
        d["shorts"].append({"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li],
                            "music": sh["music"], "segments": build(sh["segs"], li)})
    fn = f"{ROOT}{m['channel']}-{m['id'][11:]}.json"
    json.dump(d, open(fn, "w"), ensure_ascii=False, indent=2)
    print(fn, len(segs), sum(len(s["text"].split()) for s in segs), [len(s["segments"]) for s in d["shorts"]])


import json
P = lambda **k: {"id": "palito", **k}
def npc(i, **k): return {"id": i, "type": "stickman", "outfit": "tunic", "band": "none", **k}
RUINS = ["pompeii ruins vesuvius", "pompeii ruins", "roman ruins"]
S = [  # (es, en, extra)
 ("Una máquina del tiempo te deja en Pompeya, en el año 79. Misión: sobrevivir 24 horas.",
  "A time machine drops you in Pompeii, in the year 79. Mission: survive 24 hours.",
  dict(scene="roman", bg=RUINS, cam="zoom_in", clock="00:00", meter=100, fx=["flash"],
       actors=[P(type="stickman", outfit="tunic", x=0.45, do="jump", hops=1, face="shock", icon="?")])),
 ("Buena noticia: había más de ochenta puestos de comida rápida, los termopolios.",
  "Good news: there were over eighty fast-food counters, called thermopolia.",
  dict(scene="roman", bg=RUINS, cam="close", meter=100, pop=("+80 COMIDAS RÁPIDAS", "80+ FAST FOOD SPOTS"),
       actors=[P(x=0.38, do="eat", face="eat", prop="meat"), npc("vendedor", cloth="#8FB3D9", x=0.74, do="wave", face="happy", facing="left")])),
 ("Las paredes estaban llenas de grafitis: chistes, insultos y hasta propaganda política.",
  "The walls were covered in graffiti: jokes, insults and even political ads.",
  dict(scene="roman", bg=RUINS, cam="pan_right", meter=95, pop=("GRAFITIS ROMANOS", "ROMAN GRAFFITI"),
       actors=[P(x=0.3, to=0.55, do="walk", then="point", face="happy")])),
 ("Y en las lavanderías, la ropa se lavaba con pis. Sí: orina humana.",
  "And at the laundries, clothes were washed with pee. Yes: human urine.",
  dict(scene="roman", bg=RUINS, cam="close", meter=90, pop=("LAVABAN CON PIS", "WASHED WITH PEE"),
       actors=[P(x=0.5, do="facepalm", face="sad", sweat=True)])),
 ("Lo raro: nadie sabía que el Vesubio era un volcán. Tenía viñedos hasta arriba.",
  "The weird part: nobody knew Vesuvius was a volcano. It had vineyards almost to the top.",
  dict(scene="roman", bg=RUINS, cam="zoom_out", clock="04:00", meter=90,
       pop=("¿UN VOLCÁN? NI IDEA", "A VOLCANO? NO IDEA"), actors=[P(x=0.4, do="shrug", face="smug")])),
 ("Hora cinco: ¡BUM! La montaña explota y lanza una columna de más de treinta kilómetros.",
  "Hour five: BOOM! The mountain explodes, blasting a column over twenty miles high.",
  dict(scene="volcano", cam="zoom_in", clock="05:00", meter=65, fx=["flash", "shake", "meteor"],
       pop=("COLUMNA DE 30 KM", "20-MILE COLUMN"), pop_color="#FF3B30",
       actors=[P(x=0.45, do="scared", face="shock", icon="!")])),
 ("¡Ey! Suscribite para más videos y no te pierdas nada de este canal.",
  "Hey! Subscribe for more videos and don't miss anything on this channel!",
  dict(scene="roman", bg=RUINS, cam="close", cta=True, actors=[P(x=0.5, do="cheer", face="happy")])),
 ("Empieza a llover piedra pómez: unos quince centímetros por hora. Los techos se derrumban.",
  "Then it rains pumice: about six inches per hour. Roofs start collapsing.",
  dict(scene="ashfall", cam="pan_left", meter=50, fx=["ash", "shake"], pop=("15 CM POR HORA", "6 INCHES AN HOUR"),
       actors=[P(x=0.75, to=0.15, do="flee", face="scared")])),
 ("Muchos se quedan adentro esperando que pase. Error fatal.",
  "Many people stay inside, waiting for it to pass. Fatal mistake.",
  dict(scene="ashfall", cam="close", meter=40, fx=["ash"], pop=("ERROR FATAL", "FATAL MISTAKE"), pop_color="#FF3B30",
       actors=[P(x=0.35, do="crouch", face="scared", sweat=True), npc("vecino", cloth="#B5654A", x=0.7, do="sit", face="sad", facing="left")])),
 ("Del otro lado de la bahía, un chico de diecisiete años lo anota todo: Plinio el Joven.",
  "Across the bay, a seventeen-year-old writes it all down: Pliny the Younger.",
  dict(scene="coast", bg=["bay of naples", "mediterranean coast"], cam="zoom_in", meter=40,
       pop=("PLINIO EL JOVEN", "PLINY THE YOUNGER"),
       actors=[npc("plinio", outfit="toga", x=0.55, do="point", face="shock", facing="left"), P(x=0.25, do="think", scale=0.8)])),
 ("Su tío, Plinio el Viejo, salió en barco a rescatar gente... y no volvió.",
  "His uncle, Pliny the Elder, sailed off to rescue people... and never came back.",
  dict(scene="coast", bg=["bay of naples", "mediterranean coast"], cam="close", meter=35,
       pop=("PLINIO EL VIEJO", "PLINY THE ELDER"), actors=[P(x=0.45, do="stand", face="sad")])),
 ("Hora catorce: todo es ceniza y oscuridad. Ni las antorchas alcanzan.",
  "Hour fourteen: everything is ash and darkness. Even torches barely help.",
  dict(scene="night", cam="zoom_in", clock="14:00", meter=25, fx=["ash"],
       actors=[P(x=0.45, do="hold", face="scared", prop="torch")])),
 ("Hora veintitrés: baja una nube ardiente, a más de cien kilómetros por hora y a cientos de grados.",
  "Hour twenty-three: a burning cloud rushes down at over sixty miles per hour, hundreds of degrees hot.",
  dict(scene="volcano", cam="pan_left", clock="23:00", meter=5, fx=["red", "shake", "ash"],
       pop=("+100 KM/H", "60+ MPH"), pop_color="#FF3B30", actors=[P(x=0.8, to=-0.2, do="flee", face="scared")])),
 ("¿Cómo sobrevivir? Irte apenas empezó. La mayoría de los pompeyanos lo hizo y se salvó.",
  "How to survive? Leave the moment it started. Most people in Pompeii did, and they made it.",
  dict(scene="coast", bg=["bay of naples", "mediterranean coast"], cam="zoom_out", clock="24:00", meter=60,
       pop=("LA MAYORÍA HUYÓ", "MOST ESCAPED"), pop_color="#34C759", actors=[P(x=0.45, do="cheer", face="happy")])),
 ("¿Vos te ibas o te quedabas? ¡Dale like, compartilo y suscribite, que se viene el Titanic!",
  "Would you leave or stay? Smash like, share it and subscribe, because the Titanic is next!",
  dict(scene="roman", bg=RUINS, cam="close", cta=True, actors=[P(x=0.5, do="wave", face="happy")])),
]
META = {
 "es": dict(id="2026-12-15-pompeya-24h", channel="stickman-es",
   description="¿Podrías sobrevivir 24 horas en Pompeya cuando explotó el Vesubio? Comida rápida romana, grafitis, Plinio y la nube ardiente: todo real.",
   hashtags=["#stickman","#pompeya","#vesubio","#sobrevivir","#curiosidades","#historia","#roma","#animacion","#datoscuriosos","#volcan","#imperioromano","#historiaantigua","#shorts"],
   tags=["stickman","pompeya","vesubio","sobrevivir 24 horas","sobrevivirías","curiosidades","historia","imperio romano","antigua roma","erupción del vesubio","plinio el joven","plinio el viejo","año 79","volcán","termopolio","grafitis romanos","datos curiosos","stickman vs la historia","qué pasaría si","máquina del tiempo","animación","historia en 1 minuto","nube piroclástica","ciudad perdida"],
   title="¿Sobrevivirías 24 horas en Pompeya?", hook="¿SOBREVIVIRÍAS 24 H EN POMPEYA?",
   sdesc="Año 79, Pompeya. El Vesubio está por explotar y nadie sabe que es un volcán. ¿Llegás a la hora 24?"),
 "en": dict(id="2026-12-15-pompeii-24h", channel="stickman-en",
   description="Could you survive 24 hours in Pompeii when Vesuvius erupted? Roman fast food, graffiti, Pliny and the burning cloud: all real.",
   hashtags=["#stickman","#pompeii","#vesuvius","#survival","#history","#facts","#rome","#animation","#funfacts","#volcano","#romanempire","#ancienthistory","#shorts"],
   tags=["stickman","pompeii","vesuvius","survive 24 hours","could you survive","history facts","roman empire","ancient rome","vesuvius eruption","pliny the younger","pliny the elder","79 ad","volcano","thermopolium","roman graffiti","fun facts","stickman vs history","what if","time machine","animation","history in 60 seconds","pyroclastic flow","lost city"],
   title="Could You Survive 24 Hours in Pompeii?", hook="COULD YOU SURVIVE 24 H IN POMPEII?",
   sdesc="Pompeii, year 79. Vesuvius is about to blow, and nobody knows it's a volcano. Can you make it to hour 24?"),
}
for li, lang in enumerate(("es", "en")):
    m = META[lang]; segs = []
    for es, en, ex in S:
        seg = {"text": (es, en)[li]}
        for k, v in ex.items():
            seg[k] = v[li] if k == "pop" else v
        segs.append(json.loads(json.dumps(seg)))
    d = {"id": m["id"], "channel": m["channel"], "engine": "stickman", "description": m["description"],
         "hashtags": m["hashtags"], "tags": m["tags"],
         "shorts": [{"title": m["title"], "hook": m["hook"], "description": m["sdesc"], "music": "sneaky-snitch", "segments": segs}]}
    fn = f"{__import__("pathlib").Path(__file__).resolve().parents[1]}/pruebas/{m['channel']}-{m['id'][11:]}.json"
    json.dump(d, open(fn, "w"), ensure_ascii=False, indent=2); print(fn)

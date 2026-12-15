"""Fútbol Oculto: Short de prueba con fondos ilustrados por IA — Pickles, el perro que encontró la Copa (1966)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "pruebas"
DOG = {"id": "pickles", "type": "dog", "color": "#F5F1E8"}
OWNER = {"id": "dave", "type": "stickman", "outfit": "suit", "band": "none", "cloth": "#5D4037"}
COP = {"id": "poli", "type": "stickman", "outfit": "suit", "band": "none", "cloth": "#1A237E"}


def S(es, en, ai, actors, pop=None, **k):
    d = {"ai": ai, "scene": k.pop("scene", "plains"), "cam": k.pop("cam", "close"), "actors": actors, **k}
    if pop:
        d["pop"] = pop
    return (es, en, d)


SEGS = [
 S("En 1966 alguien se robó la Copa del Mundo. Y la encontró... un perro.",
   "In 1966 someone stole the World Cup. And it was found... by a dog.",
   "grand old London exhibition hall with an empty glass display case on a pedestal, red carpet, 1960s",
   [{**COP, "x": 0.3, "do": "scared", "face": "shock"}], ("ROBARON LA COPA", "THE CUP WAS STOLEN"), fx=["flash"]),
 S("Faltaban cuatro meses para el Mundial de Inglaterra. La copa estaba en una exposición en Londres.",
   "The World Cup in England was four months away. The trophy was on display in London.",
   "1960s London street with red double decker bus and old buildings, rainy day",
   [{**COP, "x": 0.4, "do": "think", "face": "normal"}], ("LONDRES, 1966", "LONDON, 1966")),
 S("Un domingo desapareció de la vitrina. Pidieron rescate y la policía no encontraba nada.",
   "One Sunday it vanished from its case. Someone demanded a ransom, and the police found nothing.",
   "old police station office in 1960s London, wooden desk with telephone and files, dim lamp",
   [{**COP, "x": 0.45, "do": "facepalm", "face": "sad"}], ("PIDIERON RESCATE", "A RANSOM DEMAND")),
 S("Una semana después, David sacó a pasear a su perro, Pickles.",
   "A week later, David took his dog Pickles for a walk.",
   "quiet suburban London street with small houses, front gardens and hedges, morning",
   [{**OWNER, "x": 0.3, "do": "walk", "to": 0.5}, {**DOG, "x": 0.55, "do": "walk", "to": 0.75}], ("PICKLES", "PICKLES")),
 S("Pickles empezó a olfatear un paquete envuelto en diario, tirado al lado de un auto.",
   "Pickles started sniffing a package wrapped in newspaper, lying next to a car.",
   "close view of a garden hedge next to a parked 1960s car, a package wrapped in newspaper on the ground",
   [{**DOG, "x": 0.55, "do": "idle"}, {**OWNER, "x": 0.25, "do": "think", "face": "normal"}], ("¿Y ESO?", "WHAT'S THAT?")),
 S("David lo abrió... y era la Copa del Mundo.",
   "David opened it... and it was the World Cup.",
   "quiet suburban London street with small houses, front gardens and hedges, morning",
   [{**OWNER, "x": 0.35, "do": "hold", "prop": "trophy", "face": "shock"}, {**DOG, "x": 0.7, "do": "idle"}], ("¡LA COPA!", "THE CUP!"), fx=["flash"]),
 S("Pickles se volvió famoso: salió en la tele y hasta lo invitaron al festejo cuando Inglaterra fue campeona.",
   "Pickles became famous: he was on TV and was even invited to the party when England won the World Cup.",
   "fancy 1960s banquet hall with chandeliers, long table with food and balloons",
   [{**DOG, "x": 0.5, "do": "idle"}], ("PERRO CAMPEÓN", "CHAMPION DOG")),
 S("Pero la historia no termina ahí: en 1983 esa misma copa la volvieron a robar, en Brasil. Y nunca apareció.",
   "But that's not the end: in 1983 the same trophy was stolen again, in Brazil. And it was never found.",
   "empty office at night in Rio de Janeiro with a broken glass display case, moonlight through window",
   [{**COP, "x": 0.4, "do": "scared", "face": "shock"}], ("NUNCA APARECIÓ", "NEVER FOUND")),
 S("¿Lo sabías? Seguinos para más historias ocultas del fútbol.",
   "Did you know? Follow for more hidden football stories.",
   "football stadium at night with bright floodlights and crowd in the stands",
   [{**DOG, "x": 0.3, "do": "idle"}, {"id": "diez", "type": "stickman", "outfit": "jersey", "band": "none", "cloth": "#75AADB",
     "kit": {"stripe": "#FFFFFF", "shorts": "#141414", "num": "10"}, "x": 0.65, "do": "cheer", "face": "happy"}], cta=True),
]
HASH = {
 "es": ["#futbol", "#mundial", "#copadelmundo", "#perros", "#pickles", "#historiadelfutbol", "#curiosidades", "#datoscuriosos",
        "#inglaterra", "#1966", "#robo", "#misterio", "#futboloculto", "#shorts"],
 "en": ["#football", "#soccer", "#worldcup", "#dogs", "#pickles", "#footballhistory", "#facts", "#funfacts",
        "#england", "#1966", "#heist", "#mystery", "#footballuncovered", "#shorts"],
}
TAGS = {
 "es": ["pickles", "perro pickles", "perro que encontró la copa", "robo de la copa del mundo", "copa jules rimet", "mundial 1966",
        "inglaterra 1966", "robo copa 1983", "historia del futbol", "curiosidades del futbol", "datos curiosos", "futbol oculto",
        "historias de futbol", "perros famosos", "mundial", "copa del mundo"],
 "en": ["pickles the dog", "dog who found the world cup", "world cup theft", "jules rimet trophy", "1966 world cup",
        "england 1966", "jules rimet stolen 1983", "football history", "football facts", "fun facts", "football uncovered",
        "football stories", "famous dogs", "world cup", "soccer history"],
}
DESC = {
 "es": "En 1966 robaron la Copa del Mundo en Londres... y la encontró un perro llamado Pickles. Y en 1983 la volvieron a robar, en Brasil. Nunca apareció.",
 "en": "In 1966 the World Cup was stolen in London... and a dog named Pickles found it. In 1983 it was stolen again, in Brazil. It was never found.",
}
META = {
 "es": ("futbol-es", "El perro que encontró la Copa del Mundo", "EL PERRO QUE SALVÓ EL MUNDIAL"),
 "en": ("futbol-en", "The Dog Who Found the World Cup", "THE DOG WHO SAVED THE WORLD CUP"),
}
for li, lang in enumerate(("es", "en")):
    ch, title, hook = META[lang]
    segs = []
    for es, en, d in SEGS:
        s = {"text": (es, en)[li], **{k: (v[li] if k == "pop" else v) for k, v in d.items()}}
        segs.append(s)
    data = {"id": "2026-12-15-pickles", "channel": ch, "engine": "stickman", "title": title, "hook": hook,
            "description": DESC[lang], "hashtags": HASH[lang], "tags": TAGS[lang],
            "shorts": [{"title": title, "hook": hook, "description": DESC[lang], "music": "sneaky-snitch", "segments": segs}]}
    fn = ROOT / f"{ch}-pickles.json"
    fn.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(fn.name, sum(len(s["text"].split()) for s in segs))

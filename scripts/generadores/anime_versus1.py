"""Anime Oculto / Anime Uncovered — «Versus imposibles» #1: Barbablanca en su prime vs el Barbanegra de hoy.

Motor de muñecos (engine "muneco"): estilo de los shorts de anime virales (muñecos de bloques, fondos de rayos,
números 3D, onomatopeyas, barra de rondas arriba, subtítulos palabra por palabra, cortes cada ~1,5 s).
Datos verificados de One Piece:
- Barbablanca (Edward Newgate), fruta del temblor (Gura Gura), «el hombre más fuerte del mundo»; peleó de igual a igual con Roger.
- Marineford: murió de pie con 267 cortes, 152 disparos y 46 cañonazos, sin una herida en la espalda.
- Barbanegra (Marshall D. Teach): fruta de la oscuridad (Yami Yami): anula poderes al tocar, pero no lo vuelve intangible
  y atrae también el dolor. Tras la muerte de Barbablanca le sacó la fruta del temblor: el único con dos frutas.
- Marineford: Barbablanca, herido, lo agarró del cuello y lo aplastó contra el piso; Barbanegra le gritó a su tripulación que disparara.
Loop: la última frase empalma con la primera.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "pruebas"
WB, BB = "#4FA3E8", "#7B3FC8"  # colores de cada uno en la barra de rondas


def C(c, **k):
    return {"c": c, **k}


def S(es, en, **k):
    return (es, en, k)


SEGS = [
 S("Barbablanca en su prime contra el Barbanegra de hoy. ¿Quién gana?",
   "Prime Whitebeard against today's Blackbeard. Who wins?",
   bg="rays:red", chars=[C("barbablanca", x=0.28, pose="cross", face="angry", aura=WB),
                         C("barbanegra", x=0.74, pose="laugh", face="gaps", aura=BB)],
   big=("¿QUIÉN GANA?", "WHO WINS?"), fx=["flash", "shake"], shot="full"),
 S("Ronda uno, fuerza. Barbablanca era el hombre más fuerte del mundo, y uno de los pocos que peleó de igual a igual con Roger.",
   "Round one, strength. Whitebeard was the strongest man in the world, one of the few who fought Roger as an equal.",
   bg="rays:blue", chars=[C("barbablanca", pose="cross", face="flat", aura=WB)], chip=("RONDA 1 · FUERZA", "ROUND 1 · STRENGTH"),
   round=0, big=("EL MÁS FUERTE", "THE STRONGEST"), big_at=0.3),
 S("Con la fruta del temblor partía el aire y levantaba maremotos de un solo golpe.",
   "With the Tremor Fruit he cracked the air and raised tidal waves with a single punch.",
   bg="sea:storm", chars=[C("barbablanca", pose="punch", face="angry", aura=WB)], fx=["quake"],
   sfx_text=("¡BOOM!", "BOOM!"), sfx_at=0.35, result=WB, shot="full"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("luffy", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda dos, frutas. Barbanegra es el único con dos: la oscuridad, que anula cualquier poder...",
   "Round two, devil fruits. Blackbeard is the only one with two: darkness, which cancels any power...",
   bg="dark:purple", chars=[C("barbanegra", pose="hold", face="gaps", aura=BB)], chip=("RONDA 2 · FRUTAS", "ROUND 2 · FRUITS"),
   round=1, fx=["dark"], props=[{"i": "fruit_dark", "x": 0.75, "y": 0.42, "s": 1.5, "at": 0.25}]),
 S("...y el temblor que le sacó a Barbablanca.",
   "...and the tremor he took from Whitebeard.",
   bg="rays:purple", chars=[C("barbanegra", pose="laugh", face="laugh", aura=BB)],
   props=[{"i": "fruit_dark", "x": 0.24, "y": 0.3, "s": 1.7}, {"i": "fruit_quake", "x": 0.76, "y": 0.3, "s": 1.7, "at": 0.2}],
   big=("2 FRUTAS", "2 FRUITS"), big_at=0.15, result=BB, shot="full"),
 S("Ronda tres, aguante. En Marineford, viejo y enfermo, Barbablanca recibió 267 cortes, 152 balazos y 46 cañonazos.",
   "Round three, endurance. At Marineford, old and sick, Whitebeard took 267 sword cuts, 152 bullets and 46 cannonballs.",
   bg="battle:red", chars=[C("barbablanca", pose="idle", face="angry")], chip=("RONDA 3 · AGUANTE", "ROUND 3 · ENDURANCE"),
   round=2, big=("267 CORTES", "267 CUTS"), big_at=0.4),
 S("Y murió de pie, sin una sola herida en la espalda.",
   "And he died standing, without a single wound on his back.",
   bg="dark:gold", chars=[C("barbablanca", pose="idle", face="flat")], shot="close", fx=["sparkle"]),
 S("Barbanegra, en cambio, no puede volverse intangible: la oscuridad lo atrae todo, hasta el dolor.",
   "Blackbeard, on the other hand, can't turn intangible: darkness pulls everything in, even pain.",
   bg="dark:purple", chars=[C("barbanegra", pose="scared", face="o")], big=("x2 DOLOR", "x2 PAIN"), big_at=0.55,
   result=WB),
 S("Ronda cuatro, cara a cara. En Marineford, Barbablanca, herido, lo agarró del cuello y lo aplastó contra el piso.",
   "Round four, face to face. At Marineford, a wounded Whitebeard grabbed him by the throat and slammed him to the ground.",
   bg="rays:red", chars=[C("barbablanca", x=0.3, pose="punch", face="angry", aura=WB), C("barbanegra", x=0.74, pose="scared", face="o")],
   chip=("RONDA 4 · CARA A CARA", "ROUND 4 · FACE TO FACE"), round=3, fx=["impact"], sfx_text=("¡CRAC!", "CRACK!"), sfx_at=0.55),
 S("Y Barbanegra tuvo que gritarle a toda su tripulación que disparara.",
   "And Blackbeard had to scream for his whole crew to open fire.",
   bg="city:red", chars=[C("marine", id="t1", x=0.17, pose="point", shadow=True, s=0.8), C("barbanegra", x=0.5, pose="scared", face="o"),
                         C("marine", id="t2", x=0.83, pose="point_l", shadow=True, s=0.8)], result=WB, shot="full"),
 S("Veredicto: el Barbablanca del prime gana. Y Barbanegra lo sabía: por eso esperó años a que envejeciera.",
   "Verdict: prime Whitebeard wins. And Blackbeard knew it: that's why he waited years for him to grow old.",
   bg="rays:gold", chars=[C("barbablanca", pose="cross", face="smirk", aura=WB)], chip=("VEREDICTO", "VERDICT"), round=4,
   big=("GANA BARBABLANCA", "WHITEBEARD WINS"), big_at=0.1, big_size=120, result=WB),
 S("¿Vos qué decís? Dale like, suscribite y comentá qué versus querés ver.",
   "What do you think? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("luffy", pose="hips", face="grin")], cta=True, shot="full"),
]
LOOP = ("Por eso la pregunta sigue siendo esta:", "That's why the question is still this:")

SHORT = dict(
    id="2026-12-22-a-barbablanca-barbanegra",
    title=("¿Podría Barbanegra ganarle a Barbablanca en su prime?", "Could Blackbeard Beat Prime Whitebeard? (One Piece)"),
    hook=("¿QUIÉN GANA?", "WHO WINS?"),
    serie=({"name": "Versus imposibles del anime", "n": 1}, {"name": "Impossible Anime Versus", "n": 1}),
    sdesc=("Barbablanca en su prime contra el Barbanegra de hoy, con sus dos frutas: fuerza, frutas, aguante y cara a cara. ¿Quién gana?",
           "Prime Whitebeard against today's Blackbeard and his two fruits: strength, fruits, endurance and face to face. Who wins?"),
    q=("¿Quién gana: Barbablanca en su prime o Barbanegra con las dos frutas?",
       "Who wins: prime Whitebeard or Blackbeard with both fruits?"),
    music="hyperfun",
    hs=(["#onepiece", "#barbablanca", "#barbanegra", "#anime", "#versus", "#animeoculto", "#teoriasonepiece", "#marineford",
         "#animeespañol", "#luffy", "#yonko", "#curiosidadesanime", "#shorts"],
        ["#onepiece", "#whitebeard", "#blackbeard", "#anime", "#versus", "#animeuncovered", "#onepiecetheory", "#marineford",
         "#animetheory", "#luffy", "#yonko", "#animefacts", "#shorts"]),
    tags=(["one piece", "barbablanca vs barbanegra", "barbablanca en su prime", "barbanegra", "barbablanca", "marineford",
           "fruta gura gura", "fruta yami yami", "dos frutas del diablo", "yonko", "teorias de one piece", "versus anime",
           "quien gana", "anime oculto", "curiosidades de anime", "one piece español", "marshall d teach", "edward newgate",
           "muerte de barbablanca", "el hombre mas fuerte del mundo", "gol d roger"],
          ["one piece", "whitebeard vs blackbeard", "prime whitebeard", "blackbeard", "whitebeard", "marineford",
           "gura gura no mi", "yami yami no mi", "two devil fruits", "yonko", "one piece theory", "anime versus",
           "who would win", "anime uncovered", "anime facts", "one piece explained", "marshall d teach", "edward newgate",
           "whitebeard death", "strongest man in the world", "gol d roger"]),
    bar={"icons": ["fist", "fruit", "shield", "haki", "?"], "from": 1},
)


def build(li):
    out = []
    for es, en, k in SEGS:
        s = {"text": (es, en)[li]}
        for kk, v in k.items():
            s[kk] = v[li] if isinstance(v, tuple) and len(v) == 2 and all(isinstance(x, str) for x in v) else v
        out.append(s)
    return out


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    sh = SHORT
    for li, lang in enumerate(("es", "en")):
        ch = "anime-" + lang
        short_d = {"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                   "music": sh["music"], "loop": LOOP[li], "serie": sh["serie"][li], "bar": sh["bar"], "segments": build(li)}
        d = {"id": sh["id"], "channel": ch, "engine": "muneco", "title": sh["title"][li], "hook": sh["hook"][li],
             "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li], "description": sh["sdesc"][li],
             "hashtags": sh["hs"][li], "tags": sh["tags"][li], "segments": [], "shorts": [short_d]}
        fn = ROOT / f"{ch}-{sh['id']}.json"
        fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in short_d["segments"]), len(",".join(d["tags"])))

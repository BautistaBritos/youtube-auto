"""Anime Oculto / Anime Uncovered — tanda 2 (motor de muñecos).

- Versus imposibles #2: Ace vs Barbanegra (canon: isla Banaro; Teach mató a Thatch por la Yami Yami; la oscuridad atrae
  a los logia y anula su poder al tocar; entregó a Ace a la Marina por un puesto de Shichibukai → Marineford).
- Versus imposibles #3: Luffy Gear 5 vs Goku (crossover de debate; dato real: Oda y Toriyama hicieron «Cross Epoch» en 2006).
- ¿Qué pasaría si...? #1: si Ace no moría (teoría; datos: murió protegiendo a Luffy de Akainu, Sabo ganó la Mera Mera en el
  coliseo de Dressrosa, después de Marineford Luffy separó a la tripulación dos años para entrenar).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "pruebas"
ACE_C, BB_C, LU_C, GK_C = "#F07A1A", "#7B3FC8", "#F4F4F4", "#F2C230"
G5 = {"hair_col": "#F6F6F6", "top_col": "#F6F6F6", "bottom_col": "#EDEDED", "sash": "#E6E6E6"}
SSJ = {"hair_col": "#FFD23A"}
UI = {"hair_col": "#D9DEEA"}


def C(c, **k):
    return {"c": c, **k}


def S(es, en, **k):
    return (es, en, k)


ACE_BB = [
 S("¿Por qué Ace, con un fuego imparable, perdió contra Barbanegra?",
   "Why did Ace, with unstoppable fire, lose to Blackbeard?",
   bg="rays:orange", chars=[C("ace", x=0.28, pose="fight", face="angry", aura=ACE_C), C("barbanegra", x=0.74, pose="laugh", face="gaps", aura=BB_C)],
   big=("¿POR QUÉ PERDIÓ?", "WHY DID HE LOSE?"), fx=["flash", "shake"], shot="full"),
 S("Todo empezó con una traición: Barbanegra mató a Thatch, su propio compañero, para robarle la fruta de la oscuridad.",
   "It all started with betrayal: Blackbeard killed Thatch, his own crewmate, to steal the Darkness Fruit.",
   bg="dark:purple", chars=[C("barbanegra", pose="hold", face="laugh", aura=BB_C)], chip=("EL ORIGEN", "THE ORIGIN"),
   props=[{"i": "fruit_dark", "x": 0.76, "y": 0.4, "s": 1.6, "at": 0.4}], fx=["dark"], shot="medium"),
 S("Ace era su comandante, así que salió a cazarlo... aunque Barbablanca le dijo que no fuera.",
   "Ace was his commander, so he went to hunt him down... even though Whitebeard told him not to.",
   bg="sea:sunset", chars=[C("ace", x=0.3, pose="point", face="angry"), C("barbablanca", x=0.74, pose="cross", face="flat")]),
 S("Si te gustan estas peleas, dale like y suscribite, que se pone peor.",
   "If you like these fights, hit like and subscribe, it gets worse.",
   bg="rays:gold", chars=[C("luffy", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda uno, fuego. Ace comió la fruta del fuego: los golpes y las balas lo atraviesan sin hacerle nada.",
   "Round one, fire. Ace ate the Flame Fruit: punches and bullets go right through him.",
   bg="rays:orange", chars=[C("ace", pose="power", face="smirk", aura=ACE_C)], chip=("RONDA 1 · FUEGO", "ROUND 1 · FIRE"), round=0,
   props=[{"i": "fruit_fire", "x": 0.78, "y": 0.36, "s": 1.5, "at": 0.3}], sfx_text=("¡FUEGO!", "FIRE!"), sfx_at=0.55, result=ACE_C, shot="medium"),
 S("Ronda dos, oscuridad. Pero la oscuridad de Barbanegra se traga todo... y anula el poder de cualquiera que toque.",
   "Round two, darkness. But Blackbeard's darkness swallows everything... and cancels the power of anyone he touches.",
   bg="dark:purple", chars=[C("barbanegra", pose="power", face="gaps", aura=BB_C)], chip=("RONDA 2 · OSCURIDAD", "ROUND 2 · DARKNESS"),
   round=1, fx=["dark"], big=("ANULA PODERES", "CANCELS POWERS"), big_at=0.55, result=BB_C),
 S("Cuando lo agarró, Ace ya no pudo volverse fuego. Y ahí fue golpe a golpe.",
   "Once he grabbed him, Ace couldn't turn into fire anymore. From there it was blow for blow.",
   bg="rays:red", chars=[C("barbanegra", x=0.3, pose="punch", face="angry", aura=BB_C), C("ace", x=0.74, pose="scared", face="o")],
   chip=("RONDA 3 · CUERPO A CUERPO", "ROUND 3 · HAND TO HAND"), round=2, fx=["impact"], sfx_text=("¡CRAC!", "CRACK!"), sfx_at=0.5,
   result=BB_C),
 S("Barbanegra ganó y entregó a Ace a la Marina, a cambio de un puesto de Shichibukai.",
   "Blackbeard won and handed Ace over to the Navy, in exchange for a Warlord seat.",
   bg="city:purple", chars=[C("marine", id="m1", x=0.2, pose="point", s=0.85), C("barbanegra", x=0.52, pose="laugh", face="laugh"),
                            C("marine", id="m2", x=0.84, pose="hold", s=0.85)], shot="full"),
 S("Y por esa captura estalló Marineford, la guerra donde Ace terminó muriendo.",
   "And that capture sparked Marineford, the war where Ace ended up dying.",
   bg="battle:red", chars=[C("ace", pose="idle", face="sad")], big=("MARINEFORD", "MARINEFORD"), big_at=0.3, fx=["sparkle"]),
 S("Veredicto: gana Barbanegra. No por fuerza: la oscuridad es la peor fruta posible contra un usuario de fuego.",
   "Verdict: Blackbeard wins. Not through strength: darkness is the worst possible fruit against a fire user.",
   bg="rays:purple", chars=[C("barbanegra", pose="cross", face="gaps", aura=BB_C)], chip=("VEREDICTO", "VERDICT"), round=3,
   big=("GANA BARBANEGRA", "BLACKBEARD WINS"), big_at=0.1, big_size=112, result=BB_C),
 S("¿Con haki, Ace le ganaba? Dale like, suscribite y comentá qué versus querés ver.",
   "Would Ace win with haki? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("luffy", pose="hips", face="grin")], cta=True, shot="full"),
]

LUFFY_GOKU = [
 S("Luffy en Gear 5 contra Goku. ¿Quién gana?",
   "Gear 5 Luffy against Goku. Who wins?",
   bg="rays:red", chars=[C("luffy", x=0.28, pose="laugh", face="laugh", aura=LU_C, over=G5), C("goku", x=0.74, pose="fight", face="smirk", aura=GK_C, over=SSJ)],
   big=("¿QUIÉN GANA?", "WHO WINS?"), fx=["flash", "shake"], shot="full"),
 S("Dato real: Oda, el creador de One Piece, es fanático de Dragon Ball. Y en 2006 hizo un cómic juntos con Toriyama.",
   "True fact: Oda, the creator of One Piece, is a huge Dragon Ball fan. And in 2006 he made a crossover comic with Toriyama.",
   bg="rays:blue", chars=[C("luffy", x=0.3, pose="cheer", face="grin"), C("goku", x=0.72, pose="cheer", face="smile")],
   chip=("DATO REAL", "TRUE FACT"), big=("CROSS EPOCH", "CROSS EPOCH"), big_at=0.6, shot="full"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("luffy", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda uno, poder. En Gear 5 Luffy es de goma... y vuelve de goma todo lo que toca, hasta el piso y los rayos.",
   "Round one, power. In Gear 5 Luffy is rubber... and turns everything he touches into rubber, even the ground and lightning.",
   bg="rays:purple", chars=[C("luffy", pose="power", face="laugh", aura=LU_C, over=G5)], chip=("RONDA 1 · PODER", "ROUND 1 · POWER"),
   round=0, sfx_text=("¡BOING!", "BOING!"), sfx_at=0.45),
 S("Pero Goku, desde Dragon Ball Z, pelea contra villanos que destruyen planetas enteros.",
   "But Goku, ever since Dragon Ball Z, fights villains who destroy entire planets.",
   bg="rays:blue", chars=[C("goku", pose="power", face="angry", aura=GK_C, over=SSJ)], fx=["quake"],
   big=("PLANETAS", "PLANETS"), big_at=0.55, result=GK_C),
 S("Ronda dos, velocidad. Con el Ultra Instinto, el cuerpo de Goku esquiva solo, sin pensar.",
   "Round two, speed. With Ultra Instinct, Goku's body dodges on its own, without thinking.",
   bg="dark:blue", chars=[C("goku", pose="fight", face="flat", aura="#CFE3FF", over=UI)], chip=("RONDA 2 · VELOCIDAD", "ROUND 2 · SPEED"),
   round=1, fx=["speed"], sfx_text=("¡ZAS!", "WHOOSH!"), sfx_at=0.6, result=GK_C),
 S("Ronda tres, ingenio. Luffy pelea como un dibujito animado: se estira, se infla y deforma todo como quiere.",
   "Round three, creativity. Luffy fights like a cartoon: he stretches, inflates and bends everything however he wants.",
   bg="rays:green", chars=[C("luffy", pose="cheer", face="laugh", aura=LU_C, over=G5)], chip=("RONDA 3 · INGENIO", "ROUND 3 · CREATIVITY"),
   round=2, sfx_text=("¡JAJAJA!", "HAHAHA!"), sfx_at=0.4, result=LU_C),
 S("Veredicto: en poder puro gana Goku. Pero si la pelea es de imaginación, nadie le gana a Luffy.",
   "Verdict: in raw power, Goku wins. But if it's a battle of imagination, nobody beats Luffy.",
   bg="rays:gold", chars=[C("goku", x=0.3, pose="cross", face="smirk", aura=GK_C, over=SSJ), C("luffy", x=0.73, pose="laugh", face="laugh", over=G5)],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA GOKU", "GOKU WINS"), big_at=0.1, big_size=120, result=GK_C, shot="full"),
 S("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.",
   "Do you agree? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("luffy", pose="hips", face="grin")], cta=True, shot="full"),
]

ACE_VIVE = [
 S("¿Qué pasaría si Ace no hubiera muerto en Marineford?",
   "What if Ace hadn't died at Marineford?",
   bg="rays:orange", chars=[C("ace", x=0.3, pose="cheer", face="grin", aura=ACE_C), C("luffy", x=0.72, pose="cheer", face="grin")],
   big=("¿Y SI ACE VIVÍA?", "WHAT IF ACE LIVED?"), fx=["flash"], shot="full"),
 S("En la serie, Ace murió protegiendo a Luffy del puño de magma de Akainu.",
   "In the series, Ace died shielding Luffy from Akainu's magma fist.",
   bg="battle:red", chars=[C("marine", id="aka", x=0.2, pose="punch", shadow=True, s=1.05), C("ace", x=0.55, pose="scared", face="sad"),
                           C("luffy", x=0.85, pose="scared", face="o", s=0.9)], fx=["impact"], sfx_text=("¡NO!", "NO!"), sfx_at=0.6, shot="full"),
 S("Si te gustan estas teorías, dale like y suscribite, que se pone mejor.",
   "If you like these theories, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("luffy", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Teoría uno: con Ace vivo, los piratas de Barbablanca seguían unidos, y a Barbanegra le costaba mucho más quedarse con su territorio.",
   "Theory one: with Ace alive, the Whitebeard Pirates stay united, and Blackbeard has a much harder time taking their territory.",
   bg="sea:storm", chars=[C("ace", x=0.3, pose="fight", face="angry", aura=ACE_C), C("barbanegra", x=0.74, pose="scared", face="o")],
   chip=("TEORÍA 1", "THEORY 1")),
 S("Teoría dos: Sabo no tendría la fruta del fuego. En Dressrosa la ganó como premio de un torneo... porque era la de Ace.",
   "Theory two: Sabo wouldn't have the Flame Fruit. In Dressrosa he won it as a tournament prize... because it was Ace's.",
   bg="rays:red", chars=[C("ace", pose="hold", face="smirk")], chip=("TEORÍA 2", "THEORY 2"),
   props=[{"i": "fruit_fire", "x": 0.76, "y": 0.38, "s": 1.6, "at": 0.35}], big=("LA FRUTA DE ACE", "ACE'S FRUIT"), big_at=0.6, shot="medium"),
 S("Teoría tres, la más fuerte: sin perder a Ace, Luffy quizás nunca separaba a su tripulación dos años para entrenar.",
   "Theory three, the biggest one: without losing Ace, Luffy might never have split his crew for two years to train.",
   bg="dark:gold", chars=[C("luffy", pose="sit", face="sad")], chip=("TEORÍA 3", "THEORY 3"), big=("2 AÑOS", "2 YEARS"), big_at=0.5),
 S("Por eso muchos fans dicen que la muerte de Ace fue lo que convirtió a Luffy en el que es hoy.",
   "That's why many fans say Ace's death is what turned Luffy into who he is today.",
   bg="rays:gold", chars=[C("luffy", pose="power", face="angry", aura=LU_C)], fx=["sparkle"]),
 S("¿Vos querías que Ace viviera? Dale like, suscribite y comentá qué «qué pasaría si» querés ver.",
   "Did you want Ace to live? Hit like, subscribe and comment which \"what if\" you want next.",
   bg="rays:orange", chars=[C("luffy", pose="hips", face="grin")], cta=True, shot="full"),
]

HS_OP = (["#onepiece", "#anime", "#animeoculto", "#teoriasonepiece", "#luffy", "#animeespañol", "#curiosidadesanime", "#shorts"],
         ["#onepiece", "#anime", "#animeuncovered", "#onepiecetheory", "#luffy", "#animetheory", "#animefacts", "#shorts"])
TAGS_BASE = (["anime oculto", "curiosidades de anime", "teorias de anime", "one piece español", "anime en español", "versus anime",
              "quien ganaria", "one piece", "luffy", "datos de anime", "anime shorts", "teorias one piece", "mugiwara"],
             ["anime uncovered", "anime facts", "anime theories", "one piece explained", "anime explained", "anime versus",
              "who would win", "one piece", "luffy", "anime trivia", "anime shorts", "one piece theories", "straw hat pirates"])

SHORTS = [
 dict(id="2026-12-22-b-ace-barbanegra", segs=ACE_BB,
      title=("¿Por qué Ace perdió contra Barbanegra? (One Piece)", "Why Did Ace Lose to Blackbeard? (One Piece Explained)"),
      hook=("¿POR QUÉ PERDIÓ?", "WHY DID HE LOSE?"),
      serie=({"name": "Versus imposibles del anime", "n": 2}, {"name": "Impossible Anime Versus", "n": 2}),
      sdesc=("Ace, con la fruta del fuego, contra Barbanegra y su oscuridad: la pelea de la isla Banaro que terminó en Marineford.",
             "Ace and his Flame Fruit against Blackbeard's darkness: the Banaro Island fight that led to Marineford."),
      q=("¿Con haki, Ace le ganaba a Barbanegra?", "Would Ace beat Blackbeard with haki?"),
      loop=("Y por eso todos se siguen preguntando:", "And that's why everyone still asks:"),
      music="hyperfun", bar={"icons": ["flame", "dark", "fist", "?"], "from": 4},
      hs=(["#ace", "#portgasdace", "#barbanegra", "#versus", "#marineford", "#yamiyami", "#merameranomi"],
          ["#ace", "#portgasdace", "#blackbeard", "#versus", "#marineford", "#yamiyami", "#merameranomi"]),
      tags=(["ace vs barbanegra", "por que perdio ace", "pelea isla banaro", "fruta mera mera", "fruta yami yami", "muerte de ace",
             "barbanegra shichibukai", "thatch", "portgas d ace", "marineford", "barbablanca", "comandante de la segunda division"],
            ["ace vs blackbeard", "why did ace lose", "banaro island fight", "mera mera no mi", "yami yami no mi", "ace death",
             "blackbeard warlord", "thatch", "portgas d ace", "marineford", "whitebeard", "second division commander"])),
 dict(id="2026-12-22-c-luffy-goku", segs=LUFFY_GOKU,
      title=("Luffy Gear 5 vs Goku: ¿quién gana de verdad?", "Gear 5 Luffy vs Goku: Who Actually Wins?"),
      hook=("¿QUIÉN GANA?", "WHO WINS?"),
      serie=({"name": "Versus imposibles del anime", "n": 3}, {"name": "Impossible Anime Versus", "n": 3}),
      sdesc=("Luffy en Gear 5 contra Goku: poder, velocidad e ingenio. Y el dato real: Oda y Toriyama hicieron juntos «Cross Epoch» en 2006.",
             "Gear 5 Luffy against Goku: power, speed and creativity. Plus a true fact: Oda and Toriyama made «Cross Epoch» together in 2006."),
      q=("¿Luffy en Gear 5 o Goku con Ultra Instinto?", "Gear 5 Luffy or Ultra Instinct Goku?"),
      loop=("Así que la pregunta sigue siendo:", "So the question is still:"),
      music="hyperfun", bar={"icons": ["fist", "star", "question", "?"], "from": 3},
      hs=(["#goku", "#dragonball", "#gear5", "#versus", "#ultrainstinto", "#nika", "#toriyama"],
          ["#goku", "#dragonball", "#gear5", "#versus", "#ultrainstinct", "#nika", "#toriyama"]),
      tags=(["luffy vs goku", "gear 5 vs goku", "quien gana luffy o goku", "luffy gear 5", "goku ultra instinto", "nika", "dragon ball",
             "cross epoch", "oda y toriyama", "dragon ball super", "one piece vs dragon ball"],
            ["luffy vs goku", "gear 5 vs goku", "who would win luffy or goku", "gear 5 luffy", "ultra instinct goku", "nika", "dragon ball",
             "cross epoch", "oda and toriyama", "dragon ball super", "one piece vs dragon ball"])),
 dict(id="2026-12-23-a-ace-vive", segs=ACE_VIVE,
      title=("¿Qué pasaría si Ace no hubiera muerto en Marineford?", "What If Ace Survived Marineford? (One Piece Theory)"),
      hook=("¿Y SI ACE VIVÍA?", "WHAT IF ACE LIVED?"),
      serie=({"name": "¿Qué pasaría si...? Anime", "n": 1}, {"name": "Anime What If", "n": 1}),
      sdesc=("Teorías de qué cambiaba en One Piece si Ace sobrevivía: los piratas de Barbablanca, la fruta de Sabo y los 2 años de Luffy.",
             "Theories on what changes in One Piece if Ace survives: the Whitebeard Pirates, Sabo's fruit and Luffy's 2 years."),
      q=("¿Vos querías que Ace viviera?", "Did you want Ace to live?"),
      loop=("Y todo arranca con una sola pregunta:", "And it all starts with one question:"),
      music="hyperfun", bar=None,
      hs=(["#ace", "#portgasdace", "#sabo", "#akainu", "#marineford", "#quepasariasi", "#teoria"],
          ["#ace", "#portgasdace", "#sabo", "#akainu", "#marineford", "#whatif", "#theory"]),
      tags=(["que pasaria si ace no moria", "ace vive", "muerte de ace", "teoria de ace", "sabo fruta mera mera", "akainu", "marineford",
             "luffy 2 años", "portgas d ace", "one piece que pasaria si"],
            ["what if ace survived", "ace lives", "ace death", "ace theory", "sabo mera mera no mi", "akainu", "marineford",
             "luffy timeskip", "portgas d ace", "one piece what if"])),
]


def build(segs, li):
    out = []
    for es, en, k in segs:
        s = {"text": (es, en)[li]}
        for kk, v in k.items():
            s[kk] = v[li] if isinstance(v, tuple) and len(v) == 2 and all(isinstance(x, str) for x in v) else v
        out.append(s)
    return out


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    for sh in SHORTS:
        for li, lang in enumerate(("es", "en")):
            ch = "anime-" + lang
            short_d = {"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                       "music": sh["music"], "loop": sh["loop"][li], "serie": sh["serie"][li], "segments": build(sh["segs"], li)}
            if sh["bar"]:
                short_d["bar"] = sh["bar"]
            d = {"id": sh["id"], "channel": ch, "engine": "muneco", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li], "description": sh["sdesc"][li],
                 "hashtags": sh["hs"][li] + HS_OP[li], "tags": sh["tags"][li] + TAGS_BASE[li], "segments": [], "shorts": [short_d]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in short_d["segments"]), len(",".join(d["tags"])),
                  len(d["hashtags"]))

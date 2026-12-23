"""Anime Oculto / Anime Uncovered — tanda 5: «Versus imposibles» #8-#10 (la serie que mejor rinde).
- #8 Barbablanca vs Goku: Barbablanca, «el hombre más fuerte del mundo», fruta Gura Gura (terremotos, rompe el aire); en Marineford
  murió de pie después de 267 cortes de espada, 152 balazos y 46 cañonazos (cap. 576 del manga). Goku pelea a escala de planetas.
- #9 Ace vs Sasuke, fuego contra fuego: Ace es un logia de fuego (Puño de Fuego, Entei); Sasuke usa la Bola de Fuego del clan Uchiha
  y el Amaterasu, fuego negro que no se apaga. Que el fuego negro queme a un hombre de fuego es teoría de fans.
- #10 Minato vs Goku, duelo de teletransporte: Minato, el Destello Amarillo, se teletransporta a sus kunais marcados (Dios del
  Trueno Volador); Goku aprendió la Teletransportación en el planeta Yardrat y aparece donde sienta el ki de alguien.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anime_tanda2 import C, S, ROOT, build, SSJ, UI  # noqa: E402
from anime_tanda3 import HS_NA, HS_DB, TAGS_A  # noqa: E402
from anime_tanda2 import HS_OP  # noqa: E402

GK_C, BB_C, ACE_C, SA_C, MI_C = "#F2C230", "#F4F4F4", "#F07A1A", "#6A3FC8", "#F7DE6A"
SERIE = ({"name": "Versus imposibles del anime"}, {"name": "Impossible Anime Versus"})

BB_GOKU = [
 S("Barbablanca, el hombre más fuerte de One Piece, contra Goku. ¿Quién gana?",
   "Whitebeard, the strongest man in One Piece, against Goku. Who wins?",
   bg="rays:red", chars=[C("barbablanca", x=0.3, pose="power", face="angry", aura=BB_C), C("goku", x=0.75, pose="fight", face="smirk", aura=GK_C, over=SSJ)],
   big=("¿QUIÉN GANA?", "WHO WINS?"), fx=["flash", "quake"], shot="full"),
 S("Ronda uno, fuerza. Barbablanca comió la fruta de los terremotos: con un golpe rompe el aire y levanta tsunamis.",
   "Round one, strength. Whitebeard ate the Tremor Fruit: one punch cracks the air and raises tsunamis.",
   bg="sea:storm", chars=[C("barbablanca", pose="punch", face="angry", aura=BB_C)], chip=("RONDA 1 · FUERZA", "ROUND 1 · STRENGTH"), round=0,
   props=[{"i": "fruit_quake", "x": 0.7, "y": 0.32, "s": 1.5, "at": 0.25}], fx=["quake"], sfx_text=("¡CRAC!", "CRACK!"), sfx_at=0.55,
   result=BB_C, shot="medium"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("luffy", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda dos, aguante. En Marineford siguió peleando con doscientos sesenta y siete cortes, ciento cincuenta y dos balazos y cuarenta y seis cañonazos. Y murió de pie.",
   "Round two, endurance. At Marineford he kept fighting with 267 sword wounds, 152 gunshots and 46 cannonball hits. And he died standing.",
   bg="battle:red", chars=[C("barbablanca", pose="idle", face="flat", aura=BB_C)], chip=("RONDA 2 · AGUANTE", "ROUND 2 · ENDURANCE"), round=1,
   big=("MURIÓ DE PIE", "DIED STANDING"), big_at=0.6, fx=["sparkle"], result=BB_C),
 S("Ronda tres, poder. Pero Goku pelea contra villanos que destruyen planetas, y con el Ultra Instinto esquiva sin pensar.",
   "Round three, power. But Goku fights villains who destroy planets, and with Ultra Instinct he dodges without thinking.",
   bg="dark:blue", chars=[C("goku", pose="fight", face="flat", aura="#CFE3FF", over=UI)], chip=("RONDA 3 · PODER", "ROUND 3 · POWER"), round=2,
   fx=["speed"], sfx_text=("¡ZAS!", "WHOOSH!"), sfx_at=0.5, result=GK_C),
 S("Veredicto: gana Goku. Pero nadie en el anime murió con más honor que Barbablanca.",
   "Verdict: Goku wins. But nobody in anime died with more honor than Whitebeard.",
   bg="rays:gold", chars=[C("goku", x=0.3, pose="cross", face="smirk", aura=GK_C, over=SSJ), C("barbablanca", x=0.75, pose="laugh", face="laugh")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA GOKU", "GOKU WINS"), big_at=0.1, big_size=120, result=GK_C, shot="full"),
 S("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.",
   "Do you agree? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("luffy", pose="hips", face="grin")], cta=True, shot="full"),
]

ACE_SASUKE = [
 S("Ace contra Sasuke. Fuego contra fuego. ¿Quién gana?",
   "Ace against Sasuke. Fire against fire. Who wins?",
   bg="rays:orange", chars=[C("ace", x=0.28, pose="power", face="smirk", aura=ACE_C), C("sasuke", x=0.74, pose="fight", face="flat", aura=SA_C)],
   big=("FUEGO vs FUEGO", "FIRE vs FIRE"), fx=["flash", "shake"], shot="full"),
 S("Ronda uno, fuego. Ace es fuego puro: los golpes lo atraviesan y su Puño de Fuego quema barcos enteros.",
   "Round one, fire. Ace is pure fire: attacks pass right through him and his Fire Fist burns whole ships.",
   bg="rays:orange", chars=[C("ace", pose="punch", face="angry", aura=ACE_C)], chip=("RONDA 1 · FUEGO", "ROUND 1 · FIRE"), round=0,
   props=[{"i": "flame", "x": 0.7, "y": 0.32, "s": 1.6, "at": 0.3}], sfx_text=("¡FUEGO!", "FIRE!"), sfx_at=0.55, result=ACE_C, shot="medium"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("ace", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda dos, ojos. Sasuke tiene el Amaterasu: un fuego negro que no se apaga hasta quemar lo que mira.",
   "Round two, eyes. Sasuke has Amaterasu: black flames that won't go out until they burn whatever he looks at.",
   bg="dark:purple", chars=[C("sasuke", pose="power", face="flat", aura="#1E1E22")], chip=("RONDA 2 · FUEGO NEGRO", "ROUND 2 · BLACK FIRE"),
   round=1, props=[{"i": "eye_red", "x": 0.66, "y": 0.32, "s": 1.4, "at": 0.3}], fx=["dark"], result=SA_C, shot="medium"),
 S("Teoría de fans: si el fuego negro quema hasta el fuego, Ace sería el primer hombre de fuego en arder.",
   "Fan theory: if black flames can burn even fire, Ace would be the first man of fire to get burned.",
   bg="dark:red", chars=[C("ace", x=0.3, pose="scared", face="o", aura=ACE_C), C("sasuke", x=0.72, pose="point", face="flat", aura="#1E1E22")],
   chip=("TEORÍA", "THEORY"), round=2, fx=["impact"], sfx_text=("¡FSSS!", "FSSS!"), sfx_at=0.6, result=SA_C, shot="full"),
 S("Veredicto: gana Sasuke. Pero si Ace usaba haki, la pelea se daba vuelta. Eso nunca lo sabremos.",
   "Verdict: Sasuke wins. But if Ace used haki, the fight could flip. We'll never know.",
   bg="rays:purple", chars=[C("sasuke", x=0.3, pose="cross", face="flat", aura=SA_C), C("ace", x=0.73, pose="shrug", face="smirk")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA SASUKE", "SASUKE WINS"), big_at=0.1, big_size=112, result=SA_C, shot="full"),
 S("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.",
   "Do you agree? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("ace", pose="hips", face="grin")], cta=True, shot="full"),
]

MINATO_GOKU = [
 S("Minato contra Goku. Dos maestros de la teletransportación. ¿Quién es más rápido?",
   "Minato against Goku. Two masters of teleportation. Who's faster?",
   bg="rays:blue", chars=[C("minato", x=0.28, pose="fight", face="smile", aura=MI_C), C("goku", x=0.74, pose="fight", face="smirk", aura=GK_C)],
   big=("¿QUIÉN ES MÁS RÁPIDO?", "WHO'S FASTER?"), big_size=96, fx=["flash", "speed"], shot="full"),
 S("Ronda uno, reflejos. A Minato le decían el Destello Amarillo: aparece al instante donde tenga un kunai marcado.",
   "Round one, reflexes. Minato was called the Yellow Flash: he appears instantly wherever he has a marked kunai.",
   bg="forest:day", chars=[C("minato", pose="power", face="flat", aura=MI_C)], chip=("RONDA 1 · REFLEJOS", "ROUND 1 · REFLEXES"), round=0,
   props=[{"i": "kunai", "x": 0.7, "y": 0.32, "s": 1.5, "at": 0.25}], fx=["speed"], sfx_text=("¡ZAP!", "ZAP!"), sfx_at=0.55, result=MI_C, shot="medium"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("naruto", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda dos, alcance. Goku aprendió la teletransportación en otro planeta, y aparece donde sienta la energía de alguien... aunque esté en la otra punta del universo.",
   "Round two, range. Goku learned teleportation on another planet, and appears wherever he senses someone's energy... even across the universe.",
   bg="dark:blue", chars=[C("goku", pose="hold", face="smirk", aura=GK_C)], chip=("RONDA 2 · ALCANCE", "ROUND 2 · RANGE"), round=1,
   big=("OTRA PUNTA DEL UNIVERSO", "ACROSS THE UNIVERSE"), big_at=0.55, big_size=84, result=GK_C, shot="medium"),
 S("Ronda tres, velocidad pura. Sin teletransportarse, Goku con el Ultra Instinto esquiva sin siquiera pensar.",
   "Round three, raw speed. Without teleporting, Ultra Instinct Goku dodges without even thinking.",
   bg="rays:blue", chars=[C("goku", pose="fight", face="flat", aura="#CFE3FF", over=UI)], chip=("RONDA 3 · VELOCIDAD", "ROUND 3 · SPEED"), round=2,
   fx=["speed"], sfx_text=("¡ZAS!", "WHOOSH!"), sfx_at=0.5, result=GK_C),
 S("Veredicto: gana Goku. Aunque en el primer segundo, el Destello Amarillo pega primero.",
   "Verdict: Goku wins. Though in the very first second, the Yellow Flash strikes first.",
   bg="rays:gold", chars=[C("goku", x=0.3, pose="cross", face="smirk", aura=GK_C), C("minato", x=0.73, pose="hips", face="smile")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA GOKU", "GOKU WINS"), big_at=0.1, big_size=120, result=GK_C, shot="full"),
 S("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.",
   "Do you agree? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("naruto", pose="hips", face="grin")], cta=True, shot="full"),
]

SHORTS = [
 dict(id="2026-12-24-b-barbablanca-goku", n=8, segs=BB_GOKU,
      title=("Barbablanca vs Goku: el hombre más fuerte contra un Saiyan", "Whitebeard vs Goku: The Strongest Man vs a Saiyan"), hook=("¿QUIÉN GANA?", "WHO WINS?"),
      sdesc=("El hombre más fuerte de One Piece contra Goku: fuerza, aguante y poder. Y el dato real: Barbablanca murió de pie con 267 cortes, 152 balazos y 46 cañonazos.",
             "One Piece's strongest man against Goku: strength, endurance and power. Plus the real stat: Whitebeard died standing after 267 sword wounds, 152 gunshots and 46 cannonballs."),
      q=("¿Barbablanca o Goku?", "Whitebeard or Goku?"), loop=("Así que la pregunta sigue siendo:", "So the question is still:"),
      bar={"icons": ["fruit_quake", "shield", "star", "?"], "from": 1},
      hs=(["#barbablanca", "#goku", "#versus", "#onepiece", "#dragonball", "#marineford", "#quienganaria", "#anime", "#animeoculto", "#shorts"],
          ["#whitebeard", "#goku", "#versus", "#onepiece", "#dragonball", "#marineford", "#whowouldwin", "#anime", "#animeuncovered", "#shorts"]),
      tags=(["barbablanca vs goku", "quien gana barbablanca o goku", "goku vs barbablanca", "gura gura no mi", "muerte de barbablanca", "marineford",
             "one piece vs dragon ball", "versus anime", "quien ganaria"] + TAGS_A[0],
            ["whitebeard vs goku", "who would win whitebeard or goku", "goku vs whitebeard", "gura gura no mi", "whitebeard death", "marineford",
             "one piece vs dragon ball", "anime versus", "who would win"] + TAGS_A[1])),
 dict(id="2026-12-25-f-ace-sasuke", n=9, segs=ACE_SASUKE,
      title=("Ace vs Sasuke: fuego contra fuego, ¿quién gana?", "Ace vs Sasuke: Fire Against Black Fire, Who Wins?"), hook=("FUEGO vs FUEGO", "FIRE vs FIRE"),
      sdesc=("Ace, el hombre de fuego de One Piece, contra Sasuke y su Amaterasu de fuego negro. ¿Puede arder un hombre de fuego? (teoría de fans)",
             "Ace, One Piece's man of fire, against Sasuke and his black-flame Amaterasu. Can a man made of fire burn? (fan theory)"),
      q=("¿Ace o Sasuke?", "Ace or Sasuke?"), loop=("Y la pregunta que nadie puede responder es:", "And the question nobody can answer is:"),
      bar={"icons": ["flame", "eye_red", "question", "?"], "from": 1},
      hs=(["#ace", "#sasuke", "#versus", "#amaterasu", "#onepiece", "#naruto", "#quienganaria", "#anime", "#animeoculto", "#shorts"],
          ["#ace", "#sasuke", "#versus", "#amaterasu", "#onepiece", "#naruto", "#whowouldwin", "#anime", "#animeuncovered", "#shorts"]),
      tags=(["ace vs sasuke", "quien gana ace o sasuke", "sasuke vs ace", "amaterasu", "mera mera no mi", "puño de fuego", "one piece vs naruto",
             "versus anime", "quien ganaria"] + TAGS_A[0],
            ["ace vs sasuke", "who would win ace or sasuke", "sasuke vs ace", "amaterasu", "mera mera no mi", "fire fist ace", "one piece vs naruto",
             "anime versus", "who would win"] + TAGS_A[1])),
 dict(id="2026-12-26-c-minato-goku", n=10, segs=MINATO_GOKU,
      title=("Minato vs Goku: ¿quién se teletransporta más rápido?", "Minato vs Goku: Who's Actually Faster? Teleport Duel"), hook=("¿QUIÉN ES MÁS RÁPIDO?", "WHO'S FASTER?"),
      sdesc=("El Destello Amarillo contra la teletransportación de Goku: reflejos, alcance y velocidad pura. El duelo más rápido del anime.",
             "The Yellow Flash against Goku's Instant Transmission: reflexes, range and raw speed. Anime's fastest duel."),
      q=("¿Minato o Goku?", "Minato or Goku?"), loop=("Así que la gran duda sigue siendo:", "So the big question remains:"),
      bar={"icons": ["kunai", "star", "fist", "?"], "from": 1},
      hs=(["#minato", "#goku", "#versus", "#hiraishin", "#naruto", "#dragonball", "#quienganaria", "#anime", "#animeoculto", "#shorts"],
          ["#minato", "#goku", "#versus", "#hiraishin", "#naruto", "#dragonball", "#whowouldwin", "#anime", "#animeuncovered", "#shorts"]),
      tags=(["minato vs goku", "quien es mas rapido minato o goku", "goku vs minato", "destello amarillo", "teletransportacion goku", "hiraishin",
             "naruto vs dragon ball", "versus anime", "quien ganaria"] + TAGS_A[0],
            ["minato vs goku", "who is faster minato or goku", "goku vs minato", "yellow flash", "instant transmission", "flying thunder god",
             "naruto vs dragon ball", "anime versus", "who would win"] + TAGS_A[1])),
]

if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    for sh in SHORTS:
        for li, lang in enumerate(("es", "en")):
            ch = "anime-" + lang
            short_d = {"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                       "music": "hyperfun", "loop": sh["loop"][li], "serie": {**SERIE[li], "n": sh["n"]}, "segments": build(sh["segs"], li),
                       "bar": sh["bar"]}
            d = {"id": sh["id"], "channel": ch, "engine": "muneco", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": "hyperfun", "comment_q": sh["q"][li], "description": sh["sdesc"][li],
                 "hashtags": sh["hs"][li], "tags": sh["tags"][li], "segments": [], "shorts": [short_d]}
            while len(",".join(d["tags"])) >= 480:
                d["tags"].pop()
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in short_d["segments"]), len(",".join(d["tags"])),
                  len(d["hashtags"]))

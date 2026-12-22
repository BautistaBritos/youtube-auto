"""Anime Oculto / Anime Uncovered — tanda 3 (motor de muñecos). Naruto y Dragon Ball.

- Versus imposibles #4: Naruto vs Luffy (debate de fans; datos reales: One Piece arrancó en la Shōnen Jump en 1997 y Naruto en 1999;
  Naruto terminó en 2014; clones de sombra, Kurama y la Bijūdama; Gear 5 + haki).
- ¿Qué pasaría si...? #2: si Goku no se golpeaba la cabeza de bebé (canon: lo mandaron a la Tierra para conquistarla; el abuelo
  Gohan lo encontró; era violento hasta que cayó a un barranco y se golpeó la cabeza; Raditz se lo cuenta al llegar en DBZ).
- Curiosidad: por qué Minato selló al Nueve Colas en Naruto (canon: el enmascarado liberó a Kurama de Kushina la noche en que nació
  Naruto; Minato usó el sello de la Muerte, se llevó la mitad de Kurama y selló la otra en su hijo, confiando en que algún día lo
  usaría para proteger a todos; Minato y Kushina murieron cubriendo a Naruto; Naruto conoce a su padre peleando contra Pain).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anime_tanda2 import C, S, G5, ROOT, build  # noqa: E402

NA_C, LU_C, GK_C, KU_C = "#F07A1A", "#F4F4F4", "#F2C230", "#F05A1A"

NARUTO_LUFFY = [
 S("Naruto contra Luffy. Los dos héroes más famosos del anime. ¿Quién gana?",
   "Naruto against Luffy. Anime's two most famous heroes. Who wins?",
   bg="rays:orange", chars=[C("naruto", x=0.28, pose="fight", face="grin", aura=NA_C), C("luffy", x=0.74, pose="fight", face="grin", aura="#D8322E")],
   big=("¿QUIÉN GANA?", "WHO WINS?"), fx=["flash", "shake"], shot="full"),
 S("Dato real: salieron en la misma revista. One Piece arrancó en 1997, Naruto en 1999, y fueron rivales de ventas durante quince años.",
   "True fact: they ran in the same magazine. One Piece started in 1997, Naruto in 1999, and they were sales rivals for fifteen years.",
   bg="city:orange", chars=[C("naruto", x=0.3, pose="point", face="smirk"), C("luffy", x=0.72, pose="hips", face="grin")],
   chip=("DATO REAL", "TRUE FACT"), big=("15 AÑOS DE RIVALES", "15 YEARS OF RIVALRY"), big_at=0.6, big_size=96, shot="full"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("naruto", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda uno, números. Naruto puede crear cientos de clones de sombra... y cada uno pelea como él.",
   "Round one, numbers. Naruto can make hundreds of shadow clones... and every one fights like him.",
   bg="forest:day", chars=[C("naruto", id="n1", x=0.2, pose="fight", face="grin", s=0.8), C("naruto", id="n2", x=0.5, pose="punch", face="angry"),
                           C("naruto", id="n3", x=0.8, pose="fight", face="grin", s=0.8)],
   chip=("RONDA 1 · NÚMEROS", "ROUND 1 · NUMBERS"), round=0, sfx_text=("¡PUF!", "POOF!"), sfx_at=0.4, result=NA_C, shot="full"),
 S("Ronda dos, poder. Con Kurama, el zorro de nueve colas, Naruto tira bombas de energía que borran montañas.",
   "Round two, power. With Kurama, the nine-tailed fox, Naruto fires energy bombs that wipe out mountains.",
   bg="dark:gold", chars=[C("naruto", pose="power", face="angry", aura=KU_C)], chip=("RONDA 2 · PODER", "ROUND 2 · POWER"), round=1,
   props=[{"i": "spiral", "x": 0.7, "y": 0.3, "s": 1.6, "at": 0.3}], fx=["quake"], big=("NUEVE COLAS", "NINE TAILS"), big_at=0.55,
   result=NA_C, shot="medium"),
 S("Ronda tres, resistencia. Pero Luffy es de goma, aguanta golpes que matarían a cualquiera, y en Gear 5 deforma hasta el piso.",
   "Round three, toughness. But Luffy is rubber, takes hits that would kill anyone, and in Gear 5 he bends even the ground.",
   bg="rays:purple", chars=[C("luffy", pose="laugh", face="laugh", aura=LU_C, over=G5)], chip=("RONDA 3 · RESISTENCIA", "ROUND 3 · TOUGHNESS"),
   round=2, sfx_text=("¡BOING!", "BOING!"), sfx_at=0.5, result=LU_C),
 S("Veredicto: por poco, gana Naruto. Los clones y Kurama le dan ventaja... aunque a Luffy nunca hay que darlo por muerto.",
   "Verdict: barely, Naruto wins. The clones and Kurama give him the edge... though you should never count Luffy out.",
   bg="rays:orange", chars=[C("naruto", x=0.3, pose="cross", face="smirk", aura=NA_C), C("luffy", x=0.73, pose="shrug", face="smile", over=G5)],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA NARUTO", "NARUTO WINS"), big_at=0.1, big_size=112, result=NA_C, shot="full"),
 S("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.",
   "Do you agree? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("naruto", pose="hips", face="grin")], cta=True, shot="full"),
]

GOKU_MALO = [
 S("¿Qué pasaría si Goku nunca se hubiera golpeado la cabeza de bebé?",
   "What if Goku had never hit his head as a baby?",
   bg="dark:red", chars=[C("goku", pose="fight", face="angry", aura="#C62828")], big=("¿GOKU MALO?", "EVIL GOKU?"), fx=["flash", "dark"],
   shot="medium"),
 S("Goku no llegó a la Tierra por casualidad: los saiyajin lo mandaron de bebé para conquistarla.",
   "Goku didn't land on Earth by accident: the Saiyans sent him as a baby to conquer it.",
   bg="rays:red", chars=[C("raditz", x=0.3, pose="point", face="smirk"), C("goku", x=0.72, pose="idle", face="flat", s=0.6)],
   chip=("CANON", "CANON"), big=("MISIÓN: CONQUISTAR", "MISSION: CONQUER"), big_at=0.55, big_size=96, shot="full"),
 S("De chiquito era violento. Hasta que se cayó a un barranco, se golpeó la cabeza... y se volvió el Goku bueno que conocemos.",
   "As a kid he was violent. Until he fell into a ravine, hit his head... and became the kind Goku we know.",
   bg="forest:day", chars=[C("goku", pose="scared", face="o", s=0.7)], sfx_text=("¡PUM!", "BONK!"), sfx_at=0.5, fx=["impact"], shot="full"),
 S("Si te gustan estas teorías, dale like y suscribite, que se pone mejor.",
   "If you like these theories, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("goku", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Teoría uno: cuando llegaba Raditz, su hermano, Goku se iba con él en vez de pelearle.",
   "Theory one: when his brother Raditz arrived, Goku would have left with him instead of fighting him.",
   bg="forest:sunset", chars=[C("raditz", x=0.3, pose="laugh", face="smirk"), C("goku", x=0.72, pose="cross", face="smirk", aura="#C62828")],
   chip=("TEORÍA 1", "THEORY 1"), shot="full"),
 S("Teoría dos: sin Goku no hay guerreros Z, y nadie frenaba a Vegeta cuando vino por las esferas.",
   "Theory two: without Goku there are no Z Fighters, and nobody stops Vegeta when he comes for the Dragon Balls.",
   bg="battle:red", chars=[C("vegeta", pose="power", face="smirk", aura="#6A3FC8")], chip=("TEORÍA 2", "THEORY 2"), fx=["quake"],
   big=("NADIE LO FRENA", "NOBODY STOPS HIM"), big_at=0.55, shot="medium"),
 S("Teoría tres, la más oscura: la Tierra terminaba siendo un planeta más del imperio de Freezer.",
   "Theory three, the darkest one: Earth would end up as just another planet in Frieza's empire.",
   bg="dark:purple", chars=[C("goku", x=0.3, pose="cross", face="angry", aura="#C62828"), C("vegeta", x=0.72, pose="cross", face="smirk")],
   chip=("TEORÍA 3", "THEORY 3"), fx=["dark"], shot="full"),
 S("O sea que un simple golpe en la cabeza salvó a todo el planeta.",
   "So a simple bump on the head saved the entire planet.",
   bg="rays:gold", chars=[C("goku", pose="laugh", face="laugh", aura=GK_C)], fx=["sparkle"], big=("UN GOLPE", "ONE BUMP"), big_at=0.4),
 S("¿Goku malo le ganaba a Vegeta? Dale like, suscribite y comentá qué «qué pasaría si» querés ver.",
   "Would evil Goku beat Vegeta? Hit like, subscribe and comment which \"what if\" you want next.",
   bg="rays:orange", chars=[C("goku", pose="hips", face="grin")], cta=True, shot="full"),
]

MINATO = [
 S("¿Por qué el papá de Naruto le encerró adentro al zorro de nueve colas?",
   "Why did Naruto's dad seal the Nine-Tailed Fox inside him?",
   bg="dark:red", chars=[C("minato", x=0.3, pose="hold", face="sad"), C("naruto", x=0.72, pose="idle", face="flat", s=0.85)],
   big=("¿POR QUÉ?", "WHY?"), fx=["flash"], shot="full"),
 S("La noche en que nació Naruto, un enmascarado liberó a Kurama, el Nueve Colas, y lo soltó contra la aldea.",
   "The night Naruto was born, a masked man freed Kurama, the Nine-Tails, and unleashed it on the village.",
   bg="forest:night", chars=[C("minato", pose="fight", face="angry")], chip=("LA NOCHE DEL ATAQUE", "THE NIGHT OF THE ATTACK"),
   fx=["quake"], sfx_text=("¡GRRR!", "GRRR!"), sfx_at=0.6, shot="medium"),
 S("Minato, el Cuarto Hokage, era el ninja más rápido del mundo. Pero no podía matar a una bestia así.",
   "Minato, the Fourth Hokage, was the fastest ninja in the world. But he couldn't kill a beast like that.",
   bg="rays:blue", chars=[C("minato", pose="power", face="flat", aura="#F2D24A")], props=[{"i": "kunai", "x": 0.7, "y": 0.32, "s": 1.5, "at": 0.25}],
   fx=["speed"], big=("EL MÁS RÁPIDO", "THE FASTEST"), big_at=0.5, shot="medium"),
 S("Si te gustan estas historias, dale like y suscribite, que se pone mejor.",
   "If you like these stories, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("naruto", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Entonces usó un sello que le costaba la vida: se llevó la mitad del zorro con él, y la otra mitad la selló en su hijo recién nacido.",
   "So he used a seal that cost him his life: he took half the fox with him, and sealed the other half inside his newborn son.",
   bg="dark:gold", chars=[C("minato", pose="hold", face="sad", aura="#F2D24A")], chip=("EL SELLO", "THE SEAL"), fx=["sparkle"],
   big=("LA MITAD EN NARUTO", "HALF IN NARUTO"), big_at=0.6, big_size=96),
 S("¿Por qué a él? Porque confiaba en que algún día Naruto iba a usar ese poder para proteger a todos.",
   "Why him? Because he believed that one day Naruto would use that power to protect everyone.",
   bg="rays:orange", chars=[C("minato", x=0.3, pose="point", face="smile"), C("naruto", x=0.72, pose="power", face="angry", aura=KU_C)],
   shot="full"),
 S("Minato y su esposa Kushina murieron cubriendo a su bebé. Y Naruto creció solo, sin saber quién era su papá.",
   "Minato and his wife Kushina died shielding their baby. And Naruto grew up alone, not knowing who his father was.",
   bg="forest:night", chars=[C("naruto", pose="sit", face="sad", s=0.8)], fx=["dark"]),
 S("Lo conoció recién dieciséis años después, en plena pelea contra Pain... y le dijo: creo en vos.",
   "He finally met him sixteen years later, in the middle of the fight against Pain... and his dad said: I believe in you.",
   bg="rays:gold", chars=[C("minato", x=0.3, pose="hips", face="smile"), C("naruto", x=0.72, pose="cheer", face="grin")],
   big=("CREO EN VOS", "I BELIEVE IN YOU"), big_at=0.6, fx=["sparkle"], shot="full"),
 S("¿Te hizo llorar esa escena? Dale like, suscribite y comentá qué historia de anime querés que contemos.",
   "Did that scene make you cry? Hit like, subscribe and comment which anime story you want us to tell.",
   bg="rays:orange", chars=[C("naruto", pose="hips", face="grin")], cta=True, shot="full"),
]

HS_NA = (["#naruto", "#narutoshippuden", "#anime", "#animeoculto", "#animeespañol", "#curiosidadesanime", "#shorts"],
         ["#naruto", "#narutoshippuden", "#anime", "#animeuncovered", "#animefacts", "#animetheory", "#shorts"])
HS_DB = (["#dragonball", "#goku", "#anime", "#animeoculto", "#animeespañol", "#curiosidadesanime", "#shorts"],
         ["#dragonball", "#goku", "#anime", "#animeuncovered", "#animefacts", "#animetheory", "#shorts"])
TAGS_A = (["anime oculto", "curiosidades de anime", "teorias de anime", "anime en español", "datos de anime", "anime shorts", "anime explicado",
           "shonen", "manga", "anime latino", "otaku", "secretos del anime", "datos que no sabias", "anime animado", "naruto español",
           "dragon ball español"],
          ["anime uncovered", "anime facts", "anime theories", "anime explained", "anime trivia", "anime shorts", "anime lore", "shonen",
           "manga", "otaku", "anime secrets", "things you didnt know", "animated anime", "naruto explained", "dragon ball explained",
           "anime breakdown"])

SHORTS = [
 dict(id="2026-12-22-d-naruto-luffy", segs=NARUTO_LUFFY,
      title=("Naruto vs Luffy: ¿quién gana de verdad?", "Naruto vs Luffy: Who Actually Wins?"),
      hook=("¿QUIÉN GANA?", "WHO WINS?"),
      serie=({"name": "Versus imposibles del anime", "n": 4}, {"name": "Impossible Anime Versus", "n": 4}),
      sdesc=("Naruto contra Luffy en tres rondas: clones de sombra, el poder de Kurama y la goma del Gear 5. Y el dato real de su rivalidad en la Shōnen Jump.",
             "Naruto against Luffy in three rounds: shadow clones, Kurama's power and Gear 5 rubber. Plus the real story of their Shōnen Jump rivalry."),
      q=("¿Naruto o Luffy?", "Naruto or Luffy?"),
      loop=("Así que la gran pregunta sigue siendo:", "So the big question is still:"),
      music="hyperfun", bar={"icons": ["fist", "spiral", "shield", "?"], "from": 3},
      hs=(["#luffy", "#onepiece", "#versus", "#kurama", "#gear5", "#quienganaria"] + HS_NA[0],
          ["#luffy", "#onepiece", "#versus", "#kurama", "#gear5", "#whowouldwin"] + HS_NA[1]),
      tags=(["naruto vs luffy", "quien gana naruto o luffy", "naruto contra luffy", "kurama", "clones de sombra", "luffy gear 5",
             "one piece vs naruto", "shonen jump", "versus anime", "quien ganaria", "naruto", "luffy", "one piece"] + TAGS_A[0],
            ["naruto vs luffy", "who would win naruto or luffy", "naruto against luffy", "kurama", "shadow clones", "gear 5 luffy",
             "one piece vs naruto", "shonen jump", "anime versus", "who would win", "naruto", "luffy", "one piece"] + TAGS_A[1])),
 dict(id="2026-12-22-e-goku-malo", segs=GOKU_MALO,
      title=("¿Qué pasaría si Goku no se golpeaba la cabeza de bebé?", "What If Goku Never Hit His Head as a Baby?"),
      hook=("¿GOKU MALO?", "EVIL GOKU?"),
      serie=({"name": "¿Qué pasaría si...? Anime", "n": 2}, {"name": "Anime What If", "n": 2}),
      sdesc=("Goku fue enviado a la Tierra para conquistarla. Un golpe en la cabeza lo cambió todo. ¿Qué pasaba con Raditz, Vegeta y Freezer si eso no ocurría?",
             "Goku was sent to Earth to conquer it. One bump on the head changed everything. What happens with Raditz, Vegeta and Frieza if it never did?"),
      q=("¿Goku malo le ganaba a Vegeta?", "Would evil Goku beat Vegeta?"),
      loop=("Y todo depende de una sola pregunta:", "And it all comes down to one question:"),
      music="hyperfun", bar=None,
      hs=(["#vegeta", "#raditz", "#saiyajin", "#quepasariasi", "#teoria", "#dragonballz"] + HS_DB[0],
          ["#vegeta", "#raditz", "#saiyan", "#whatif", "#theory", "#dragonballz"] + HS_DB[1]),
      tags=(["que pasaria si goku", "goku malo", "goku se golpeo la cabeza", "kakaroto", "raditz", "vegeta", "saiyajin", "freezer",
             "dragon ball z", "teoria dragon ball", "goku de bebe", "abuelo gohan"] + TAGS_A[0],
            ["what if goku", "evil goku", "goku hit his head", "kakarot", "raditz", "vegeta", "saiyan", "frieza", "dragon ball z",
             "dragon ball theory", "baby goku", "grandpa gohan"] + TAGS_A[1])),
 dict(id="2026-12-23-b-minato-kurama", segs=MINATO,
      title=("¿Por qué Minato encerró al Nueve Colas en Naruto?", "Why Did Minato Seal the Nine-Tails Inside Naruto?"),
      hook=("¿POR QUÉ?", "WHY?"),
      serie=({"name": "Secretos del anime", "n": 1}, {"name": "Anime Secrets", "n": 1}),
      sdesc=("La noche en que nació Naruto, Kurama atacó la aldea. Por qué su papá, el Cuarto Hokage, lo selló en su propio hijo.",
             "The night Naruto was born, Kurama attacked the village. Why his father, the Fourth Hokage, sealed it inside his own son."),
      q=("¿Te hizo llorar el encuentro de Naruto y Minato?", "Did Naruto meeting Minato make you cry?"),
      loop=("Y la respuesta empieza con esta pregunta:", "And the answer starts with this question:"),
      music="hyperfun", bar=None,
      hs=(["#minato", "#kurama", "#nuevecolas", "#hokage", "#kushina", "#pain"] + HS_NA[0],
          ["#minato", "#kurama", "#ninetails", "#hokage", "#kushina", "#pain"] + HS_NA[1]),
      tags=(["minato", "por que minato sello a kurama", "kurama", "nueve colas", "cuarto hokage", "kushina", "naruto y minato",
             "naruto conoce a su padre", "pain", "jinchuriki", "naruto shippuden", "historia de naruto"] + TAGS_A[0],
            ["minato", "why did minato seal kurama", "kurama", "nine tails", "fourth hokage", "kushina", "naruto meets minato",
             "naruto meets his father", "pain", "jinchuriki", "naruto shippuden", "naruto story"] + TAGS_A[1])),
]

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
                 "hashtags": sh["hs"][li], "tags": sh["tags"][li], "segments": [], "shorts": [short_d]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in short_d["segments"]), len(",".join(d["tags"])),
                  len(d["hashtags"]))

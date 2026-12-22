"""Anime Oculto / Anime Uncovered — tanda 4: más «Versus imposibles» (la serie que mejor rinde en anime-en).
- #5 Goku vs Naruto (dato real: Kishimoto contó muchas veces que Dragon Ball y Toriyama fueron su gran influencia; Goku: Kamehameha,
  teletransportación, Ultra Instinto, pelea contra dioses; Naruto: clones de sombra, Kurama, modo Sabio de los Seis Caminos).
- #6 Zoro vs Sasuke (Zoro: estilo de tres espadas, haki del rey en Wano; Sasuke: Sharingan/Rinnegan, Chidori, Amaterasu, Susanoo).
- #7 Vegeta vs Sasuke: los dos «rivales eternos» del protagonista (orgullo, envidia del héroe, cambio de bando).
Todo dicho como debate de fans; el veredicto es nuestra opinión.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anime_tanda2 import C, S, ROOT, build, SSJ, UI  # noqa: E402
from anime_tanda3 import HS_NA, HS_DB, TAGS_A, KU_C, NA_C  # noqa: E402

GK_C, SA_C, ZO_C, VE_C = "#F2C230", "#6A3FC8", "#3FA45B", "#2E4FB0"
SAGE = {"hair_col": "#FFE27A", "top_col": "#F6C531", "bottom_col": "#1E1E22"}  # modo Seis Caminos (manto dorado)
SSB = {"hair_col": "#3FA9F5"}  # Super Saiyan Blue

GOKU_NARUTO = [
 S("Goku contra Naruto. El héroe original contra el que creció mirándolo. ¿Quién gana?",
   "Goku against Naruto. The original hero against the one who grew up watching him. Who wins?",
   bg="rays:orange", chars=[C("goku", x=0.28, pose="fight", face="smirk", aura=GK_C, over=SSJ), C("naruto", x=0.74, pose="fight", face="grin", aura=KU_C)],
   big=("¿QUIÉN GANA?", "WHO WINS?"), fx=["flash", "shake"], shot="full"),
 S("Dato real: el creador de Naruto contó muchas veces que Dragon Ball fue su gran inspiración. Toriyama era su ídolo.",
   "True fact: Naruto's creator has said many times that Dragon Ball was his biggest inspiration. Toriyama was his idol.",
   bg="rays:blue", chars=[C("goku", x=0.3, pose="hips", face="smile"), C("naruto", x=0.72, pose="cheer", face="grin")],
   chip=("DATO REAL", "TRUE FACT"), big=("SU ÍDOLO", "HIS IDOL"), big_at=0.6, shot="full"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("naruto", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda uno, ataque. El Rasengan contra el Kamehameha: los dos pueden borrar montañas enteras.",
   "Round one, attack. Rasengan against Kamehameha: both can wipe out entire mountains.",
   bg="rays:blue", chars=[C("naruto", x=0.28, pose="power", face="angry", aura=KU_C), C("goku", x=0.74, pose="power", face="angry", aura="#7FD3FF")],
   chip=("RONDA 1 · ATAQUE", "ROUND 1 · ATTACK"), round=0, props=[{"i": "spiral", "x": 0.5, "y": 0.42, "s": 1.5, "at": 0.3}],
   sfx_text=("¡BOOM!", "BOOM!"), sfx_at=0.6, fx=["quake"], result="#FFFFFF", shot="full"),
 S("Ronda dos, velocidad. Goku se teletransporta en un instante. Naruto, con el modo Sabio, siente el peligro antes de que llegue.",
   "Round two, speed. Goku teleports in an instant. Naruto, in Sage Mode, senses danger before it arrives.",
   bg="forest:sunset", chars=[C("goku", x=0.3, pose="punch", face="smirk", aura=GK_C), C("naruto", x=0.72, pose="cross", face="flat", aura="#FFE27A", over=SAGE)],
   chip=("RONDA 2 · VELOCIDAD", "ROUND 2 · SPEED"), round=1, fx=["speed"], sfx_text=("¡ZAS!", "WHOOSH!"), sfx_at=0.4, result=GK_C, shot="full"),
 S("Ronda tres, techo de poder. Pero Goku ya pelea contra dioses que destruyen universos... y con el Ultra Instinto esquiva sin pensar.",
   "Round three, power ceiling. But Goku already fights gods who destroy universes... and with Ultra Instinct he dodges without thinking.",
   bg="dark:blue", chars=[C("goku", pose="fight", face="flat", aura="#CFE3FF", over=UI)], chip=("RONDA 3 · PODER MÁXIMO", "ROUND 3 · MAX POWER"),
   round=2, big=("NIVEL DIOS", "GOD LEVEL"), big_at=0.55, result=GK_C),
 S("Veredicto: gana Goku. Naruto pelea con el corazón... pero contra el que lo inspiró, todavía no le alcanza.",
   "Verdict: Goku wins. Naruto fights with heart... but against the one who inspired him, it's not enough yet.",
   bg="rays:gold", chars=[C("goku", x=0.3, pose="cross", face="smirk", aura=GK_C, over=SSJ), C("naruto", x=0.73, pose="shrug", face="grin")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA GOKU", "GOKU WINS"), big_at=0.1, big_size=120, result=GK_C, shot="full"),
 S("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.",
   "Do you agree? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("naruto", pose="hips", face="grin")], cta=True, shot="full"),
]

ZORO_SASUKE = [
 S("Zoro contra Sasuke. Los dos espadachines más fríos del anime. ¿Quién gana?",
   "Zoro against Sasuke. The two coldest swordsmen in anime. Who wins?",
   bg="rays:green", chars=[C("zoro", x=0.28, pose="fight", face="smirk", aura=ZO_C), C("sasuke", x=0.74, pose="fight", face="flat", aura=SA_C)],
   big=("¿QUIÉN GANA?", "WHO WINS?"), fx=["flash", "slash"], shot="full"),
 S("Ronda uno, espada. Zoro pelea con tres espadas a la vez, una en la boca. En Wano cortó a un emperador del mar.",
   "Round one, swords. Zoro fights with three swords at once, one in his mouth. In Wano he cut down an Emperor of the Sea.",
   bg="rays:green", chars=[C("zoro", pose="power", face="angry", aura=ZO_C)], chip=("RONDA 1 · ESPADA", "ROUND 1 · SWORDS"), round=0,
   props=[{"i": "sword", "x": 0.74, "y": 0.38, "s": 1.6, "at": 0.3}], fx=["slash"], sfx_text=("¡SLASH!", "SLASH!"), sfx_at=0.55, result=ZO_C,
   shot="medium"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("zoro", pose="cross", face="smirk")], cta=True, shot="full"),
 S("Ronda dos, ojos. Pero Sasuke tiene el Sharingan: copia y anticipa cada movimiento antes de que pase.",
   "Round two, eyes. But Sasuke has the Sharingan: he copies and predicts every move before it happens.",
   bg="dark:purple", chars=[C("sasuke", pose="fight", face="flat", aura=SA_C)], chip=("RONDA 2 · OJOS", "ROUND 2 · EYES"), round=1,
   props=[{"i": "eye_red", "x": 0.66, "y": 0.32, "s": 1.5, "at": 0.3}], fx=["dark"], result=SA_C, shot="medium"),
 S("Ronda tres, voluntad. Zoro tiene el haki del rey: la misma voluntad de los futuros reyes piratas. Y nunca se rinde.",
   "Round three, willpower. Zoro has Conqueror's Haki: the same will as future Pirate Kings. And he never gives up.",
   bg="rays:red", chars=[C("zoro", pose="power", face="angry", aura="#1E1E22")], chip=("RONDA 3 · VOLUNTAD", "ROUND 3 · WILLPOWER"), round=2,
   fx=["quake"], big=("HAKI DEL REY", "CONQUEROR'S HAKI"), big_at=0.5, big_size=96, result=ZO_C),
 S("Veredicto: por poco, gana Sasuke. El fuego negro y su guerrero gigante de chakra son demasiado... aunque Zoro lo haría sudar.",
   "Verdict: barely, Sasuke wins. His black flames and giant chakra warrior are too much... though Zoro would make him sweat.",
   bg="rays:purple", chars=[C("sasuke", x=0.3, pose="cross", face="flat", aura=SA_C), C("zoro", x=0.73, pose="shrug", face="smirk")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA SASUKE", "SASUKE WINS"), big_at=0.1, big_size=112, result=SA_C, shot="full"),
 S("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.",
   "Do you agree? Hit like, subscribe and comment which versus you want next.",
   bg="rays:green", chars=[C("zoro", pose="hips", face="smirk")], cta=True, shot="full"),
]

VEGETA_SASUKE = [
 S("Vegeta contra Sasuke. Los dos rivales eternos del anime. ¿Quién gana?",
   "Vegeta against Sasuke. Anime's two eternal rivals. Who wins?",
   bg="rays:blue", chars=[C("vegeta", x=0.28, pose="cross", face="smirk", aura=GK_C, over=SSJ), C("sasuke", x=0.74, pose="fight", face="flat", aura=SA_C)],
   big=("¿QUIÉN GANA?", "WHO WINS?"), fx=["flash", "shake"], shot="full"),
 S("Tienen todo en común: orgullo, envidia del héroe... y los dos empezaron como villanos.",
   "They have everything in common: pride, envy of the hero... and both started out as villains.",
   bg="dark:red", chars=[C("vegeta", x=0.3, pose="point", face="angry"), C("sasuke", x=0.72, pose="cross", face="flat")],
   chip=("RIVALES ETERNOS", "ETERNAL RIVALS"), fx=["dark"], shot="full"),
 S("Si te gustan los versus, dale like y suscribite, que se pone mejor.",
   "If you like versus battles, hit like and subscribe, it gets better.",
   bg="rays:gold", chars=[C("vegeta", pose="cross", face="smirk")], cta=True, shot="full"),
 S("Ronda uno, orgullo. Vegeta es el príncipe de los saiyajin y entrena sin parar solo para superar a Goku.",
   "Round one, pride. Vegeta is the prince of all Saiyans and trains nonstop just to surpass Goku.",
   bg="rays:blue", chars=[C("vegeta", pose="power", face="angry", aura="#3FA9F5", over=SSB)], chip=("RONDA 1 · ORGULLO", "ROUND 1 · PRIDE"),
   round=0, big=("PRÍNCIPE SAIYAJIN", "SAIYAN PRINCE"), big_at=0.5, big_size=96, result=VE_C, shot="medium"),
 S("Ronda dos, técnica. Sasuke combina rayos, fuego negro que no se apaga y ojos que controlan el espacio.",
   "Round two, technique. Sasuke combines lightning, black flames that never go out and eyes that control space.",
   bg="dark:purple", chars=[C("sasuke", pose="power", face="flat", aura=SA_C)], chip=("RONDA 2 · TÉCNICA", "ROUND 2 · TECHNIQUE"), round=1,
   props=[{"i": "eye_red", "x": 0.66, "y": 0.32, "s": 1.4, "at": 0.3}], sfx_text=("¡CHIDORI!", "CHIDORI!"), sfx_at=0.55, result=SA_C, shot="medium"),
 S("Ronda tres, poder bruto. Pero Vegeta con el Super Saiyan Blue destruye planetas... y Sasuke pelea a escala de montañas y lunas.",
   "Round three, raw power. But Super Saiyan Blue Vegeta destroys planets... while Sasuke fights at the scale of mountains and moons.",
   bg="rays:blue", chars=[C("vegeta", pose="punch", face="angry", aura="#3FA9F5", over=SSB)], chip=("RONDA 3 · PODER", "ROUND 3 · POWER"),
   round=2, fx=["quake", "impact"], sfx_text=("¡BOOM!", "BOOM!"), sfx_at=0.6, result=VE_C),
 S("Veredicto: gana Vegeta. Sasuke tiene más trucos, pero en poder bruto el príncipe está en otro nivel.",
   "Verdict: Vegeta wins. Sasuke has more tricks, but in raw power the prince is on another level.",
   bg="rays:gold", chars=[C("vegeta", x=0.3, pose="laugh", face="smirk", aura=GK_C, over=SSJ), C("sasuke", x=0.73, pose="cross", face="angry")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA VEGETA", "VEGETA WINS"), big_at=0.1, big_size=112, result=VE_C, shot="full"),
 S("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.",
   "Do you agree? Hit like, subscribe and comment which versus you want next.",
   bg="rays:orange", chars=[C("vegeta", pose="hips", face="smirk")], cta=True, shot="full"),
]

HS_OP = (["#onepiece", "#zoro"], ["#onepiece", "#zoro"])
SERIE = ({"name": "Versus imposibles del anime"}, {"name": "Impossible Anime Versus"})
SHORTS = [
 dict(id="2026-12-22-f-goku-naruto", n=5, segs=GOKU_NARUTO,
      title=("Goku vs Naruto: ¿quién gana de verdad?", "Goku vs Naruto: Who Actually Wins?"), hook=("¿QUIÉN GANA?", "WHO WINS?"),
      sdesc=("Goku contra Naruto en tres rondas: Rasengan vs Kamehameha, velocidad y poder máximo. Y el dato real: Toriyama fue el ídolo de Kishimoto.",
             "Goku against Naruto in three rounds: Rasengan vs Kamehameha, speed and max power. Plus the true fact: Toriyama was Kishimoto's idol."),
      q=("¿Goku o Naruto?", "Goku or Naruto?"), loop=("Así que la gran pregunta sigue siendo:", "So the big question is still:"),
      bar={"icons": ["spiral", "star", "crown", "?"], "from": 3},
      hs=(["#goku", "#dragonball", "#versus", "#kamehameha", "#rasengan", "#quienganaria"] + HS_NA[0],
          ["#goku", "#dragonball", "#versus", "#kamehameha", "#rasengan", "#whowouldwin"] + HS_NA[1]),
      tags=(["goku vs naruto", "quien gana goku o naruto", "naruto vs goku", "kamehameha vs rasengan", "ultra instinto", "kurama",
             "toriyama kishimoto", "dragon ball vs naruto", "versus anime", "quien ganaria"] + TAGS_A[0],
            ["goku vs naruto", "who would win goku or naruto", "naruto vs goku", "kamehameha vs rasengan", "ultra instinct", "kurama",
             "toriyama kishimoto", "dragon ball vs naruto", "anime versus", "who would win"] + TAGS_A[1])),
 dict(id="2026-12-23-a-zoro-sasuke", n=6, segs=ZORO_SASUKE,
      title=("Zoro vs Sasuke: ¿qué espadachín gana?", "Zoro vs Sasuke: Which Swordsman Wins?"), hook=("¿QUIÉN GANA?", "WHO WINS?"),
      sdesc=("Zoro y sus tres espadas contra Sasuke y su Sharingan: espada, ojos y voluntad. ¿Quién gana el duelo de espadachines?",
             "Zoro and his three swords against Sasuke and his Sharingan: swords, eyes and willpower. Who wins the swordsman duel?"),
      q=("¿Zoro o Sasuke?", "Zoro or Sasuke?"), loop=("Y la pregunta que divide a todos es:", "And the question that splits everyone is:"),
      bar={"icons": ["sword", "eye_red", "haki", "?"], "from": 1},
      hs=(["#sasuke", "#versus", "#sharingan", "#santoryu", "#quienganaria"] + HS_OP[0] + HS_NA[0],
          ["#sasuke", "#versus", "#sharingan", "#santoryu", "#whowouldwin"] + HS_OP[1] + HS_NA[1]),
      tags=(["zoro vs sasuke", "quien gana zoro o sasuke", "sasuke vs zoro", "santoryu", "sharingan", "haki del rey", "espadachines anime",
             "one piece vs naruto", "versus anime", "quien ganaria"] + TAGS_A[0],
            ["zoro vs sasuke", "who would win zoro or sasuke", "sasuke vs zoro", "santoryu", "sharingan", "conquerors haki", "anime swordsmen",
             "one piece vs naruto", "anime versus", "who would win"] + TAGS_A[1])),
 dict(id="2026-12-24-a-vegeta-sasuke", n=7, segs=VEGETA_SASUKE,
      title=("Vegeta vs Sasuke: ¿qué rival eterno gana?", "Vegeta vs Sasuke: Which Eternal Rival Wins?"), hook=("¿QUIÉN GANA?", "WHO WINS?"),
      sdesc=("Los dos rivales eternos del anime cara a cara: orgullo, técnica y poder bruto. Vegeta contra Sasuke.",
             "Anime's two eternal rivals face to face: pride, technique and raw power. Vegeta against Sasuke."),
      q=("¿Vegeta o Sasuke?", "Vegeta or Sasuke?"), loop=("Así que la pregunta sigue siendo:", "So the question remains:"),
      bar={"icons": ["crown", "eye_red", "fist", "?"], "from": 3},
      hs=(["#vegeta", "#sasuke", "#versus", "#rivales", "#quienganaria"] + HS_DB[0][:2] + HS_NA[0],
          ["#vegeta", "#sasuke", "#versus", "#rivals", "#whowouldwin"] + HS_DB[1][:2] + HS_NA[1]),
      tags=(["vegeta vs sasuke", "quien gana vegeta o sasuke", "sasuke vs vegeta", "rivales eternos", "super saiyan blue", "chidori",
             "dragon ball vs naruto", "versus anime", "quien ganaria"] + TAGS_A[0],
            ["vegeta vs sasuke", "who would win vegeta or sasuke", "sasuke vs vegeta", "eternal rivals", "super saiyan blue", "chidori",
             "dragon ball vs naruto", "anime versus", "who would win"] + TAGS_A[1])),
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
                 "hashtags": sh["hs"][li][:15], "tags": sh["tags"][li], "segments": [], "shorts": [short_d]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in short_d["segments"]), len(",".join(d["tags"])),
                  len(d["hashtags"]))

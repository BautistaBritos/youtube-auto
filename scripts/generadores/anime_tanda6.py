"""Anime Oculto / Anime Uncovered — tanda 6: «Versus imposibles» #11-#13 (datos del canon):
- #11 Naruto vs Sasuke: en la primera pelea del Valle del Fin gana Sasuke y se va de la aldea; en la pelea final del manga
  (caps. 698-699) los dos pierden un brazo (Naruto el derecho, Sasuke el izquierdo) y Sasuke admite la derrota.
- #12 Roger vs Barbablanca: recompensas reveladas en el cap. 957: Roger 5.564.800.000 berries, Barbablanca 5.046.000.000. Después de
  la muerte de Roger a Barbablanca le decían «el hombre más fuerte del mundo». Barbablanca decía que su tesoro era su familia.
- #13 Goku vs Vegeta: en la saga Saiyajin gana Goku con ayuda y Vegeta escapa; en la saga de Buu, Majin Vegeta lo noquea por la espalda
  para pelear solo contra Buu. Durante la pelea contra Kid Buu, Vegeta admite: «Kakarotto, tú eres el número uno».
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anime_tanda2 import C, S, ROOT, build, SSJ  # noqa: E402
from anime_tanda3 import TAGS_A  # noqa: E402

NA_C, SA_C, RO_C, BB_C, GK_C, VE_C = "#F07A1A", "#6A3FC8", "#C62828", "#F4F4F4", "#F2C230", "#2F73E0"
SERIE = ({"name": "Versus imposibles del anime"}, {"name": "Impossible Anime Versus"})
CTA_MID = ("Si te gustan los versus, dale like y suscribite, que se pone mejor.", "If you like versus battles, hit like and subscribe, it gets better.")
CTA_END = ("¿Estás de acuerdo? Dale like, suscribite y comentá qué versus querés ver.", "Do you agree? Hit like, subscribe and comment which versus you want next.")

NARUTO_SASUKE = [
 S("Naruto y Sasuke pelearon dos veces en el mismo lugar. ¿Quién ganó de verdad?",
   "Naruto and Sasuke fought twice in the same place. Who really won?",
   bg="forest:sunset", chars=[C("naruto", x=0.28, pose="fight", face="angry", aura=NA_C), C("sasuke", x=0.74, pose="fight", face="flat", aura=SA_C)],
   big=("¿QUIÉN GANÓ?", "WHO WON?"), fx=["flash", "shake"], shot="full"),
 S("Ronda uno, la primera pelea en el Valle del Fin. Gana Sasuke: deja a Naruto tirado bajo la lluvia y se va de la aldea.",
   "Round one, the first fight at the Valley of the End. Sasuke wins: he leaves Naruto lying in the rain and walks out of the village.",
   bg="forest:night", chars=[C("sasuke", pose="power", face="flat", aura=SA_C)], chip=("RONDA 1 · VALLE DEL FIN", "ROUND 1 · VALLEY OF THE END"), round=0,
   props=[{"i": "eye_red", "x": 0.66, "y": 0.32, "s": 1.4, "at": 0.3}], sfx_text=("¡CHIDORI!", "CHIDORI!"), sfx_at=0.45, result=SA_C, shot="medium"),
 S(*CTA_MID, bg="rays:gold", chars=[C("naruto", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda dos, años después, en el mismo valle. El Rasengan contra el Chidori. El choque es tan fuerte que los dos pierden un brazo.",
   "Round two, years later, in the same valley. Rasengan against Chidori. The clash is so strong that both of them lose an arm.",
   bg="dark:blue", chars=[C("naruto", x=0.3, pose="punch", face="angry", aura=NA_C), C("sasuke", x=0.72, pose="punch", face="angry", aura=SA_C)],
   chip=("RONDA 2 · PELEA FINAL", "ROUND 2 · FINAL FIGHT"), round=1, props=[{"i": "spiral", "x": 0.5, "y": 0.3, "s": 1.5, "at": 0.3}],
   fx=["impact"], sfx_text=("¡BOOM!", "BOOM!"), sfx_at=0.55, result="#9E9E9E", shot="full"),
 S("Ronda tres, la verdad. Tirados en el piso, Sasuke lo dice él mismo: perdió. Y vuelve a la aldea.",
   "Round three, the truth. Lying on the ground, Sasuke says it himself: he lost. And he goes back to the village.",
   bg="forest:day", chars=[C("sasuke", x=0.3, pose="idle", face="flat"), C("naruto", x=0.72, pose="laugh", face="grin")],
   chip=("RONDA 3 · LA VERDAD", "ROUND 3 · THE TRUTH"), round=2, big=("«PERDÍ»", "«I LOST»"), big_at=0.5, result=NA_C, shot="full"),
 S("Veredicto: uno a uno en peleas. Pero la última la ganó Naruto, y lo admitió el propio Sasuke.",
   "Verdict: one win each. But Naruto won the last one, and Sasuke admitted it himself.",
   bg="rays:orange", chars=[C("naruto", x=0.3, pose="cross", face="smirk", aura=NA_C), C("sasuke", x=0.73, pose="hips", face="flat")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA NARUTO", "NARUTO WINS"), big_at=0.1, big_size=112, result=NA_C, shot="full"),
 S(*CTA_END, bg="rays:orange", chars=[C("naruto", pose="hips", face="grin")], cta=True, shot="full"),
]

ROGER_BB = [
 S("Roger contra Barbablanca: las dos recompensas más altas de One Piece. ¿Quién era más fuerte?",
   "Roger against Whitebeard: the two highest bounties in One Piece. Who was stronger?",
   bg="sea:storm", chars=[C("roger", x=0.28, pose="fight", face="grin", aura=RO_C), C("barbablanca", x=0.74, pose="power", face="angry", aura=BB_C)],
   big=("¿QUIÉN ERA MÁS FUERTE?", "WHO WAS STRONGER?"), big_size=96, fx=["flash", "quake"], shot="full"),
 S("Ronda uno, recompensa. Roger valía más de cinco mil quinientos millones de berries. Barbablanca, poco más de cinco mil millones.",
   "Round one, bounty. Roger was worth over five and a half billion berries. Whitebeard, just over five billion.",
   bg="rays:gold", chars=[C("roger", pose="laugh", face="laugh", aura=RO_C)], chip=("RONDA 1 · RECOMPENSA", "ROUND 1 · BOUNTY"), round=0,
   props=[{"i": "coins", "x": 0.68, "y": 0.32, "s": 1.5, "at": 0.25}], big=("5.564.800.000", "5,564,800,000"), big_at=0.4, big_size=92,
   result=RO_C, shot="medium"),
 S(*CTA_MID, bg="rays:gold", chars=[C("luffy", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda dos, poder. Barbablanca tiene la fruta de los terremotos. Y cuando Roger murió, el mundo lo llamó el hombre más fuerte.",
   "Round two, power. Whitebeard has the Tremor Fruit. And when Roger died, the world called him the strongest man alive.",
   bg="battle:red", chars=[C("barbablanca", pose="punch", face="angry", aura=BB_C)], chip=("RONDA 2 · PODER", "ROUND 2 · POWER"), round=1,
   props=[{"i": "fruit_quake", "x": 0.68, "y": 0.32, "s": 1.5, "at": 0.25}], fx=["quake"], sfx_text=("¡CRAC!", "CRACK!"), sfx_at=0.55,
   result=BB_C, shot="medium"),
 S("Ronda tres, ambición. Roger llegó al final del mar y encontró el tesoro. Barbablanca nunca lo quiso: decía que su tesoro era su familia.",
   "Round three, ambition. Roger reached the end of the sea and found the treasure. Whitebeard never wanted it: he said his family was his treasure.",
   bg="sea:sunset", chars=[C("roger", x=0.3, pose="point", face="grin"), C("barbablanca", x=0.73, pose="cross", face="smile")],
   chip=("RONDA 3 · AMBICIÓN", "ROUND 3 · AMBITION"), round=2, props=[{"i": "crown", "x": 0.5, "y": 0.3, "s": 1.3, "at": 0.3}], result=RO_C, shot="full"),
 S("Veredicto: por recompensa y por llegar al final, gana Roger. Pero por muy poquito.",
   "Verdict: by bounty and by reaching the end, Roger wins. But only just.",
   bg="rays:red", chars=[C("roger", x=0.3, pose="cross", face="grin", aura=RO_C), C("barbablanca", x=0.73, pose="laugh", face="laugh")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA ROGER", "ROGER WINS"), big_at=0.1, big_size=120, result=RO_C, shot="full"),
 S(*CTA_END, bg="rays:orange", chars=[C("luffy", pose="hips", face="grin")], cta=True, shot="full"),
]

GOKU_VEGETA = [
 S("¿Cuántas veces le ganó Vegeta a Goku? La respuesta te va a sorprender.",
   "How many times did Vegeta actually beat Goku? The answer will surprise you.",
   bg="rays:blue", chars=[C("vegeta", x=0.28, pose="cross", face="angry", aura=VE_C), C("goku", x=0.74, pose="fight", face="smirk", aura=GK_C)],
   big=("¿CUÁNTAS VECES?", "HOW MANY TIMES?"), fx=["flash", "shake"], shot="full"),
 S("Ronda uno, la saga Saiyajin. Goku le gana, con ayuda de sus amigos, y Vegeta se escapa en su nave.",
   "Round one, the Saiyan saga. Goku beats him, with help from his friends, and Vegeta escapes in his pod.",
   bg="battle:red", chars=[C("goku", pose="punch", face="angry", aura=GK_C)], chip=("RONDA 1 · SAIYAJIN", "ROUND 1 · SAIYAN SAGA"), round=0,
   props=[{"i": "fist", "x": 0.68, "y": 0.32, "s": 1.4, "at": 0.3}], sfx_text=("¡PUM!", "POW!"), sfx_at=0.45, result=GK_C, shot="medium"),
 S(*CTA_MID, bg="rays:gold", chars=[C("goku", pose="cheer", face="grin")], cta=True, shot="full"),
 S("Ronda dos, la saga de Buu. Vegeta por fin lo noquea... pero de un golpe por la espalda, para pelear solo contra Buu.",
   "Round two, the Buu saga. Vegeta finally knocks him out... but with a hit from behind, so he can fight Buu alone.",
   bg="dark:purple", chars=[C("vegeta", x=0.4, pose="punch", face="angry", aura="#F2C230", over=SSJ), C("goku", x=0.76, pose="scared", face="o")],
   chip=("RONDA 2 · BUU", "ROUND 2 · BUU SAGA"), round=1, fx=["impact"], sfx_text=("¡ZAS!", "WHACK!"), sfx_at=0.6, result=VE_C, shot="full"),
 S("Ronda tres, la confesión. Mirando pelear a Goku contra Buu, Vegeta lo admite: Kakarotto, tú eres el número uno.",
   "Round three, the confession. Watching Goku fight Buu, Vegeta admits it: Kakarot, you are number one.",
   bg="dark:blue", chars=[C("vegeta", pose="idle", face="flat")], chip=("RONDA 3 · CONFESIÓN", "ROUND 3 · CONFESSION"), round=2,
   big=("«TÚ ERES EL N.º 1»", "«YOU ARE NUMBER ONE»"), big_at=0.55, big_size=90, result=GK_C, shot="medium"),
 S("Veredicto: Vegeta le ganó una sola vez, y fue con trampa. Pero nunca dejó de intentarlo.",
   "Verdict: Vegeta beat him only once, and it was a cheap shot. But he never stopped trying.",
   bg="rays:gold", chars=[C("goku", x=0.3, pose="cross", face="smirk", aura=GK_C, over=SSJ), C("vegeta", x=0.73, pose="cross", face="angry")],
   chip=("VEREDICTO", "VERDICT"), round=3, big=("GANA GOKU", "GOKU WINS"), big_at=0.1, big_size=120, result=GK_C, shot="full"),
 S(*CTA_END, bg="rays:orange", chars=[C("goku", pose="hips", face="grin")], cta=True, shot="full"),
]

SHORTS = [
 dict(id="2026-12-25-g-naruto-sasuke", n=11, segs=NARUTO_SASUKE,
      title=("Naruto vs Sasuke: ¿quién ganó de verdad en el Valle del Fin?", "Naruto vs Sasuke: Who Really Won at the Valley of the End?"),
      hook=("¿QUIÉN GANÓ?", "WHO WON?"),
      sdesc=("Pelearon dos veces en el Valle del Fin: la primera la ganó Sasuke; en la última los dos perdieron un brazo y Sasuke admitió la derrota.",
             "They fought twice at the Valley of the End: Sasuke won the first; in the last one both lost an arm and Sasuke admitted defeat."),
      q=("¿Naruto o Sasuke?", "Naruto or Sasuke?"), loop=("Por eso la pregunta sigue siendo:", "That's why the question is still:"),
      bar={"icons": ["eye_red", "spiral", "star", "?"], "from": 1},
      hs=(["#naruto", "#sasuke", "#versus", "#valledelfin", "#boruto", "#narutoshippuden", "#quienganaria", "#anime", "#animeoculto", "#shorts"],
          ["#naruto", "#sasuke", "#versus", "#valleyoftheend", "#boruto", "#narutoshippuden", "#whowouldwin", "#anime", "#animeuncovered", "#shorts"]),
      tags=(["naruto vs sasuke", "quien gano naruto o sasuke", "valle del fin", "pelea final naruto sasuke", "rasengan vs chidori", "naruto shippuden",
             "versus anime", "quien ganaria"] + TAGS_A[0],
            ["naruto vs sasuke", "who won naruto or sasuke", "valley of the end", "naruto vs sasuke final fight", "rasengan vs chidori", "naruto shippuden",
             "anime versus", "who would win"] + TAGS_A[1])),
 dict(id="2026-12-26-e-roger-barbablanca", n=12, segs=ROGER_BB,
      title=("Roger vs Barbablanca: ¿quién era de verdad el más fuerte?", "Roger vs Whitebeard: Who Was Really the Strongest Pirate?"),
      hook=("¿QUIÉN ERA MÁS FUERTE?", "WHO WAS STRONGER?"),
      sdesc=("Las dos recompensas más altas de One Piece: Roger 5.564.800.000 berries y Barbablanca 5.046.000.000 (cap. 957). Recompensa, poder y ambición.",
             "One Piece's two highest bounties: Roger 5,564,800,000 berries and Whitebeard 5,046,000,000 (ch. 957). Bounty, power and ambition."),
      q=("¿Roger o Barbablanca?", "Roger or Whitebeard?"), loop=("Así que la gran duda sigue siendo:", "So the big question remains:"),
      bar={"icons": ["coins", "fruit_quake", "crown", "?"], "from": 1},
      hs=(["#roger", "#barbablanca", "#versus", "#onepiece", "#reydelospiratas", "#luffy", "#quienganaria", "#anime", "#animeoculto", "#shorts"],
          ["#roger", "#whitebeard", "#versus", "#onepiece", "#pirateking", "#luffy", "#whowouldwin", "#anime", "#animeuncovered", "#shorts"]),
      tags=(["roger vs barbablanca", "quien era mas fuerte roger o barbablanca", "recompensa de roger", "gol d roger", "barbablanca", "one piece 957",
             "versus anime", "quien ganaria"] + TAGS_A[0],
            ["roger vs whitebeard", "who was stronger roger or whitebeard", "roger bounty", "gol d roger", "whitebeard", "one piece chapter 957",
             "anime versus", "who would win"] + TAGS_A[1])),
 dict(id="2026-12-27-a-goku-vegeta", n=13, segs=GOKU_VEGETA,
      title=("Goku vs Vegeta: ¿cuántas veces le ganó Vegeta de verdad?", "Goku vs Vegeta: How Many Times Did Vegeta Actually Win?"),
      hook=("¿CUÁNTAS VECES?", "HOW MANY TIMES?"),
      sdesc=("Saga Saiyajin, saga de Buu y la confesión de Vegeta: «Kakarotto, tú eres el número uno». ¿Cuántas veces le ganó de verdad?",
             "Saiyan saga, Buu saga and Vegeta's confession: «Kakarot, you are number one». How many times did he really win?"),
      q=("¿Goku o Vegeta?", "Goku or Vegeta?"), loop=("Y la pregunta que todos se hacen es:", "And the question everyone asks is:"),
      bar={"icons": ["fist", "star", "crown", "?"], "from": 1},
      hs=(["#goku", "#vegeta", "#versus", "#dragonball", "#dragonballz", "#majinvegeta", "#quienganaria", "#anime", "#animeoculto", "#shorts"],
          ["#goku", "#vegeta", "#versus", "#dragonball", "#dragonballz", "#majinvegeta", "#whowouldwin", "#anime", "#animeuncovered", "#shorts"]),
      tags=(["goku vs vegeta", "cuantas veces vegeta le gano a goku", "majin vegeta", "kakarotto eres el numero uno", "dragon ball z",
             "saga de buu", "versus anime", "quien ganaria"] + TAGS_A[0],
            ["goku vs vegeta", "how many times did vegeta beat goku", "majin vegeta", "kakarot you are number one", "dragon ball z",
             "buu saga", "anime versus", "who would win"] + TAGS_A[1])),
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

"""Anime Oculto / Anime Uncovered — primer video LARGO (16:9, motor de muñecos): recopilación de los versus con capítulos.
Reutiliza los bloques de los Shorts (sin los llamados a suscribirse de cada uno) y suma presentación, capítulos y cierre."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import anime_versus1 as V1  # noqa: E402
import anime_tanda2 as T2  # noqa: E402
from anime_tanda2 import C, S, G5, SSJ, build  # noqa: E402

ROOT = Path(__file__).resolve().parents[1] / "pruebas"
DROP = ("round", "result")


def chapter(segs):
    out = []
    for es, en, k in segs:
        if k.get("cta"):
            continue
        out.append((es, en, {kk: v for kk, v in k.items() if kk not in DROP}))
    return out


def cap(n, es, en, chars, bg):
    return S(f"Versus número {n}. {es}", f"Versus number {n}. {en}", bg=bg, chars=chars,
             chip=(f"VERSUS {n}", f"VERSUS {n}"), big=(es.upper().rstrip("."), en.upper().rstrip(".")), big_at=0.25,
             big_size=96, fx=["flash"], shot="full")


SEGS = (
 [S("Barbablanca, Ace, Barbanegra, Luffy y Goku. Cuatro peleas que los fans discuten hace años. Hoy las resolvemos.",
    "Whitebeard, Ace, Blackbeard, Luffy and Goku. Four fights fans have argued about for years. Today we settle them.",
    bg="rays:red", chars=[C("barbablanca", x=0.2, pose="cross", face="angry"), C("ace", x=0.4, pose="fight", face="smirk"),
                          C("luffy", x=0.6, pose="cheer", face="grin", over=G5), C("goku", x=0.8, pose="fight", face="smirk", over=SSJ)],
    big=("¿QUIÉN GANA?", "WHO WINS?"), fx=["flash", "shake"], shot="full"),
  S("Quedate hasta el final, porque el último es el más polémico de todos.",
    "Stay until the end, because the last one is the most controversial of all.",
    bg="rays:purple", chars=[C("barbanegra", pose="laugh", face="laugh")], shot="full"),
  cap(1, "Barbablanca contra Barbanegra.", "Whitebeard against Blackbeard.",
      [C("barbablanca", x=0.32, pose="cross", face="angry"), C("barbanegra", x=0.7, pose="laugh", face="gaps")], "rays:blue")]
 + chapter(V1.SEGS)[1:]
 + [S("Si te están gustando, dale like y suscribite: subimos versus nuevos todas las semanas.",
      "If you're enjoying this, hit like and subscribe: we post new versus battles every week.",
      bg="rays:gold", chars=[C("luffy", pose="cheer", face="grin")], cta=True, shot="full"),
    cap(2, "Ace contra Barbanegra.", "Ace against Blackbeard.",
        [C("ace", x=0.32, pose="fight", face="angry"), C("barbanegra", x=0.7, pose="laugh", face="gaps")], "rays:orange")]
 + chapter(T2.ACE_BB)
 + [cap(3, "¿Y si Ace no moría?", "What if Ace had lived?",
        [C("ace", x=0.32, pose="cheer", face="grin"), C("luffy", x=0.7, pose="cheer", face="grin")], "rays:green")]
 + chapter(T2.ACE_VIVE)[1:]
 + [cap(4, "Luffy en Gear 5 contra Goku.", "Gear 5 Luffy against Goku.",
        [C("luffy", x=0.32, pose="laugh", face="laugh", over=G5), C("goku", x=0.7, pose="fight", face="smirk", over=SSJ)], "rays:red")]
 + chapter(T2.LUFFY_GOKU)[1:]
 + [S("¿Cuál de los cuatro veredictos te pareció más injusto? Dale like, suscribite y comentá qué versus querés ver en el próximo video.",
      "Which of the four verdicts felt the most unfair? Hit like, subscribe and comment which versus you want in the next video.",
      bg="rays:orange", chars=[C("luffy", pose="hips", face="grin")], cta=True, shot="full")]
)

D = dict(
    id="2026-12-21-l-versus-anime-1",
    title=("Barbablanca, Ace, Luffy y Goku: 4 versus que nadie resolvió", "Whitebeard, Ace, Luffy and Goku: 4 Fights Fans Still Argue About"),
    hook=("¿QUIÉN GANA?", "WHO WINS?"),
    desc=("Cuatro versus de One Piece y Dragon Ball, con datos del canon: Barbablanca en su prime contra Barbanegra, Ace contra Barbanegra, "
          "qué pasaba si Ace no moría en Marineford y Luffy en Gear 5 contra Goku.\n\n0:00 Presentación\nVersus 1: Barbablanca vs Barbanegra\n"
          "Versus 2: Ace vs Barbanegra\nVersus 3: ¿Y si Ace vivía?\nVersus 4: Luffy Gear 5 vs Goku",
          "Four One Piece and Dragon Ball versus battles, using canon facts: prime Whitebeard against Blackbeard, Ace against Blackbeard, "
          "what if Ace survived Marineford, and Gear 5 Luffy against Goku.\n\n0:00 Intro\nVersus 1: Whitebeard vs Blackbeard\n"
          "Versus 2: Ace vs Blackbeard\nVersus 3: What if Ace lived?\nVersus 4: Gear 5 Luffy vs Goku"),
    q=("¿Cuál de los cuatro veredictos te pareció más injusto?", "Which of the four verdicts felt the most unfair?"),
    hs=(["#onepiece", "#dragonball", "#goku", "#luffy", "#gear5", "#barbablanca", "#barbanegra", "#ace", "#versus", "#anime",
         "#animeoculto", "#teoriasonepiece", "#animeespañol", "#marineford"],
        ["#onepiece", "#dragonball", "#goku", "#luffy", "#gear5", "#whitebeard", "#blackbeard", "#ace", "#versus", "#anime",
         "#animeuncovered", "#onepiecetheory", "#animetheory", "#marineford"]),
    tags=(["one piece", "versus anime", "quien gana", "barbablanca vs barbanegra", "ace vs barbanegra", "luffy vs goku", "gear 5 vs goku",
           "que pasaria si ace no moria", "teorias de one piece", "marineford", "dragon ball", "anime oculto", "curiosidades de anime",
           "one piece español", "anime en español", "barbablanca en su prime", "muerte de ace", "nika", "ultra instinto"],
          ["one piece", "anime versus", "who would win", "whitebeard vs blackbeard", "ace vs blackbeard", "luffy vs goku", "gear 5 vs goku",
           "what if ace survived", "one piece theories", "marineford", "dragon ball", "anime uncovered", "anime facts",
           "one piece explained", "anime explained", "prime whitebeard", "ace death", "nika", "ultra instinct"]),
)

if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    for li, lang in enumerate(("es", "en")):
        ch = "anime-" + lang
        d = {"id": D["id"], "channel": ch, "engine": "muneco", "title": D["title"][li], "hook": D["hook"][li],
             "thumbnail_text": D["hook"][li], "music": "hyperfun", "comment_q": D["q"][li], "description": D["desc"][li],
             "hashtags": D["hs"][li], "tags": D["tags"][li], "segments": build(SEGS, li), "shorts": []}
        fn = ROOT / f"{ch}-{D['id']}.json"
        fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, len(D["title"][li]), len(d["segments"]), sum(len(s["text"].split()) for s in d["segments"]), len(",".join(d["tags"])))

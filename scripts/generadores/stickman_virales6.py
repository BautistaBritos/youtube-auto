"""Stickman, mitos: Napoleón no era bajito, María Antonieta y los pasteles, los ninjas no iban de negro
(guias/temas-pendientes.md S14, S15, S19)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from medieval import S, X, build, short, ROOT  # noqa: E402
from stickman_virales import HASH, BASE  # noqa: E402
from stickman_virales5 import EXTRA as EX5  # noqa: E402

CAMP = "Napoleonic army camp in 1805, tents, cannons, French flags, sunny morning, green hills"
LONDON = "cartoonist's desk in London in 1803 with ink, quills and satirical drawings, candle light"
RULER = "old wooden measuring ruler and two antique rulers of different lengths on a table, close up, warm light"
VERS = "Palace of Versailles hall of mirrors, golden chandeliers, 1780s, bright"
BOOK = "18th century writing desk with an open old book, quill and candle, warm light"
PARIS = "angry crowd on a Paris street in 1789, revolution, French flags, smoke, daytime"
CASTLE = "Japanese castle in the 1500s, cherry blossoms, wooden walls, sunny day"
KABUKI = "traditional Japanese kabuki theater stage, wooden stage, painted backdrop, lanterns"
VILLAGE = "Japanese village street in the 1500s, farmers and merchants, wooden houses, daytime"

NAP = {"band": "none", "cloth": "#1A3A7A", "look": {"hair": "#2B1B12", "hairstyle": "short"}}
INGLES = "#B71C1C"
MAR = {"band": "none", "cloth": "#F48FB1", "look": {"hair": "#ECEFF1", "hairstyle": "bun"}}
NINJA = {"band": "none", "cloth": "#1B1B1B"}
NINJA_REAL = {"band": "none", "cloth": "#6D4C41"}

NAPO = [
 S("Napoleón no era bajito. Y el mito lo inventaron sus enemigos.",
   "Napoleon wasn't short. And his enemies made that myth up.",
   CAMP, ("NO ERA BAJITO", "HE WASN'T SHORT"), do="flex", face="smug", pk=NAP, cam="zoom_in", fx=["flash"]),
 S("Cuando murió, anotaron que medía cinco pies y dos pulgadas. Pero eran pulgadas francesas, más largas que las inglesas.",
   "When he died, he was recorded at five feet two. But those were French inches, longer than English ones.",
   RULER, ("PULGADAS FRANCESAS", "FRENCH INCHES"), do="think", face="normal", pk=NAP, scene="roman"),
 S("En realidad medía alrededor de un metro sesenta y ocho. Normal, o hasta un poco más alto que el francés promedio de su época.",
   "In reality he was around five foot seven. Average, or even a bit taller than the typical Frenchman of his time.",
   CAMP, ("≈ 1,68 m", "≈ 5 FT 7"), do="cheer", face="happy", pk=NAP, fx=["shake"]),
 S("¿Y el mito? Un caricaturista inglés, James Gillray, lo dibujaba enano y berrinchudo. Y le quedó para siempre. ¿Qué otro mito querés que desmintamos? Comentalo.",
   "And the myth? An English cartoonist, James Gillray, drew him as a tiny, tantrum-throwing man. And it stuck forever. What other myth should we bust? Tell me.",
   LONDON, ("PROPAGANDA INGLESA", "BRITISH PROPAGANDA"), scene="roman",
   actors=[X("gillray", INGLES, look={"hair": "#5D4037"}, x=0.3, do="point", face="smug"), X("napoleon", NAP["cloth"], x=0.7, do="facepalm", face="angry", facing="left", look=NAP["look"])]),
]
MARIA = [
 S("María Antonieta nunca dijo «que coman pasteles».",
   "Marie Antoinette never said «let them eat cake».",
   VERS, ("NUNCA LO DIJO", "SHE NEVER SAID IT"), do="shrug", face="smug", pk=MAR, scene="roman", cam="zoom_in", fx=["flash"]),
 S("La frase aparece en un libro de Rousseau, atribuida a «una gran princesa» sin nombre. Cuando lo escribió, María Antonieta era una nena en Austria.",
   "The line appears in a book by Rousseau, credited to «a great princess» with no name. When he wrote it, Marie Antoinette was a little girl in Austria.",
   BOOK, ("ERA UNA NENA", "SHE WAS A KID"), do="think", face="normal", pk=MAR, scene="roman"),
 S("Y ni siquiera decía pasteles: decía brioche, un pan dulce. Se la atribuyeron a ella recién en mil ochocientos cuarenta y tres.",
   "And it didn't even say cake: it said brioche, a sweet bread. It was pinned on her only in 1843.",
   BOOK, ("¡ERA BRIOCHE!", "IT WAS BRIOCHE!"), do="eat", face="happy", pk=MAR, scene="roman", fx=["shake"]),
 S("La propaganda de la revolución hizo el resto. ¿Qué otra frase famosa creés que es falsa? Comentalo.",
   "Revolutionary propaganda did the rest. What other famous quote do you think is fake? Tell me.",
   PARIS, ("PROPAGANDA", "PROPAGANDA"), do="scared", face="shock", pk=MAR, scene="roman"),
]
NIN = [
 S("Los ninjas no se vestían de negro. Eso salió del teatro.",
   "Ninjas didn't wear black. That came from the theater.",
   CASTLE, ("NO IBAN DE NEGRO", "THEY DIDN'T WEAR BLACK"), do="crouch", face="smug", pk=NINJA, scene="roman", cam="zoom_in", fx=["flash"]),
 S("En el teatro kabuki, los ayudantes de escena se visten de negro para que el público haga de cuenta que no están.",
   "In kabuki theater, stagehands dress in black so the audience pretends they aren't there.",
   KABUKI, ("TEATRO KABUKI", "KABUKI THEATER"), do="hold", face="normal", pk=NINJA, scene="roman"),
 S("Según los historiadores, cuando en las obras un ayudante de negro sacaba un cuchillo, el público pensaba: ¡un ninja! Y la imagen quedó.",
   "According to historians, when a black-clad stagehand pulled a knife in a play, the audience thought: a ninja! And the image stuck.",
   KABUKI, ("¡UN NINJA!", "A NINJA!"), do="jump", face="shock", pk=NINJA, scene="roman", fx=["shake"]),
 S("Los ninjas de verdad usaban marrón o azul oscuro, y casi siempre se disfrazaban de gente común para pasar desapercibidos. ¿Ninja o samurái? Comentalo.",
   "Real ninjas wore brown or dark blue, and usually dressed as ordinary people to blend in. Ninja or samurai? Tell me.",
   VILLAGE, ("DISFRAZADOS DE GENTE COMÚN", "DRESSED AS ORDINARY PEOPLE"), do="walk", face="smug", pk=NINJA_REAL, scene="roman"),
]

END_MITO = ("¿Lo sabías? Dale like, suscribite y comentá qué mito querés que desmintamos en el próximo video.",
            "Did you know? Hit like, subscribe and comment which myth we should bust next.")


def mshort(items, mid):
    segs = short(items, mid)
    segs[-1] = (*END_MITO, segs[-1][2])
    return segs


SHORTS = [
 dict(id="2026-12-20-n-napoleon-bajito", title=("Napoleón no era bajito: el mito lo inventaron los ingleses", "Napoleon Wasn't Short: The British Made That Up"),
      hook=("NO ERA BAJITO", "HE WASN'T SHORT"),
      sdesc=("Napoleón medía alrededor de 1,68 m: las «5 pies 2 pulgadas» eran medidas francesas. El mito vino de las caricaturas inglesas de Gillray.",
             "Napoleon was around 5 ft 7: his «5 ft 2» was in French units. The myth came from James Gillray's British cartoons."),
      q=("¿Qué otro mito de la historia querés que desmintamos?", "What other history myth should we bust?"), music="investigations",
      segs=mshort(NAPO, 1), cloth=NAP["cloth"], look=NAP["look"],
      tags=(["napoleon no era bajito", "altura de napoleon", "mitos de la historia", "napoleon bonaparte", "complejo de napoleon", "james gillray"],
            ["napoleon wasnt short", "napoleon height", "history myths", "napoleon bonaparte", "napoleon complex", "james gillray"])),
 dict(id="2026-12-20-o-maria-antonieta", title=("María Antonieta nunca dijo «que coman pasteles»", "Marie Antoinette Never Said 'Let Them Eat Cake'"),
      hook=("NUNCA LO DIJO", "SHE NEVER SAID IT"),
      sdesc=("La frase sale de las Confesiones de Rousseau, atribuida a «una gran princesa» cuando María Antonieta era una nena. Y decía brioche.",
             "The line comes from Rousseau's Confessions, credited to «a great princess» when Marie Antoinette was a child. And it said brioche."),
      q=("¿Qué frase famosa creés que es falsa?", "What famous quote do you think is fake?"), music="life-of-riley",
      segs=mshort(MARIA, 1), cloth=MAR["cloth"], look=MAR["look"],
      tags=(["maria antonieta", "que coman pasteles", "frases falsas de la historia", "revolucion francesa", "mitos de la historia", "rousseau"],
            ["marie antoinette", "let them eat cake", "fake history quotes", "french revolution", "history myths", "rousseau"])),
 dict(id="2026-12-21-m-ninjas-negro", title=("Los ninjas no se vestían de negro: eso salió del teatro", "Ninjas Didn't Wear Black: That Came From Theater"),
      hook=("NO IBAN DE NEGRO", "THEY DIDN'T WEAR BLACK"),
      sdesc=("El ninja de negro viene de los ayudantes del teatro kabuki. Los ninjas reales usaban marrón o azul oscuro y se disfrazaban de gente común.",
             "The black ninja comes from kabuki stagehands. Real ninjas wore brown or dark blue and dressed as ordinary people."),
      q=("¿Ninja o samurái?", "Ninja or samurai?"), music="investigations", segs=mshort(NIN, 1), cloth=NINJA["cloth"],
      tags=(["ninjas", "los ninjas no iban de negro", "japon feudal", "kabuki", "mitos de la historia", "ninja o samurai"],
            ["ninjas", "ninjas didnt wear black", "feudal japan", "kabuki", "history myths", "ninja or samurai"])),
]

EXTRA = {"es": EX5["es"] + ["mitos que todos creen", "mentiras de la historia"],
         "en": EX5["en"] + ["myths everyone believes", "history lies"]}

if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "stickman-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li],
                 "description": sh["sdesc"][li], "hashtags": HASH[lang], "tags": sh["tags"][li] + BASE[lang] + EXTRA[lang], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "music": sh["music"], "segments": build(sh["segs"], li)}]}
            segs = d["shorts"][0]["segments"]
            for i, sg in enumerate(segs):  # el llamado a suscribirse, en el mismo escenario y con la misma ropa
                if sg.get("cta") and i:
                    sg["scene"] = segs[i - 1]["scene"]
                    for a in sg["actors"]:
                        a["cloth"], a["band"] = sh["cloth"], "none"
                        if sh.get("look"):
                            a["look"] = sh["look"]
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in segs), len(",".join(d["tags"])))

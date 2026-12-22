"""Fútbol — temas muy famosos (con gancho + loop):
- Neymar: el PSG pagó su cláusula de 222 millones de euros al Barça (agosto 2017), el pase más caro de la historia, más del doble
  del récord anterior (Pogba). El Barça usó la plata en Dembélé y Coutinho.
- Ronaldinho: 19/11/2005, Real Madrid 0-3 Barcelona en el Bernabéu; hizo dos goles y la hinchada del Madrid lo ovacionó de pie.
  Antes solo Maradona (1983) había sido aplaudido así con la camiseta del Barça.
- Roberto Carlos: tiro libre contra Francia en Lyon (Torneo de Francia, 3/6/1997), a unos 35 m; un alcanzapelotas se agachó;
  entró pegando en el palo; Barthez no se movió. En 2010 físicos franceses publicaron por qué la curva se cierra en espiral.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, S, build  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
from futbol_tendencia2 import short, BASE  # noqa: E402
from futbol_tendencia3 import EXTRA  # noqa: E402

M.LOOKS.update({"rcarlos": {"hair": "#1B1B1B", "hairstyle": "bald"}, "casillas": {"hair": "#3E2723"},
                "barthez": {"hair": "#5D4037", "hairstyle": "bald"}})

CAMPNOU = "Camp Nou stadium in Barcelona at night, packed crowd in blue and red, bright floodlights, green pitch"
PARIS = "Parc des Princes stadium in Paris at night, crowd in navy blue, Eiffel tower lights in the distance, green pitch"
BERNABEU = "Santiago Bernabeu stadium in Madrid at night in 2005, packed white crowd standing and applauding, floodlights, green pitch"
LYON = "French football stadium in Lyon in 1997, sunny evening, crowd, green pitch with a defensive wall of players"

NEY = lambda t="bar", n="11", x=0.5, do="stand", face="normal", **k: {**J(t, n, x, do, face, **k), "id": "neymar"}
DINHO = lambda x=0.5, do="stand", face="normal", **k: {**J("bar", "10", x, do, face, **k), "id": "ronaldinho"}
RC = lambda x=0.5, do="stand", face="normal", **k: {**J("bra", "6", x, do, face, **k), "id": "rcarlos"}

NEYMAR = [
 S("El Barça vendió a Neymar por doscientos veintidós millones... y nadie pagó más desde entonces.",
   "Barcelona sold Neymar for 222 million euros... and nobody has paid more since.",
   PARIS, [NEY("psg", "10", 0.5, "cheer", "happy")], ("222 MILLONES", "€222 MILLION"), cam="zoom_in", fx=["flash"], meter=100),
 S("Agosto de dos mil diecisiete. Neymar formaba con Messi y Suárez la MSN, el tridente más temido del mundo.",
   "August 2017. Neymar, Messi and Suárez were the MSN, the most feared front three in the world.",
   CAMPNOU, [{**J("bar", "10", 0.25, "cheer", "happy"), "id": "messi"}, NEY("bar", "11", 0.5, "cheer", "happy"),
             {**J("bar", "9", 0.75, "cheer", "happy"), "id": "suarez"}], ("LA MSN", "THE MSN")),
 S("Pero quería salir de la sombra de Messi. Y el PSG pagó su cláusula completa, de un saque.",
   "But he wanted out of Messi's shadow. And PSG paid his full release clause, in one go.",
   PARIS, [NEY("psg", "10", 0.4, "point", "smug"), {**J("bar", "10", 0.72, "facepalm", "shock", facing="left"), "id": "messi"}],
   ("CLÁUSULA PAGADA", "CLAUSE PAID"), fx=["shake"]),
 S("Fue el pase más caro de la historia: más del doble del récord anterior, el de Pogba.",
   "It was the most expensive transfer ever: more than double the previous record, Pogba's.",
   PARIS, [NEY("psg", "10", 0.5, "hold", "happy", prop="trophy")], ("EL DOBLE DEL RÉCORD", "DOUBLE THE RECORD")),
 S("Con esa plata el Barça compró a Dembélé y a Coutinho... y ninguno pudo reemplazarlo.",
   "With that money Barcelona bought Dembélé and Coutinho... and neither could replace him.",
   CAMPNOU, [J("bar", "11", 0.35, "shrug", "sad"), J("bar", "7", 0.68, "facepalm", "sad", facing="left")], ("DEMBÉLÉ + COUTINHO", "DEMBÉLÉ + COUTINHO")),
 S("Casi diez años después, sigue siendo el récord. ¿Fue mal negocio para el Barça o para el PSG? Comentalo.",
   "Almost ten years later, it's still the record. Was it a bad deal for Barça or for PSG? Tell me.",
   PARIS, [NEY("psg", "10", 0.5, "shrug", "smug")], ("¿QUIÉN PERDIÓ?", "WHO LOST?")),
]
DINHO_B = [
 S("El estadio del Real Madrid se paró a aplaudir a un jugador del Barcelona.",
   "Real Madrid's own stadium stood up to applaud a Barcelona player.",
   BERNABEU, [DINHO(0.5, "wave", "happy")], ("OVACIÓN", "STANDING OVATION"), cam="zoom_in", fx=["flash"], meter=100),
 S("Diecinueve de noviembre de dos mil cinco. Clásico en el Bernabéu. Ronaldinho agarra la pelota cerca de la mitad de la cancha.",
   "November 19, 2005. El Clásico at the Bernabéu. Ronaldinho picks up the ball near the halfway line.",
   BERNABEU, [DINHO(0.4, "run", "happy"), J("rma", "4", 0.72, "run", "angry", facing="left")], ("EL CLÁSICO", "EL CLÁSICO")),
 S("Deja atrás a Sergio Ramos, después a Helguera, y define ante Casillas. Golazo.",
   "He skips past Sergio Ramos, then Helguera, and finishes past Casillas. What a goal.",
   BERNABEU, [DINHO(0.35, "kick", "happy"), {**J("rma", "1", 0.72, "fall", "shock", facing="left"), "id": "casillas"}], ("¡GOLAZO!", "GOLAZO!"),
   fx=["shake"]),
 S("Veinte minutos después hizo otro casi igual. Y ahí pasó lo impensado: la hinchada del Madrid lo aplaudió de pie.",
   "Twenty minutes later he scored an almost identical one. Then the unthinkable: the Madrid fans gave him a standing ovation.",
   BERNABEU, [DINHO(0.5, "cheer", "happy")], ("APLAUSOS DEL RIVAL", "APPLAUSE FROM RIVALS")),
 S("Antes, solo Maradona había recibido algo así con la camiseta del Barça, en mil novecientos ochenta y tres.",
   "Before him, only Maradona had received that in a Barça shirt, back in 1983.",
   BERNABEU, [DINHO(0.35, "point", "happy"), {**J("bar", "10", 0.7, "wave", "happy", facing="left"), "id": "maradona"}], ("COMO MARADONA", "LIKE MARADONA")),
 S("Terminó tres a cero. ¿Quién fue más mago, Ronaldinho o Messi? Comentalo.",
   "It ended three-nil. Who was the bigger magician, Ronaldinho or Messi? Tell me.",
   BERNABEU, [DINHO(0.5, "shrug", "happy")], ("¿DINHO O MESSI?", "DINHO OR MESSI?")),
]
RCARLOS = [
 S("Este tiro libre se iba afuera... hasta que dobló en el aire.",
   "This free kick was going wide... until it bent in mid-air.",
   LYON, [RC(0.5, "kick", "angry")], ("¿CÓMO ENTRÓ?", "HOW DID IT GO IN?"), cam="zoom_in", fx=["flash"], meter=100),
 S("Junio de mil novecientos noventa y siete. Brasil contra Francia, en Lyon. Roberto Carlos acomoda la pelota a unos treinta y cinco metros.",
   "June 1997. Brazil against France, in Lyon. Roberto Carlos places the ball about thirty-five meters out.",
   LYON, [RC(0.35, "think", "smug"), J("fra", "4", 0.72, "stand", "shock", facing="left")], ("A 35 METROS", "35 METERS OUT")),
 S("Le pega con tanta fuerza y tanto efecto que la pelota sale muy abierta. Un alcanzapelotas al lado del arco hasta se agacha.",
   "He strikes it so hard, with so much spin, that the ball flies way wide. A ball boy next to the goal even ducks.",
   LYON, [RC(0.3, "kick", "angry"), {"id": "alcanza", "type": "stickman", "x": 0.75, "do": "scared", "face": "shock", "facing": "left"}],
   ("¡SE VA AFUERA!", "IT'S GOING WIDE!")),
 S("Pero en el último tramo dobla de golpe, pega en el palo y entra. Barthez, el arquero, ni se movió.",
   "But at the last moment it swerves, hits the post and goes in. Barthez, the goalkeeper, didn't even move.",
   LYON, [RC(0.35, "cheer", "happy"), {**J("fra", "16", 0.72, "facepalm", "shock", facing="left"), "id": "barthez"}], ("¡GOLAZO!", "GOLAZO!"),
   fx=["shake"]),
 S("En dos mil diez, unos físicos franceses lo explicaron: la pelota gira tan rápido que su curva se va cerrando como una espiral.",
   "In 2010, French physicists explained it: the ball spins so fast that its curve keeps tightening like a spiral.",
   LYON, [RC(0.5, "think", "happy", icon="idea")], ("EFECTO ESPIRAL", "THE SPIRAL EFFECT")),
 S("¿Es el mejor tiro libre de la historia? Comentalo.",
   "Is it the greatest free kick ever? Tell me.",
   LYON, [RC(0.5, "shrug", "smug")], ("¿EL MEJOR DE LA HISTORIA?", "THE GREATEST EVER?")),
]

T = lambda es, en: (es, en)
SHORTS = [
 dict(id="2026-12-23-b-neymar-222", title=T("Neymar costó 222 millones y nadie pagó más desde entonces", "Neymar Cost €222 Million and Nobody Has Paid More Since"),
      hook=T("222 MILLONES", "€222 MILLION"),
      sdesc=T("Agosto 2017: el PSG pagó la cláusula de Neymar al Barça. El pase más caro de la historia, más del doble del récord de Pogba.",
              "August 2017: PSG paid Neymar's release clause to Barcelona. The most expensive transfer ever, more than double Pogba's record."),
      q=T("¿Fue mal negocio para el Barça o para el PSG?", "Was it a bad deal for Barça or for PSG?"), loop=T("Y por eso", "And that's why"),
      music="funky-chunk", segs=short(NEYMAR, 2, NEY("psg", "10")),
      hs=(["#neymar", "#psg", "#barcelona", "#messi", "#fichajes", "#msn"],
          ["#neymar", "#psg", "#barcelona", "#messi", "#transfers", "#msn"]),
      tags=(["neymar 222 millones", "fichaje mas caro de la historia", "neymar psg", "neymar barcelona", "clausula de neymar", "msn messi suarez neymar",
             "dembele coutinho", "record de fichajes"],
            ["neymar 222 million", "most expensive transfer ever", "neymar psg", "neymar barcelona", "neymar release clause", "msn messi suarez neymar",
             "dembele coutinho", "world record transfer"])),
 dict(id="2026-12-23-c-ronaldinho-bernabeu", title=T("El Bernabéu aplaudió de pie a Ronaldinho: la historia completa", "The Bernabéu Gave Ronaldinho a Standing Ovation"),
      hook=T("OVACIÓN", "STANDING OVATION"),
      sdesc=T("19/11/2005: Real Madrid 0-3 Barcelona. Ronaldinho hizo dos golazos y la hinchada del Madrid lo aplaudió de pie, como a Maradona en 1983.",
              "Nov 19, 2005: Real Madrid 0-3 Barcelona. Ronaldinho scored twice and the Madrid fans applauded him on their feet, like Maradona in 1983."),
      q=T("¿Quién fue más mago, Ronaldinho o Messi?", "Who was the bigger magician, Ronaldinho or Messi?"), loop=T("Por eso, aquel día,", "That's why, that day,"),
      music="sneaky-snitch", segs=short(DINHO_B, 2, DINHO()),
      hs=(["#ronaldinho", "#barcelona", "#realmadrid", "#bernabeu", "#elclasico", "#maradona"],
          ["#ronaldinho", "#barcelona", "#realmadrid", "#bernabeu", "#elclasico", "#maradona"]),
      tags=(["ronaldinho bernabeu", "ronaldinho ovacion", "real madrid 0 3 barcelona", "clasico 2005", "aplausos del bernabeu", "ronaldinho golazo",
             "maradona bernabeu 1983", "mejor clasico de la historia"],
            ["ronaldinho bernabeu", "ronaldinho standing ovation", "real madrid 0 3 barcelona", "el clasico 2005", "bernabeu applause",
             "ronaldinho best goals", "maradona bernabeu 1983", "greatest clasico ever"])),
 dict(id="2026-12-24-b-roberto-carlos", title=T("El tiro libre de Roberto Carlos que la ciencia tuvo que explicar", "Roberto Carlos' Free Kick That Science Had to Explain"),
      hook=T("¿CÓMO ENTRÓ?", "HOW DID IT GO IN?"),
      sdesc=T("Brasil vs Francia, Lyon 1997: el tiro libre imposible de Roberto Carlos. En 2010, físicos franceses explicaron el efecto espiral.",
              "Brazil vs France, Lyon 1997: Roberto Carlos' impossible free kick. In 2010, French physicists explained the spiral effect."),
      q=T("¿Es el mejor tiro libre de la historia?", "Is it the greatest free kick ever?"), loop=T("Y todos se preguntaron:", "And everyone asked:"),
      music="funky-chunk", segs=short(RCARLOS, 2, RC()),
      hs=(["#robertocarlos", "#brasil", "#francia", "#tirolibre", "#golazo", "#ciencia"],
          ["#robertocarlos", "#brazil", "#france", "#freekick", "#golazo", "#science"]),
      tags=(["roberto carlos tiro libre", "tiro libre imposible", "roberto carlos francia 1997", "mejor tiro libre de la historia",
             "efecto magnus", "barthez", "gol con efecto", "fisica del futbol"],
            ["roberto carlos free kick", "impossible free kick", "roberto carlos vs france 1997", "greatest free kick ever", "magnus effect",
             "barthez", "banana kick", "physics of football"])),
]

if __name__ == "__main__":
    for li, lang in enumerate(("es", "en")):
        ch = "futbol-" + lang
        for sh in SHORTS:
            d = {"id": sh["id"], "channel": ch, "engine": "stickman", "title": sh["title"][li], "hook": sh["hook"][li],
                 "thumbnail_text": sh["hook"][li], "music": sh["music"], "comment_q": sh["q"][li], "description": sh["sdesc"][li],
                 "hashtags": sh["hs"][li] + BASE[lang][0], "tags": sh["tags"][li] + BASE[lang][1] + EXTRA[lang], "segments": [],
                 "shorts": [{"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li], "comment_q": sh["q"][li],
                             "loop": sh["loop"][li], "music": sh["music"], "segments": build(sh["segs"], li)}]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in d["shorts"][0]["segments"]), len(",".join(d["tags"])),
                  len(d["hashtags"]))

"""Video LARGO de misterios armado con los Shorts famosos que ya salieron (motor de imágenes).
10 capítulos: Ötzi, la foto del almuerzo en el rascacielos, Roanoke, D. B. Cooper, el Vuelo 19, Jack el Destripador,
Amelia Earhart, el robo de la Mona Lisa, la oreja de Van Gogh y Houdini. Saca los llamados a suscribirse de cada Short y el «¿...? Comentalo» final,
numera los capítulos y agrega presentación, llamado a mitad y cierre.
"""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from recopilar import ORD, clean_end  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "pruebas"
ID = "2026-12-25-a-10-misterios-famosos"
SRC = ["2026-12-21-h-otzi", "2026-12-20-p-almuerzo-rascacielos", "2026-12-21-d-roanoke", "2026-12-20-i-db-cooper", "2026-12-20-e-vuelo-19",
       "2026-12-23-f-jack-destripador", "2026-12-22-d-amelia-earhart", "2026-12-23-e-mona-lisa", "2026-12-23-d-van-gogh-oreja", "2026-12-22-c-houdini"]
L = {
 "es": dict(
   title="10 misterios famosos sin resolver (y el último es el peor)",
   hook="10 MISTERIOS",
   intro=("Un hombre asesinado hace cinco mil años, una colonia entera que desaparece, un secuestrador que salta de un avión y nunca "
          "aparece. Acá van diez misterios famosos que nadie pudo resolver del todo. Quedate hasta el final, que el último es el más raro."),
   mid="Si te están gustando estos misterios, dale like y suscribite: subimos casos así todos los días. Y ahora, el siguiente.",
   end=("Esos fueron diez misterios que todavía se discuten. ¿Cuál te pareció el más raro? Dale like, suscribite y comentá qué misterio "
        "querés que investiguemos en el próximo video."),
   q="¿Cuál de los diez te pareció el más raro?",
   desc=("Ötzi, Roanoke, D. B. Cooper, el Vuelo 19, Jack el Destripador, Amelia Earhart, el robo de la Mona Lisa, la oreja de Van Gogh, Houdini y la foto más famosa "
         "de Nueva York: diez misterios reales, con lo que se sabe y lo que no. Capítulos en la barra del video."),
   hs=["#misterios", "#historia", "#misteriossinresolver", "#jackeldestripador", "#ameliaearhart", "#monalisa", "#houdini", "#roanoke",
       "#dbcooper", "#triangulodelasbermudas", "#otzi", "#vangogh", "#casosreales", "#loqueoculto"],
   tags=["misterios sin resolver", "misterios de la historia", "jack el destripador", "amelia earhart", "robo de la mona lisa", "houdini",
         "colonia perdida de roanoke", "db cooper", "vuelo 19", "triangulo de las bermudas", "otzi el hombre de hielo",
         "almuerzo en el rascacielos", "casos reales", "misterios famosos", "historia oculta", "documental de misterios"],
   badge="10 CASOS REALES", t1="*10 MISTERIOS* / SIN RESOLVER", t2="EL ÚLTIMO / *ES EL PEOR*"),
 "en": dict(
   title="10 Famous Mysteries Nobody Solved (The Last One Is the Worst)",
   hook="10 MYSTERIES",
   intro=("A man murdered five thousand years ago, a whole colony that vanished, a hijacker who jumped from a plane and was never found. "
          "Here are ten famous mysteries nobody has fully solved. Stay until the end, because the last one is the strangest."),
   mid="If you're enjoying these mysteries, hit like and subscribe: we post cases like this every day. Now, the next one.",
   end=("Those were ten mysteries people still argue about. Which one was the strangest? Hit like, subscribe and comment which mystery "
        "you want us to dig into next."),
   q="Which of the ten was the strangest?",
   desc=("Ötzi, Roanoke, D. B. Cooper, Flight 19, Jack the Ripper, Amelia Earhart, the Mona Lisa theft, Van Gogh's ear, Houdini and New York's most famous "
         "photo: ten real mysteries, what we know and what we don't. Chapters in the video bar."),
   hs=["#mysteries", "#history", "#unsolvedmysteries", "#jacktheripper", "#ameliaearhart", "#monalisa", "#houdini", "#roanoke",
       "#dbcooper", "#bermudatriangle", "#otzi", "#vangogh", "#truestory", "#whathistoryhid"],
   tags=["unsolved mysteries", "history mysteries", "jack the ripper", "amelia earhart", "mona lisa theft", "houdini", "lost colony of roanoke",
         "db cooper", "flight 19", "bermuda triangle", "otzi the iceman", "lunch atop a skyscraper", "true stories", "famous mysteries",
         "hidden history", "mystery documentary", "van gogh ear", "creepy history facts", "mysteries that were never solved"],
   badge="10 TRUE CASES", t1="*10 MYSTERIES* / UNSOLVED", t2="LAST ONE / *IS THE WORST*"),
}

if __name__ == "__main__":
    for lang, R in L.items():
        ch = "misterios-" + lang
        chapters, n = [], 0
        for sid in SRC:
            f = ROOT / "done" / ch / f"{sid}.json"
            if not f.exists():
                print("   falta", f)
                continue
            d = json.loads(f.read_text(encoding="utf-8"))
            body = [copy.deepcopy(s) for s in d["shorts"][0]["segments"] if not s.get("cta") and not s.get("loop_bridge")]
            body[-1]["text"] = clean_end(body[-1]["text"], lang)
            body = [s for s in body if s["text"]]
            body[0]["text"] = f"{ORD[lang][n]}. {body[0]['text']}"
            chapters.append(body)
            n += 1
        intro = {"text": R["intro"], "visuals": [f"card:{R['hook']}|{R['badge']}", "wiki:Ötzi", "wiki:Jack the Ripper", "wiki:Amelia Earhart"]}
        segs = [intro]
        for i, c in enumerate(chapters):
            segs += c
            if i == len(chapters) // 2 - 1:
                segs.append({"text": R["mid"], "visuals": ["card:LIKE|+ SUSCRIBITE" if lang == "es" else "card:LIKE|+ SUBSCRIBE", "wiki:Mona Lisa"],
                             "cta": True})
        segs.append({"text": R["end"], "visuals": ["card:¿CUÁL ES EL PEOR?|Comentá" if lang == "es" else "card:WHICH ONE IS WORST?|Comment",
                                                   "wiki:Harry Houdini"], "cta": True})
        out = {"id": ID, "channel": ch, "title": R["title"], "description": R["desc"], "comment_q": R["q"],
               "tags": R["tags"], "hashtags": R["hs"], "thumbnail_text": R["hook"],
               "thumbnails": [{"bg": "wiki:Jack the Ripper", "inset": "wiki:Amelia Earhart", "text": R["t1"], "highlight": "#FFC107", "badge": R["badge"]},
                              {"bg": "wiki:Mona Lisa", "inset": "wiki:Harry Houdini", "text": R["t2"], "highlight": "#FF3B30", "badge": R["badge"]}],
               "segments": segs, "shorts": []}
        while len(",".join(out["tags"])) >= 480:
            out["tags"].pop()
        fn = OUT / f"{ch}-{ID}.json"
        fn.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, n, "capítulos,", len(segs), "bloques,", sum(len(s["text"].split()) for s in segs), "palabras,", len(R["title"]), "car.")

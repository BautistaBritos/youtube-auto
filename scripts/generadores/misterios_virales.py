"""Lo Que Ocultó la Historia / What History Hid: 3 Shorts virales (supervivientes imposibles y un caso resuelto). Datos reales."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from tutankamon import ROOT, mk, seg  # noqa: E402

END = ("Dale like, suscribite y pedime en los comentarios qué historia querés que cuente.",
       "Hit like, subscribe and tell me in the comments which story you want next.")
MID = ("Si te está gustando, dale like y suscribite, que lo mejor viene ahora.",
       "If you're enjoying this, hit like and subscribe, because the best part is coming.")

SHORTS = [
 dict(id="2026-12-18-e-dos-bombas",
      title=("Sobrevivió a las dos bombas atómicas (y vivió hasta los 93)", "He Survived Both Atomic Bombs (and Lived to 93)"),
      hook=("SOBREVIVIÓ A LAS DOS BOMBAS", "SURVIVED BOTH BOMBS"),
      desc=("Tsutomu Yamaguchi estaba en Hiroshima el 6 de agosto de 1945. Volvió a su casa... en Nagasaki. Historia real.",
            "Tsutomu Yamaguchi was in Hiroshima on August 6, 1945. Then he went home... to Nagasaki. True story."),
      q=("¿Suerte o la peor mala suerte de la historia?", "Luckiest or unluckiest man in history?"),
      tags=["hiroshima", "nagasaki", "tsutomu yamaguchi", "bomba atomica", "segunda guerra mundial", "sobreviviente", "historia real"],
      tags_en=["hiroshima", "nagasaki", "tsutomu yamaguchi", "atomic bomb", "world war 2", "survivor", "true story"],
      segs=[
       seg("Este hombre sobrevivió a las dos bombas atómicas. Primero Hiroshima. Y tres días después, Nagasaki.",
           "This man survived both atomic bombs. First Hiroshima. And three days later, Nagasaki.",
           ["card:2 BOMBAS|1 hombre|2 BOMBS|1 man", "wiki:Atomic bombing of Hiroshima", "nuclear explosion mushroom cloud"]),
       seg("Se llamaba Tsutomu Yamaguchi. El seis de agosto de 1945 estaba en Hiroshima por trabajo, a unos tres kilómetros de donde cayó la bomba. Se quemó la cara y los brazos, y quedó casi sordo.",
           "His name was Tsutomu Yamaguchi. On August sixth, 1945, he was in Hiroshima on business, about three kilometers from where the bomb fell. His face and arms were burned, and he was left almost deaf.",
           ["wiki:Hiroshima after the bomb", "old japanese city ruins", "card:6 DE AGOSTO|Hiroshima|AUGUST 6|Hiroshima"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "old japanese city ruins"], cta=True),
       seg("Al día siguiente, vendado, tomó un tren a su casa. ¿Su ciudad? Nagasaki. El nueve de agosto le estaba contando a su jefe lo de la bomba... cuando cayó la segunda.",
           "The next day, bandaged, he took a train home. His city? Nagasaki. On August ninth he was telling his boss about the bomb... when the second one hit.",
           ["old steam train japan", "card:9 DE AGOSTO|Nagasaki|AUGUST 9|Nagasaki", "wiki:Atomic bombing of Nagasaki"]),
       seg("Sobrevivió otra vez. Japón lo reconoció oficialmente como sobreviviente de las dos bombas, y murió en 2010, con noventa y tres años. ¿Suerte, o la peor mala suerte de la historia? Comentalo.",
           "He survived again. Japan officially recognized him as a survivor of both bombs, and he died in 2010, at ninety-three. Luck, or the worst bad luck in history? Tell me in the comments.",
           ["card:93 AÑOS|Sobrevivió a las dos|AGE 93|Survived both", "wiki:Nagasaki Peace Park", "sunrise light"]),
      ]),
 dict(id="2026-12-18-f-violet-jessop",
      title=("Sobrevivió al Titanic... y a sus dos barcos gemelos", "She Survived the Titanic... and Both Its Sister Ships"),
      hook=("LA MUJER INHUNDIBLE", "MISS UNSINKABLE"),
      desc=("Violet Jessop estuvo en el choque del Olympic, en el Titanic y en el hundimiento del Britannic. Historia real.",
            "Violet Jessop was on the Olympic crash, the Titanic and the Britannic sinking. True story."),
      q=("¿Vos te subías a un cuarto barco?", "Would you board a fourth ship?"),
      tags=["titanic", "violet jessop", "britannic", "olympic", "la mujer inhundible", "historia real", "naufragio"],
      tags_en=["titanic", "violet jessop", "britannic", "olympic", "miss unsinkable", "true story", "shipwreck"],
      segs=[
       seg("Esta mujer estuvo en el Titanic. Y también en los otros dos barcos gemelos. Y sobrevivió a los tres desastres.",
           "This woman was on the Titanic. And also on its two sister ships. And she survived all three disasters.",
           ["card:3 BARCOS|3 desastres|3 SHIPS|3 disasters", "wiki:Violet Jessop", "wiki:RMS Titanic"]),
       seg("Se llamaba Violet Jessop y era camarera. En 1911 trabajaba en el Olympic, el gemelo del Titanic, cuando chocó contra un buque de guerra. No se hundió.",
           "Her name was Violet Jessop, and she was a stewardess. In 1911 she worked on the Olympic, the Titanic's twin, when it collided with a warship. It didn't sink.",
           ["wiki:RMS Olympic", "old ship collision", "card:1911|El Olympic choca|1911|Olympic crash"]),
       seg("Al año siguiente se subió al Titanic. Esa noche la mandaron a un bote salvavidas y le pusieron un bebé en los brazos para que lo cuidara.",
           "The next year she boarded the Titanic. That night she was sent to a lifeboat and handed a baby to look after.",
           ["wiki:Titanic lifeboat 1912", "night ocean waves dark", "card:1912|Titanic|1912|Titanic"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "night ocean waves dark"], cta=True),
       seg("Y en 1916, en plena guerra, era enfermera en el Britannic, el tercer gemelo. Chocó con una mina y se hundió. Ella saltó del bote, se golpeó la cabeza... y sobrevivió otra vez. ¿Vos te subías a un cuarto barco? Comentalo.",
           "And in 1916, during the war, she was a nurse on the Britannic, the third twin. It hit a mine and sank. She jumped from her lifeboat, hit her head... and survived again. Would you board a fourth ship? Tell me in the comments.",
           ["wiki:HMHS Britannic", "card:1916|Britannic|1916|Britannic", "sunrise light"]),
      ]),
 dict(id="2026-12-19-c-somerton",
      title=("Murió en una playa sin nombre y lo identificaron 73 años después", "He Died Nameless on a Beach. 73 Years Later, They Knew"),
      hook=("TAMÁM SHUD", "TAMAM SHUD"),
      desc=("Australia, 1948: un hombre sin documentos, las etiquetas de la ropa cortadas y un papel que decía Tamám Shud. El ADN lo resolvió en 2022.",
            "Australia, 1948: a man with no ID, his clothing labels cut off and a note reading Tamam Shud. DNA solved it in 2022."),
      q=("¿Espía o no? ¿Qué creés que le pasó?", "Spy or not? What do you think happened?"),
      tags=["hombre de somerton", "tamam shud", "misterio sin resolver", "caso resuelto", "adn", "australia", "misterios"],
      tags_en=["somerton man", "tamam shud", "unsolved mystery", "solved case", "dna", "australia", "mysteries"],
      segs=[
       seg("Un hombre apareció muerto en una playa, sin nombre, sin documentos, y con un papelito escondido que decía: terminado.",
           "A man was found dead on a beach, no name, no ID, and with a hidden slip of paper that said: finished.",
           ["card:TAMÁM SHUD|Terminado|TAMAM SHUD|Finished", "wiki:Somerton Park", "beach at dawn"]),
       seg("Australia, primero de diciembre de 1948. Estaba bien vestido, pero alguien le había cortado todas las etiquetas a la ropa. Nadie sabía quién era.",
           "Australia, December first, 1948. He was well dressed, but someone had cut every label off his clothes. Nobody knew who he was.",
           ["wiki:Somerton Man", "vintage suit 1940s", "card:1948|Adelaida|1948|Adelaide"]),
       seg("En un bolsillo secreto tenía un papel arrancado de un libro de poemas persas. Encontraron ese libro... y adentro había un código que nadie pudo descifrar nunca.",
           "In a secret pocket he had a scrap torn from a book of Persian poems. They found that book... and inside was a code no one has ever cracked.",
           ["old book poems", "secret code handwriting", "magnifying glass old documents"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "magnifying glass old documents"], cta=True),
       seg("Durante décadas dijeron que era un espía. Hasta que en 2022, con ADN de un pelo, lo identificaron: Carl Webb, un ingeniero de Melbourne. Pero cómo murió, todavía nadie lo sabe. ¿Espía o no? Comentalo.",
           "For decades people said he was a spy. Until in 2022, using DNA from a hair, he was identified: Carl Webb, an engineer from Melbourne. But how he died, nobody knows yet. Spy or not? Tell me in the comments.",
           ["dna helix science", "card:CARL WEBB|Identificado en 2022|CARL WEBB|Identified in 2022", "beach at dawn"]),
      ]),
]

HASH_ES = ["#misterios", "#historia", "#historiareal", "#curiosidades", "#datoscuriosos", "#sabiasque", "#misterio", "#documental",
           "#casosreales", "#loqueocultolahistoria", "#shorts", "#viral"]
HASH_EN = ["#mystery", "#history", "#truestory", "#facts", "#funfacts", "#didyouknow", "#mysteries", "#documentary",
           "#truecrime", "#whathistoryhid", "#shorts", "#viral"]


def main():
    for li, lang in enumerate(("es", "en")):
        ch = "misterios-" + lang
        for sh in SHORTS:
            tags = (sh["tags"] if lang == "es" else sh["tags_en"]) + (
                ["historia", "misterios", "datos curiosos", "curiosidades de la historia", "lo que oculto la historia", "historias reales",
                 "sabias que", "documental", "casos reales", "historia oculta", "misterios sin resolver", "historias increibles",
                 "enigmas de la historia", "cosas que no sabias"] if lang == "es" else
                ["history", "mysteries", "fun facts", "history facts", "what history hid", "true stories", "did you know",
                 "documentary", "real cases", "hidden history", "unsolved mysteries", "incredible true stories",
                 "history mysteries", "things you didn't know", "strange history"])
            data = {"id": sh["id"], "channel": ch, "title": sh["title"][li], "description": sh["desc"][li],
                    "comment_q": sh["q"][li], "tags": tags, "hashtags": HASH_ES if lang == "es" else HASH_EN,
                    "thumbnail_text": sh["hook"][li], "segments": [],
                    "shorts": [{"title": sh["title"][li], "description": sh["desc"][li], "hook": sh["hook"][li],
                                "comment_q": sh["q"][li], "segments": [mk(s, li, lang) for s in sh["segs"] + [
                                    seg(*END, ["card:SUSCRIBITE|Una historia por día|SUBSCRIBE|A story every day", sh["segs"][-1]["visuals"][-1]], cta=True)]]}]}
            fn = ROOT / f"{ch}-{sh['id']}.json"
            fn.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            print(fn.name, len(sh["title"][li]), sum(len(s["text"].split()) for s in data["shorts"][0]["segments"]))


if __name__ == "__main__":
    main()

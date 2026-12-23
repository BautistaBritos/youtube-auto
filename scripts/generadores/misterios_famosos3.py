"""Lo Que Ocultó la Historia / What History Hid — tanda famosa 3 (con gancho + loop), temas de la investigación del 23/12:
- Titanic: en 1985 la Marina de EE.UU. financió a Robert Ballard para inspeccionar en secreto los restos de los submarinos nucleares
  Thresher (1963) y Scorpion (1968); le dejaron buscar el Titanic con el tiempo que le sobrara (unos 12 días). Lo encontró siguiendo el
  rastro de escombros, el método que aprendió con los submarinos. Se supo recién en 2008 (National Geographic).
- Chernóbil, la «pata de elefante»: masa de combustible nuclear derretido que se solidificó debajo del reactor 4; con la radiación de
  1986, unos 300 segundos al lado alcanzaban para una dosis mortal. Era tan dura que le dispararon con un fusil para sacar muestras.
- El cerebro de Einstein: en la autopsia de 1955 el patólogo Thomas Harvey se lo llevó sin permiso; lo cortó y lo guardó en frascos.
  En 1978 un periodista lo encontró en frascos dentro de una caja de sidra en su casa; lo devolvió a Princeton recién en los 90.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import misterios_virales as MV  # noqa: E402
from misterios_virales import MID, ROOT, seg  # noqa: E402

MV.SHORTS = [
 dict(id="2026-12-24-f-titanic-mision-secreta",
      title=("Encontraron el Titanic durante una misión secreta de la Marina", "The Titanic Was Found During a Secret Navy Mission"),
      hook=("MISIÓN SECRETA", "SECRET MISSION"),
      desc=("1985: la Marina de EE.UU. mandó a Robert Ballard a revisar dos submarinos nucleares hundidos. Con los días que le sobraron, encontró el Titanic. Se supo en 2008.",
            "1985: the US Navy sent Robert Ballard to inspect two sunken nuclear submarines. With the days left over, he found the Titanic. It came out in 2008."),
      q=("¿Qué otro secreto creés que esconde el Titanic?", "What other secret do you think the Titanic hides?"),
      loop=("Y por eso, durante años,", "And that's why, for years,"),
      tags=["titanic", "como encontraron el titanic", "robert ballard", "mision secreta", "submarino nuclear", "secretos del titanic", "guerra fria"],
      tags_en=["titanic", "how the titanic was found", "robert ballard", "secret mission", "nuclear submarine", "titanic secrets", "cold war"],
      segs=[
       seg("Buscaban dos submarinos nucleares hundidos. Y encontraron el Titanic.",
           "They were looking for two sunken nuclear submarines. And they found the Titanic.",
           ["card:MISIÓN SECRETA|1985|SECRET MISSION|1985", "wiki:RMS Titanic", "deep ocean"]),
       seg("Mil novecientos ochenta y cinco, plena Guerra Fría. La Marina de Estados Unidos le paga al explorador Robert Ballard para revisar en secreto dos submarinos nucleares en el fondo del mar.",
           "1985, the height of the Cold War. The US Navy pays explorer Robert Ballard to secretly inspect two nuclear submarines on the ocean floor.",
           ["wiki:Robert Ballard", "card:GUERRA FRÍA|Top secret|COLD WAR|Top secret", "submarine ocean"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "wiki:RMS Titanic"], cta=True),
       seg("El trato era este: si terminaba antes, podía usar los días que sobraran para buscar el Titanic. Le quedaron unos doce días.",
           "The deal was this: if he finished early, he could use the leftover days to search for the Titanic. He had about twelve days.",
           ["card:12 DÍAS|Para encontrarlo|12 DAYS|To find it", "research ship ocean", "wiki:Titanic wreck"]),
       seg("Y lo encontró con el truco que aprendió en los submarinos: seguir el rastro de escombros. El secreto se supo recién en dos mil ocho. ¿Qué más esconde el Titanic? Comentalo.",
           "And he found it with the trick he learned from the submarines: follow the debris trail. The secret only came out in 2008. What else is the Titanic hiding? Tell me.",
           ["wiki:Titanic wreck", "card:SECRETO HASTA 2008|SECRET UNTIL 2008", "deep ocean"]),
      ]),
 dict(id="2026-12-26-b-pata-de-elefante",
      title=("La «pata de elefante» de Chernóbil te mataba en 5 minutos", "Chernobyl's Elephant's Foot Could Kill You in 5 Minutes"),
      hook=("5 MINUTOS", "5 MINUTES"),
      desc=("Debajo del reactor 4 de Chernóbil se formó una masa de combustible derretido. En 1986, cinco minutos al lado eran una dosis mortal.",
            "Under Chernobyl's reactor 4, a mass of melted nuclear fuel formed. In 1986, five minutes next to it was a lethal dose."),
      q=("¿Entrarías a Chernóbil hoy?", "Would you go into Chernobyl today?"),
      loop=("Por eso, hasta hoy,", "That's why, to this day,"),
      tags=["chernobil", "pata de elefante", "chernobyl", "reactor 4", "objeto mas peligroso del mundo", "radiacion", "desastre nuclear"],
      tags_en=["chernobyl", "elephants foot", "reactor 4", "most dangerous object in the world", "radiation", "nuclear disaster", "corium"],
      segs=[
       seg("En Chernóbil hay algo que te mataba en cinco minutos. Le dicen «la pata de elefante».",
           "Chernobyl's Elephant's Foot could kill you in five minutes.",
           ["card:5 MINUTOS|Dosis mortal|5 MINUTES|Lethal dose", "wiki:Elephant's Foot (Chernobyl)", "wiki:Chernobyl nuclear power plant"]),
       seg("Después de la explosión de mil novecientos ochenta y seis, el combustible nuclear se derritió como lava y bajó por el edificio del reactor cuatro.",
           "After the 1986 explosion, the nuclear fuel melted like lava and flowed down through the reactor 4 building.",
           ["wiki:Chernobyl reactor 4", "card:LAVA NUCLEAR|NUCLEAR LAVA", "wiki:Chernobyl nuclear power plant"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "wiki:Chernobyl nuclear power plant"], cta=True),
       seg("Al enfriarse quedó con forma de pata de elefante. Con la radiación de esa época, unos trescientos segundos al lado alcanzaban para morir.",
           "When it cooled down, it was shaped like an elephant's foot. With the radiation back then, about three hundred seconds next to it was enough to die.",
           ["wiki:Elephant's Foot (Chernobyl)", "card:300 SEGUNDOS|300 SECONDS", "radiation warning sign"]),
       seg("Era tan dura que para sacarle muestras le dispararon con un fusil. ¿Entrarías a Chernóbil hoy? Comentalo.",
           "It was so hard that, to get samples, they shot at it with a rifle. Would you go into Chernobyl today? Tell me.",
           ["card:LE DISPARARON|Para sacar muestras|THEY SHOT IT|To get samples", "wiki:Pripyat", "wiki:Chernobyl nuclear power plant"]),
      ]),
 dict(id="2026-12-27-a-cerebro-einstein",
      title=("Robaron el cerebro de Einstein y lo guardaron en frascos", "Einstein's Brain Was Stolen and Kept in Jars for Decades"),
      hook=("EL CEREBRO DE EINSTEIN", "EINSTEIN'S BRAIN"),
      desc=("1955: el médico de la autopsia se llevó el cerebro de Einstein sin permiso. En 1978 lo encontraron en frascos, dentro de una caja de sidra.",
            "1955: the doctor who did the autopsy took Einstein's brain without permission. In 1978 it was found in jars, inside a cider box."),
      q=("¿Para qué querría alguien el cerebro de Einstein?", "Why would anyone want Einstein's brain?"),
      loop=("Y así fue como", "And that's how"),
      tags=["cerebro de einstein", "einstein", "albert einstein", "thomas harvey", "historias reales", "misterios de la ciencia", "curiosidades de einstein"],
      tags_en=["einstein brain", "einstein", "albert einstein", "thomas harvey", "true stories", "science mysteries", "einstein facts"],
      segs=[
       seg("El médico que hizo la autopsia de Einstein se llevó su cerebro a su casa.",
           "The doctor who did Einstein's autopsy took his brain home.",
           ["card:SE LO LLEVÓ|1955|HE TOOK IT|1955", "wiki:Albert Einstein", "old hospital"]),
       seg("Einstein murió en mil novecientos cincuenta y cinco, en Princeton. El patólogo Thomas Harvey le sacó el cerebro en la autopsia, sin pedirle permiso a nadie.",
           "Einstein died in 1955, in Princeton. Pathologist Thomas Harvey removed his brain during the autopsy, without asking anyone.",
           ["wiki:Princeton Hospital", "card:SIN PERMISO|WITHOUT PERMISSION", "wiki:Albert Einstein"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "wiki:Albert Einstein"], cta=True),
       seg("Lo cortó en pedacitos y lo guardó en frascos. Quería descubrir por qué Einstein era un genio.",
           "He cut it into small pieces and kept them in jars. He wanted to find out why Einstein was a genius.",
           ["glass jars laboratory", "card:EN FRASCOS|IN JARS", "brain science"]),
       seg("En mil novecientos setenta y ocho un periodista lo encontró en su casa, adentro de una caja de sidra. ¿Para qué querría alguien el cerebro de Einstein? Comentalo.",
           "In 1978 a reporter found it at his house, inside a cider box. Why would anyone want Einstein's brain? Tell me.",
           ["cardboard box", "card:UNA CAJA DE SIDRA|A CIDER BOX", "wiki:Albert Einstein"]),
      ]),
]

if __name__ == "__main__":
    MV.main()
    for sh in MV.SHORTS:  # loop: la última frase empalma con la primera
        for li, lang in enumerate(("es", "en")):
            fn = ROOT / f"misterios-{lang}-{sh['id']}.json"
            d = json.loads(fn.read_text(encoding="utf-8"))
            d["shorts"][0]["loop"] = sh["loop"][li]
            fn.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

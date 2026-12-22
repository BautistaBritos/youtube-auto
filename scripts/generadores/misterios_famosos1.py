"""Lo Que Ocultó la Historia / What History Hid — temas muy famosos (con gancho + loop):
- Mona Lisa (1911): Vincenzo Peruggia, que había trabajado en el Louvre, se la llevó bajo la ropa un lunes con el museo cerrado; tardaron
  más de un día en notarlo; arrestaron al poeta Apollinaire e interrogaron a Picasso; apareció en Florencia en 1913. El robo la hizo
  el cuadro más famoso del mundo.
- Houdini (1926): un estudiante en Montreal le pegó varias trompadas en el estómago antes de que se preparara; murió el 31 de octubre
  de peritonitis por el apéndice roto. Había acordado un código secreto con su esposa Bess para comunicarse desde el más allá; ella
  hizo sesiones espiritistas cada Halloween durante diez años (la última en 1936).
- Amelia Earhart (2/7/1937): desapareció con Fred Noonan cerca de la isla Howland; último mensaje: «debemos estar sobre ustedes, pero no
  los vemos... queda poco combustible». En 1940 aparecieron huesos en Nikumaroro; un estudio de 2018 (Jantz) dijo que se parecían más
  a Earhart que el 99 % de las personas. Es una teoría, no está confirmado.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import misterios_virales as MV  # noqa: E402
from misterios_virales import MID, ROOT, seg  # noqa: E402

MV.SHORTS = [
 dict(id="2026-12-23-e-mona-lisa",
      title=("Robaron la Mona Lisa y tardaron un día en darse cuenta", "They Stole the Mona Lisa and Nobody Noticed for a Day"),
      hook=("ROBARON LA MONA LISA", "THE MONA LISA WAS STOLEN"),
      desc=("Agosto de 1911: un ex empleado del Louvre se llevó la Mona Lisa bajo la ropa. Interrogaron a Picasso. Y el robo la hizo el cuadro más famoso del mundo.",
            "August 1911: a former Louvre worker walked out with the Mona Lisa under his smock. Picasso was questioned. And the theft made it the world's most famous painting."),
      q=("¿Vos creés que hoy se podría robar?", "Do you think it could be stolen today?"),
      loop=("Y así fue como", "And that's how"),
      tags=["mona lisa", "robo de la mona lisa", "la gioconda", "museo del louvre", "picasso", "leonardo da vinci", "robos famosos"],
      tags_en=["mona lisa", "mona lisa theft", "la gioconda", "louvre museum", "picasso", "leonardo da vinci", "famous heists"],
      segs=[
       seg("Robaron la Mona Lisa del Louvre... y nadie se dio cuenta por más de un día.",
           "Someone stole the Mona Lisa from the Louvre... and nobody noticed for over a day.",
           ["card:ROBADA|1911|STOLEN|1911", "wiki:Mona Lisa", "louvre museum gallery empty wall"]),
       seg("Agosto de mil novecientos once. Un lunes, con el museo cerrado, un ex empleado italiano, Vincenzo Peruggia, descuelga el cuadro y sale caminando con él escondido bajo la ropa.",
           "August 1911. On a Monday, with the museum closed, a former Italian worker, Vincenzo Peruggia, takes the painting down and walks out with it hidden under his smock.",
           ["wiki:Vincenzo Peruggia", "card:21/08/1911|Museo cerrado|08/21/1911|Museum closed", "paris street 1911"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "louvre museum gallery empty wall"], cta=True),
       seg("La policía arrestó al poeta Apollinaire e interrogó a un joven pintor: Pablo Picasso. Los dos eran inocentes. El cuadro estuvo desaparecido más de dos años.",
           "Police arrested the poet Apollinaire and questioned a young painter: Pablo Picasso. Both were innocent. The painting stayed missing for more than two years.",
           ["wiki:Pablo Picasso 1908", "card:¿PICASSO?|Interrogado|PICASSO?|Questioned", "old police station paris"]),
       seg("Apareció en Florencia cuando Peruggia intentó venderlo. Y ahí está lo increíble: antes del robo no era el cuadro más famoso del mundo. El robo la volvió famosa. ¿Vos creés que hoy se podría robar? Comentalo.",
           "It turned up in Florence when Peruggia tried to sell it. And here's the incredible part: before the theft, it wasn't the world's most famous painting. The theft made it famous. Do you think it could be stolen today? Tell me.",
           ["wiki:Mona Lisa", "card:LA HIZO FAMOSA|El robo|IT MADE HER FAMOUS|The theft", "florence old city"]),
      ]),
 dict(id="2026-12-25-c-houdini",
      title=("Houdini murió por una trompada... y prometió volver", "Houdini Died After a Punch... and Promised to Come Back"),
      hook=("PROMETIÓ VOLVER", "HE PROMISED TO RETURN"),
      desc=("Octubre de 1926: un estudiante le pegó a Houdini en el estómago. Murió en Halloween. Y su esposa lo esperó diez años con un código secreto.",
            "October 1926: a student punched Houdini in the stomach. He died on Halloween. And his wife waited ten years for a secret code."),
      q=("¿Creés que se puede hablar con los muertos?", "Do you believe anyone can talk to the dead?"),
      loop=("Y todo empezó con esto:", "And it all started with this:"),
      tags=["houdini", "harry houdini", "muerte de houdini", "halloween", "escapista", "magos famosos", "sesion espiritista"],
      tags_en=["houdini", "harry houdini", "houdini death", "halloween", "escape artist", "famous magicians", "seance"],
      segs=[
       seg("El mago más famoso del mundo murió por una trompada. Y prometió volver del más allá.",
           "The world's most famous magician died from a punch. And promised to return.",
           ["card:PROMETIÓ VOLVER|Houdini|HE PROMISED|Houdini", "wiki:Harry Houdini", "old theater stage spotlight"]),
       seg("Octubre de mil novecientos veintiséis, Montreal. Un estudiante le pregunta si es verdad que aguanta cualquier golpe en el estómago... y le pega varias veces antes de que se pueda preparar.",
           "October 1926, Montreal. A student asks him if it's true he can take any punch to the stomach... and hits him several times before he can brace himself.",
           ["vintage dressing room theater", "card:MONTREAL|1926|MONTREAL|1926", "wiki:Harry Houdini"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "old theater stage spotlight"], cta=True),
       seg("Siguió actuando con dolor, pero tenía el apéndice reventado. Murió el treinta y uno de octubre: en Halloween.",
           "He kept performing in pain, but his appendix had burst. He died on October thirty-first: Halloween.",
           ["old hospital room 1920s", "card:31 DE OCTUBRE|Halloween|OCTOBER 31|Halloween", "halloween pumpkins night"]),
       seg("Antes de morir acordó un código secreto con su esposa Bess: si había vida después de la muerte, se lo iba a mandar. Ella lo esperó en sesiones espiritistas cada Halloween, durante diez años. El mensaje nunca llegó. ¿Creés que se puede hablar con los muertos? Comentalo.",
           "Before he died he agreed on a secret code with his wife Bess: if there was life after death, he would send it. She waited for him at séances every Halloween for ten years. The message never came. Do you believe anyone can talk to the dead? Tell me.",
           ["candle seance table dark", "card:EL CÓDIGO SECRETO|10 años esperando|THE SECRET CODE|10 years waiting", "wiki:Bess Houdini"]),
      ]),
 dict(id="2026-12-26-b-amelia-earhart",
      title=("El último mensaje de Amelia Earhart antes de desaparecer", "Amelia Earhart's Last Message Before She Vanished"),
      hook=("EL ÚLTIMO MENSAJE", "THE LAST MESSAGE"),
      desc=("2 de julio de 1937: Amelia Earhart desapareció sobre el Pacífico. Su último mensaje, la búsqueda gigante y los huesos de la isla Nikumaroro.",
            "July 2, 1937: Amelia Earhart vanished over the Pacific. Her last message, the massive search and the bones on Nikumaroro island."),
      q=("¿Qué creés que le pasó a Amelia Earhart?", "What do you think happened to Amelia Earhart?"),
      loop=("Por eso, hasta hoy,", "That's why, to this day,"),
      tags=["amelia earhart", "desaparicion de amelia earhart", "misterios sin resolver", "nikumaroro", "aviadora", "oceano pacifico", "1937"],
      tags_en=["amelia earhart", "amelia earhart disappearance", "unsolved mysteries", "nikumaroro", "aviator", "pacific ocean", "1937"],
      segs=[
       seg("Su último mensaje fue: debemos estar sobre ustedes, pero no los vemos. Después, silencio.",
           "Her last message was: we must be on you, but we cannot see you. Then, silence.",
           ["card:EL ÚLTIMO MENSAJE|1937|THE LAST MESSAGE|1937", "wiki:Amelia Earhart", "vintage airplane over pacific ocean"]),
       seg("Dos de julio de mil novecientos treinta y siete. Amelia Earhart, la aviadora más famosa del mundo, intentaba dar la vuelta al planeta junto a su navegante, Fred Noonan.",
           "July second, 1937. Amelia Earhart, the most famous aviator in the world, was trying to fly around the planet with her navigator, Fred Noonan.",
           ["wiki:Amelia Earhart Lockheed Electra", "card:02/07/1937|La vuelta al mundo|07/02/1937|Around the world", "vintage airfield 1930s"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "vintage airplane over pacific ocean"], cta=True),
       seg("Buscaban una isla diminuta en medio del Pacífico, Howland. Por radio dijeron que les quedaba poco combustible... y nunca más se supo de ellos, pese a una búsqueda enorme de la Marina.",
           "They were looking for a tiny island in the middle of the Pacific, Howland. By radio they said they were low on fuel... and they were never heard from again, despite a huge Navy search.",
           ["tiny island pacific ocean aerial", "card:HOWLAND|Una isla diminuta|HOWLAND|A tiny island", "old navy ship searching sea"]),
       seg("En mil novecientos cuarenta aparecieron huesos en otra isla, Nikumaroro. Un estudio de dos mil dieciocho dijo que se parecen mucho a los de Earhart. Pero no está confirmado. ¿Qué creés que le pasó? Comentalo.",
           "In 1940, bones turned up on another island, Nikumaroro. A 2018 study said they closely match Earhart's. But it's not confirmed. What do you think happened to her? Tell me.",
           ["deserted tropical island beach", "card:¿LOS HUESOS?|Nikumaroro|THE BONES?|Nikumaroro", "wiki:Amelia Earhart"]),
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

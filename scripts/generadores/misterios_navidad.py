"""Lo Que Ocultó la Historia / What History Hid: Shorts de Navidad y tendencia (Papá Noel, Coca-Cola, Troya). Fuentes: guias/temas-pendientes.md (M2-M4)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import misterios_virales as MV  # noqa: E402
from misterios_virales import MID, seg  # noqa: E402

MV.SHORTS = [
 dict(id="2026-12-19-e-papa-noel-huesos",
      title=("Papá Noel existió y 47 marineros le robaron los huesos", "Santa Was Real... and 47 Sailors Stole His Bones"),
      hook=("LE ROBARON LOS HUESOS", "THEY STOLE HIS BONES"),
      desc=("San Nicolás de Myra, el origen de Papá Noel. En 1087 unos marineros de Bari se llevaron sus restos. Historia real.",
            "Saint Nicholas of Myra, the origin of Santa Claus. In 1087 sailors from Bari took his remains. True story."),
      q=("¿A qué edad te enteraste de lo de Papá Noel?", "How old were you when you found out about Santa?"),
      tags=["papa noel", "san nicolas", "san nicolas de bari", "navidad", "origen de papa noel", "historia de la navidad", "reliquias"],
      tags_en=["santa claus", "saint nicholas", "st nicholas bari", "christmas", "origin of santa", "christmas history", "relics"],
      segs=[
       seg("Papá Noel existió de verdad. Y en 1087, un grupo de marineros le robó los huesos.",
           "Santa Claus really existed. And in 1087, a group of sailors stole his bones.",
           ["card:PAPÁ NOEL|Existió|SANTA CLAUS|Was real", "wiki:Saint Nicholas icon", "old sailing ship medieval"]),
       seg("Se llamaba Nicolás, y fue obispo de Myra, en lo que hoy es Turquía, hace unos mil setecientos años. Era famoso por hacer regalos en secreto.",
           "His name was Nicholas, and he was the bishop of Myra, in what's now Turkey, about seventeen hundred years ago. He was famous for giving gifts in secret.",
           ["wiki:Myra Lycia", "ancient church ruins turkey", "card:SAN NICOLÁS|Obispo de Myra|SAINT NICHOLAS|Bishop of Myra"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "ancient church ruins turkey"], cta=True),
       seg("Siglos después, sus restos eran tan valiosos que dos ciudades italianas, Bari y Venecia, los querían. Los marineros de Bari llegaron primero: según las crónicas eran cuarenta y siete.",
           "Centuries later, his remains were so valuable that two Italian cities, Bari and Venice, wanted them. Bari's sailors got there first: according to the chronicles, there were forty-seven of them.",
           ["old sailing ship medieval", "card:47 MARINEROS|1087|47 SAILORS|1087", "medieval sea storm"]),
       seg("Se los llevaron a Bari, y ahí siguen hoy, en la basílica de San Nicolás. ¿A qué edad te enteraste de lo de Papá Noel? Comentalo.",
           "They took them to Bari, and they're still there today, in the Basilica of Saint Nicholas. How old were you when you found out about Santa? Tell me in the comments.",
           ["wiki:Basilica di San Nicola", "christmas lights night", "card:BARI|Hasta hoy|BARI|To this day"]),
      ]),
 dict(id="2026-12-20-c-coca-cola-papa-noel",
      title=("Coca-Cola no inventó a Papá Noel rojo (el mito que todos creen)", "Coca-Cola Did NOT Make Santa Red (The Myth Everyone Believes)"),
      hook=("EL MITO DE COCA-COLA", "THE COCA-COLA MYTH"),
      desc=("Todos dicen que Coca-Cola vistió de rojo a Papá Noel. Thomas Nast lo dibujaba décadas antes. La historia real.",
            "Everyone says Coca-Cola dressed Santa in red. Thomas Nast was drawing him decades earlier. The real story."),
      q=("¿Qué otro mito de la Navidad creías?", "What other Christmas myth did you believe?"),
      tags=["coca cola papa noel", "papa noel rojo", "mito de coca cola", "thomas nast", "haddon sundblom", "navidad", "mitos"],
      tags_en=["coca cola santa", "santa red suit", "coca cola myth", "thomas nast", "haddon sundblom", "christmas", "myths"],
      segs=[
       seg("Coca-Cola no inventó a Papá Noel vestido de rojo. Es uno de los mitos más creídos del mundo.",
           "Coca-Cola did not invent Santa in a red suit. It's one of the most believed myths in the world.",
           ["card:MITO|Coca-Cola y Papá Noel|MYTH|Coca-Cola and Santa", "christmas lights night", "vintage christmas card"]),
       seg("Desde la década de 1860, el dibujante Thomas Nast dibujó a Papá Noel durante treinta años en una revista de Estados Unidos, y terminó vistiéndolo de rojo.",
           "Starting in the 1860s, cartoonist Thomas Nast drew Santa for thirty years in an American magazine, and ended up dressing him in red.",
           ["wiki:Thomas Nast Santa Claus", "old magazine illustration", "card:THOMAS NAST|1860s|THOMAS NAST|1860s"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "vintage christmas card"], cta=True),
       seg("Coca-Cola recién contrató al pintor Haddon Sundblom en 1931. Sus publicidades lo hicieron famosísimo en todo el mundo... pero el rojo ya existía.",
           "Coca-Cola only hired the painter Haddon Sundblom in 1931. His ads made that Santa world famous... but the red was already there.",
           ["card:1931|Haddon Sundblom|1931|Haddon Sundblom", "vintage advertisement", "christmas lights night"]),
       seg("Lo hicieron popular, no lo inventaron. ¿Qué otro mito de la Navidad creías? Comentalo.",
           "They made him popular, they didn't invent him. What other Christmas myth did you believe? Tell me in the comments.",
           ["card:POPULAR, NO INVENTADO|El verdadero origen|POPULAR, NOT INVENTED|The real origin", "vintage christmas card"]),
      ]),
 dict(id="2026-12-19-f-troya-dinamita",
      title=("Encontró la Troya de La Odisea y la destruyó con dinamita", "He Found the Real Troy... Then Blew It Up With Dynamite"),
      hook=("LA DESTRUYÓ CON DINAMITA", "BLEW IT UP"),
      desc=("Heinrich Schliemann encontró Troya en Turquía y, buscando la de Homero, destruyó capas enteras. Historia real.",
            "Heinrich Schliemann found Troy in Turkey and, hunting for Homer's city, destroyed entire layers. True story."),
      q=("¿Creés que la guerra de Troya pasó de verdad?", "Do you think the Trojan War really happened?"),
      tags=["troya", "la odisea", "heinrich schliemann", "guerra de troya", "homero", "arqueologia", "tesoro de priamo"],
      tags_en=["troy", "the odyssey", "heinrich schliemann", "trojan war", "homer", "archaeology", "priams treasure"],
      segs=[
       seg("El hombre que encontró la Troya de La Odisea... la destruyó con dinamita.",
           "The man who found the Troy of The Odyssey... blew it up with dynamite.",
           ["card:TROYA|Existió|TROY|Was real", "wiki:Troy archaeological site", "ancient ruins turkey"]),
       seg("Se llamaba Heinrich Schliemann. En 1870 empezó a excavar una colina en Turquía, convencido de que ahí estaba la ciudad de Homero.",
           "His name was Heinrich Schliemann. In 1870 he started digging a hill in Turkey, convinced Homer's city was there.",
           ["wiki:Heinrich Schliemann", "archaeologist dig", "card:1870|Turquía|1870|Turkey"]),
       seg("Y tenía razón: había una ciudad. Pero creía que la Troya de la guerra era la más profunda, así que rompió todo lo de arriba para llegar. Hasta con dinamita.",
           "And he was right: there was a city. But he believed the Troy of the war was the deepest layer, so he smashed everything above to get there. Even with dynamite.",
           ["ancient ruins turkey", "explosion dust", "card:CON DINAMITA|Capas destruidas|WITH DYNAMITE|Layers destroyed"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "ancient ruins turkey"], cta=True),
       seg("El tesoro que encontró era siglos más viejo que la guerra de Troya, y lo sacó de contrabando del país. Encontró Troya, pero también la destruyó. ¿Creés que la guerra pasó de verdad? Comentalo.",
           "The treasure he found was centuries older than the Trojan War, and he smuggled it out of the country. He found Troy, but he also destroyed it. Do you think the war really happened? Tell me in the comments.",
           ["wiki:Priam's Treasure", "gold ancient jewelry", "wiki:Trojan Horse Canakkale"]),
      ]),
]

if __name__ == "__main__":
    MV.main()

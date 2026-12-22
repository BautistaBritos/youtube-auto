"""Lo Que Ocultó la Historia / What History Hid — clásicos famosos (con gancho + loop):
- Jack el Destripador (Londres, Whitechapel, 1888): cinco víctimas «canónicas» entre agosto y noviembre; cartas firmadas «Jack el
  Destripador» (la de «Dear Boss», probablemente invento de un periodista) y la carta «Desde el infierno» con medio riñón; nunca lo
  atraparon; más de cien sospechosos; en 2014 un análisis de ADN de un chal apuntó a Aaron Kosminski, muy discutido por expertos.
- Stonehenge: empezó a construirse hace unos 5.000 años; las «piedras azules» vinieron de las colinas de Preseli, en Gales, a unos
  225 km; en 2024 un estudio mostró que la Piedra del Altar (unas 6 toneladas) vino del noreste de Escocia, a más de 700 km;
  está alineado con el sol de los solsticios. Cómo las movieron sigue sin respuesta segura.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import misterios_virales as MV  # noqa: E402
from misterios_virales import MID, ROOT, seg  # noqa: E402

MV.SHORTS = [
 dict(id="2026-12-23-f-jack-destripador",
      title=("Jack el Destripador firmó sus cartas... y nunca lo atraparon", "Jack the Ripper Signed His Letters... and Was Never Caught"),
      hook=("NUNCA LO ATRAPARON", "NEVER CAUGHT"),
      desc=("Londres, 1888: cinco víctimas, cartas firmadas y una con medio riñón. Más de cien sospechosos y un ADN de 2014 que todavía se discute.",
            "London, 1888: five victims, signed letters and one with half a kidney. Over a hundred suspects and a 2014 DNA claim still disputed."),
      q=("¿Quién creés que era Jack el Destripador?", "Who do you think Jack the Ripper was?"),
      loop=("Y por eso, hasta hoy,", "And that's why, to this day,"),
      tags=["jack el destripador", "whitechapel", "londres 1888", "asesinos famosos", "misterios sin resolver", "aaron kosminski", "crimenes historicos"],
      tags_en=["jack the ripper", "whitechapel", "london 1888", "famous killers", "unsolved mysteries", "aaron kosminski", "historic crimes"],
      segs=[
       seg("Jack el Destripador le mandaba cartas a la policía. Y aun así, nunca lo atraparon.",
           "Jack the Ripper sent letters to the police. And still, he was never caught.",
           ["card:NUNCA LO ATRAPARON|1888|NEVER CAUGHT|1888", "foggy victorian london street", "wiki:Jack the Ripper letter"]),
       seg("Londres, mil ochocientos ochenta y ocho, barrio de Whitechapel. Entre agosto y noviembre aparecen cinco mujeres asesinadas, siempre de noche y en la niebla.",
           "London, 1888, the Whitechapel district. Between August and November, five women are found murdered, always at night, in the fog.",
           ["wiki:Whitechapel 1888", "card:WHITECHAPEL|1888|WHITECHAPEL|1888", "gas lamp foggy alley"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "foggy victorian london street"], cta=True),
       seg("Llegaron cartas firmadas con ese nombre. Una decía venir desde el infierno, y traía medio riñón humano adentro de una caja.",
           "Letters arrived signed with that name. One claimed to come from hell, and it came with half a human kidney in a box.",
           ["wiki:From Hell letter", "card:DESDE EL INFIERNO|Medio riñón|FROM HELL|Half a kidney", "old letter ink"]),
       seg("Hubo más de cien sospechosos. En dos mil catorce, un análisis de ADN apuntó a un barbero polaco, Aaron Kosminski, pero muchos expertos no lo aceptan. ¿Quién creés que era? Comentalo.",
           "There were more than a hundred suspects. In 2014, a DNA test pointed to a Polish barber, Aaron Kosminski, but many experts reject it. Who do you think he was? Tell me.",
           ["old police files", "card:+100 SOSPECHOSOS|Y ningún culpable|100+ SUSPECTS|And no culprit", "foggy victorian london street"]),
      ]),
 dict(id="2026-12-25-d-stonehenge",
      title=("Las piedras de Stonehenge viajaron cientos de kilómetros", "Stonehenge's Stones Traveled Hundreds of Miles"),
      hook=("+700 KM", "450+ MILES"),
      desc=("Hace 5.000 años trajeron piedras desde Gales, a 225 km, y una de 6 toneladas desde Escocia, a más de 700 km. Sin ruedas ni caballos de tiro.",
            "5,000 years ago they brought stones from Wales, 140 miles away, and a 6-ton one from Scotland, over 450 miles away. No wheels, no draft horses."),
      q=("¿Cómo creés que movieron las piedras?", "How do you think they moved the stones?"),
      loop=("Y la gran pregunta sigue siendo:", "And the big question is still:"),
      tags=["stonehenge", "misterios de la historia", "piedras de stonehenge", "solsticio", "inglaterra", "arqueologia", "construcciones antiguas"],
      tags_en=["stonehenge", "history mysteries", "stonehenge stones", "solstice", "england", "archaeology", "ancient structures"],
      segs=[
       seg("Una piedra de Stonehenge viajó más de setecientos kilómetros. Hace cinco mil años.",
           "One Stonehenge stone traveled over 450 miles. Five thousand years ago.",
           ["card:+700 KM|Hace 5.000 años|450+ MILES|5,000 years ago", "wiki:Stonehenge", "stonehenge sunrise"]),
       seg("Stonehenge se empezó a construir hace unos cinco mil años, antes que las grandes pirámides de Egipto. Y está alineado con el sol de los solsticios.",
           "Stonehenge was started about five thousand years ago, before the great pyramids of Egypt. And it lines up with the solstice sun.",
           ["stonehenge sunrise", "card:SOLSTICIO|El sol entra justo|SOLSTICE|The sun lines up", "wiki:Stonehenge solstice"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "stonehenge sunrise"], cta=True),
       seg("Las piedras más chicas, las azules, las trajeron desde unas colinas de Gales, a unos doscientos veinticinco kilómetros. Sin ruedas y sin caballos de tiro.",
           "The smaller ones, the bluestones, were brought from hills in Wales, about a hundred and forty miles away. With no wheels and no draft horses.",
           ["wiki:Preseli Hills", "card:225 KM|Desde Gales|140 MILES|From Wales", "green hills wales"]),
       seg("Y en dos mil veinticuatro descubrieron que la Piedra del Altar, de unas seis toneladas, vino del norte de Escocia. ¿Cómo creés que la movieron? Comentalo.",
           "And in 2024 researchers found that the Altar Stone, about six tons, came from northern Scotland. How do you think they moved it? Tell me.",
           ["scottish highlands", "card:6 TONELADAS|Desde Escocia|6 TONS|From Scotland", "wiki:Stonehenge"]),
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

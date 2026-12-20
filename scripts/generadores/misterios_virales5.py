"""Lo Que Ocultó la Historia / What History Hid: Dostoievski (22/12), Van Gogh (23/12). Fuentes: guias/temas-pendientes.md (M22, M19)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import misterios_virales as MV  # noqa: E402
from misterios_virales import MID, seg  # noqa: E402

MV.SHORTS = [
 dict(id="2026-12-21-k-dostoievski",
      title=("Iban a fusilar a Dostoievski y lo frenaron en el último segundo", "Dostoevsky Faced a Firing Squad... Then Came the Twist"),
      hook=("EL ÚLTIMO SEGUNDO", "THE LAST SECOND"),
      desc=("22 de diciembre de 1849: Dostoievski frente al pelotón de fusilamiento. El perdón llegó en el último momento... y ya estaba decidido.",
            "December 22, 1849: Dostoevsky in front of a firing squad. The pardon came at the last moment... and had been decided all along."),
      q=("¿Qué es peor: el castigo o el simulacro?", "What's worse: the punishment or the fake execution?"),
      tags=["dostoievski", "crimen y castigo", "fusilamiento", "historia de rusia", "siberia", "escritores famosos", "historia real"],
      tags_en=["dostoevsky", "crime and punishment", "firing squad", "russian history", "siberia", "famous writers", "true story"],
      segs=[
       seg("Iban a fusilar a Dostoievski. Y en el último segundo, alguien gritó que pararan.",
           "They were about to shoot Dostoevsky. And in the last second, someone shouted to stop.",
           ["card:EL ÚLTIMO SEGUNDO|1849|THE LAST SECOND|1849", "wiki:Fyodor Dostoevsky 1847", "snowy square st petersburg"]),
       seg("Veintidós de diciembre de mil ochocientos cuarenta y nueve, San Petersburgo. Lo acusaban de participar en un grupo contra el zar. Lo llevan a una plaza helada con otros presos.",
           "December twenty-second, 1849, Saint Petersburg. He was accused of belonging to a group against the Tsar. He's taken to a frozen square with other prisoners.",
           ["snowy square st petersburg", "card:22/12/1849|San Petersburgo|12/22/1849|St. Petersburg", "russian soldiers winter"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "snowy square st petersburg"], cta=True),
       seg("Él estaba en el segundo grupo de tres. Los soldados apuntan... y llega un mensajero con el perdón del zar. Pero era un engaño: el perdón ya estaba decidido. El simulacro era parte del castigo.",
           "He was in the second group of three. The soldiers take aim... and a messenger arrives with the Tsar's pardon. But it was a trick: the pardon had already been decided. The fake execution was part of the punishment.",
           ["russian soldiers winter", "card:ERA UN ENGAÑO|El simulacro|IT WAS A TRICK|A fake execution", "old letter seal"]),
       seg("Lo mandaron a Siberia a trabajos forzados, y años después escribió Crimen y castigo. ¿Qué es peor, el castigo o el simulacro? Comentalo.",
           "He was sent to forced labor in Siberia, and years later wrote Crime and Punishment. What's worse, the punishment or the fake execution? Tell me in the comments.",
           ["siberia snow forest", "card:SIBERIA|Y después, un clásico|SIBERIA|Then, a classic", "old books library"]),
      ]),
 dict(id="2026-12-23-d-van-gogh-oreja",
      title=("Van Gogh se cortó casi toda la oreja y se la dio a una chica", "Van Gogh Cut Off Almost His Whole Ear and Gave It Away"),
      hook=("CASI TODA LA OREJA", "ALMOST THE WHOLE EAR"),
      desc=("23 de diciembre de 1888, Arlés: durante un siglo se dijo que fue un pedacito. Un dibujo del médico mostró que fue casi toda la oreja.",
            "December 23, 1888, Arles: for a century people said it was just a piece. A doctor's drawing showed it was almost the whole ear."),
      q=("¿Sabías que fue casi toda la oreja?", "Did you know it was almost the whole ear?"),
      tags=["van gogh", "oreja de van gogh", "arles", "pintores famosos", "historia del arte", "datos curiosos", "la noche estrellada"],
      tags_en=["van gogh", "van gogh ear", "arles", "famous painters", "art history", "fun facts", "starry night"],
      segs=[
       seg("Van Gogh no se cortó un pedacito de oreja. Se cortó casi toda. Y después se la regaló a una chica.",
           "Van Gogh didn't cut off a small piece of his ear. He cut off almost all of it. And then he gave it to a young woman.",
           ["card:CASI TODA|La oreja|ALMOST ALL|The ear", "wiki:Self-Portrait with Bandaged Ear", "starry night sky village"]),
       seg("Veintitrés de diciembre de mil ochocientos ochenta y ocho, en Arlés, Francia. Después de una pelea con su amigo, el pintor Gauguin, Van Gogh se corta la oreja con una navaja.",
           "December twenty-third, 1888, in Arles, France. After a fight with his friend, the painter Gauguin, Van Gogh cuts off his ear with a razor.",
           ["wiki:Arles France old town", "card:23/12/1888|Arlés|12/23/1888|Arles", "old french street night"]),
       seg(*MID, ["card:DALE LIKE|y suscribite|HIT LIKE|and subscribe", "starry night sky village"], cta=True),
       seg("Durante más de cien años se dijo que fue solo el lóbulo. En dos mil dieciséis, una investigadora encontró un dibujo del médico que lo atendió: faltaba casi toda la oreja.",
           "For more than a hundred years people said it was just the earlobe. In 2016, a researcher found a drawing by the doctor who treated him: almost the whole ear was missing.",
           ["old medical drawing", "card:2016|El dibujo del médico|2016|The doctor's drawing", "old archive documents"]),
       seg("Y se la entregó a Gabrielle, una joven que trabajaba limpiando en un burdel. ¿Sabías que fue casi toda la oreja? Comentalo.",
           "And he handed it to Gabrielle, a young woman who worked as a cleaner in a brothel. Did you know it was almost the whole ear? Tell me in the comments.",
           ["wiki:Self-Portrait with Bandaged Ear", "card:¿LO SABÍAS?|Casi toda|DID YOU KNOW?|Almost all", "starry night sky village"]),
      ]),
]

if __name__ == "__main__":
    MV.main()

"""Fútbol Oculto / Football Uncovered: cracks que lo tuvieron todo y lo perdieron (largo + 3 Shorts). Todo verificable."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import mundiales as M  # noqa: E402
from mundiales import J, MAN, S, build, END_SHORT, MID_SHORT  # noqa: E402
from futbol_estrellas import ROOT  # noqa: E402
import futbol_estrellas2  # noqa: E402,F401

M.TEAMS.update({
    "int": ("#0A3D91", {"stripe": "#141414", "shorts": "#141414"}),
    "mci": ("#6CABDD", {"shorts": "#FFFFFF", "numcol": "#FFFFFF"}),
    "nap": ("#12A0D7", {"shorts": "#FFFFFF", "numcol": "#FFFFFF"}),
    "bot": ("#141414", {"stripe": "#FFFFFF", "shorts": "#141414"}),
})

NIGHT = M.NIGHT
PRISON = "grey prison corridor with metal bars and cell doors, cold light, Paraguay"
HOTEL = "luxury hotel room with closed curtains and a police officer at the door, evening"
LAKE = "lake shore in southern Brazil with a wooden pier under construction, cloudy day"
CAMPNOU = "huge football stadium in Barcelona at night, packed crowd waving blue and red flags, floodlights"
BERNA05 = "huge white football stadium in Madrid at night in 2005, crowd standing and clapping, floodlights"
LIMA = "football stadium in Lima in 2004 at night, crowd in yellow and white, floodlights"
MILAN = "giant football stadium in Milan at night, blue and black crowd, floodlights"
FAVELA = "colorful favela houses on a hill in Rio de Janeiro at dusk, narrow streets"
PAU = "small Brazilian town in the 1940s with a dirt football field, sunny day"
SWEDEN58 = "football stadium in Sweden in 1958, crowd with hats, sunny day, green pitch"
CHILE62 = "1960s football stadium in Santiago de Chile with the Andes mountains behind, crowd, sunny day"
GRAVE = "simple cemetery in a small Brazilian town at sunset, flowers on a grave"
OLDTRAF = "old English football stadium with red seats in the 1960s, foggy night, floodlights"
CARS = "1970s nightclub entrance at night with neon lights and a red sports car parked outside"
HOSP = "hospital corridor at night, soft light, empty chairs"
NAPLES = "football stadium in Naples at night in the 1980s, light blue crowd, flares, floodlights"
USA94 = "big American football stadium in Boston in 1994 on a sunny day, crowd in blue and white and green"
NURSE = "side of a football pitch on a sunny day with a nurse in white walking next to a player, stadium behind"
MANC = "brick terraced houses in Manchester at night, a house with smoke coming out of a window, fire truck"
OT11 = "big English football stadium with red seats at night in 2011, light blue crowd section celebrating, floodlights"
DARK = "dark empty football stadium at night with only one floodlight on, rain"

DINHO = lambda x=0.5, do="stand", face="normal", t="bar", n="10", **k: {**J(t, n, x, do, face, **k), "id": "dinho"}
ADRI = lambda x=0.5, do="stand", face="normal", t="int", n="10", **k: {**J(t, n, x, do, face, **k), "id": "adriano"}
GAR = lambda x=0.5, do="stand", face="normal", t="bra", n="7", **k: {**J(t, n, x, do, face, **k), "id": "garrincha"}
BEST = lambda x=0.5, do="stand", face="normal", **k: {**J("mun", "7", x, do, face, **k), "id": "best"}
D10 = lambda x=0.5, do="stand", face="normal", t="nap", **k: {**J(t, "10", x, do, face, **k), "id": "diego"}
BALO = lambda x=0.5, do="stand", face="normal", **k: {**J("mci", "45", x, do, face, **k), "id": "balo"}
COP = lambda x=0.5, do="point", face="angry", **k: MAN("#1A237E", x, do, face, i="cop", **k)

HOOK = [
 S("Uno ganó el Balón de Oro y terminó preso. Otro era el delantero más temido del mundo y terminó escondido en una favela. Y otro ganó dos Mundiales y murió sin nada.",
   "One won the Ballon d'Or and ended up in prison. Another was the most feared striker in the world and ended up hiding in a favela. And another won two World Cups and died with nothing.",
   DARK, [DINHO(0.3, "sit", "sad"), ADRI(0.7, "facepalm", "sad", facing="left")], ("LO PERDIERON TODO", "THEY LOST EVERYTHING"),
   cam="zoom_in", fx=["flash"], meter=100),
 S("Todo esto pasó de verdad. Estas son las historias de los cracks que lo tuvieron todo... y lo perdieron.",
   "All of this really happened. These are the stories of stars who had it all... and lost it.",
   NIGHT, [GAR(0.35, "cheer", "happy"), BEST(0.65, "wave", "smug", facing="left")], ("TODO ES REAL", "ALL TRUE")),
 S("Y quedate hasta el final, porque al final te pregunto cuál fue el talento más desperdiciado de la historia. Y la respuesta no es fácil.",
   "And stay until the end, because I'll ask you who was the most wasted talent in history. And it's not an easy answer.",
   NIGHT, [D10(0.5, "think")], ("¿EL MÁS DESPERDICIADO?", "THE MOST WASTED?"), pop_color="#FF3B30"),
]
DINHO_ = [
 S("Empezamos con Ronaldinho. En 2005 era el mejor jugador del planeta: Balón de Oro, Champions con el Barcelona, y siempre con una sonrisa.",
   "We start with Ronaldinho. In 2005 he was the best player on the planet: Ballon d'Or, Champions League with Barcelona, and always smiling.",
   CAMPNOU, [DINHO(0.5, "cheer", "happy")], ("EL MEJOR DEL MUNDO", "BEST IN THE WORLD"), fx=["flash"], meter=100),
 S("Ese año pasó algo que casi nunca se ve: en el Bernabéu, la casa del Real Madrid, los hinchas rivales lo aplaudieron de pie después de hacerles dos goles.",
   "That year something almost never seen happened: at the Bernabéu, Real Madrid's home, the rival fans gave him a standing ovation after he scored twice.",
   BERNA05, [DINHO(0.5, "wave", "happy"), J("rma", "4", 0.8, "facepalm", "sad", facing="left")], ("LO APLAUDIÓ EL MADRID", "MADRID APPLAUDED"),
   fx=["shake"]),
 S("Pero las noches de fiesta empezaron a pesar más que los entrenamientos. En 2008 el Barça lo vendió al Milan, con solo veintiocho años.",
   "But the party nights started to weigh more than training. In 2008 Barça sold him to Milan, at just twenty-eight.",
   CAMPNOU, [DINHO(0.5, "shrug", "sad")], ("LO VENDIERON", "SOLD"), time="night"),
 S("Años después, en Brasil, construyó un muelle en una zona protegida de un lago. No pagó la multa, y en 2018 la justicia le retuvo el pasaporte.",
   "Years later, in Brazil, he built a pier in a protected area of a lake. He didn't pay the fine, and in 2018 a court seized his passport.",
   LAKE, [DINHO(0.5, "think", "normal", t="bra"), COP(0.8, facing="left")], ("SIN PASAPORTE", "NO PASSPORT"), scene="coast"),
 S("Y en marzo de 2020 entró a Paraguay con su hermano... usando un pasaporte paraguayo falso. Lo detuvieron en el hotel.",
   "And in March 2020 he entered Paraguay with his brother... using a fake Paraguayan passport. He was arrested at his hotel.",
   HOTEL, [DINHO(0.4, "scared", "shock", t="bra"), COP(0.75, facing="left")], ("PASAPORTE FALSO", "FAKE PASSPORT"),
   fx=["flash", "shake"], pop_color="#FF3B30"),
 S("El Balón de Oro de 2005 pasó treinta y dos días en una cárcel de Asunción. Y adentro, cuentan, jugó un torneo de fútbol con los presos.",
   "The 2005 Ballon d'Or winner spent thirty-two days in a prison in Asunción. And inside, reports say, he played in a football tournament with the inmates.",
   PRISON, [MAN("#FF8F00", 0.5, "sit", "sad", i="dinho")], ("32 DÍAS PRESO", "32 DAYS IN JAIL"), meter=100),
 S("Después pasó meses detenido en un hotel, hasta que en agosto lo dejaron volver a Brasil.",
   "Then he spent months under arrest in a hotel, until in August he was allowed to go back to Brazil.",
   HOTEL, [MAN("#FF8F00", 0.5, "think", "sad", i="dinho")], ("MESES DETENIDO", "MONTHS DETAINED")),
]
ADRI_ = [
 S("Adriano. En el Inter de Milán lo llamaban el Emperador. Zurdo, enorme, con un remate que rompía redes.",
   "Adriano. At Inter Milan they called him the Emperor. Left-footed, huge, with a shot that ripped nets.",
   MILAN, [ADRI(0.5, "flex", "smug")], ("EL EMPERADOR", "THE EMPEROR"), fx=["flash"]),
 S("En la final de la Copa América 2004, Brasil perdía con Argentina en el último minuto. Y Adriano la empató. Brasil ganó por penales.",
   "In the 2004 Copa América final, Brazil was losing to Argentina in the last minute. And Adriano equalized. Brazil won on penalties.",
   LIMA, [ADRI(0.4, "jump", "happy", t="bra", n="7"), J("arg", "2", 0.75, "facepalm", "sad", facing="left")],
   ("EMPATÓ EN EL ÚLTIMO MINUTO", "LAST-MINUTE EQUALIZER"), fx=["flash", "shake"], meter=100),
 S("Días después le avisaron que su papá había muerto. Tenía veintidós años. Y él mismo contó que desde ahí nunca volvió a ser el mismo.",
   "Days later he was told his father had died. He was twenty-two. And he himself said he was never the same after that.",
   DARK, [ADRI(0.5, "sit", "sad")], ("NUNCA FUE EL MISMO", "NEVER THE SAME"), meter=30),
 S("Empezó a faltar a entrenamientos, a tomar, a desaparecer. El Inter lo terminó dejando ir, y en Brasil volvía una y otra vez a su favela, Vila Cruzeiro.",
   "He started missing training, drinking, disappearing. Inter eventually let him go, and in Brazil he kept going back to his favela, Vila Cruzeiro.",
   FAVELA, [ADRI(0.5, "facepalm", "sad", t="bra", n="10")], ("VOLVIÓ A LA FAVELA", "BACK TO THE FAVELA"), scene="plains"),
 S("En 2024 escribió una carta que dio la vuelta al mundo. Dijo, con sus palabras, que él era el mayor desperdicio del fútbol.",
   "In 2024 he wrote a letter that went around the world. He said, in his own words, that he was football's biggest waste.",
   FAVELA, [ADRI(0.5, "think", "sad", t="bra", n="10")], ("'EL MAYOR DESPERDICIO'", "'THE BIGGEST WASTE'"), scene="plains",
   pop_color="#FF3B30"),
]
MIDCTA = S("Si te está gustando, dale like y suscribite a Fútbol Oculto, que la que viene es la historia más triste de todas.",
           "If you're enjoying this, hit like and subscribe to Football Uncovered, because the next one is the saddest story of all.",
           NIGHT, [J("bra", "10", 0.5, "cheer", "happy")], cta=True)
GAR_ = [
 S("Garrincha nació en Brasil con las piernas torcidas, una más corta que la otra. Los médicos decían que nunca iba a ser deportista.",
   "Garrincha was born in Brazil with crooked legs, one shorter than the other. Doctors said he'd never be an athlete.",
   PAU, [GAR(0.5, "stand", "normal", t="bot", n="")], ("PIERNAS TORCIDAS", "CROOKED LEGS"), scene="pitch"),
 S("Y fue uno de los mejores gambeteadores de la historia. Ganó el Mundial de 1958 con Pelé, y en 1962, con Pelé lesionado, Brasil lo ganó con él como la gran figura.",
   "And he became one of the greatest dribblers ever. He won the 1958 World Cup with Pelé, and in 1962, with Pelé injured, Brazil won it with him as the star.",
   CHILE62, [GAR(0.5, "run", "happy", to=0.75), J("chi", "5", 0.85, "fall", "shock", facing="left")], ("2 MUNDIALES", "2 WORLD CUPS"),
   scene="pitch", fx=["flash"], meter=100),
 S("Le decían la Alegría del Pueblo. Pero fuera de la cancha, el alcohol lo fue destruyendo de a poco.",
   "They called him the Joy of the People. But off the pitch, alcohol slowly destroyed him.",
   SWEDEN58, [GAR(0.5, "sit", "sad")], ("LA ALEGRÍA DEL PUEBLO", "JOY OF THE PEOPLE"), scene="pitch"),
 S("Murió en 1983, con cuarenta y nueve años, pobre y enfermo. En su tumba dice: aquí descansa en paz el que fue la alegría del pueblo.",
   "He died in 1983, at forty-nine, poor and ill. His grave reads: here rests in peace the one who was the joy of the people.",
   GRAVE, [GAR(0.5, "lie", "sleep")], ("MURIÓ SIN NADA", "DIED WITH NOTHING"), scene="plains", meter=20),
]
BEST_ = [
 S("George Best fue la primera estrella de rock del fútbol. Pelo largo, autos rápidos, y un talento que enloquecía a Old Trafford.",
   "George Best was football's first rock star. Long hair, fast cars, and a talent that drove Old Trafford crazy.",
   OLDTRAF, [BEST(0.5, "flex", "smug")], ("LA PRIMERA ROCKSTAR", "THE FIRST ROCKSTAR"), scene="pitch", time="night"),
 S("En 1968 ganó la Copa de Europa con el Manchester United y el Balón de Oro. Tenía veintidós años.",
   "In 1968 he won the European Cup with Manchester United and the Ballon d'Or. He was twenty-two.",
   OLDTRAF, [BEST(0.5, "hold", "happy", prop="trophy")], ("BALÓN DE ORO A LOS 22", "BALLON D'OR AT 22"), fx=["flash"]),
 S("Con veintisiete ya se había ido del United. Y él mismo lo resumió en una frase famosa: gasté mucho dinero en alcohol, mujeres y autos rápidos. El resto lo desperdicié.",
   "At twenty-seven he'd already left United. And he summed it up himself in a famous line: I spent a lot of money on booze, birds and fast cars. The rest I just squandered.",
   CARS, [BEST(0.5, "shrug", "smug")], ("'EL RESTO LO DESPERDICIÉ'", "'THE REST I SQUANDERED'"), scene="night", pop_color="#FF3B30"),
 S("En 2002 le trasplantaron el hígado. Y en 2005 murió, con cincuenta y nueve años.",
   "In 2002 he had a liver transplant. And in 2005 he died, aged fifty-nine.",
   HOSP, [BEST(0.5, "lie", "sleep")], ("TRASPLANTE DE HÍGADO", "LIVER TRANSPLANT"), scene="night", meter=20),
]
D10_ = [
 S("Diego Maradona. En Nápoles era un dios: le dio al Napoli los dos únicos campeonatos de liga que había ganado hasta ese momento.",
   "Diego Maradona. In Naples he was a god: he gave Napoli the only two league titles they had ever won up to then.",
   NAPLES, [D10(0.5, "cheer", "happy")], ("UN DIOS EN NÁPOLES", "A GOD IN NAPLES"), fx=["flash"], meter=100),
 S("Pero en 1991 dio positivo por cocaína en un control. Lo suspendieron quince meses, y se fue de Italia.",
   "But in 1991 he tested positive for cocaine. He was banned for fifteen months, and he left Italy.",
   NAPLES, [D10(0.5, "facepalm", "sad")], ("15 MESES AFUERA", "15-MONTH BAN"), pop_color="#FF3B30"),
 S("Volvió para el Mundial de Estados Unidos 1994. Le hizo un golazo a Grecia y gritó a la cámara con una cara que todavía se recuerda.",
   "He came back for the 1994 World Cup in the USA. He scored a stunner against Greece and screamed into the camera with a face people still remember.",
   USA94, [D10(0.5, "jump", "angry", t="arg")], ("EL GRITO", "THE SCREAM"), fx=["flash", "shake"]),
 S("Después del partido contra Nigeria, una enfermera lo fue a buscar a la cancha para el control antidoping. Dio positivo por efedrina, y lo echaron del Mundial.",
   "After the match against Nigeria, a nurse came onto the pitch to take him to the doping test. He tested positive for ephedrine, and was thrown out of the World Cup.",
   NURSE, [D10(0.4, "wave", "happy", t="arg"), MAN("#FFFFFF", 0.7, "point", "normal", i="nurse", facing="left")],
   ("LO ECHARON DEL MUNDIAL", "THROWN OUT"), fx=["flash"], meter=100),
 S("Y su frase quedó para siempre: me cortaron las piernas.",
   "And his line stayed forever: they cut off my legs.",
   DARK, [D10(0.5, "sit", "sad", t="arg")], ("'ME CORTARON LAS PIERNAS'", "'THEY CUT OFF MY LEGS'"), meter=30),
]
BALO_ = [
 S("Y uno más loco. Octubre de 2011: en la casa de Mario Balotelli tiran fuegos artificiales dentro del baño. La casa se prende fuego y tienen que ir los bomberos.",
   "And a crazier one. October 2011: at Mario Balotelli's house, fireworks are set off inside the bathroom. The house catches fire and firefighters have to come.",
   MANC, [BALO(0.4, "scared", "shock"), MAN("#C62828", 0.75, "point", "angry", i="bombero", facing="left")], ("FUEGO EN EL BAÑO", "BATHROOM FIRE"),
   fx=["flash", "shake"], scene="night"),
 S("Dos días después, el City juega el clásico en la cancha del United. Balotelli hace un gol, levanta la camiseta y abajo tiene otra que dice: ¿por qué siempre yo?",
   "Two days later, City play the derby at United's ground. Balotelli scores, lifts his shirt and underneath there's another one that says: why always me?",
   OT11, [BALO(0.5, "flex", "smug")], ("¿POR QUÉ SIEMPRE YO?", "WHY ALWAYS ME?"), fx=["flash"], meter=100),
 S("El City ganó seis a uno. Pero Balotelli nunca llegó a ser la estrella que todos esperaban, y pasó por más de diez clubes.",
   "City won six one. But Balotelli never became the star everyone expected, and he went through more than ten clubs.",
   OT11, [BALO(0.5, "shrug", "normal")], ("6 A 1", "6-1")),
]
FINAL = [
 S("Ronaldinho, Adriano, Garrincha, Best, Maradona, Balotelli. Todos tuvieron el talento para ser los mejores del mundo. Y algunos lo fueron.",
   "Ronaldinho, Adriano, Garrincha, Best, Maradona, Balotelli. They all had the talent to be the best in the world. And some of them were.",
   NIGHT, [DINHO(0.3, "stand", "normal"), D10(0.5, "stand", "normal", t="arg"), ADRI(0.7, "stand", "normal")], ("TODOS LO TUVIERON", "THEY ALL HAD IT")),
 S("Pero el talento no alcanza: hace falta cabeza, gente que te cuide, y a veces, simplemente, suerte.",
   "But talent isn't enough: you need a strong mind, people who look after you, and sometimes, simply, luck.",
   DARK, [ADRI(0.5, "think", "sad")], ("EL TALENTO NO ALCANZA", "TALENT ISN'T ENOUGH")),
 S("Ahora decime vos: ¿quién fue el talento más desperdiciado de la historia? Dejalo en los comentarios, que acá se arma.",
   "Now you tell me: who was the most wasted talent in history? Drop it in the comments, this one gets heated.",
   NIGHT, [DINHO(0.3, "shrug", "smug"), ADRI(0.7, "point", "smug", facing="left")], ("¿EL MÁS DESPERDICIADO?", "THE MOST WASTED?"), fx=["shake"]),
 S("Dale like, compartilo con ese amigo que dice que Adriano era mejor que Ronaldo, y suscribite a Fútbol Oculto: todos los días, una historia que no te contaron.",
   "Hit like, share it with that friend who says Adriano was better than Ronaldo, and subscribe to Football Uncovered: every day, a story they never told you.",
   NIGHT, [J("bra", "10", 0.4, "wave", "happy")], cta=True),
]

LONG = HOOK + DINHO_ + ADRI_ + [MIDCTA] + GAR_ + BEST_ + D10_ + BALO_ + FINAL


def short(items, mid_after, actor, first=None):
    segs = copy.deepcopy(items)
    if first:
        segs[0] = (first[0], first[1], segs[0][2])
    sc = segs[mid_after][2]
    segs.insert(mid_after + 1, S(*MID_SHORT, sc["ai"], [{**actor, "do": "cheer", "face": "happy", "x": 0.5}], scene=sc["scene"], cta=True))
    last = segs[-1][2]
    segs.append(S(*END_SHORT, last["ai"], [{**actor, "do": "wave", "face": "happy", "x": 0.5}], scene=last["scene"], cta=True))
    return segs


SHORTS = [
 dict(title=("Ronaldinho ganó el Balón de Oro y terminó preso", "Ronaldinho Won the Ballon d'Or and Ended Up in Jail"),
      hook=("DEL BALÓN DE ORO A LA CÁRCEL", "FROM BALLON D'OR TO JAIL"),
      sdesc=("Paraguay, 2020: un pasaporte falso, 32 días en la cárcel y un torneo de fútbol con los presos.",
             "Paraguay, 2020: a fake passport, 32 days in jail and a football tournament with the inmates."),
      comment_q=("¿Lo sabías? ¿Fue injusto o se lo buscó?", "Did you know? Was it unfair or his own fault?"),
      music="sneaky-snitch",
      segs=short([DINHO_[0], DINHO_[3], DINHO_[4], DINHO_[5], DINHO_[6]], 1, DINHO(),
                 first=("Ronaldinho ganó el Balón de Oro y quince años después estaba preso en Paraguay.",
                        "Ronaldinho won the Ballon d'Or and fifteen years later he was in jail in Paraguay."))),
 dict(title=("Le empató a Argentina en el último minuto y días después lo perdió todo", "He Broke Argentina's Hearts, Then Lost Everything"),
      hook=("EL EMPERADOR QUE LO PERDIÓ TODO", "THE EMPEROR WHO LOST IT ALL"),
      sdesc=("Adriano, Copa América 2004: el gol en el último minuto, la muerte de su papá y la carta de 2024.",
             "Adriano, Copa América 2004: the last-minute goal, his father's death and his 2024 letter."),
      comment_q=("¿Adriano pudo ser mejor que Ronaldo?", "Could Adriano have been better than Ronaldo?"),
      music="volatile-reaction",
      segs=short([ADRI_[1], ADRI_[2], ADRI_[3], ADRI_[4]], 1, ADRI())),
 dict(title=("Se le prendió fuego la casa y 2 días después humilló al United", "His House Caught Fire, 2 Days Later He Humiliated United"),
      hook=("¿POR QUÉ SIEMPRE YO?", "WHY ALWAYS ME?"),
      sdesc=("Balotelli, octubre de 2011: fuegos artificiales en el baño, los bomberos y el 6-1 en Old Trafford.",
             "Balotelli, October 2011: fireworks in the bathroom, firefighters and the 6-1 at Old Trafford."),
      comment_q=("¿El jugador más loco de la historia?", "The craziest player ever?"),
      music="jaunty-gumption",
      segs=short([BALO_[0], BALO_[1], BALO_[2]], 0, BALO())),
]

HASH_ES = ["#futbol", "#ronaldinho", "#adriano", "#maradona", "#garrincha", "#georgebest", "#balotelli", "#historiadelfutbol",
           "#curiosidades", "#polemica", "#brasil", "#argentina", "#datoscuriosos", "#futboloculto"]
HASH_EN = ["#football", "#soccer", "#ronaldinho", "#adriano", "#maradona", "#garrincha", "#georgebest", "#balotelli",
           "#footballhistory", "#facts", "#brazil", "#argentina", "#funfacts", "#footballuncovered"]
META = {
 "es": dict(id="2026-12-18-perdieron-todo", channel="futbol-es", title="Eran los mejores del mundo... y lo perdieron todo",
            hook="LO PERDIERON TODO", thumbnail_text="¡PRESO!", thumb_text=["DEL BALÓN DE ORO", "A LA CÁRCEL"],
            comment_q="¿Quién fue el talento más desperdiciado de la historia?",
            description=("Ronaldinho preso en Paraguay, Adriano y la favela, Garrincha y sus piernas torcidas, George Best y el hígado, "
                         "Maradona y la enfermera del Mundial 94, y Balotelli con los fuegos artificiales en el baño. Historias reales de "
                         "cracks que lo tuvieron todo y lo perdieron."),
            hashtags=HASH_ES,
            tags=["ronaldinho preso", "ronaldinho paraguay", "ronaldinho carcel", "adriano emperador", "adriano favela", "adriano copa america 2004",
                  "garrincha", "george best", "maradona doping 1994", "maradona enfermera", "maradona napoli", "balotelli why always me",
                  "balotelli fuegos artificiales", "futbolistas que lo perdieron todo", "talentos desperdiciados", "historias del futbol",
                  "curiosidades del futbol", "futbolistas arruinados", "polemicas del futbol", "futbol oculto"]),
 "en": dict(id="2026-12-18-perdieron-todo", channel="futbol-en", title="They Were the Best in the World... Then Lost Everything",
            hook="THEY LOST EVERYTHING", thumbnail_text="JAILED!", thumb_text=["BALLON D'OR", "TO JAIL"],
            comment_q="Who was the most wasted talent in football history?",
            description=("Ronaldinho jailed in Paraguay, Adriano and the favela, Garrincha's crooked legs, George Best's liver, "
                         "Maradona and the 1994 World Cup nurse, and Balotelli's bathroom fireworks. True stories of stars who had it all and lost it."),
            hashtags=HASH_EN,
            tags=["ronaldinho jail", "ronaldinho paraguay", "ronaldinho prison", "adriano emperor", "adriano favela", "adriano copa america 2004",
                  "garrincha", "george best", "maradona doping 1994", "maradona nurse", "maradona napoli", "balotelli why always me",
                  "balotelli fireworks", "footballers who lost everything", "wasted talents", "football stories",
                  "football facts", "biggest wasted talent", "football controversies", "football uncovered"]),
}


def main():
    for li, lang in enumerate(("es", "en")):
        m = META[lang]
        segs = build(LONG, li)
        d = {"id": m["id"], "channel": m["channel"], "engine": "stickman", "title": m["title"], "hook": m["hook"],
             "thumbnail_text": m["thumbnail_text"], "music": "volatile-reaction", "voice_rate": "+4%" if lang == "es" else "+0%",
             "comment_q": m["comment_q"],
             "stick_thumb": {"scene": "stadium", "text": m["thumb_text"],
                             "actors": [MAN("#FF8F00", 0.62, "scared", "shock", i="dinho"), COP(0.88, facing="left")]},
             "description": m["description"], "hashtags": m["hashtags"], "tags": m["tags"], "segments": segs, "shorts": []}
        for sh in SHORTS:
            d["shorts"].append({"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li],
                                "comment_q": sh["comment_q"][li], "music": sh["music"], "segments": build(sh["segs"], li)})
        fn = ROOT / f"{m['channel']}-perdieron-todo.json"
        fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, len(segs), sum(len(s["text"].split()) for s in segs), [len(s["segments"]) for s in d["shorts"]],
              len({s["ai"] for s in segs}), "fondos", len(",".join(m["tags"])), len(m["title"]))


if __name__ == "__main__":
    main()

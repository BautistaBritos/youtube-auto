"""Fútbol Oculto / Football Uncovered: Los secretos más locos de los Mundiales (video largo + 3 Shorts).

Todo con datos reales y verificables; nada de imágenes de transmisiones (fondos ilustrados por IA + stickmen).
"""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "pruebas"

TEAMS = {
    "arg": ("#75AADB", {"stripe": "#FFFFFF", "shorts": "#141414"}),
    "eng": ("#FFFFFF", {"shorts": "#1A237E", "numcol": "#1A237E"}),
    "uru": ("#5CBFEB", {"shorts": "#141414"}),
    "bra": ("#FFDF00", {"shorts": "#1E4FC2", "numcol": "#1E8C3A"}),
    "bra50": ("#FFFFFF", {"shorts": "#FFFFFF", "numcol": "#1E4FC2"}),
    "ger": ("#FFFFFF", {"shorts": "#141414", "numcol": "#141414"}),
    "ita": ("#1E63C8", {"shorts": "#FFFFFF"}),
    "fra": ("#1F3A93", {"shorts": "#FFFFFF"}),
    "kuw": ("#FFFFFF", {"shorts": "#1565C0", "numcol": "#1565C0"}),
    "chi": ("#D52B1E", {"shorts": "#1A3C8F"}),
    "tur": ("#FFFFFF", {"shorts": "#FFFFFF", "numcol": "#E30A17"}),
    "kor": ("#D32F2F", {"shorts": "#1A237E"}),
    "gha": ("#FFFFFF", {"shorts": "#FFFFFF", "numcol": "#141414"}),
    "slv": ("#0F47AF", {"shorts": "#FFFFFF"}),
    "hon": ("#FFFFFF", {"shorts": "#0F47AF", "numcol": "#0F47AF"}),
    "ref": ("#141414", {"shorts": "#141414", "numcol": "#FFFFFF"}),
    # clubes, con el dibujo real de la camiseta (pattern: stripes, hoops, band, sash, center)
    "bar": ("#A50044", {"stripe": "#004D98", "shorts": "#004D98", "numcol": "#FFD400", "socks": "#004D98"}),
    "rma": ("#FFFFFF", {"shorts": "#FFFFFF", "numcol": "#1A237E", "socks": "#FFFFFF"}),
    "mia": ("#F7B5CD", {"shorts": "#141414", "numcol": "#141414", "socks": "#F7B5CD"}),
    "ans": ("#FFD200", {"shorts": "#1C3F94", "numcol": "#1C3F94", "socks": "#FFD200"}),
    "mun": ("#DA291C", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#141414"}),
    "mci": ("#6CABDD", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#6CABDD"}),
    "psg": ("#1A2A5A", {"stripe": "#C8102E", "pattern": "center", "shorts": "#1A2A5A", "numcol": "#FFFFFF"}),
    "boc": ("#0B3D91", {"stripe": "#FFD100", "pattern": "band", "shorts": "#0B3D91", "numcol": "#FFD100", "socks": "#0B3D91"}),
    "riv": ("#FFFFFF", {"stripe": "#E1001A", "pattern": "sash", "shorts": "#141414", "numcol": "#141414"}),
    "juv": ("#FFFFFF", {"stripe": "#141414", "shorts": "#141414", "numcol": "#141414"}),
    "mil": ("#D50000", {"stripe": "#141414", "shorts": "#FFFFFF", "numcol": "#FFFFFF"}),
    "int": ("#0A3D91", {"stripe": "#141414", "shorts": "#141414", "numcol": "#FFFFFF"}),
    "atm": ("#FFFFFF", {"stripe": "#CB3524", "shorts": "#1A2A5A", "numcol": "#1A2A5A"}),
    "liv": ("#C8102E", {"shorts": "#C8102E", "numcol": "#FFFFFF", "socks": "#C8102E"}),
    "che": ("#034694", {"shorts": "#034694", "numcol": "#FFFFFF", "socks": "#FFFFFF"}),
    "ars": ("#EF0107", {"sleeves": "#FFFFFF", "shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#FFFFFF"}),
    "bay": ("#DC052D", {"shorts": "#FFFFFF", "numcol": "#FFFFFF", "socks": "#DC052D"}),
    "cel": ("#FFFFFF", {"stripe": "#0B8A3E", "pattern": "hoops", "shorts": "#FFFFFF"}),
    "fla": ("#C8102E", {"stripe": "#141414", "pattern": "hoops", "shorts": "#FFFFFF", "numcol": "#FFFFFF"}),
    "nap": ("#12A0D7", {"shorts": "#FFFFFF", "numcol": "#FFFFFF"}),
    "por": ("#C8102E", {"shorts": "#1E6B3A", "numcol": "#FFD400", "socks": "#C8102E"}),
    "esp": ("#C60B1E", {"shorts": "#1A237E", "numcol": "#FFD400", "socks": "#1A237E"}),
}

def add_teams(d):
    """Suma equipos sin pisar los que ya tienen la camiseta bien dibujada."""
    for k, v in d.items():
        TEAMS.setdefault(k, v)


# cómo se ve cada jugador (se aplica solo según el "id" del muñeco): pelo, peinado y barba
LOOKS = {
    "messi": {"hair": "#5D4037", "beard": "#5D4037"},
    "cr7": {"hair": "#1B1B1B", "hairstyle": "slick"}, "cristiano": {"hair": "#1B1B1B", "hairstyle": "slick"},
    "mbappe": {"hair": "#1B1B1B", "hairstyle": "buzz"},
    "lamine": {"hair": "#1B1B1B", "hairstyle": "buzz"},
    "neymar": {"hair": "#3E2723", "hairstyle": "slick", "beard": "#3E2723"},
    "kane": {"hair": "#8D6E63"},
    "haaland": {"hair": "#F2D16B", "hairstyle": "bun"},
    "diego": {"hair": "#1B1B1B", "hairstyle": "curly"}, "maradona": {"hair": "#1B1B1B", "hairstyle": "curly"},
    "ronaldinho": {"hair": "#1B1B1B", "hairstyle": "long"}, "dinho": {"hair": "#1B1B1B", "hairstyle": "long"},
    "dibu": {"hair": "#3E2723", "beard": "#3E2723"},
    "tevez": {"hair": "#1B1B1B"},
    "zidane": {"hair": "#5D4037", "hairstyle": "bald"},
    "pele": {"hair": "#1B1B1B", "hairstyle": "buzz"},
    "adriano": {"hair": "#1B1B1B", "hairstyle": "buzz"},
    "balo": {"hair": "#1B1B1B", "hairstyle": "slick"},
    "garrincha": {"hair": "#1B1B1B", "hairstyle": "curly"},
    "best": {"hair": "#3E2723", "hairstyle": "long"},
    "just": {"hair": "#8D6E63"},
    "hakan": {"hair": "#3E2723", "hairstyle": "buzz"},
    "suarez": {"hair": "#1B1B1B", "beard": "#1B1B1B"},
    "modric": {"hair": "#A1887F", "hairstyle": "long"},
    "ferguson": {"hair": "#E0E0E0", "hairstyle": "buzz"},
}


def J(team, num="", x=0.5, do="stand", face="normal", **k):
    cloth, kit = TEAMS[team]
    return {"id": f"{team}{num}", "type": "stickman", "outfit": "jersey", "band": "none", "cloth": cloth,
            "kit": {**kit, "num": num}, "x": x, "do": do, "face": face, **k}


def REF(x=0.5, do="stand", face="normal", **k):
    return J("ref", "", x, do, face, **k)


def MAN(cloth="#5D4037", x=0.5, do="stand", face="normal", i="man", **k):
    return {"id": i, "type": "stickman", "outfit": "suit", "band": "none", "cloth": cloth, "x": x, "do": do, "face": face, **k}


# fondos (se reutilizan: la caché por prompt ahorra imágenes del cupo gratis)
NIGHT = "football stadium at night with bright floodlights and crowd in the stands, green pitch"
STAD30 = "old 1930s football stadium in Montevideo with concrete stands full of crowd wearing hats, sunny day, green pitch"
BALLS = "two old brown leather 1930s footballs lying on the grass of a football pitch, old stadium stands behind"
BANK = "old Italian bank vault with a heavy round steel door, 1940s, dim light"
BEDROOM = "cozy 1940s Italian bedroom with a wooden bed and a shoebox under the bed, night lamp"
MARACANA = "huge round football stadium in Rio de Janeiro in 1950, packed with a giant crowd, sunny day, green pitch"
SILENT = "huge empty round stadium stands after a match, papers on the seats, sunset, sad atmosphere"
NEWS = "old 1950s newspaper printing room with stacks of newspapers and printing machines"
LONDON = "1960s London street with red double decker bus and old buildings, rainy day"
EXPO = "grand old London exhibition hall with an empty glass display case on a pedestal, red carpet, 1960s"
SUBURB = "quiet suburban London street with small houses, front gardens and hedges, morning"
WEMBLEY = "old 1960s English football stadium with two white towers, crowd in the stands, cloudy day, green pitch"
CARPET = "red carpet and royal box seats beside a 1960s football pitch, stadium stands behind"
TRAFFIC = "1960s London street at dusk with a traffic light glowing amber, old cars, wet road"
SANTIAGO = "1960s football stadium in Santiago de Chile with the Andes mountains behind, crowd, sunny day"
GOAL = "close view of a football goal with the white goal line on the grass and the crossbar above, stadium behind"
SPAIN82 = "1980s Spanish football stadium at night with floodlights, crowd waving flags"
TOWN = "1960s Central American town square with palm trees and colonial buildings, dusk, tense atmosphere"
RIO83 = "empty office at night in Rio de Janeiro with a broken glass display case, moonlight through the window"
KOREA = "modern football stadium in South Korea in 2002, crowd dressed in red in the stands, daytime"
INDIA = "1950s Indian city with old colonial buildings and a dusty football field, sunny day"
BERLIN = "big modern football stadium in Berlin at night, floodlights, crowd, a golden trophy on a pedestal by the pitch"
SA10 = "football stadium in South Africa at night in 2010, colorful crowd with plastic horns, floodlights"
AZTECA = "giant football stadium in Mexico City in 1986, packed crowd, sunny day, green pitch"
AUCTION = "elegant auction house room with a wooden podium and rows of chairs, spotlight on a glass case"


def S(es, en, ai=NIGHT, actors=(), pop=None, **k):
    d = {"ai": ai, "scene": k.pop("scene", "stadium"), "cam": k.pop("cam", "close"), "actors": list(actors), **k}
    if pop:
        d["pop"] = pop
    return (es, en, d)


HOOK = [
 S("Un perro encontró la Copa del Mundo. Un árbitro inventó las tarjetas mirando un semáforo. Y un jeque cambió un resultado desde la tribuna.",
   "A dog found the World Cup. A referee invented red cards by looking at a traffic light. And a sheikh changed a result from the stands.",
   NIGHT, [REF(0.35, "hold", "smug", prop="red"), J("arg", "10", 0.65, "scared", "shock")],
   ("SECRETOS DEL MUNDIAL", "WORLD CUP SECRETS"), cam="zoom_in", fx=["flash"], meter=100),
 S("Todo esto pasó de verdad. Estos son los secretos más locos de la historia de los Mundiales.",
   "All of this really happened. These are the craziest secrets in World Cup history.",
   NIGHT, [J("bra", "10", 0.35, "cheer", "happy"), J("eng", "9", 0.65, "think")], ("TODO ES REAL", "ALL TRUE")),
 S("Y quedate hasta el final, porque el último es el más polémico de todos.",
   "And stay until the end, because the last one is the most controversial of all.",
   NIGHT, [J("arg", "10", 0.5, "point", "smug")], ("EL ÚLTIMO ES POLÉMICO", "THE LAST ONE IS WILD")),
]

PELOTAS = [
 S("Arrancamos en 1930, en el primer Mundial de la historia, en Uruguay.",
   "We start in 1930, at the very first World Cup, in Uruguay.",
   STAD30, [J("uru", "9", 0.5, "wave", "happy")], ("URUGUAY 1930", "URUGUAY 1930"), scene="pitch"),
 S("Solo fueron trece selecciones. Y las europeas tuvieron que viajar unas dos semanas en barco.",
   "Only thirteen teams went. And the European ones had to travel about two weeks by ship.",
   "1930s ocean liner ship sailing on the Atlantic ocean, blue sky, seagulls", [J("fra", "7", 0.45, "lie", "sad")],
   ("2 SEMANAS EN BARCO", "2 WEEKS BY SHIP"), scene="sea"),
 S("La final fue Uruguay contra Argentina. Y antes de empezar, se pelearon... por la pelota.",
   "The final was Uruguay versus Argentina. And before kickoff, they fought... over the ball.",
   STAD30, [J("uru", "9", 0.3, "point", "angry"), J("arg", "10", 0.7, "point", "angry", facing="left")],
   ("¿CON QUÉ PELOTA?", "WHICH BALL?"), scene="pitch", fx=["shake"]),
 S("Cada equipo quería jugar con su propia pelota. Y nadie aflojaba.",
   "Each team wanted to play with its own ball. And nobody would back down.",
   BALLS, [J("uru", "9", 0.3, "hold", "angry", prop="ball"), J("arg", "10", 0.7, "hold", "angry", prop="ball", facing="left")],
   scene="pitch"),
 S("La solución fue salomónica: un tiempo con la pelota argentina y el otro con la uruguaya.",
   "The solution: one half with the Argentine ball, the other with the Uruguayan one.",
   BALLS, [REF(0.5, "shrug", "normal")], ("UN TIEMPO CADA UNO", "ONE HALF EACH"), scene="pitch"),
 S("Primer tiempo, pelota argentina: Argentina se fue al descanso ganando dos a uno.",
   "First half, Argentine ball: Argentina went into halftime leading two to one.",
   STAD30, [J("arg", "10", 0.5, "cheer", "happy")], ("ARG 2 - 1 URU", "ARG 2 - 1 URU"), scene="pitch"),
 S("Segundo tiempo, pelota uruguaya: Uruguay lo dio vuelta y ganó cuatro a dos.",
   "Second half, Uruguayan ball: Uruguay turned it around and won four to two.",
   STAD30, [J("uru", "9", 0.35, "cheer", "happy"), J("arg", "10", 0.7, "facepalm", "sad")], ("URU 4 - 2 ARG", "URU 4 - 2 ARG"),
   scene="pitch", fx=["flash"]),
 S("¿Fue por la pelota? Nunca lo vamos a saber. Pero en el Río de la Plata se discute hasta hoy.",
   "Was it the ball? We'll never know. But around the River Plate, people still argue about it.",
   STAD30, [J("uru", "9", 0.3, "smug", "smug"), J("arg", "10", 0.7, "shrug", "angry", facing="left")], scene="pitch"),
]

CAJA = [
 S("Ahora, la copa. La primera se llamaba Jules Rimet, por el presidente de la FIFA que inventó el Mundial.",
   "Now, the trophy. The first one was called the Jules Rimet, after the FIFA president who created the World Cup.",
   EXPO, [MAN("#37474F", 0.45, "point", "happy")], ("COPA JULES RIMET", "JULES RIMET TROPHY"), scene="plains"),
 S("En la Segunda Guerra Mundial la copa estaba en Italia, que había ganado el Mundial de 1938.",
   "During World War Two, the trophy was in Italy, which had won the 1938 World Cup.",
   BANK, [J("ita", "8", 0.5, "hold", "happy", prop="trophy")], ("ITALIA 1938", "ITALY 1938"), scene="plains"),
 S("Y el vicepresidente de la FIFA, Ottorino Barassi, tenía miedo de que los nazis se la llevaran.",
   "And FIFA's vice president, Ottorino Barassi, feared the Nazis would take it.",
   BANK, [MAN("#263238", 0.45, "scared", "scared", i="barassi")], ("MIEDO A LOS NAZIS", "FEAR OF THE NAZIS"), scene="plains"),
 S("Así que la sacó del banco, la metió en una caja de zapatos... y la escondió debajo de su cama.",
   "So he took it out of the bank, put it in a shoebox... and hid it under his bed.",
   BEDROOM, [MAN("#263238", 0.45, "hold", "smug", prop="trophy", i="barassi")], ("EN UNA CAJA DE ZAPATOS", "IN A SHOEBOX"),
   scene="plains", time="night"),
 S("La copa más famosa del planeta pasó la guerra al lado de unas pantuflas.",
   "The most famous trophy on the planet spent the war next to a pair of slippers.",
   BEDROOM, [MAN("#263238", 0.45, "sleep", "sleep", i="barassi")], ("ESCONDIDA", "HIDDEN"), scene="plains", time="night"),
 S("No hubo Mundial ni en 1942 ni en 1946. El fútbol volvió recién en 1950, en Brasil.",
   "There was no World Cup in 1942 or 1946. Football only came back in 1950, in Brazil.",
   MARACANA, [J("bra50", "9", 0.5, "cheer", "happy")], ("BRASIL 1950", "BRAZIL 1950"), scene="pitch"),
]

MARACANAZO = [
 S("Y ahí pasó la tragedia más grande del fútbol brasileño: el Maracanazo.",
   "And that's when the biggest tragedy in Brazilian football happened: the Maracanazo.",
   MARACANA, [J("bra50", "9", 0.5, "scared", "shock")], ("EL MARACANAZO", "THE MARACANAZO"), scene="pitch", fx=["flash"]),
 S("Brasil había construido el estadio más grande del mundo: el Maracaná.",
   "Brazil had built the biggest stadium in the world: the Maracanã.",
   MARACANA, [J("bra50", "9", 0.45, "point", "happy")], ("EL MÁS GRANDE", "THE BIGGEST"), scene="pitch", cam="zoom_out"),
 S("En el último partido, a Brasil le alcanzaba con empatar contra Uruguay para ser campeón.",
   "In the last match, Brazil only needed a draw against Uruguay to be champions.",
   MARACANA, [J("bra50", "9", 0.3, "flex", "smug"), J("uru", "7", 0.7, "think", "normal", facing="left")],
   ("LE ALCANZABA EL EMPATE", "A DRAW WAS ENOUGH"), scene="pitch"),
 S("Los diarios ya lo daban campeón, y había festejos preparados en todo el país.",
   "Newspapers already called them champions, and parties were ready all over the country.",
   NEWS, [MAN("#455A64", 0.45, "hold", "happy", i="periodista")], ("¡CAMPEONES!", "CHAMPIONS!"), scene="plains"),
 S("Había casi doscientas mil personas en la cancha. Un récord que nunca se volvió a romper.",
   "There were almost two hundred thousand people in the stadium. A record that has never been broken.",
   MARACANA, [J("bra50", "9", 0.5, "cheer", "happy")], ("200.000 PERSONAS", "200,000 PEOPLE"), scene="pitch", cam="zoom_out"),
 S("Brasil hizo el primer gol y el Maracaná explotó.",
   "Brazil scored first and the Maracanã exploded.",
   MARACANA, [J("bra50", "9", 0.5, "jump", "happy")], ("1 - 0", "1 - 0"), scene="pitch", fx=["shake"]),
 S("Pero Uruguay lo empató. Y a once minutos del final, Ghiggia hizo el segundo.",
   "But Uruguay equalized. And with eleven minutes left, Ghiggia scored the second.",
   MARACANA, [J("uru", "7", 0.35, "cheer", "happy"), J("bra50", "1", 0.72, "scared", "shock", facing="left")],
   ("1 - 2", "1 - 2"), scene="pitch", fx=["flash"]),
 S("Doscientas mil personas en silencio. Ghiggia dijo después: solo tres personas callaron al Maracaná: Frank Sinatra, el Papa y yo.",
   "Two hundred thousand people went silent. Ghiggia later said: only three people silenced the Maracanã: Frank Sinatra, the Pope and me.",
   SILENT, [J("uru", "7", 0.5, "smug", "smug")], ("SINATRA, EL PAPA Y YO", "SINATRA, THE POPE AND ME"), scene="plains", time="sunset"),
 S("Brasil quedó tan traumado que dejó de usar su camiseta blanca. Por eso hoy juega de amarillo.",
   "Brazil was so traumatized it stopped wearing its white shirt. That's why it plays in yellow today.",
   MARACANA, [J("bra50", "9", 0.3, "facepalm", "sad"), J("bra", "10", 0.7, "cheer", "happy")],
   ("ADIÓS CAMISETA BLANCA", "GOODBYE WHITE SHIRT"), scene="pitch"),
 S("La nueva salió de un concurso, y la dibujó un chico de diecinueve años de la frontera con Uruguay.",
   "The new one came from a contest, and it was drawn by a nineteen year old from the border with Uruguay.",
   NEWS, [J("bra", "10", 0.5, "think", "happy", icon="idea")], ("UN CONCURSO", "A CONTEST"), scene="plains"),
 S("El detalle polémico: años después, ese chico confesó que era hincha... de Uruguay.",
   "The controversial detail: years later, he admitted he was a fan... of Uruguay.",
   NEWS, [J("bra", "10", 0.5, "facepalm", "shock")], ("¡HINCHA DE URUGUAY!", "A URUGUAY FAN!"), scene="plains",
   fx=["flash"], pop_color="#FF3B30"),
]

PICKLES = [
 S("Saltamos a 1966. Inglaterra organiza el Mundial... y cuatro meses antes, alguien se roba la copa.",
   "We jump to 1966. England hosts the World Cup... and four months before, someone steals the trophy.",
   EXPO, [MAN("#1A237E", 0.4, "scared", "shock", i="poli")], ("ROBARON LA COPA", "THE CUP WAS STOLEN"), scene="plains", fx=["flash"]),
 S("La estaban mostrando en una exposición en Londres, y desapareció de la vitrina un domingo.",
   "It was on display at an exhibition in London, and it vanished from its case one Sunday.",
   LONDON, [MAN("#1A237E", 0.45, "think", i="poli")], ("LONDRES, 1966", "LONDON, 1966"), scene="plains"),
 S("Pidieron rescate. Y la policía no encontraba nada.",
   "Someone demanded a ransom. And the police found nothing.",
   LONDON, [MAN("#1A237E", 0.45, "facepalm", "sad", i="poli")], ("PIDIERON RESCATE", "A RANSOM DEMAND"), scene="plains"),
 S("Una semana después, un hombre llamado David sacó a pasear a su perro, Pickles.",
   "A week later, a man named David took his dog Pickles for a walk.",
   SUBURB, [MAN("#5D4037", 0.3, "walk", to=0.5, i="dave"), {"id": "pickles", "type": "dog", "x": 0.55, "do": "walk", "to": 0.75}],
   ("PICKLES", "PICKLES"), scene="plains"),
 S("Pickles olfateó un paquete envuelto en diario al lado de un auto. Adentro estaba la Copa del Mundo.",
   "Pickles sniffed a package wrapped in newspaper next to a car. Inside was the World Cup.",
   SUBURB, [MAN("#5D4037", 0.35, "hold", "shock", prop="trophy", i="dave"), {"id": "pickles", "type": "dog", "x": 0.7, "do": "idle"}],
   ("¡LA COPA!", "THE CUP!"), scene="plains", fx=["flash"]),
 S("Pickles se hizo famoso: salió en la tele y lo invitaron al festejo cuando Inglaterra salió campeona.",
   "Pickles became famous: he was on TV and was invited to the party when England won the World Cup.",
   WEMBLEY, [{"id": "pickles", "type": "dog", "x": 0.4, "do": "idle"}, J("eng", "6", 0.65, "cheer", "happy")],
   ("PERRO CAMPEÓN", "CHAMPION DOG"), scene="pitch"),
]

SANTIAGO_ = [
 S("Pero antes de ese Mundial hay que hablar de un árbitro inglés: Ken Aston.",
   "But before that World Cup, we need to talk about an English referee: Ken Aston.",
   SANTIAGO, [REF(0.5, "stand", "normal")], ("KEN ASTON", "KEN ASTON"), scene="pitch"),
 S("En 1962 dirigió Chile contra Italia, un partido que pasó a la historia como la Batalla de Santiago.",
   "In 1962 he refereed Chile versus Italy, a match that went down in history as the Battle of Santiago.",
   SANTIAGO, [J("chi", "5", 0.3, "flex", "angry"), J("ita", "4", 0.7, "flex", "angry", facing="left")],
   ("LA BATALLA DE SANTIAGO", "THE BATTLE OF SANTIAGO"), scene="pitch", fx=["shake"]),
 S("La primera falta fuerte llegó a los doce segundos. Hubo piñas, patadas, y la policía tuvo que entrar a la cancha varias veces.",
   "The first nasty foul came after twelve seconds. There were punches, kicks, and police had to come onto the pitch several times.",
   SANTIAGO, [J("chi", "5", 0.3, "throw", "angry"), J("ita", "4", 0.7, "fall", "shock", facing="left")],
   ("PIÑAS Y PATADAS", "PUNCHES AND KICKS"), scene="pitch", fx=["shake"]),
 S("Y Aston no tenía tarjetas. Para echar a un jugador, tenía que convencerlo de que se fuera.",
   "And Aston had no cards. To send a player off, he had to convince him to leave.",
   SANTIAGO, [REF(0.35, "point", "angry"), J("ita", "4", 0.7, "shrug", "smug", facing="left")], ("SIN TARJETAS", "NO CARDS"), scene="pitch"),
]

TARJETAS = [
 S("Volvemos a 1966. Cuartos de final: Inglaterra contra Argentina. El árbitro era alemán y no hablaba español.",
   "Back to 1966. Quarterfinal: England versus Argentina. The referee was German and spoke no Spanish.",
   WEMBLEY, [J("eng", "9", 0.25, "stand"), REF(0.5, "think"), J("arg", "10", 0.75, "stand", facing="left")],
   ("INGLATERRA vs ARGENTINA", "ENGLAND vs ARGENTINA"), scene="pitch"),
 S("Expulsó al capitán argentino, Antonio Rattín. Y Rattín no entendía por qué.",
   "He sent off Argentina's captain, Antonio Rattín. And Rattín had no idea why.",
   WEMBLEY, [REF(0.35, "point", "angry"), J("arg", "10", 0.65, "shrug", "shock", facing="left")], ("¿POR QUÉ?", "WHY?"), scene="pitch"),
 S("Se negó a salir durante varios minutos. Y cuando por fin se fue, se sentó en la alfombra roja reservada para la Reina.",
   "He refused to leave for several minutes. And when he finally did, he sat on the red carpet reserved for the Queen.",
   CARPET, [J("arg", "10", 0.5, "sit", "smug")], ("EN LA ALFOMBRA DE LA REINA", "ON THE QUEEN'S CARPET"), scene="plains"),
 S("Encima, al otro día, dos ingleses, los hermanos Charlton, se enteraron por el diario de que también los habían amonestado.",
   "On top of that, the next day, two English players, the Charlton brothers, found out from the newspaper that they had been booked too.",
   NEWS, [J("eng", "5", 0.35, "hold", "shock"), J("eng", "9", 0.65, "facepalm", "shock")], ("SE ENTERARON POR EL DIARIO", "FOUND OUT FROM THE PAPER"),
   scene="plains"),
 S("Ken Aston, que ahora era el jefe de los árbitros, pensó: tiene que haber algo que entienda todo el mundo, hable el idioma que hable.",
   "Ken Aston, now the head of referees, thought: there has to be something everyone understands, whatever language they speak.",
   LONDON, [REF(0.5, "think", "normal", icon="?")], ("UN IDIOMA UNIVERSAL", "A UNIVERSAL LANGUAGE"), scene="plains"),
 S("Manejando por Londres, frenó en un semáforo. Amarillo: cuidado. Rojo: frená.",
   "Driving through London, he stopped at a traffic light. Yellow: careful. Red: stop.",
   TRAFFIC, [REF(0.35, "point", "shock")], ("AMARILLO Y ROJO", "YELLOW AND RED"), scene="plains",
   props=[{"type": "traffic", "x": 0.72}], time="sunset"),
 S("Así nacieron las tarjetas amarilla y roja. Se usaron por primera vez en el Mundial de México 1970.",
   "That's how yellow and red cards were born. They were first used at the 1970 World Cup in Mexico.",
   AZTECA, [REF(0.35, "hold", "smug", prop="yellow"), REF(0.65, "hold", "smug", prop="red", facing="left", id="ref2")],
   ("MÉXICO 1970", "MEXICO 1970"), scene="pitch", fx=["flash"]),
 S("Y el dato más loco: en todo ese Mundial no hubo ni una sola tarjeta roja.",
   "And the craziest part: in that entire World Cup, there wasn't a single red card.",
   AZTECA, [REF(0.5, "shrug", "smug", prop="red")], ("CERO ROJAS", "ZERO RED CARDS"), scene="pitch", pop_color="#FF3B30"),
]

FANTASMA = [
 S("La final del 66, Inglaterra contra Alemania, también terminó en escándalo.",
   "The 1966 final, England versus Germany, also ended in scandal.",
   WEMBLEY, [J("eng", "10", 0.3, "stand"), J("ger", "5", 0.7, "stand", facing="left")], ("LA FINAL DEL 66", "THE 1966 FINAL"), scene="pitch"),
 S("En el alargue, un remate de Geoff Hurst pegó en el travesaño, picó en la línea... y salió.",
   "In extra time, a shot by Geoff Hurst hit the crossbar, bounced on the line... and came out.",
   GOAL, [J("eng", "10", 0.3, "point", "shock")], ("¿ENTRÓ?", "WAS IT IN?"), scene="pitch",
   props=[{"type": "goal", "x": 0.72}], fx=["shake"]),
 S("El juez de línea dijo que había entrado. Gol. Inglaterra ganó cuatro a dos y fue campeón del mundo.",
   "The linesman said it was in. Goal. England won four to two and became world champions.",
   WEMBLEY, [J("eng", "10", 0.35, "hold", "happy", prop="trophy"), J("ger", "5", 0.7, "facepalm", "angry", facing="left")],
   ("ENG 4 - 2 GER", "ENG 4 - 2 GER"), scene="pitch", fx=["flash"]),
 S("Ese juez de línea era de Azerbaiyán. Y hoy el estadio nacional de su país lleva su nombre.",
   "That linesman was from Azerbaijan. And today his country's national stadium is named after him.",
   NIGHT, [REF(0.5, "flex", "smug")], ("TIENE UN ESTADIO", "HE GOT A STADIUM"), scene="stadium"),
 S("En Alemania, hasta hoy, juran que esa pelota nunca entró.",
   "In Germany, to this day, they swear that ball never went in.",
   GOAL, [J("ger", "5", 0.4, "shrug", "angry")], ("NUNCA ENTRÓ", "IT NEVER WENT IN"), scene="pitch", props=[{"type": "goal", "x": 0.74}]),
]

MIDCTA = S("¡Ey! Si te está gustando, suscribite a Fútbol Oculto y dale like: todavía falta lo más polémico.",
           "Hey! If you're enjoying this, subscribe to Football Uncovered and hit like: the most controversial part is still coming.",
           NIGHT, [J("arg", "10", 0.3, "cheer", "happy")], cta=True)

KUWAIT = [
 S("Mundial de España, 1982. Francia le gana tres a uno a Kuwait, y hace el cuarto.",
   "Spain 1982. France is beating Kuwait three to one, and scores a fourth.",
   SPAIN82, [J("fra", "12", 0.35, "cheer", "happy"), J("kuw", "1", 0.7, "facepalm", "sad", facing="left")], ("ESPAÑA 1982", "SPAIN 1982")),
 S("Pero los de Kuwait se quejan: se habían quedado quietos porque escucharon un silbato... que vino de la tribuna.",
   "But Kuwait's players complain: they had stopped because they heard a whistle... that came from the stands.",
   SPAIN82, [J("kuw", "5", 0.4, "point", "angry")], ("¡UN SILBATO!", "A WHISTLE!")),
 S("Entonces baja a la cancha el jeque Fahad, presidente de la federación de Kuwait, y amenaza con llevarse al equipo.",
   "Then Sheikh Fahad, head of Kuwait's football federation, walks onto the pitch and threatens to pull his team off.",
   SPAIN82, [MAN("#ECEFF1", 0.3, "walk", "angry", to=0.45, i="jeque"), REF(0.7, "scared", "shock", facing="left")],
   ("¡BAJÓ EL JEQUE!", "THE SHEIKH CAME DOWN!"), fx=["shake"]),
 S("Y el árbitro... anuló el gol.",
   "And the referee... disallowed the goal.",
   SPAIN82, [REF(0.5, "shrug", "scared")], ("GOL ANULADO", "GOAL DISALLOWED"), pop_color="#FF3B30", fx=["flash"]),
 S("Un dirigente bajó de la tribuna y le cambió el resultado a un partido del Mundial.",
   "An official walked down from the stands and changed the result of a World Cup match.",
   SPAIN82, [MAN("#ECEFF1", 0.5, "flex", "smug", i="jeque")]),
 S("Francia igual hizo otro gol y ganó cuatro a uno. Y ese árbitro nunca más dirigió un partido internacional.",
   "France scored again anyway and won four to one. And that referee never officiated an international match again.",
   SPAIN82, [J("fra", "12", 0.35, "cheer", "happy"), REF(0.7, "facepalm", "sad", facing="left")], ("FRA 4 - 1 KUW", "FRA 4 - 1 KUW")),
]

GUERRA = [
 S("Pero lo más extremo pasó en 1969. El Salvador y Honduras jugaban la eliminatoria para el Mundial de México.",
   "But the most extreme story is from 1969. El Salvador and Honduras were playing a qualifier for the World Cup in Mexico.",
   TOWN, [J("slv", "9", 0.3, "stand", "angry"), J("hon", "9", 0.7, "stand", "angry", facing="left")], ("1969", "1969"), scene="plains"),
 S("Los dos países ya tenían problemas muy serios, por tierras y por inmigrantes.",
   "The two countries already had very serious problems, over land and immigrants.",
   TOWN, [MAN("#6D4C41", 0.5, "think", "sad")], scene="plains"),
 S("Los partidos fueron violentísimos, en la cancha y en la tribuna.",
   "The matches were extremely violent, on the pitch and in the stands.",
   NIGHT, [J("slv", "9", 0.3, "throw", "angry"), J("hon", "9", 0.7, "scared", "shock", facing="left")], fx=["shake"]),
 S("Y semanas después empezó una guerra de verdad. La llamaron la Guerra del Fútbol.",
   "And weeks later, a real war broke out. They called it the Football War.",
   TOWN, [MAN("#6D4C41", 0.5, "scared", "scared")], ("LA GUERRA DEL FÚTBOL", "THE FOOTBALL WAR"), scene="plains", time="night",
   fx=["shake", "flash"], pop_color="#FF3B30"),
 S("Duró unas cien horas y murieron miles de personas. El fútbol no la causó, pero fue la chispa.",
   "It lasted about a hundred hours and thousands of people died. Football didn't cause it, but it was the spark.",
   TOWN, [MAN("#6D4C41", 0.5, "facepalm", "sad")], ("100 HORAS", "100 HOURS"), scene="plains", time="night"),
 S("Ah, y El Salvador ganó el desempate y jugó su primer Mundial.",
   "Oh, and El Salvador won the playoff and went to its first World Cup.",
   AZTECA, [J("slv", "9", 0.5, "cheer", "happy")], scene="pitch"),
]

ROBO83 = [
 S("Volvamos a la copa Jules Rimet. Brasil la ganó por tercera vez en 1970, y se la quedó para siempre.",
   "Back to the Jules Rimet trophy. Brazil won it for the third time in 1970, and got to keep it forever.",
   AZTECA, [J("bra", "10", 0.5, "hold", "happy", prop="trophy")], ("PARA SIEMPRE", "FOREVER"), scene="pitch"),
 S("La guardaron en la federación, en Río, en una vitrina con vidrio a prueba de balas.",
   "They kept it at the federation in Rio, in a case with bulletproof glass.",
   RIO83, [MAN("#1B5E20", 0.45, "flex", "smug", i="guardia")], ("A PRUEBA DE BALAS", "BULLETPROOF"), scene="plains"),
 S("El problema: la parte de atrás de la vitrina era de madera.",
   "The problem: the back of the case was made of wood.",
   RIO83, [MAN("#1B5E20", 0.45, "facepalm", "shock", i="guardia")], ("DE MADERA", "MADE OF WOOD"), scene="plains"),
 S("En 1983 la robaron otra vez. Y esta vez no hubo ningún Pickles.",
   "In 1983 it was stolen again. And this time there was no Pickles.",
   RIO83, [{"id": "pickles", "type": "dog", "x": 0.5, "do": "idle", "face": "sad"}], ("ROBADA OTRA VEZ", "STOLEN AGAIN"), scene="plains",
   time="night", fx=["flash"]),
 S("Se cree que la fundieron para vender el oro. Nunca apareció. La que se ve hoy es una réplica.",
   "It's believed it was melted down to sell the gold. It was never found. The one you see today is a replica.",
   RIO83, [MAN("#1A237E", 0.5, "shrug", "sad", i="poli")], ("NUNCA APARECIÓ", "NEVER FOUND"), scene="plains", time="night"),
]

RAPIDO = [
 S("Ahora, un récord: el gol más rápido de la historia de los Mundiales.",
   "Now, a record: the fastest goal in World Cup history.",
   KOREA, [J("tur", "9", 0.5, "run", "happy", to=0.7)], ("EL GOL MÁS RÁPIDO", "THE FASTEST GOAL"), scene="pitch"),
 S("2002, partido por el tercer puesto, Turquía contra Corea del Sur. Corea saca del medio... y pierde la pelota.",
   "2002, third place match, Turkey versus South Korea. Korea kicks off... and loses the ball.",
   KOREA, [J("kor", "6", 0.3, "facepalm", "shock"), J("tur", "9", 0.65, "run", "happy", to=0.8)], ("TUR vs KOR", "TUR vs KOR"), scene="pitch"),
 S("La pelota le llega a Hakan Şükür... y gol. A los once segundos.",
   "The ball reaches Hakan Şükür... and goal. After eleven seconds.",
   KOREA, [J("tur", "9", 0.5, "cheer", "happy")], ("¡11 SEGUNDOS!", "11 SECONDS!"), scene="pitch", fx=["flash"], clock="00:11"),
 S("Y ese mismo Corea había llegado a semifinales con arbitrajes que en Italia y en España todavía no perdonan.",
   "And that same Korea team reached the semifinals with refereeing that Italy and Spain still haven't forgiven.",
   KOREA, [J("ita", "10", 0.3, "point", "angry"), REF(0.65, "shrug", "smug", facing="left")], ("¿ROBO?", "ROBBERY?"), scene="pitch",
   meter=80),
]

INDIA_ = [
 S("Un mito que todo el mundo repite: India no fue al Mundial de 1950 porque no la dejaban jugar descalza.",
   "A myth everyone repeats: India skipped the 1950 World Cup because they weren't allowed to play barefoot.",
   INDIA, [MAN("#E65100", 0.5, "shrug", "normal", i="indio")], ("¿DESCALZOS?", "BAREFOOT?"), scene="plains"),
 S("La realidad es más aburrida: el viaje era carísimo, y su federación le daba más importancia a los Juegos Olímpicos.",
   "The truth is more boring: the trip was very expensive, and their federation cared more about the Olympics.",
   INDIA, [MAN("#E65100", 0.5, "think", "normal", i="indio", icon="idea")], ("MITO", "MYTH"), scene="plains", pop_color="#FF3B30"),
]

ZIDANE = [
 S("2006, la final, Francia contra Italia. Zidane, el mejor del mundo, jugaba el último partido de su carrera.",
   "2006, the final, France versus Italy. Zidane, the best in the world, was playing the last match of his career.",
   BERLIN, [J("fra", "10", 0.5, "wave", "happy")], ("EL ÚLTIMO PARTIDO", "THE LAST MATCH")),
 S("En el alargue, Materazzi le dice algo... y Zidane le da un cabezazo en el pecho.",
   "In extra time, Materazzi says something to him... and Zidane headbutts him in the chest.",
   BERLIN, [J("fra", "10", 0.35, "flex", "angry"), J("ita", "23", 0.62, "fall", "shock", facing="left")], ("¡CABEZAZO!", "HEADBUTT!"),
   fx=["shake", "flash"]),
 S("Roja. Se fue caminando al lado de la copa, sin mirarla. E Italia ganó por penales.",
   "Red card. He walked right past the trophy without looking at it. And Italy won on penalties.",
   BERLIN, [J("fra", "10", 0.3, "walk", "sad", to=0.55)], ("ROJA", "RED CARD"), props=[{"type": "trophy", "x": 0.75}], pop_color="#FF3B30"),
]

SUDAFRICA = [
 S("2010, Sudáfrica. Inglaterra contra Alemania. Lampard patea, la pelota pega en el travesaño y pica medio metro adentro del arco.",
   "2010, South Africa. England versus Germany. Lampard shoots, it hits the bar and bounces half a meter inside the goal.",
   GOAL, [J("eng", "8", 0.35, "cheer", "happy")], ("¡ADENTRO!", "IN!"), scene="pitch", props=[{"type": "goal", "x": 0.72}]),
 S("El árbitro no lo vio. No fue gol. Y Alemania ganó cuatro a uno.",
   "The referee didn't see it. No goal. And Germany won four to one.",
   SA10, [REF(0.35, "shrug", "normal"), J("eng", "8", 0.7, "facepalm", "angry", facing="left")], ("NO FUE GOL", "NO GOAL")),
 S("Cuarenta y cuatro años después del gol fantasma del 66... la revancha alemana.",
   "Forty-four years after the ghost goal of '66... Germany's revenge.",
   SA10, [J("ger", "13", 0.5, "smug", "smug")], ("LA REVANCHA", "REVENGE")),
 S("Fue tan escandaloso que la FIFA terminó aceptando la tecnología de la línea de gol.",
   "It was such a scandal that FIFA ended up accepting goal-line technology.",
   GOAL, [REF(0.4, "point", "happy", icon="idea")], ("TECNOLOGÍA DE GOL", "GOAL-LINE TECH"), scene="pitch", props=[{"type": "goal", "x": 0.74}]),
 S("Mismo Mundial, cuartos de final: Uruguay contra Ghana, último minuto del alargue.",
   "Same World Cup, quarterfinal: Uruguay versus Ghana, last minute of extra time.",
   SA10, [J("uru", "9", 0.3, "stand"), J("gha", "3", 0.7, "stand", facing="left")], ("URU vs GHA", "URU vs GHA"), clock="120:00"),
 S("Ghana tira un cabezazo que es gol seguro... y Luis Suárez la saca con la mano, sobre la línea.",
   "Ghana fires a header that's a sure goal... and Luis Suárez blocks it with his hand, on the line.",
   GOAL, [J("uru", "9", 0.5, "cheer", "shock")], ("¡CON LA MANO!", "WITH HIS HAND!"), scene="pitch", props=[{"type": "goal", "x": 0.72}],
   fx=["flash", "shake"]),
 S("Roja y penal. Si lo metían, Ghana era la primera selección africana en llegar a una semifinal.",
   "Red card and a penalty. If they scored, Ghana would be the first African team ever in a semifinal.",
   SA10, [REF(0.35, "hold", "angry", prop="red"), J("uru", "9", 0.7, "facepalm", "sad", facing="left")], ("ROJA Y PENAL", "RED + PENALTY")),
 S("Asamoah Gyan pateó... y pegó en el travesaño. Suárez lo festejó como un gol. Y Uruguay ganó por penales.",
   "Asamoah Gyan stepped up... and hit the crossbar. Suárez celebrated like it was a goal. And Uruguay won on penalties.",
   SA10, [J("uru", "9", 0.35, "jump", "happy"), J("gha", "3", 0.7, "facepalm", "sad", facing="left")], ("¡TRAVESAÑO!", "CROSSBAR!"),
   fx=["flash"]),
 S("¿Trampa o sacrificio? En Uruguay es un héroe. En Ghana, todavía no lo perdonan.",
   "Cheating or sacrifice? In Uruguay he's a hero. In Ghana, they still haven't forgiven him.",
   SA10, [J("uru", "9", 0.5, "shrug", "smug")], ("¿TRAMPA O SACRIFICIO?", "CHEAT OR SACRIFICE?"), meter=90),
]

MANO = [
 S("Y el más polémico de todos: México 1986. Argentina contra Inglaterra.",
   "And the most controversial of all: Mexico 1986. Argentina versus England.",
   AZTECA, [J("arg", "10", 0.3, "stand"), J("eng", "1", 0.7, "stand", facing="left")], ("ARG vs ENG", "ARG vs ENG"), scene="pitch",
   meter=100, fx=["flash"]),
 S("Cuatro años después de la guerra de Malvinas. No era un partido más.",
   "Four years after the Falklands War. This was not just another match.",
   AZTECA, [J("arg", "10", 0.5, "think", "angry")], ("NO ERA UN PARTIDO MÁS", "NOT JUST A MATCH"), scene="pitch"),
 S("Maradona salta contra el arquero Shilton, que le sacaba veinte centímetros... y la empuja con la mano.",
   "Maradona jumps against goalkeeper Shilton, who was twenty centimeters taller... and pushes the ball in with his hand.",
   AZTECA, [J("arg", "10", 0.4, "jump", "smug"), J("eng", "1", 0.65, "scared", "shock", facing="left")], ("¡LA MANO!", "THE HAND!"),
   scene="pitch", fx=["shake"]),
 S("Gol. El árbitro no lo vio. Los ingleses se volvieron locos.",
   "Goal. The referee didn't see it. The English players went crazy.",
   AZTECA, [REF(0.3, "point", "normal"), J("eng", "1", 0.65, "point", "angry", facing="left")], ("GOL", "GOAL"), scene="pitch"),
 S("Después Maradona dijo que fue un poco con la cabeza de Maradona... y otro poco con la mano de Dios.",
   "Later Maradona said it was a little with Maradona's head... and a little with the hand of God.",
   AZTECA, [J("arg", "10", 0.5, "smug", "smug")], ("LA MANO DE DIOS", "THE HAND OF GOD"), scene="pitch", fx=["flash"]),
 S("Y cuatro minutos después hizo el mejor gol de la historia: arrancó en su campo y gambeteó a medio equipo inglés.",
   "And four minutes later he scored the greatest goal ever: he started in his own half and dribbled past half the English team.",
   AZTECA, [J("arg", "10", 0.2, "run", "happy", to=0.8)], ("EL GOL DEL SIGLO", "GOAL OF THE CENTURY"), scene="pitch", cam="zoom_out"),
 S("En el mismo partido, la trampa más famosa y el gol más hermoso. Argentina ganó, y después fue campeón del mundo.",
   "In the same match, the most famous cheat and the most beautiful goal. Argentina won, and went on to become world champions.",
   AZTECA, [J("arg", "10", 0.5, "hold", "happy", prop="trophy")], ("CAMPEÓN 1986", "CHAMPIONS 1986"), scene="pitch"),
 S("Y en 2022, la camiseta que usó ese día se vendió en una subasta por más de nueve millones de dólares.",
   "And in 2022, the shirt he wore that day sold at auction for more than nine million dollars.",
   AUCTION, [MAN("#212121", 0.5, "point", "shock", i="subasta")], ("+9 MILLONES", "+$9 MILLION"), scene="plains", fx=["flash"]),
]

FINAL = [
 S("¿Cuál te pareció el más loco? ¿La mano de Suárez o la mano de Dios? Dejalo en los comentarios.",
   "Which one was the craziest? Suárez's hand or the Hand of God? Tell me in the comments.",
   NIGHT, [J("uru", "9", 0.3, "point", "smug"), J("arg", "10", 0.7, "point", "smug", facing="left")], ("¿CUÁL MÁS LOCO?", "WHICH WAS CRAZIER?")),
 S("Dale like, compartilo con ese amigo que sabe todo de fútbol, y suscribite a Fútbol Oculto: acá contamos lo que no te contaron.",
   "Hit like, share it with that friend who knows everything about football, and subscribe to Football Uncovered: the stories they never told you.",
   NIGHT, [J("arg", "10", 0.3, "wave", "happy"), {"id": "pickles", "type": "dog", "x": 0.65, "do": "idle"}], cta=True),
]

LONG = (HOOK + PELOTAS + CAJA + MARACANAZO + SANTIAGO_ + PICKLES + TARJETAS + [MIDCTA] + FANTASMA + KUWAIT + GUERRA
        + ROBO83 + RAPIDO + INDIA_ + ZIDANE + SUDAFRICA + MANO + FINAL)

END_SHORT = ("¿Lo sabías? Dale like, suscribite y decime en los comentarios de qué jugador querés el próximo video.",
             "Did you know? Hit like, subscribe and tell me in the comments which player you want next.")
MID_SHORT = ("Si te está gustando, dale like y suscribite, que lo mejor viene ahora.",
             "If you're enjoying this, hit like and subscribe, because the best part is coming.")


def short(items, mid_after, first=None):
    segs = copy.deepcopy(items)
    if first:
        segs[0] = (first[0], first[1], segs[0][2])
    sc = segs[mid_after][2]
    segs.insert(mid_after + 1, S(*MID_SHORT, sc["ai"], [J("arg", "10", 0.5, "cheer", "happy")], scene=sc["scene"], cta=True))
    last = segs[-1][2]
    segs.append(S(*END_SHORT, last["ai"], [J("arg", "10", 0.5, "wave", "happy")], scene=last["scene"], cta=True))
    return segs


SHORTS = [
 dict(title=("Las tarjetas rojas se inventaron por culpa de Argentina", "Red Cards Were Invented Because of Argentina"),
      hook=("LAS TARJETAS NACIERON POR ARGENTINA", "RED CARDS WERE BORN FROM THIS MATCH"),
      sdesc=("Rattín, la alfombra de la Reina y un semáforo en Londres: el origen real de las tarjetas.",
             "Rattín, the Queen's carpet and a London traffic light: the real origin of yellow and red cards."),
      music="sneaky-snitch",
      segs=short([TARJETAS[0], TARJETAS[1], TARJETAS[2], TARJETAS[4], TARJETAS[5], TARJETAS[6], TARJETAS[7]], 2,
                 first=("Las tarjetas rojas existen por un partido de Argentina. En 1966, contra Inglaterra, el árbitro no hablaba español.",
                        "Red cards exist because of one match. 1966, England versus Argentina, and the referee spoke no Spanish."))),
 dict(title=("La final que se jugó con dos pelotas", "The World Cup Final Played With Two Balls"),
      hook=("UNA FINAL CON DOS PELOTAS", "A FINAL WITH TWO BALLS"),
      sdesc=("Uruguay y Argentina no se ponían de acuerdo con la pelota en la final de 1930. Y la solución fue increíble.",
             "Uruguay and Argentina couldn't agree on the ball for the 1930 final. The solution was unbelievable."),
      music="jaunty-gumption",
      segs=short([PELOTAS[2], PELOTAS[3], PELOTAS[4], PELOTAS[5], PELOTAS[6], PELOTAS[7]], 2,
                 first=("La primera final del Mundial se jugó con dos pelotas distintas. Uruguay contra Argentina, 1930, y se pelearon por la pelota.",
                        "The first World Cup final was played with two different balls. Uruguay versus Argentina, 1930, and they fought over the ball."))),
 dict(title=("La mano de Suárez: ¿trampa o sacrificio?", "Suárez's Handball: Cheating or Sacrifice?"),
      hook=("¿TRAMPA O SACRIFICIO?", "CHEATING OR SACRIFICE?"),
      sdesc=("Uruguay contra Ghana, 2010, último minuto. La mano más polémica después de la de Maradona.",
             "Uruguay vs Ghana, 2010, last minute. The most controversial handball after Maradona's."),
      music="volatile-reaction",
      segs=short([SUDAFRICA[4], SUDAFRICA[5], SUDAFRICA[6], SUDAFRICA[7], SUDAFRICA[8]], 1)),
]

HASH_ES = ["#futbol", "#mundial", "#maradona", "#manodedios", "#suarez", "#copadelmundo", "#historiadelfutbol", "#curiosidades",
           "#polemica", "#argentina", "#uruguay", "#brasil", "#datoscuriosos", "#futboloculto"]
HASH_EN = ["#football", "#soccer", "#worldcup", "#maradona", "#handofgod", "#suarez", "#footballhistory", "#facts",
           "#controversy", "#argentina", "#uruguay", "#brazil", "#funfacts", "#footballuncovered"]
META = {
 "es": dict(id="2026-12-16-mundiales", channel="futbol-es", title="Los Secretos Más Locos de la Historia de los Mundiales",
            hook="SECRETOS DEL MUNDIAL", thumbnail_text="¡ESTO PASÓ!", thumb_text=["SECRETOS", "DEL MUNDIAL"],
            description=("La final con dos pelotas, la copa escondida en una caja de zapatos, el Maracanazo, el perro que encontró la Copa, "
                         "el semáforo que inventó las tarjetas, el jeque que anuló un gol, la Guerra del Fútbol, la mano de Suárez y la Mano de Dios. "
                         "Todo real.\n\n¿Cuál te pareció más polémico? Comentalo."),
            hashtags=HASH_ES,
            tags=["futbol", "mundial", "historia del futbol", "secretos del mundial", "curiosidades del futbol", "maradona", "mano de dios",
                  "suarez mano ghana", "maracanazo", "copa jules rimet", "pickles perro copa", "tarjeta roja origen", "ken aston",
                  "rattin", "batalla de santiago", "guerra del futbol", "zidane cabezazo", "gol fantasma", "lampard", "hakan sukur",
                  "kuwait francia 1982", "polemicas del mundial", "datos curiosos", "futbol oculto", "mundial 2026"]),
 "en": dict(id="2026-12-16-world-cups", channel="futbol-en", title="The Craziest Secrets in World Cup History",
            hook="WORLD CUP SECRETS", thumbnail_text="THIS HAPPENED!", thumb_text=["WORLD CUP", "SECRETS"],
            description=("The final played with two balls, the trophy hidden in a shoebox, the Maracanazo, the dog who found the World Cup, "
                         "the traffic light that invented red cards, the sheikh who cancelled a goal, the Football War, Suárez's handball and the Hand of God. "
                         "All true.\n\nWhich one is the most controversial? Tell me in the comments."),
            hashtags=HASH_EN,
            tags=["football", "soccer", "world cup", "world cup history", "world cup secrets", "football facts", "maradona", "hand of god",
                  "suarez handball ghana", "maracanazo", "jules rimet trophy", "pickles dog world cup", "red card origin", "ken aston",
                  "battle of santiago", "football war", "zidane headbutt", "ghost goal", "lampard goal", "hakan sukur",
                  "kuwait france 1982", "world cup controversies", "fun facts", "football uncovered", "world cup 2026"]),
}


def build(items, li):
    out = []
    for es, en, k in items:
        s = {"text": (es, en)[li]}
        for kk, v in k.items():
            s[kk] = v[li] if kk == "pop" else copy.deepcopy(v)
        for a in s.get("actors", []):  # cara reconocible de cada jugador
            if a.get("id") in LOOKS and "look" not in a:
                a["look"] = dict(LOOKS[a["id"]])
        out.append(s)
    return out


def main():
    for li, lang in enumerate(("es", "en")):
        m = META[lang]
        segs = build(LONG, li)
        d = {"id": m["id"], "channel": m["channel"], "engine": "stickman", "title": m["title"], "hook": m["hook"],
             "thumbnail_text": m["thumbnail_text"], "music": "volatile-reaction", "voice_rate": "+4%" if lang == "es" else "+0%",
             "stick_thumb": {"scene": "stadium", "text": m["thumb_text"], "actors": [
                 REF(0.62, "hold", "angry", prop="red"), J("arg", "10", 0.88, "scared", "shock", facing="left")]},
             "description": m["description"], "hashtags": m["hashtags"], "tags": m["tags"], "segments": segs, "shorts": []}
        for sh in SHORTS:
            d["shorts"].append({"title": sh["title"][li], "hook": sh["hook"][li], "description": sh["sdesc"][li],
                                "music": sh["music"], "segments": build(sh["segs"], li)})
        fn = ROOT / f"{m['channel']}-mundiales.json"
        fn.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
        print(fn.name, len(segs), sum(len(s["text"].split()) for s in segs), [len(s["segments"]) for s in d["shorts"]],
              len({s["ai"] for s in segs}), "fondos")


if __name__ == "__main__":
    main()

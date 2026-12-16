"""Lo Que Ocultó la Historia / What History Hid: la maldición de Tutankamón (largo + 3 Shorts). Datos reales."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "pruebas"


def seg(es, en, vis, on=None, cta=False):
    d = {"es": es, "en": en, "visuals": vis}
    if on:
        d["on"] = on
    if cta:
        d["cta"] = True
    return d


LONG = [
 seg("Abril de 1923. En un hotel de El Cairo muere el hombre que pagó la excavación más famosa de la historia. Según contó su familia, en ese mismo momento se cortó la luz en toda la ciudad. Y en Inglaterra, a miles de kilómetros, su perra aulló y cayó muerta. Al otro día, los diarios del mundo tenían un título: la maldición del faraón. Hoy te cuento qué pasó de verdad en la tumba de Tutankamón, qué parte de la maldición es real, qué parte la inventaron los diarios, y el secreto que casi nadie conoce sobre lo que le hicieron a la momia.",
     "April 1923. In a hotel in Cairo, the man who paid for the most famous excavation in history dies. According to his family, at that exact moment the lights went out across the whole city. And in England, thousands of miles away, his dog howled and dropped dead. The next day, newspapers around the world had one headline: the pharaoh's curse. Today I'll tell you what really happened in Tutankhamun's tomb, which part of the curse is real, which part the newspapers made up, and the secret almost nobody knows about what was done to the mummy.",
     ["card:LA MALDICIÓN|De Tutankamón|THE CURSE|Of Tutankhamun", "wiki:Tutankhamun mask", "cairo night city", "old newspaper printing press"],
     ("El Cairo, 1923", "Cairo, 1923")),
 seg("Para entender todo, hay que ir al Valle de los Reyes, en Egipto. Ahí estaban enterrados los faraones más poderosos. Y para 1920, casi todas sus tumbas ya habían sido saqueadas hace miles de años. Los arqueólogos decían que no quedaba nada por encontrar. Pero un inglés terco, Howard Carter, estaba convencido de que faltaba una tumba: la de un faraón casi desconocido, que murió joven y del que la historia apenas se acordaba. Se llamaba Tutankamón.",
     "To understand all this, we have to go to the Valley of the Kings, in Egypt. The most powerful pharaohs were buried there. And by 1920, almost all their tombs had already been robbed thousands of years earlier. Archaeologists said there was nothing left to find. But a stubborn Englishman, Howard Carter, was convinced one tomb was still missing: that of an almost unknown pharaoh, who died young and whom history barely remembered. His name was Tutankhamun.",
     ["egypt desert valley", "wiki:Valley of the Kings", "archaeologist dig", "wiki:Howard Carter"],
     ("El Valle de los Reyes", "The Valley of the Kings")),
 seg("¿Quién era Tutankamón? Un chico que llegó al trono con unos nueve años, en una época de caos. Su padre, el faraón Akenatón, había prohibido a los dioses de siempre y obligó a todo Egipto a adorar a uno solo, el sol. El chico, al principio, ni siquiera se llamaba Tutankamón: se llamaba Tutankatón. Cuando subió al trono, le cambiaron el nombre y devolvieron a los dioses antiguos. Reinó unos diez años y murió de repente, tan joven que su tumba parece hecha a las apuradas: chica, para un rey.",
     "Who was Tutankhamun? A boy who took the throne at around nine years old, in a time of chaos. His father, the pharaoh Akhenaten, had banned the old gods and forced all of Egypt to worship just one, the sun. At first the boy wasn't even called Tutankhamun: his name was Tutankhaten. When he took the throne, his name was changed and the old gods were brought back. He reigned about ten years and died suddenly, so young that his tomb looks rushed: small, for a king.",
     ["card:9 AÑOS|Rey de Egipto|AGE 9|King of Egypt", "wiki:Akhenaten", "sun rays desert", "ancient egyptian statue gold"],
     ("El rey niño", "The boy king")),
 seg("Carter llevaba años cavando sin encontrar nada. Y el que pagaba todo era un aristócrata, Lord Carnarvon, fanático de los autos y de las antigüedades. En 1922, Carnarvon le dijo que esa era la última temporada. Si no aparecía nada, se terminaba la plata. Carter le pidió una última oportunidad, en un rincón que nadie había revisado: justo debajo de unas chozas de obreros, al lado de la tumba de otro faraón, Ramsés Sexto.",
     "Carter had been digging for years and finding nothing. And the man paying for everything was an aristocrat, Lord Carnarvon, a fan of cars and antiquities. In 1922, Carnarvon told him this was the last season. If nothing turned up, the money was over. Carter asked for one last chance, in a corner nobody had checked: right under some workers' huts, next to the tomb of another pharaoh, Ramesses the Sixth.",
     ["wiki:Lord Carnarvon", "old money coins table", "egypt desert workers dig", "ancient ruins egypt"],
     ("La última oportunidad", "The last chance")),
 seg("El cuatro de noviembre de 1922 apareció un escalón tallado en la roca. Después otro. Y otro. Dieciséis escalones que bajaban hasta una puerta sellada. Carter tapó todo y le mandó un telegrama a Carnarvon a Inglaterra. Esperó casi tres semanas a que llegara. Y el veintiséis de noviembre, con una vela en la mano, hizo un agujerito en la segunda puerta y miró adentro.",
     "On November fourth, 1922, a step carved into the rock appeared. Then another. And another. Sixteen steps going down to a sealed door. Carter covered it all up and sent a telegram to Carnarvon in England. He waited almost three weeks for him to arrive. And on November twenty-sixth, with a candle in his hand, he made a small hole in the second door and looked inside.",
     ["card:4 DE NOVIEMBRE|1922|NOVEMBER 4|1922", "stone stairs underground", "old telegram paper", "candle dark"],
     ("4 de noviembre de 1922", "November 4, 1922")),
 seg("Según su propio relato, Carnarvon le preguntó: ¿ves algo? Y Carter, con los ojos acostumbrándose a la oscuridad, contestó: sí, cosas maravillosas. Había oro por todos lados. Carros, camas con forma de animales, estatuas, cofres. La tumba estaba casi intacta. Era la primera tumba real egipcia encontrada así en toda la historia moderna. Adentro había más de cinco mil objetos, y Carter tardó diez años en sacarlos y catalogarlos uno por uno.",
     "According to his own account, Carnarvon asked him: can you see anything? And Carter, his eyes adjusting to the dark, answered: yes, wonderful things. There was gold everywhere. Chariots, beds shaped like animals, statues, chests. The tomb was almost intact. It was the first royal Egyptian tomb found like that in all of modern history. Inside there were more than five thousand objects, and Carter spent ten years removing and cataloguing them one by one.",
     ["card:COSAS MARAVILLOSAS|Más de 5.000 objetos|WONDERFUL THINGS|Over 5,000 objects", "egyptian gold treasure", "wiki:Tutankhamun tomb antechamber", "ancient egyptian statue gold"],
     ("Cosas maravillosas", "Wonderful things")),
 seg("Y acá empieza la parte rara. Carnarvon le vendió la exclusiva al diario The Times de Londres. Solo ellos podían publicar fotos y noticias de la tumba. ¿Y qué hicieron los demás diarios del mundo, que se quedaron afuera? Empezaron a inventar. Si no podían contar lo que había adentro, contaban historias de miedo. Y la mejor historia de miedo estaba por llegar.",
     "And here's where it gets strange. Carnarvon sold the exclusive to The Times of London. Only they could publish photos and news from the tomb. And what did all the other newspapers in the world do, left out in the cold? They started making things up. If they couldn't report what was inside, they reported scary stories. And the best scary story was about to arrive.",
     ["old newspaper headline", "wiki:The Times 1923", "journalists old cameras", "card:LA EXCLUSIVA|The Times|THE EXCLUSIVE|The Times"],
     ("La guerra de los diarios", "The newspaper war")),
 seg("En marzo de 1923, una novelista famosa, Marie Corelli, publicó una carta advirtiendo que cualquiera que entrara a la tumba iba a recibir un castigo terrible. Dos semanas después, Lord Carnarvon se cortó afeitándose una picadura de mosquito en la cara. La herida se infectó, le agarró una infección en la sangre, después una neumonía. Y el cinco de abril de 1923 murió en El Cairo, con cincuenta y seis años.",
     "In March 1923, a famous novelist, Marie Corelli, published a letter warning that anyone who entered the tomb would face a terrible punishment. Two weeks later, Lord Carnarvon nicked a mosquito bite on his face while shaving. The wound got infected, he developed blood poisoning, then pneumonia. And on April fifth, 1923, he died in Cairo, at fifty-six.",
     ["old letter handwriting", "mosquito macro", "vintage razor shaving", "hospital bed vintage"],
     ("5 de abril de 1923", "April 5, 1923")),
 seg("Y los diarios explotaron. Contaron lo de la luz de El Cairo y lo de la perra Susie en Inglaterra, una historia que difundió el hijo de Carnarvon. Hasta Arthur Conan Doyle, el creador de Sherlock Holmes, dijo que la muerte podía ser obra de espíritus puestos por los sacerdotes para cuidar la tumba. Y se publicó una frase que supuestamente estaba escrita en la entrada: la muerte vendrá con alas veloces para el que perturbe la paz del rey.",
     "And the newspapers exploded. They ran the story of the Cairo blackout and of Susie the dog in England, a story spread by Carnarvon's son. Even Arthur Conan Doyle, the creator of Sherlock Holmes, said the death could be the work of spirits placed by the priests to guard the tomb. And a sentence was published that was supposedly written at the entrance: death shall come on swift wings to him who disturbs the peace of the king.",
     ["card:LA MUERTE VENDRÁ|con alas veloces|DEATH SHALL COME|on swift wings", "dog howling night", "wiki:Arthur Conan Doyle", "egyptian hieroglyphs wall"],
     ("La maldición en los diarios", "The curse hits the papers")),
 seg("Antes de seguir: si te gustan estas historias que la historia oficial no te cuenta, suscribite y activá la campanita, que subo una nueva todos los días. Y dejame en los comentarios si creés en la maldición, porque lo que viene ahora te va a hacer cambiar de opinión.",
     "Before we go on: if you like these stories that official history doesn't tell you, subscribe and hit the bell, because I upload a new one every day. And tell me in the comments if you believe in the curse, because what's coming next will change your mind.",
     ["card:SUSCRIBITE|Una historia nueva cada día|SUBSCRIBE|A new story every day", "egyptian gold treasure", "candle dark"],
     None, True),
 seg("Primero, la frase. Esa inscripción de las alas veloces nunca se encontró en la tumba. Ninguno de los egiptólogos que trabajaron ahí la vio jamás. Fue inventada o deformada por la prensa. Segundo, lo de las luces de El Cairo: en esa época los cortes de luz en la ciudad eran muy comunes. Y lo de la perra, no hay forma de comprobarlo. Pero el mito ya estaba suelto, y cada vez que moría alguien relacionado con la tumba, los diarios lo sumaban a la lista.",
     "First, the sentence. That swift wings inscription was never found in the tomb. None of the Egyptologists who worked there ever saw it. It was invented or twisted by the press. Second, the Cairo blackout: back then, power cuts in the city were very common. And the dog story can't be verified. But the myth was already loose, and every time someone connected to the tomb died, the newspapers added them to the list.",
     ["card:NUNCA EXISTIÓ|La frase de la maldición|IT NEVER EXISTED|The curse inscription", "magnifying glass old documents", "power lines city night", "old archive files"],
     ("Lo que es mentira", "What's false")),
 seg("Un millonario que visitó la tumba y murió poco después de neumonía. Un príncipe egipcio al que mató su esposa en un hotel de Londres. El secretario de Carter, que murió joven, y su padre, que se cayó de un séptimo piso. Los diarios llegaron a hablar de más de veinte víctimas. Sonaba aterrador. Pero había un problema enorme con esa lista. Y es el hombre que abrió la tumba.",
     "A millionaire who visited the tomb and died soon after of pneumonia. An Egyptian prince shot by his wife in a London hotel. Carter's secretary, who died young, and his father, who fell from a seventh floor. The newspapers spoke of more than twenty victims. It sounded terrifying. But there was a huge problem with that list. And it's the man who opened the tomb.",
     ["card:+20 VÍCTIMAS|Según los diarios|20+ VICTIMS|According to the papers", "old hotel london night", "old newspaper headline", "graveyard fog"],
     ("La lista de víctimas", "The list of victims")),
 seg("Howard Carter, el que entró primero, el que tocó todo, el que abrió los sarcófagos y estuvo diez años adentro de la tumba, vivió dieciséis años más. Murió en 1939, a los sesenta y cuatro, de un cáncer. Y en 2002, un médico australiano, Mark Nelson, publicó un estudio en una revista médica británica: siguió a los cuarenta y cuatro occidentales que estaban en Egipto cuando se abrió la tumba. Los que estuvieron expuestos a la tumba vivieron, en promedio, hasta los setenta años. Exactamente igual que el resto.",
     "Howard Carter, the first one in, the one who touched everything, who opened the sarcophagi and spent ten years inside the tomb, lived sixteen more years. He died in 1939, at sixty-four, of cancer. And in 2002, an Australian doctor, Mark Nelson, published a study in a British medical journal: he followed the forty-four Westerners who were in Egypt when the tomb was opened. Those exposed to the tomb lived, on average, to seventy. Exactly the same as everyone else.",
     ["wiki:Howard Carter 1924", "sarcophagus", "card:ESTUDIO 2002|Vivieron 70 años en promedio|2002 STUDY|They lived to 70 on average", "medical journal research"],
     ("La prueba", "The proof")),
 seg("¿Y la teoría del hongo? Algunos dijeron que en las tumbas cerradas hay esporas de moho que pueden enfermar a quien las respira. Es cierto que existen hongos así, y que pueden ser peligrosos para personas con las defensas bajas. Pero nunca se probó que alguien de la excavación muriera por eso. Carnarvon murió de una herida infectada, en una época sin antibióticos. Lo raro, en realidad, habría sido que se salvara.",
     "And the fungus theory? Some said sealed tombs contain mold spores that can make anyone who breathes them sick. It's true that such fungi exist, and that they can be dangerous for people with weak immune systems. But it was never proven that anyone from the excavation died from that. Carnarvon died of an infected wound, in an era without antibiotics. The strange thing, really, would have been for him to survive.",
     ["mold spores microscope", "dark tomb corridor dust", "old medicine bottles", "card:SIN ANTIBIÓTICOS|1923|NO ANTIBIOTICS|1923"],
     ("La teoría del hongo", "The fungus theory")),
 seg("Ahora, el secreto que casi nadie conoce. En 1925 abrieron el último ataúd, de oro macizo, y encontraron la momia de Tutankamón. Pero los aceites que usaron los sacerdotes para el entierro se habían endurecido y la tenían pegada al ataúd. No la podían sacar. ¿Y qué hicieron? La cortaron. Separaron la cabeza, los brazos y las piernas para poder despegarla, e incluso usaron cuchillos calientes para sacarle la máscara de oro.",
     "Now, the secret almost nobody knows. In 1925 they opened the last coffin, made of solid gold, and found Tutankhamun's mummy. But the oils the priests used for the burial had hardened and glued it to the coffin. They couldn't get it out. So what did they do? They cut it. They separated the head, arms and legs to free it, and even used hot knives to remove the golden mask.",
     ["card:LA CORTARON|1925|THEY CUT IT|1925", "wiki:Tutankhamun mummy", "golden coffin", "old surgical tools"],
     ("1925: la autopsia", "1925: the autopsy")),
 seg("Así que, si había alguien maldito en esta historia, era el propio Tutankamón. Y pensá en esto: su tumba sobrevivió intacta porque los faraones que vinieron después intentaron borrarlo de la historia, por ser parte de la familia del faraón hereje, Akenatón. Tacharon su nombre de las listas de reyes. Se olvidaron de él. Y encima de su tumba construyeron chozas para obreros. Ese olvido fue lo que la salvó de los ladrones.",
     "So if anyone was cursed in this story, it was Tutankhamun himself. And think about this: his tomb survived intact because the pharaohs who came after tried to erase him from history, since he belonged to the family of the heretic pharaoh, Akhenaten. They struck his name from the king lists. They forgot about him. And on top of his tomb they built huts for workers. That forgetting is what saved it from the robbers.",
     ["wiki:Akhenaten", "egyptian hieroglyphs wall", "ancient ruins egypt", "card:BORRADO|De la historia|ERASED|From history"],
     ("El faraón borrado", "The erased pharaoh")),
 seg("Hoy sabemos mucho más de él. Murió con unos diecinueve años. Estudios de ADN encontraron rastros de malaria y una enfermedad en los huesos del pie, y en su tumba había más de cien bastones. Probablemente caminaba con dificultad. El faraón que sus sucesores quisieron hacer desaparecer, hoy es el más famoso de todo Egipto. Su máscara de oro pesa más de diez kilos y es una de las piezas más conocidas del planeta.",
     "Today we know much more about him. He died at around nineteen. DNA studies found traces of malaria and a bone disease in his foot, and his tomb held more than a hundred walking sticks. He probably walked with difficulty. The pharaoh his successors wanted to make disappear is now the most famous in all of Egypt. His golden mask weighs over ten kilos and is one of the best-known objects on the planet.",
     ["wiki:Tutankhamun mask", "museum egypt gold", "walking cane ancient", "card:19 AÑOS|El faraón niño|AGE 19|The boy pharaoh"],
     ("El faraón niño", "The boy pharaoh")),
 seg("Entonces, ¿existe la maldición de Tutankamón? Los hechos dicen que no: la inventó una guerra de diarios, la alimentó un escritor famoso y la confirmó la casualidad. Pero hay algo que sí es verdad: un rey que quisieron borrar para siempre terminó siendo inmortal. Vos, ¿qué creés? Contame en los comentarios. Y si te gustan estas historias reales, suscribite a Lo Que Ocultó la Historia, que la próxima te va a sorprender todavía más.",
     "So, does Tutankhamun's curse exist? The facts say no: it was invented by a newspaper war, fed by a famous writer and confirmed by coincidence. But there is something true: a king they tried to erase forever ended up immortal. What do you think? Tell me in the comments. And if you like these real stories, subscribe to What History Hid, because the next one will surprise you even more.",
     ["pyramids sunset", "wiki:Tutankhamun mask", "egyptian gold treasure", "card:SUSCRIBITE|Lo Que Ocultó la Historia|SUBSCRIBE|What History Hid"],
     None, True),
]

SHORTS = [
 dict(title=("La maldición de Tutankamón la inventaron los diarios", "Tutankhamun's Curse Was Invented by Newspapers"),
      hook=("LA MALDICIÓN FUE INVENTADA", "THE CURSE WAS MADE UP"),
      desc=("Una exclusiva, diarios celosos y una frase que nunca existió. Así nació la maldición del faraón.",
            "An exclusive deal, jealous newspapers and a sentence that never existed. That's how the pharaoh's curse was born."),
      segs=[
       seg("La maldición de Tutankamón la inventaron los diarios. Y te lo puedo probar.",
           "Tutankhamun's curse was invented by newspapers. And I can prove it.",
           ["card:LA MALDICIÓN|¿Real o inventada?|THE CURSE|Real or made up?", "wiki:Tutankhamun mask", "old newspaper headline"]),
       seg("En 1922 encontraron su tumba, y el que pagaba todo le vendió la exclusiva a un solo diario de Londres. El resto se quedó afuera, y empezó a inventar historias de miedo.",
           "In 1922 his tomb was found, and the man paying for it sold the exclusive to a single London paper. Everyone else was left out, and started inventing scary stories.",
           ["old newspaper printing press", "egyptian gold treasure", "journalists old cameras"]),
       seg("Si te gustan estas historias, suscribite.", "If you like these stories, subscribe.",
           ["card:SUSCRIBITE|Historias reales|SUBSCRIBE|True stories", "candle dark"], cta=True),
       seg("Publicaron que en la tumba decía: la muerte vendrá con alas veloces para el que perturbe al rey. Esa frase nunca se encontró. Y el que abrió la tumba, Howard Carter, vivió dieciséis años más. Un estudio de 2002 mostró que los que estuvieron ahí vivieron, en promedio, setenta años.",
           "They published that the tomb said: death shall come on swift wings to him who disturbs the king. That sentence was never found. And the man who opened the tomb, Howard Carter, lived sixteen more years. A 2002 study showed those who were there lived, on average, to seventy.",
           ["egyptian hieroglyphs wall", "wiki:Howard Carter", "card:70 AÑOS|En promedio|AGE 70|On average"]),
      ]),
 dict(title=("Murió el que abrió la tumba y El Cairo se quedó a oscuras", "He Died and All of Cairo Went Dark"),
      hook=("SE APAGÓ EL CAIRO", "CAIRO WENT DARK"),
      desc=("Lord Carnarvon, el mosquito, la perra Susie y el apagón. Qué es verdad y qué no.",
            "Lord Carnarvon, the mosquito, Susie the dog and the blackout. What's true and what isn't."),
      segs=[
       seg("El hombre que pagó la tumba de Tutankamón murió, y dicen que en ese momento se apagó toda la ciudad de El Cairo.",
           "The man who paid for Tutankhamun's tomb died, and they say at that moment all of Cairo went dark.",
           ["cairo night city", "wiki:Lord Carnarvon", "card:EL CAIRO|1923|CAIRO|1923"]),
       seg("Lord Carnarvon se cortó afeitándose una picadura de mosquito. Se le infectó y murió en abril de 1923. Su familia contó que en Inglaterra su perra aulló y murió a la misma hora.",
           "Lord Carnarvon nicked a mosquito bite while shaving. It got infected and he died in April 1923. His family said that in England his dog howled and died at the same hour.",
           ["mosquito macro", "vintage razor shaving", "dog howling night"]),
       seg("Suscribite para más historias así.", "Subscribe for more stories like this.",
           ["card:SUSCRIBITE|Historias reales|SUBSCRIBE|True stories", "candle dark"], cta=True),
       seg("¿La verdad? En esa época los cortes de luz en El Cairo eran comunes, lo de la perra no se puede comprobar, y en 1923 no había antibióticos. Pero los diarios ya tenían su título: la maldición del faraón.",
           "The truth? Power cuts in Cairo were common back then, the dog story can't be verified, and in 1923 there were no antibiotics. But the papers already had their headline: the pharaoh's curse.",
           ["power lines city night", "old medicine bottles", "old newspaper headline"]),
      ]),
 dict(title=("Cortaron la momia de Tutankamón en pedazos", "They Cut Tutankhamun's Mummy Into Pieces"),
      hook=("LA CORTARON EN PEDAZOS", "THEY CUT IT TO PIECES"),
      desc=("En 1925 la momia estaba pegada al ataúd de oro. La solución de los arqueólogos fue brutal.",
            "In 1925 the mummy was stuck to its golden coffin. The archaeologists' solution was brutal."),
      segs=[
       seg("Los arqueólogos cortaron la momia de Tutankamón en pedazos. Y no es un mito.",
           "Archaeologists cut Tutankhamun's mummy into pieces. And it's not a myth.",
           ["card:1925|La momia|1925|The mummy", "wiki:Tutankhamun mummy", "golden coffin"]),
       seg("En 1925 abrieron su último ataúd, de oro macizo. Pero los aceites del entierro se habían endurecido y la momia estaba pegada.",
           "In 1925 they opened his last coffin, made of solid gold. But the burial oils had hardened and the mummy was stuck.",
           ["golden coffin", "sarcophagus", "dark tomb corridor dust"]),
       seg("Suscribite para más secretos de la historia.", "Subscribe for more history secrets.",
           ["card:SUSCRIBITE|Historias reales|SUBSCRIBE|True stories", "candle dark"], cta=True),
       seg("Para sacarla, le separaron la cabeza, los brazos y las piernas, y usaron cuchillos calientes para despegar la máscara de oro. Si alguien quedó maldito en esta historia, fue él.",
           "To get it out, they separated the head, arms and legs, and used hot knives to free the golden mask. If anyone was cursed in this story, it was him.",
           ["old surgical tools", "wiki:Tutankhamun mask", "pyramids sunset"]),
      ]),
]

META = {
 "es": dict(channel="misterios-es", id="2026-12-17-a-tutankamon",
            title="La maldición de Tutankamón: qué pasó de verdad",
            desc=("En 1922 Howard Carter encontró la tumba de Tutankamón y meses después murió Lord Carnarvon, el hombre que pagó la excavación. "
                  "Los diarios hablaron de la maldición del faraón, de un apagón en El Cairo y de una perra que murió a la misma hora. "
                  "¿Qué es verdad y qué inventó la prensa? Y el secreto que casi nadie conoce: lo que le hicieron a la momia en 1925.\n\n"
                  "Fuentes: relato de Howard Carter; M. R. Nelson, BMJ 2002 (estudio de cohorte sobre la maldición); estudios de ADN de 2010."),
            thumb_text="¿MALDICIÓN?",
            thumbs=[{"bg": "wiki:Tutankhamun mask", "inset": "wiki:Howard Carter", "text": "LA MALDICIÓN / *ERA MENTIRA*", "highlight": "#FFC107", "badge": "TUTANKAMÓN · 1922"},
                    {"bg": "frame", "inset": "wiki:Tutankhamun mask", "text": "*CORTARON* / LA MOMIA", "highlight": "#FF3B30", "badge": "1925"},
                    {"bg": "wiki:Valley of the Kings", "text": "20 MUERTOS / *¿MALDICIÓN?*", "highlight": "#FF3B30", "badge": "CASO REAL"}],
            hashtags=["#tutankamon", "#egipto", "#maldicion", "#faraon", "#misterios", "#historia", "#historiareal", "#curiosidades", "#datoscuriosos",
                      "#arqueologia", "#antiguoegipto", "#momias", "#documental", "#loqueocultolahistoria"],
            tags=["tutankamon", "maldicion de tutankamon", "la maldicion del faraon", "howard carter", "lord carnarvon", "tumba de tutankamon",
                  "momia de tutankamon", "valle de los reyes", "antiguo egipto", "historia de egipto", "misterios de egipto", "faraones",
                  "mascara de tutankamon", "arqueologia", "historia real", "misterios sin resolver", "curiosidades de la historia",
                  "datos curiosos", "documental historia", "lo que oculto la historia", "akenaton", "conan doyle", "maldiciones reales", "secretos de egipto", "historia de miedo real"]),
 "en": dict(channel="misterios-en", id="2026-12-17-a-tutankhamun",
            title="Tutankhamun's Curse: What Really Happened",
            desc=("In 1922 Howard Carter found Tutankhamun's tomb, and months later Lord Carnarvon, the man who paid for the dig, was dead. "
                  "Newspapers talked about the pharaoh's curse, a blackout in Cairo and a dog that died at the same hour. "
                  "What's true and what did the press invent? Plus the secret almost nobody knows: what was done to the mummy in 1925.\n\n"
                  "Sources: Howard Carter's account; M. R. Nelson, BMJ 2002 (cohort study on the mummy's curse); 2010 DNA studies."),
            thumb_text="CURSE?",
            thumbs=[{"bg": "wiki:Tutankhamun mask", "inset": "wiki:Howard Carter", "text": "THE CURSE / *WAS A LIE*", "highlight": "#FFC107", "badge": "TUTANKHAMUN · 1922"},
                    {"bg": "frame", "inset": "wiki:Tutankhamun mask", "text": "THEY *CUT* / THE MUMMY", "highlight": "#FF3B30", "badge": "1925"},
                    {"bg": "wiki:Valley of the Kings", "text": "20 DEAD / *A CURSE?*", "highlight": "#FF3B30", "badge": "TRUE STORY"}],
            hashtags=["#tutankhamun", "#egypt", "#curse", "#pharaoh", "#mystery", "#history", "#truestory", "#facts", "#funfacts",
                      "#archaeology", "#ancientegypt", "#mummy", "#documentary", "#whathistoryhid"],
            tags=["tutankhamun", "tutankhamun curse", "curse of the pharaoh", "howard carter", "lord carnarvon", "tutankhamun tomb",
                  "tutankhamun mummy", "valley of the kings", "ancient egypt", "egypt history", "egypt mysteries", "pharaohs",
                  "tutankhamun mask", "archaeology", "true story", "unsolved mysteries", "history facts", "fun facts",
                  "history documentary", "what history hid", "akhenaten", "conan doyle", "real curses", "egypt secrets", "scary true stories", "king tut", "king tut curse"]),
}


def card(v, li):
    if not v.startswith("card:"):
        return v
    p = v[5:].split("|")
    return "card:" + "|".join(p[2 * li:2 * li + 2]) if len(p) == 4 else v


def mk(s, li, lang):
    d = {"text": s[lang], "visuals": [card(v, li) for v in s["visuals"]]}
    if s.get("on") and s["on"][li]:
        d["onscreen"] = s["on"][li]
    if s.get("cta"):
        d["cta"] = True
    return d


def main():
    for li, lang in enumerate(("es", "en")):
        m = META[lang]
        data = {"id": m["id"], "channel": m["channel"], "title": m["title"], "description": m["desc"],
                "tags": m["tags"], "hashtags": m["hashtags"], "thumbnail_text": m["thumb_text"], "thumbnails": m["thumbs"],
                "segments": [mk(s, li, lang) for s in LONG],
                "shorts": [{"title": sh["title"][li], "description": sh["desc"][li], "hook": sh["hook"][li],
                            "segments": [mk(s, li, lang) for s in sh["segs"]]} for sh in SHORTS]}
        fn = ROOT / f"{m['channel']}-tutankamon.json"
        fn.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        print(fn.name, sum(len(s["text"].split()) for s in data["segments"]), len(",".join(m["tags"])),
              [sum(len(s["text"].split()) for s in sh["segments"]) for sh in data["shorts"]])


if __name__ == "__main__":
    main()

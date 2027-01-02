# Línea editorial (qué buscamos en cada video)

Objetivo: **vistas y suscriptores**. Canales de curiosidades, historia y misterios
(ES "Lo Que Ocultó la Historia" / EN "What History Hid"). Todo lo que se escriba o se
renderice tiene que seguir esto.

## Temas
- Curiosidades e historia **que estén en auge** o que den vistas seguro: casos reales,
  misterios, "lo que no te contaron de...", datos increíbles de cosas que todos conocen.
- Siempre buscar **el cruce con algo famoso** (película, serie, marca, celebridad, videojuego,
  personaje, evento viral): es lo que la gente ya busca y hace clic.
  Ej.: el Paso Dyatlov se vende como "Frozen resolvió un misterio de 60 años".
- Todo tiene que ser **real y verificable**. Hechos ≠ teorías.

## Empaquetado: título + miniatura + hashtags (lo más importante)
- **Baitero pero fiel**: se vende el dato más impactante del video; todo lo que prometen el
  título y la miniatura pasa en el video (si no, YouTube lo castiga).
- **Título**: 45-65 caracteres, gancho al principio, con el nombre famoso si lo hay.
  Ej.: "Frozen resolvió un misterio de 60 años: el Paso Dyatlov".
- **Miniatura**: foto real y dramática del caso de fondo + **un personaje famoso o una cara**
  en el círculo con flecha roja + 2-5 palabras gigantes con la palabra gancho en color +
  etiqueta roja ("CASO REAL · 1959"). Ej.: Olaf en el círculo + "FROZEN LO RESOLVIÓ".
  - Personajes con copyright (Disney, Marvel, etc.): **nunca capturas de la película ni
    imágenes oficiales**. Sí fotos libres de Wikimedia Commons de disfraces, desfiles,
    globos, estatuas, museos de cera, cosplay. Buscar con el flujo "Extraer miniaturas"
    (campo `buscar`) y usar el archivo exacto con `file:Nombre.jpg` + `inset_crop` para
    agrandar al personaje.
- **Hashtags**: 12-15 en la descripción (máximo 15). Los 3 primeros, los que se ven arriba
  del título: nicho + caso + gancho famoso. Después personajes, nicho amplio, tema, formato.
- **Tags**: 20-25 (~450 caracteres): caso + variantes y errores de escritura + preguntas +
  gancho famoso + nicho. Todo relacionado con el video (si no, YouTube lo toma como spam).
- **Descripción**: 2-3 frases que enganchen con el gancho famoso, fuentes y créditos.

## Videos
- **Dinámicos y animados**: cortes cada 2-4 s, placas (`card:`), títulos en pantalla
  (`onscreen`), flashes, zooms, subtítulos karaoke, efectos de sonido. Nada de planos quietos.
- **Mostrar lo que se nombra**: si se habla de Frozen, se ve algo de Frozen (foto libre o placa).
- Arranque brutal (primeros 15 s), loops abiertos, cambios de ángulo cada 60-90 s.
- Shorts: aún más rápidos, gancho en la primera frase, remate que invite a re-ver.
- **Siempre pedir la suscripción**: en los Shorts a la mitad (bloque `cta` con botón rojo
  animado) y al final; en los largos al 30-40 % y al final. Natural, en una frase, con ganas.
  - Mitad: like + suscripción («si te está gustando, dale like y suscribite, que lo mejor viene ahora»).
  - Final: una PREGUNTA concreta para comentar (¿Messi o Cristiano? ¿vos sobrevivías?) + like + suscripción.
  - `comment_q` en el guion (y en cada Short): la pregunta que encabeza la descripción. yt/build.py agrega
    solo el bloque de like/comentarios/suscripción y el link al canal del otro idioma.
- Voz: la de español queda como está (es-MX-JorgeNeural); inglés AndrewMultilingual.

## Lo que funciona en canales chicos (data/outliers/latest.md, se actualiza lunes y jueves)
Leer antes de elegir temas: son videos de los últimos 30 días con +50 mil vistas en canales de menos de 10 mil subs.
Patrones vistos (dic. 2026):
- Fútbol: un dato/curiosidad concreta en 20-60 s ("La red del arco NO es para frenar la pelota", "¿Por qué se acuestan
  detrás de la barrera?", "El origen de la Panenka", "La venganza más fría de la historia del fútbol", "Faltaban 72
  segundos…") y debates de nombres grandes ("¿Será Cristiano el primero en llegar a 1.000 goles?" 1,3 M con 3 mil subs).
- Misterios/historia: casos famosos sin resolver o resueltos (D.B. Cooper), ingeniería antigua sorprendente (el Coliseo
  subía leones por el piso; los romanos armaban un fuerte cada noche), "fotos que nadie puede explicar".
- Stickman: "¿Podrías sobrevivir a…?" con situación extrema concreta (eyectarte de un avión, despertar en un ataúd,
  tormenta de arena, tsunami, un día en los 80, el espacio sin traje); formato "Elegí A o B" para que comenten.

## Voces (elegidas por el dueño, 18/12)
- Español: **es-MX-JorgeNeural** en todos los canales. **es-US-PalomaNeural** se alterna con Jorge en misterios-es (`voices_alt` en el canal). No usar Alonso.
- Inglés: las de siempre (Ryan en fútbol, Andrew en misterios y stickman).
- Ritmo ágil y entretenido, sobre todo en los Shorts: futbol-es +30 %, misterios-es +28 %, stickman-es +32 %. No bajarlo.
- Música de fondo chill/divertida, bien bajita (ver `MUSIC_VOL` en yt/stickman/engine.py).

## Pedidos del público (comentarios)
- `python -m yt.comentarios` (corre con las estadísticas cada 2 h) deja los comentarios en `data/comentarios/latest.md` y en el panel.
- Si alguien pide un jugador, tema o época concreta: hacer un **Short** rápido (no un video largo) y nombrar al que lo pidió de forma genérica («nos lo pidieron en los comentarios»). El público se queda, lo comparte y comenta más.
- Cierre de Shorts y descripción: además de like y suscripción, invitar a **pedir el próximo tema en los comentarios**.

## Muñecos de fútbol reconocibles (pedido del dueño, 19/12)
- Cada jugador con la camiseta del equipo del que se habla (Messi en el Barça = azulgrana; en la selección = albiceleste; en Miami = rosa).
- `TEAMS` en scripts/generadores/mundiales.py tiene el dibujo real: rayas, rayas horizontales (`hoops`), franja de Boca (`band`), banda de River (`sash`), franja del PSG (`center`), mangas y medias. Para sumar equipos usar `M.add_teams(...)` (no pisa los buenos).
- `LOOKS` (mismo archivo) le pone pelo/peinado/barba según el `id` del muñeco (`messi`, `cr7`, `mbappe`, `diego`...). Si aparece un jugador nuevo, agregarlo ahí.

## Qué suma suscriptores (análisis 19/12)
- Fútbol Oculto pasó de 3 a 28 subs en un día con Shorts de Cristiano/Messi/Mbappé y el cierre pidiendo like + suscripción + qué jugador quieren. Football Uncovered +9.
- Misterios en español: los Shorts de sobrevivientes y récords (dos bombas, Titanic) superan las 1.000 vistas.
- Stickman en español: los mitos («Los vikingos nunca usaron cascos con cuernos») rinden más que «¿Sobrevivirías?».
- Los videos largos casi no tienen vistas: priorizar Shorts; en fútbol, el largo semanal se mantiene.

### Análisis 20/12
- Fútbol sigue siendo el motor: cada Short nuevo de futbol-es saca ~900-1.200 vistas y futbol-en ~800. Suscriptores: futbol-es 35, futbol-en 25, misterios-es 25, stickman-es 14.
- Misterios-es: los Shorts nuevos (Vuelo 19, Flannan, Dostoievski) quedaron en 19-262 vistas por tomas negras/vacías (búsquedas de imagen demasiado específicas o con «night/dark») e imágenes que no tenían nada que ver. Ya está arreglado en el render (búsquedas más cortas → imagen IA → repetir una imagen del video) y el tono es menos oscuro. Regla: búsquedas de 2-3 palabras, claras, y `wiki:` sólo para personas o lugares famosos.
- Mitos de stickman: final propio («comentá qué mito querés que desmintamos»), sin barra de «supervivencia».
- Los guiones con fecha (Navidad, aniversarios) llevan esa fecha en el nombre del archivo: dosificar no los sube antes del día anterior.

### Análisis 21/12
- Total de los canales: ~95.600 vistas (meta 100.000 para el 22/12). Subs: futbol-es 46 (+11), futbol-en 30 (+5), misterios-es 25, stickman-es 18, misterios-en 4, stickman-en 2.
- futbol-es sacó 12.300 vistas en 48 h con 12 Shorts: anécdotas cortas de Messi, Higuita y Maradona con un dato «prohibido» (gol anulado, roja, offside) rinden ~1.200 cada una.
- stickman-en casi no arranca (730 vistas en total): en inglés probar mitos y famosos (no «Could You Survive…» genérico) y pasarle los temas que mejor andan en español.
- GitHub corre `dosificar` 1 vez por día aunque tenga 4 horarios: la tarea diaria lo relanza a mano si la cola está vacía, para no perder subidas.
- Los pedidos de los comentarios (Taremi, Andy Najar) se hacen al día siguiente y se responde avisando.
- Horario de subida (mediana de vistas por hora de publicación): lo que sale entre las 12 y las 21 UTC rinde mucho más; de noche y de madrugada casi nada (sobre todo misterios y stickman). Ventanas: ES 12-23 UTC (9-20 h de Argentina), EN 14-23 UTC (9-18 h de Nueva York). Fuera de la ventana el video se programa solo.
- El cupo gratis de fondos IA (Cloudflare, 10.000 «neurons» por día) se terminó a la tarde: lo que se renderiza después usa los escenarios dibujados. No encolar de golpe más de ~20 Shorts con IA por día.

- 22/12 (00:20 UTC): ~108.800 vistas sumando los 8 canales: se pasó la meta de 100k. anime-en arrancó muy bien (~1.100 vistas por Short en horas) y anime-es casi nada (5-7 por Short): seguir con los dos, el algoritmo en español todavía está probando el canal.
- Motor stickman: la acción `kick` ahora es una patada de verdad (carga, golpe y la pelota sale volando; `kick_at` = segundo del golpe, `ball: false` para patear sin pelota). Antes el muñeco quedaba quieto. Bigote: `look.beardstyle = "stache"`.
- Motor muñecos: Naruto, Minato, Sasuke, Vegeta y Raditz; fondo `forest:day|sunset|night`; íconos `spiral`, `kunai`, `eye_red`.

- 22/12 (16:40 UTC) · Qué suma suscriptores: fútbol sigue primero (+4 es, +4 en en un día). Ronaldinho en el Bernabéu: 1.109 vistas en horas (clásico famoso + palabra fuerte «aplaudió de pie»). anime-en: la serie «Impossible Anime Versus» promedia ~1.150 por capítulo y los «What If» no arrancan (58 y 2) → en anime-en hacer sobre todo versus. stickman-es: «Mitos que todos creen» #1 (Einstein) 624 → seguir la serie. misterios bajó (Mona Lisa 68 en es, ~0 en en): probar títulos con más choque.
- Motor muñecos: «impact frame» en cada golpe con `sfx_text` (2-3 cuadros en negativo blanco y negro con líneas de impacto, zoom seco y temblor). Sale solo; no hace falta tocar los guiones.
- 23/12 · Subtítulos con números en cifras (los 3 motores, sale solo): el guion sigue escribiendo los números con letras para que la voz los lea bien («dos mil diecisiete», «seiscientos mil», «cuatro a cero», «cien por ciento»), y en pantalla se ven «2017», «600.000», «4-0», «100%» en un solo golpe. «un/una/uno» y «cero» sueltos quedan en letras (salvo «Ronda uno» → «Ronda 1» o marcadores). Código: `yt/numeros.py`.

- 23/12 (16:40 UTC) · Qué suma suscriptores: futbol-es 50→53 y futbol-en 35→37 (otra vez lo que más suma; «Récords imposibles» sigue arriba del canal: 964 de promedio). stickman-es 24→27 con «Mitos que todos creen» (763 de promedio, todos los capítulos entre 670 y 909): seguir. stickman-en, primer capítulo que pasa 100 (Walt Disney, 133). ALERTA anime-en: los Versus #1-#3 (21/12) hicieron ~1.150 cada uno, pero del #4 en adelante casi no tienen vistas (7, 11, 3); anime-es no arrancó nunca (0-11). Probar variedad de títulos (no siempre «X vs Y: ¿quién gana?») y ganchos con números o momentos famosos. Misterios: lo que más rinde son las fotos/casos con imagen fuerte (almuerzo en el rascacielos, Ötzi); apostar a Titanic/Chernóbil/Einstein.
- Motor stickman (limpio): el que narra gesticula cada ~1,7 s en los bloques largos (abre las manos, enfatiza; con «point» mueve el otro brazo). Se apaga por actor con `"talk": false`.

- 24/12 (16:45 UTC) · PRIMEROS NÚMEROS DEL ESTILO NUEVO (3D): futbol-es, Maradona 991 vistas en 3,7 h (la mediana vieja es 1.042, pero en más de 2 días); stickman-es, Pata de Elefante 939 en 4,6 h y Titanic 676 en 4,3 h (mediana vieja 757 a 2 días); futbol-en, Maradona 289 en 2 h. O sea: llega a lo mismo unas 10 veces más rápido. Falta ver si pasa el techo de ~1.000-1.200 por Short: mirar los mismos videos a las 24 y 48 h.
- Como casi todos los Shorts terminan cerca de ~1.000 vistas, las vistas por día dependen de cuántos se publican: desde el 27/12 van DOS por día en futbol-es, futbol-en, stickman-es y anime-en (los que tienen tracción). anime-es, misterios y stickman-en siguen con uno.
- anime-en saltó de 3.765 a 9.922 vistas y de 3 a 29 suscriptores en un día. anime-es sigue en 0 vistas por video: el problema es del canal, no del contenido.
- OJO al cambiar un guion que ya está en scripts/queue: primero mirar los trabajos `in_progress` de TODAS las ejecuciones (`actions/workflows/render.yml/runs?status=in_progress`), no sólo de las últimas. Si se toca uno en uso puede fallar el guardado y subirse dos veces.

- 25/12 (17:00 UTC) · ESTILO NUEVO A LAS 24 h: rompe el techo de ~1.000. stickman-es, «¿Cuánto durarías frente a la Pata de Elefante de Chernóbil?» 4.024 vistas y 81 likes en 27 h (mediana del canal 750); la misma en stickman-en 1.396 (mediana 4: es la primera que arranca en ese canal). futbol-es: Maradona 1.607, chilena de Cristiano 1.541, Ronaldinho 1.233 (mediana 1.041). futbol-en: 912-1.146 (mediana 674). misterios-es, Stonehenge 302 (mediana 64). anime-en 841 en 17 h (mediana 1.162, parecido). Mismo canal y mismo día, el Titanic contado como historia hizo 833: lo que hace la diferencia es la pregunta que pone al espectador en peligro («¿cuánto durarías…?») con un lugar famosísimo.
- Decisión: «¿Cuánto durarías?» va TODOS los días a las 21:00 UTC en stickman-es y stickman-en (reprogramado del 28/12 al 6/1). Hay que hacer capítulos nuevos para el 8/1 en adelante, siempre con lugares o casos famosos.
- anime-es (0-7 vistas) y misterios-en (27) siguen sin arrancar.

- 26/12 (16:45 UTC) · ANIME-ES ARRANCÓ: pasó de 55 a 2.570 vistas en un día y sumó sus 2 primeros suscriptores. «¿Por qué Goku se vuelve rubio?» 1.283 (30 likes) y «El capítulo de Pokémon que mandó a cientos de chicos al hospital» 1.011 en 19 h; los versus viejos, mediana 3. Lo que funciona: curiosidad real + nombre gigantesco (Goku, Pokémon). Decisión: DOS por día en anime-es desde el 27/12 (16:30 y 21:30 UTC), adelantando los que estaban del 11 al 22/1.
- Estilo nuevo a 48 h: Pata de Elefante 7.466 en stickman-es y 1.704 en stickman-en (medianas viejas 765 y 5) y sigue sumando; Titanic helado 900 y 711 en 20 h. Fútbol-es: chilena de Cristiano 1.796, gol del siglo 1.657, Ronaldinho 1.243 (mediana 1.045). Fútbol-en: 955-1.195 (mediana 737). Misterios-es: Chaplin 689 en 20 h, tsunami 280 en 4 h, Stonehenge 335 (mediana 63). Misterios-en sigue sin arrancar (4-32).
- «Fuego contra rayo» (pelea de personajes desconocidos) quedó en 229: confirma el pedido del dueño, sólo curiosidades y casos reales con nombre famoso.
- La versión en español de un tema puede tardar 1-2 días en despegar en un canal nuevo: no sacar conclusiones a las 24 h.

- 27/12 (16:45 UTC) · «¿CUÁNTO DURARÍAS?» SIGUE SIENDO LO MEJOR: Pompeya hizo 2.136 en unas 19 h en stickman-es (mediana vieja 765) y Titanic helado 1.048. Seguir con un lugar o caso famosísimo por día.
- anime-es sigue creciendo (5.376 vistas, 5 suscriptores): Hulk 1.403, Goku 1.323, Sony contra Marvel 1.296 en 17 h, Pokémon 1.058 (mediana vieja 3). anime-en parejo: Pokémon 1.173, Goku 1.115, Sony 967, Hulk 860. O sea: curiosidad real con nombre gigante, también Marvel de vez en cuando.
- Fútbol, estilo nuevo contra mediana vieja (1.045 es, 737 en): Cristiano 992 1.203 y 38 likes en menos de un día, Mano de Dios 1.113 es y 1.068 en, gol 66 966 es y 406 en, Ronaldo 862 en. Rinde lo que está pasando hoy (récord de Cristiano) y los nombres eternos.
- misterios-es: tsunami 810 y Chaplin 753 (mediana vieja 63), Einstein 356. La llave del Titanic, 18: título muy parecido a otro ya publicado; no repetir tema en el mismo canal. misterios-en (<40) y stickman-en (Pompeya 22, Titanic 763) siguen irregulares: no sacar conclusiones antes de 48 h.
- Fecha caliente: el 3/1/2027 Demon Slayer promete anuncio; el Short del cocodrilo (quién lo creó) sale ese día. Cristiano está en 992: a los 995 y a los 1.000, Short exprés.

### Mejora de motor del 27/12 (tarde)
- `yt/tres/nieve.mjs`: montaña nevada completa para reutilizar: `pico`, `cordillera`, `nevado`, `ventisca().cae(t, viento)`, `gorroLana(f)`, `bufanda(f)`, `fuselaje`, `avioncito().gira(t)`, `helicoptero(color)` y `caballo().trote(fase, k)`. Con nieve usar exposición ~.86: con más se queman las caras.
- `yt/tres/bichos.mjs`: `cocodrilo(f)` convierte un muñeco en cocodrilo con boina y anteojos; la mandíbula sigue sola a la voz. Sirve de modelo para otros animales que hablan.
- `yt/tres/bano.mjs`: Messi bañando al bebé Lamine Yamal, listo para reutilizar.
- Jinetes: `arr.g.position.y = lomo - arr.root.position.y + .12`, después de `pone` (si no, queda parado arriba del caballo).
- Soles con rayos: nunca disco rojo con rayos blancos y rojos (es una bandera con historia sensible); sol amarillo sobre cielo celeste.

### Mejora de motor del 27/12 (noche)
- Capítulos de largos: si el remate cambia y falta la palabra que busca la escena («comentalo», «suscribite»), `pw` usa el comienzo de la última frase en vez de cortar el render. Los carteles que hablan del Short («¿tu casa?», «acordate…») llevan su versión con `voz.num`.
- Marcadores de fútbol en 16:9: tamaño `Q = W>H ? H*.72 : W`; si no, salen gigantes.
- Fotos en Shorts (`c:[x,y,zoom]`): la `y` va de abajo (0) hacia arriba (1). Para que se vea una cara que está arriba en la foto, y = .8 o más.
- Recreaciones de muñecos de prueba: pedir «mannequin with a blank faceless smooth plastic head, visible metal joints»; con «dummy» sale una persona real. Regenerar una sola imagen tarda un minuto con `material.yml -f ids=<caso> -f buscar_min=0`.
- `actualizar.yml` y `render.yml`: si la descarga del repo se cuelga, a los 6 minutos se corta y se reintenta sola.

### Mejora de motor del 26/12
- `yt/tres/tropico.mjs`: `palmera(escala, inclinación)` con hojas que caen (antes se cerraban como un tulipán) y `silueta({color, lado, arco})` para mostrar gente real a lo lejos con respeto, sin caricatura.
- Muñecos sentados: el motor ya los apoya solo; no bajar `root.position.y`, alcanza con `lL/lR:[84,4,80]`.
- Pueblos reales, víctimas y tragedias: siluetas o lugar vacío, sin nombre ni retrato de la víctima, y el remate explica por qué hay que respetarlos.

### Mejora de motor del 27/12
- `yt/tres/atmos.mjs`: `haz(largo, radio, color, alfa)` es un cono de luz con volumen (`.luz(k)`) y `polvillo(n, [w,h,d], [x,y,z])` es polvo flotando (`.vive(t)`). Cuidado: con arena o pared clara queman la imagen; usar colores oscuros y alfa baja.
- `yt/tres/espacio.mjs`: `solazo` (Sol con superficie viva y corona), `tierra`, `lugar(lon, lat, r)` para marcar ciudades, `traje` de astronauta y `sonda`.
- Carteles con poste: el poste va detrás del cartel (z -.03), si no atraviesa las letras.
- En los festejos, los compañeros van detrás del protagonista y todos de frente a la cámara.

### Temas: siempre famosos (pedido del usuario, 21/12)
- Cada Short o video tiene que ser de algo o alguien MUY conocido: Messi, Cristiano, Mbappé, Maradona, Mundiales, Champions; Titanic, Chernóbil, Tutankamón, vikingos, Napoleón; One Piece, Naruto, Dragon Ball, Marvel. No importa que ya haya miles de videos del tema: lo famoso se busca y se recomienda más.
- Nada de temas o jugadores poco conocidos elegidos al azar. Los pedidos de los comentarios se hacen solo si el personaje es famoso (Taremi sí, de a uno; Andy Najar no: casi nadie lo busca), y cada tanto, no siempre.
- Videos LARGOS: al menos uno por semana en cada canal (también anime). Se pueden armar reusando los Shorts que más rindieron (`scripts/generadores/recopilar.py`, y en anime `anime_largo1.py` como modelo), siempre con temas famosos en el título.

### Fondos y escenarios siempre en contexto (pedido del usuario, 21/12)
- Todo tiene que ver con lo que se cuenta: un partido → estadio (`stadium`/`pitch`); hotel, casa, oficina → `room`; gala o palacio → `gala`; museo, teatro o armería → `museum`; selva, playa o montaña sólo si la historia pasa ahí.
- El `ai` (fondo IA) describe el lugar real de la escena, y el `scene` (dibujado) es el respaldo cuando no hay IA: los dos tienen que coincidir. Nunca dejar el escenario por defecto (selva) en un video de fútbol.
- Cámara: pocos zooms y con sentido, siempre al personaje del que se habla (estilo limpio).

- 27/12, motor de fotos: `entera` muestra la foto apaisada completa como copia de época sobre su fondo desenfocado; usarla en el gancho y el cierre cuando el video trata de una foto.
- 28/12 (15:00 UTC) · RITMO: 4 SHORTS POR DÍA en futbol-es, futbol-en, stickman-es, anime-es y anime-en (stickman-en sigue con 2; misterios es/en con 1). Motivo, medido video por video: un Short hace el 90 % de sus vistas en las primeras 24 h y casi todo a las 48 h; los videos de más de 4 días aportaron sólo ~300 de 13.700 vistas en el último día (2 %). Las vistas NO se acumulan solas: dependen de cuántos se publican. Del 18 al 22/12 futbol-es publicó 6-13 por día y cada uno hizo igual ~1.000 (8.000-10.000 vistas por día); al bajar a 2 por día cayó a 2.500-3.500 aunque cada video rinde más (media 1.544 contra 775).
- Control del ritmo: mirar cada día la media por video a las 24 h. Si con 4 por día baja más de un 30 % contra la media del 24 al 27/12 (futbol-es 1.544, futbol-en 991, stickman-es 2.384, anime-es 1.108, anime-en 928), volver a 3. Horarios UTC: futbol-es 16, 19, 22 y 01; stickman-es 16:30, 18:45, 21 y 00; anime-es 16:30, 19, 21:30 y 00:30; futbol-en 17, 20, 22:30 y 01; anime-en 17:30, 20, 22:30 y 01. Lo ya programado alcanza hasta el 4-6/1: hay que producir 3 temas nuevos por noche en fútbol, stickman y anime (misterios, 1).
- Temas que rompen el techo de ~1.000: una sola jugada o decisión rarísima de una figura enorme (Higuita 2.379, Cristiano aplaudido por la Juve 1.955, gol del siglo 1.695, récord de Cristiano 1.636), Marvel/Dragon Ball con «el motivo real» (Hulk 1.467, Sony 1.422, Goku 1.339) y «¿Cuánto durarías?» en un lugar real famosísimo (Chernóbil 7.866, Pompeya 2.346). Flojos: fechas o estadísticas sin protagonista (66 goles 512 en inglés), temas repetidos en el canal (llave del Titanic 26).
- 28/12, motor 3D: `yt/tres/aldea.mjs` trae piezas de campo para reusar: `gallina` (camina, picotea, aletea), `abuela(f)` (convierte un muñeco en abuela con pañuelo, canas y anteojos), `casita`, `noria`, `monoblock` abandonado, `hongo` y `radiacion`. `letrero` acepta `calado:1` para carteles recortados (triángulos, siluetas) sin fondo negro.
- 28/12, motor 3D: `monumentos.mjs` trae `estatua` (con pátina que cambia de cobre a verde), `pedestal`, `escudo`, `moneda`, `galera`, `fez` y `piramide`; `bichos.mjs` suma `peludo`, un espíritu del bosque propio que saluda, llora y salta (para hablar de criaturas famosas sin dibujarlas). `dinos.mjs` trae `Dino` (con o sin plumas), `pavo`, `golilla` (cuatro patas con gola), `garra` y `fosil` (convierte cualquier pieza en piedra). `estambul.mjs` es el molde para partidos con varios goles: marcador animado, gol de pie, de cabeza, rebote y penal atajado.
- 28/12, día al aire libre: con cielo celeste más oscuro, menos brillo y pasto más saturado los muñecos se despegan del fondo; el fondo casi blanco los lavaba.
- 28/12 (17:00 UTC) · DURACIÓN: en nuestros canales los Shorts de 31-37 s rinden x1,7 y los de 42 s o más x0,3 contra la mediana de su canal. Se rehacen más cortos los 62 programados que pasaban de 42 s: `python3 -m yt.encorto` lista los que faltan por fecha y `python3 -m yt.encorto <tema>-<idioma>` los encola; al subir el nuevo, el viejo queda privado y sin fecha (nunca salen los dos). Por cupo de YouTube: hasta 4 por canal por día en misterios y 2 en el resto, siempre los de fecha más cercana, dejando lugar a la producción nocturna. El cupo se renueva a las 08:00 UTC.
- El validador ahora estima segundos (inglés .305 s por palabra, español .33) y rechaza lo que pase de 42 s. Referencia: 112 palabras en español o 120 en inglés dan ~37 s.
- 28/12 · Total 194.160 vistas y 251 suscriptores. Lo mejor: «¿Cuánto durarías?» en Chernóbil (7.867, x8,8 su mediana) y Pompeya (2.346, x2,6), Higuita (2.437, x2,3), Chernóbil en inglés (1.712, x4,3) y el tsunami (1.016, x2,3).
- 28/12 (19:30 UTC) · VOCES: el servicio de voz se cae por horas. El render ahora usa la voz ya revisada de `previews/tres/voz/<nombre>/` si coinciden texto, voz y velocidad; por eso, antes de encolar un Short, copiar a main su carpeta de voz junto con la escena: `git checkout origin/motor-3d -- previews/tres/voz/<nombre>-es previews/tres/voz/<nombre>-en`.
- 29/12, motor 3D: `utiles.mjs` (falda, velo, barba larga, corazón, rayo que cae, `bichin` = criatura redonda propia, `arana`, `telarana`, `foco`), `partido.mjs` (`montaC` para escenas de estadio, tablero, botín, copa, aro de básquet, parlante, notas, estela de pelota), `arena.mjs` (Coliseo con público, casco, espada, escudo, tridente, red) y `volcan.mjs` (volcán en erupción, barco de vapor, ola gigante). `espacio.mjs` exporta `TI`, los contornos de los continentes, para dibujar mapas.
- 29/12, voces: si una voz pasa de 37 s por poco, `python scripts/apretar_voz.py <id> 1.05` (en motor-3d, tope 1.1) la acelera sin volver a pedirla al servicio, que se corta seguido. En los planes de fotos el eje vertical va de abajo (0) hacia arriba (1).
- 29/12, motor 3D, ARRANQUE (sale solo en todos los Shorts; en los largos no): antes el primer segundo era casi una foto quieta y el cuadro 0 no tenía subtítulo. Ahora el cuadro 0 muestra de cerca la cara del protagonista con la primera frase ya escrita y en 0,8 s la cámara se abre hasta el encuadre de la escena (`yt/tres/arranque.mjs`); en las fotos se abre con más profundidad. Por eso el cuadro 0 importa: que el protagonista esté de frente, que nada quede detrás del cartel y sin fogonazo blanco en t=0. Si una escena choca, `crear` devuelve `arranque:0` (sin arranque), `arranque:1.2` (más suave) o `arranque:[1.4,x,y]` (a qué punto mirar, de -1 a 1; sirve cuando el protagonista no es un muñeco `Figura`). No sumar otro zoom propio en el primer segundo.
- 29/12, ARRANQUE, revisión: en fotos no se suma profundidad (deformaba orejas y bordes), sólo el acercamiento. Mirar siempre el cuadro 0: si el protagonista del que habla la frase queda afuera (pasó con Messi y Boateng), fijar `arranque:[zoom,x,y]`.
- 29/12, motor 3D, PISADA: suela redondeada y sombra de contacto bajo los pies (`yt/tres/apoyo.mjs`), automática cuando el piso está en y=0. Los pisos nuevos, siempre en y=0. Falta medir con vistas si el arranque baja el abandono de los primeros 2 segundos: comparar a las 48 h contra los Shorts del 24 al 28/12.
- 29/12, gestión: el 28/12 fue el primer día con más de 20.000 vistas entre todos los canales. Casi todos los Shorts juntan ~1.000 vistas en 12 h y ahí frenan (YouTube los prueba con ese público y no los amplía). Los que siguieron: Pata de Elefante 7.927, Higuita 2.845, Pompeya 2.372 y Cristiano aplaudido 2.005 (28-30 s los cuatro), Cristiano a 8 goles 1.950 (37 s) y Yamal 1.751 (35 s). Por eso los guiones nuevos van a 95-100 palabras.
- 29/12, medición: `yt.stats` guarda las vistas exactas a las 12, 24 y 48 h de cada video en `data/stats/horas.json`, y `yt.aprende` arma con eso la tabla por duración y «arranque nuevo» contra «arranque de antes». Mirarla antes de decidir; sirve recién con 8 o más Shorts por grupo.
- 29/12, contadores en pantalla: que lleguen al número final por lo menos 0,4 s antes de que se cierre el cartel (en el del avión se leía «19» mientras la voz decía veinte). «1 MINUTOS» y parecidos los corrige solo `cartel`.
- Cristiano sigue en 992 según lo último publicado (Supercopa saudí, 23/12); falta confirmar el partido del 27/12 y el clásico con Al Hilal, que sería el 1/1. A los 995, Short exprés.
- 30/12, gestión: suscriptores futbol-es 90, futbol-en 61, stickman-es 58, anime-en 41, misterios-es 31, anime-es 22. Lo mejor de las últimas 24 h: Roberto Carlos 1.563 en futbol-es (los demás, 900-1.180) y SIUU 1.181 en futbol-en. Flojos: los largos de 8 historias (51 y 109) y Pickles en inglés (363): un perro no reemplaza a un jugador famoso en el título.
- 30/12, títulos: antes de encolar, buscar el tema en `scripts/done/<canal>`: el Short nuevo de Amelia Earhart repetía palabra por palabra el título de uno del 22/12 (74 vistas). Se cambió antes de publicar; un título casi igual ya había hundido la llave del Titanic (18 vistas).
- 31/12: un canal nuevo tarda de 0 a 4 días en despegar y lo publicado antes queda en cero para siempre (0 de 33 levantaron). En un canal nuevo, guardar las mejores historias para después del despegue, o reestrenarlas (ver «Arranque en frío» en `data/aprendizaje.md`). «¿Cuánto durarías?» sigue siendo el rasgo que más rinde (x1,6, 4 % de azar).
- 2/1/2027 · DURACIÓN, corrección: con más videos medidos a la misma cantidad de horas, los Shorts de 28-31 s rompieron la pared de las ~1.000 vistas en 5 de 22 casos; los de 32-37 s, en 1 de 60; los de 38 s o más, en 5 de 40. Los de 30 s o menos rinden x1,45 (1 % de azar). Los temas nuevos de fútbol, anime y stickman se escriben para 28-31 s: 80-92 palabras en español (voz +16/+20 %) y 85-98 en inglés. En inglés, si da más de 32 s, acortar frases antes de encolar. Revisar la tabla cuando haya 20 de la tanda nueva.
- 2/1, gestión: ~10.000 vistas entre anoche y las 13:30 de hoy. Suscriptores futbol-es 113, stickman-es 83, futbol-en 70, anime-en 51, anime-es 48, misterios-es 37. Misterios-es despegó: los últimos 4 días promedian 826 por Short (Anastasia 1.228, Mona Lisa 1.097) contra una mediana histórica de 226. Roblox sigue en cero en los dos canales: decidir el 3/1 a la noche.
- 2/1, hueco: fútbol y anime quedaban sin Shorts desde el 6/1 (todo lo demás se había adelantado). Antes de adelantar fechas, mirar que queden por lo menos 4 días cubiertos por canal.
- 2/1, motor 3D: `opciones(a,b,t,t0,t1,{t2,sz,ca,cb})` (en `base.mjs`) pone los carteles «A) …» y «B) …» uno debajo del otro sin que se pisen, en los dos idiomas. Usarlo en la pregunta final en vez de dos `cartel`. Criatura propia con cuernos, púas y colmillos: `bestia` en `escenas/hechizo.mjs`. Si un personaje propio se parece a uno conocido del que habla el video (rosa, redondo), cambiarle la silueta.
- Números de serie usados hasta el 6/1: «Secretos del anime» #43 y «¿Cuánto durarías?» #26. Siguen #44 y #27.
- Cristiano sigue en 992: Al Nassr perdió 0-1 con Al Hilal el 1/1. Próximo partido, 7/1 contra Al Fateh. A los 995, Short exprés.
- 2/1, motor, SONIDO: lo que a veces se acercaba a la voz no eran los efectos sino el tambor de la música, que pega en cada corte, justo donde arranca la frase. `cuidar_voz` (en `audio.py`) ahora lo baja sólo encima de las palabras y lo deja entero en las pausas. Medido en cuatro Shorts, el peor 5 % de las palabras pasó de 4,8 a 9,5 dB sobre el fondo (Pelé) y de 11,8 a 16,6 (Cristiano). No toca la música de Roblox. Sale solo en todos los videos nuevos.

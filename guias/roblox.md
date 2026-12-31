# Canales de Roblox (desde el 29/12/2026)

`roblox-es` («Tino Cubo») y `roblox-en` («Tino Cube») usan las cuentas que eran Misterios y Stickman en inglés. Los videos viejos están en privado; la lista para volver atrás está en `data/archivo/`.

**ACTIVOS desde el 29/12 a la noche:** el usuario ya cambió nombre e identificador (@tinocubo y @tinocube), eligió la voz y quedan declarados «para niños». Se sube todo lo que se pueda.

**Qué son:** historias cortas de ficción para chicos, con personajes de bloques propios y juegos de Roblox del momento nombrados en la voz y el título.

**Reglas**
- La primera frase nombra Roblox o el juego («En este juego de Roblox…», «En Adopt Me me ofrecieron…»).
- Estructura: situación rara en 3 s → regla o deseo → algo sale mal → suscripción → giro → final gracioso o tierno → última línea abierta que empalma con la primera.
- Elenco fijo: Tino (protagonista), Luna, la abuela. Los demás se inventan por episodio (`extra(i,{...})`, `Bicho`).
- Nunca: el logo de Roblox, los colores del muñeco por defecto, personajes de juegos ajenos o de otros canales, promesas de Robux gratis, miedo de verdad, violencia, datos personales.
- Los canales están declarados «para niños»: no hay comentarios, así que no se piden. En la descripción va siempre «Historia original de ficción… No es contenido oficial de Roblox».
- Cuentos cortos: 95-110 palabras. Voz (elegida por el usuario, los dos idiomas): en-US-AndrewMultilingualNeural +10 %, SIEMPRE actuada: en `scripts/tres/<id>.json` va `"emo"` con una letra por frase: n normal, a alegre, g grito, u susto, s secreto, t triste, i intriga, r pícaro, p pregunta. El campo `oido` del json de la voz dice cuánto se entiende (mirar lo que marque «distinto»). En español la máquina escucha cada frase y, si no se entiende, la repite (el registro de voz-3d.yml dice «se entendía… quedó en…»). Las frases de una a cuatro palabras son las que peor salen («Le hice cosquillas.», «Quise cortarlo.», «Cayeron cien.»): escribirlas pegadas a otra más larga o con otras palabras.

**Cómo se hace uno**
1. `scripts/tres/<id>-<es|en>.json` en la rama `motor-3d` (con `git push` se genera la voz).
2. Escena `yt/tres/escenas/<id>.mjs` con `rbx(voz,w0,h0)`: `R.actor`, `R.pon`, `R.toma`, `R.chat`, `R.hud`, `R.suscribite`, `R.arma`. Mapas: `barrio`, `bosque`, `obby`, `granja`, `mar(R)` (playa con olas, islita y barco). Corte cada ~1,6 s. Ejemplos: `shawarma.mjs`, `dragon.mjs`, `vendedor.mjs`.
3. Hoja de cuadros en los dos idiomas, sonido medido y, con la voz REAL, recorrer toda la historia cada 0,35 s en miniatura (`render.mjs … --w 108 --cuadros …`): las hojas saltean cuadros y una toma puede fallar recién en GitHub.
4. Textos en `scripts/generadores/roblox_textos.json` y `python3 -m scripts.generadores.roblox_cola <id>-<lang> <AAAA-MM-DDTHH:MM> …`.

**Horarios** (pedido del usuario el 29/12: son chicos y están de vacaciones, así que de mañana a la tarde, no de noche). En UTC:
- es (de 9:30 a 20:00 de Argentina): 12:30, 14:00, 15:30, 17:00, 18:30, 20:00, 21:30, 23:00.
- en (de 9:00 a 19:30 de Nueva York): 14:00, 15:30, 17:00, 18:30, 20:00, 21:30, 23:00, 00:30.
- Largos: es 14:00, en 15:00, preferiblemente sábado o domingo.
- Cuando vuelven las clases (Estados Unidos y México, primera quincena de enero; Argentina, marzo), entre semana correr todo a la salida de la escuela y dejar la mañana para el fin de semana.
- Cada semana mirar «Hora de salida» en `data/aprendizaje.md` (vistas a las 24 h por franja y por canal) y mover los horarios hacia lo que rinda. Vale para los ocho canales.

**Serie «En este pueblo de Roblox» / «In this Roblox town»** (la que más rinde hoy en canales chicos, ver `data/outliers/latest.md`): una regla absurda por pueblo, contada en ~80 s (200-235 palabras, se marca sola con `historia` y el validador la acepta). Molde: regla → tres ejemplos graciosos → le sale mal a Tino o llega alguien distinto → suscripción → todos se equivocan con él → giro con ternura → fiesta → última línea que empalma con la primera. En `roblox.mjs`: `pueblo(R)` (cal, den, hud, chat, q), `plano(R,tipo,x,z,k,t)`, `tinte`, `COMIDA`, `lluvia`, `perrito`, `veces`. Los personajes que hablan de cerca van con la cámara apuntando más abajo: la boca tiene que quedar arriba del subtítulo.

**Largos** (16:9, 8-10 min): siete historias del pueblo como «DÍA 1…7» con apertura y cierre propios. Textos en `scripts/generadores/roblox_largos.json`; `python3 -m scripts.generadores.roblox_largo <clave> <es|en> <AAAA-MM-DDTHH:MM>`. Corta solo la frase puente y los «suscribite» repetidos.

**Hechos:** 1 noche99, 2 huevo, 3 abuela, 4 obby100, 5 amigo, 6 rpuerta, 7 escondidas, 8 vendedor, 9 dragon, 10 shawarma. Pueblo: 11 cabezon, 12 lluvia, 13 sombra, 14 congelado, 15 colores, 16 silencio, 17 numero, 18 dibujo, 19 lava, 20 perros, 21 flota (mentira = flotás), 22 mandan (mandan los chicos), 23 crece (algo lindo = crece). Juegos: 24 fruta (Blox Fruits), 25 papa (obby), 26 tarea (Grow a Garden), 29 tres (Brookhaven, papá salta a las 3 AM), 30 pesca (Fish It, la abuela buceando). Pueblo: 27 risa (cada risa, una moneda; Nico), 28 boton (botón rojo, sala de juegos). **Chistes cortos (15-22 s):** 31 mama (obby nivel 99, ¡a comer!), 32 hermano (5 minutos), 33 empuje (3 horas encerrados, decía EMPUJE), 34 pip (Steal a Brainrot, 200 bichitos y la mamá), 35 perrogamer (el perro famoso), 36 lag (la abuela con lag gana la carrera). Chistes de 23-27 s: 37 tortilla (Steal An Egg, el huevo con la abuela), 38 crac (noche 99, Luna comiendo papitas), 39 plantado (Grow a Garden, 40 hermanitos), 40 retrato (dibujar a Tino, la papa con capa). Cuentos de 35 s: 41 tortuga (Adopt Me, la isla es la mamá), 42 casaviva (Brookhaven, la casa de una moneda). Pueblo: 43 nombre (dicen tu nombre y aparecés; Milo), 44 comes (te convertís en lo que comés; el árbol de brócoli). Próximo número: 45. Ya hay dos reglas sobre mentir (11 y 21): no hacer una tercera.

**Ideas:** Murder Mystery 2 (el sheriff que no quería), un pueblo donde todos tienen el rango a la vista, concierto de K-pop, más chistes cortos. Segundo largo hecho («lava7», 3/1: lava, comes, flota, crece, perros, mandan, nombre). Tercero para el 9-10/1: cuentos de juegos famosos (huevo, abuela, obby100, dragon, shawarma, fruta, tortuga, casaviva) con apertura y cierre nuevos.

**Para entrar en YouTube Kids** (lo decide YouTube, nadie lo garantiza): final con un valor claro (amistad, compartir, valentía), nada de compras, retos peligrosos, burlas ni engaños; título que cumpla lo que promete; historia que se entienda sola; pocas llamadas a suscribirse (una por Short). Fuente: https://support.google.com/youtube/answer/10774223

**Diario**
- 30/12 (16:40 UTC), primer día: 12 Shorts públicos (6 por canal), 10 vistas en total. Revisado desde afuera con `verificar.yml`: los dos canales y todos los videos se ven, están procesados, sin restricciones, marcados «para niños» y en categoría Juegos. No hay falla técnica: YouTube todavía no los está mostrando. Referencia propia: anime-es estuvo varios días en 0-7 vistas por Short y pasó a ~1.000 cuando llegaron temas con nombre gigante. No sacar conclusiones antes de 48 h; si el 2-3/1 sigue igual, cambiar UNA cosa por vez.
- PRUEBA para las historias 27 en adelante: en `data/outliers/latest.md` varios de los más vistos de Roblox en canales chicos son chistes de 8 a 30 s (x622, x210, x136, x129), no sólo cuentos. En cada tanda, 2 de las 6 piezas van como «chiste corto»: 15-22 s, una sola situación que se entiende sin sonido, remate visual y vuelta al principio, 40-60 palabras. Comparar contra los cuentos a las 48 h.
- Otras ideas vistas ahí, para adaptar con historia propia: un pueblo donde todos tienen un rango a la vista, y uno donde pasa algo cada vez que dicen tu nombre.
- Al reconvertir un canal, comparar `data/archivo/` contra TODOS los ids de `scripts/done/<canal viejo>`: el 30/12 había cinco Shorts viejos de stickman-en todavía programados en Tino Cube porque la lista de subidas de YouTube no los trajo.
- **30/12, tarde.** El usuario pidió no esperar al 2/1 para probar el estilo nuevo: los chistes cortos y las historias 27 a 30 salen desde hoy, intercalados entre los horarios fijos, para comparar cuanto antes. Comparar a las 48 h: vistas y porcentaje visto de los chistes (31 a 36) contra las historias (27 a 30) en los dos idiomas.
- **Piezas nuevas en `yt/tres/roblox.mjs`:** ELENCO.papa, mama, hermano y nico; `panadero()`, `enMano(b, objeto)` (llamar a la función DESPUÉS de `pon`), `fideos()`, `patito()`, `moneda()`. Un mapa propio va como `R.mapa({g: group(...)})`. Un disco acostado va adentro de un `group`: `R.cosa` le borra el giro al objeto suelto.
- **Cuidados:** para "quedar cubierto de humo" usar polvo claro (`tinte(b,'#e6e2ee',.8)`), nunca oscurecer la piel. Los animales bajos van sobre una tarima: si no, los subtítulos los tapan. La panza de un Bicho no puede llegar a la boca.
- **31/12, noche.** 37 a 44 para el 2/1 (cuatro chistes, dos cuentos, dos pueblos). Juegos con más gente en diciembre de 2026: Anime Pixel Legends, Steal An Egg, Blox Fruits, Brookhaven, Murder Mystery 2, Adopt Me, RIVALS, 99 Nights in the Forest. Los juegos para mayores de 13 no se nombran.
- **Piezas nuevas:** `carita()` (cara animada para cualquier objeto), `multitud(R,b,n)` (decenas de copias animadas), `puf()` (nube de aparecer), `sofa()`, `maceta()`, `bote()`, ELENCO.milo, `P.W(línea,/es/,/en/)` (todas las veces que aparece una palabra) y `P.M.arboles`.
- **Voz:** no escribir «shhh»: lo deletrea. **Inglés:** los carteles con medidas o números van con `tr()` (mph, ft, 10,000).

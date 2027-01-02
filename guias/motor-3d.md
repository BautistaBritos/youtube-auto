# Motor 3D (yt/tres)

Shorts con escenas 3D reales: three.js en Chromium sin GPU, gratis, corre en GitHub Actions (~4-5 cuadros/s con 4 núcleos).

- Guion: `scripts/tres/<id>.json` (`lineas`, `voces`, `escena`). Voz: `python -m yt.tres.voz` (todo el texto de una vez = entonación más natural).
- `python -m yt.tres.audio voz` recorta silencios muertos; `... mezcla` arma música, ambiente y efectos propios (sintetizados) y deja -14 LUFS.
- `node yt/tres/render.mjs <escena> <voz.json> <salida.mp4> [--fps 60] [--cuadros 1,2,3 --w 540]` (con `--cuadros` saca imágenes para revisar).
- `figura.mjs`: muñeco articulado (poses, carrera, caras). `elenco.mjs`: personajes. `estadio.mjs`, `barco.mjs`: mundos reutilizables.
- `vida.mjs` (automático en todas las escenas): el muñeco de cara más grande que mira a cámara y tiene `boca` ≥ .08 habla con la voz real (la curva la calcula `audio.py voz`) y acompaña los acentos con cabeza y cejas; todos respiran, pestañean y mueven la mirada. `boca` marca cuánto se abre, ya no hace falta animarla con senos. Para apagarlo: `mudo:1` (no habla) o `quieto:1` (nada) en las opciones del muñeco; las estatuas (piel cambiada de material) ya quedan quietas.
- `rebote.mjs` (automático en todas las historias de bloques, lo usa `R.arma`): 1) el primer cuadro muestra de cerca la cara del protagonista y en 0,8 s se abre; 2) en cada corte los muñecos entran con un rebote y la cámara con un golpecito; 3) el que salta o cae se agacha antes, se estira en el aire y se aplasta al pisar. No hace falta animarlo en la escena. Se apaga con `tieso:1` en el muñeco o `R.arma(TO,{rebote:0})`. Para medir el salto vuelve a calcular la toma unos instantes antes y después: la función de la toma tiene que depender sólo del tiempo (nada de contadores ni de dibujar en ella algo que no se borre).
- `sonido.mjs` + `juego.py` (historias de bloques; **APAGADO desde el 2/1/2027 hasta que el usuario lo escuche y lo apruebe**: se prende con `R.arma(TO,{sonido:1})` o, para todas, `sonido=1` en `arma` de `roblox.mjs`): el sonido sale de la animación. Antes de dibujar se recorre la historia entera (0,1-0,3 s) y se anota qué pasa: pasos, saltos, caídas, pisadas, globos de chat, carteles, contadores, cosas que aparecen y el botón; cada cosa lleva su efecto suave, con volumen según la cercanía y del lado en que se ve. Con las caras y poses de cada toma se elige el ánimo de la música (alegre, fiesta, acción, misterio, susto, triste, tierno); entran compases enteros y las colas del final caen sobre el principio, así el Short se repite sin corte. De día hay pajaritos y de noche grillos en los mapas con `libre:'prado'` (en los propios, agregarlo). Lo que la escena pone a mano en `sonidos` manda: el automático se calla cerca de eso, así que ya no hace falta poner pasos, saltos ni «plin» de carteles. Para que una cara hecha con un objeto cuente, usar los mismos campos de siempre (`sonrie`, `ceja`, `ojos`). Se apaga con `R.arma(TO,{sonido:0})`: vuelven la música «aventura» y la mezcla de antes.
- `tomas.mjs`: `taller` + `monta` arman una escena como lista de tomas con carteles (así se hacen todas las nuevas).
- `bichos.mjs`: `Vibora` (repta, se enrosca, cuelga de una rama) y `Pajaro` (vuela, se marea). Ejemplo: `escenas/serpientes.mjs`. Falta: perro, gato, tiburón. `peludo(o)`: criatura de bosque propia (`g.pon(X,Y,Z,ry,k,{t,boca,triste,saluda,salta})`).
- `aldea.mjs`: gallina, abuela, casita, noria, monoblock, hongo, radiación. `monumentos.mjs`: estatua con pátina, pedestal, escudo, moneda, galera, fez, pirámide. `escenas/estambul.mjs`: molde de partido con marcador y varios goles.
- `escenas/venus.mjs`: suelo de lajas volcánicas, tambor que se aplasta (deforma la malla), lluvia que se evapora y sonda con paracaídas, para reusar en temas de espacio.
- Contraste: si el muñeco es naranja, el fondo no puede ser naranja. Oscurecer lo de atrás antes que cambiarle la ropa.
- Escena = función del tiempo, sincronizada con palabras de la voz (`pw(linea, /palabra/)`). Una toma nueva cada 1,5-3 s.
- Revisar SIEMPRE una hoja de ~24 cuadros antes del render completo: encuadre, textos encimados, luces quemadas.

Estado: aprobado por el dueño. Es el único motor para videos nuevos.

## Fotos vivas (misterios)

- `yt/tres/fotos.mjs`: la cámara se mueve dentro de fotos reales o imágenes realistas usando su mapa de profundidad (foco, agua, niebla, polvo, película). Ejemplo: `escenas/foto_llave_titanic.mjs`. Sin muñecos, tono serio.
- Material: `scripts/material/<id>.json` (búsquedas de Commons + pedidos de imágenes) → flujo "Material realista" → `previews/material/<id>/` (jpg + `.prof.png` + `registro.json` con licencias).
- Imágenes: `flux-2-klein-4b` rinde unas 15 por día con el cupo gratis; `klein-9b` es apenas mejor y rinde la mitad. El cupo vuelve a las 00:00 UTC.
- Cada imagen generada lleva el rótulo "Recreación con IA" y cada foto de época "Foto real de archivo". Nunca hacer imágenes realistas de una persona real haciendo algo.

## Peleas de anime

- `yt/tres/anime.mjs` (luchadores), `pelo.mjs` (pelo por mechones), `poderes.mjs` (auras, rayos, ondas, rocas). Ejemplo: `escenas/brasa_tormenta.mjs`.
- Los luchadores son originales nuestros (Brasa, Tormenta): nombre, diseño y poderes propios.

- **Foto entera (27/12):** en un plan de fotos, `"entera":[-1.5,.8]` muestra la foto apaisada completa como copia de papel (inclinación desde/hasta en grados) sobre su propio fondo desenfocado y oscuro. Usarla cuando lo importante no entra en vertical (barcos, paisajes, la foto que da título al video).

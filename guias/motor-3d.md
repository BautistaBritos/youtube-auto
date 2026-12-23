# Motor 3D (yt/tres)

Shorts con escenas 3D reales: three.js en Chromium sin GPU, gratis, corre en GitHub Actions (~4-5 cuadros/s con 4 núcleos).

- Guion: `scripts/tres/<id>.json` (`lineas`, `voces`, `escena`). Voz: `python -m yt.tres.voz` (todo el texto de una vez = entonación más natural).
- `python -m yt.tres.audio voz` recorta silencios muertos; `... mezcla` arma música, ambiente y efectos propios (sintetizados) y deja -14 LUFS.
- `node yt/tres/render.mjs <escena> <voz.json> <salida.mp4> [--fps 60] [--cuadros 1,2,3 --w 540]` (con `--cuadros` saca imágenes para revisar).
- `figura.mjs`: muñeco articulado (poses, carrera, caras). `elenco.mjs`: personajes. `estadio.mjs`, `barco.mjs`: mundos reutilizables.
- Escena = función del tiempo, sincronizada con palabras de la voz (`pw(linea, /palabra/)`). Una toma nueva cada 1,5-3 s.
- Revisar SIEMPRE una hoja de ~24 cuadros antes del render completo: encuadre, textos encimados, luces quemadas.

Estado: en prueba. No subir a YouTube hasta que el dueño lo apruebe.

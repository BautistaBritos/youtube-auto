# Motor 3D (yt/tres)

Aprobado por el dueño el 23/12/2026: es el único motor con el que se sube. three.js en Chromium sin GPU, gratis, corre en GitHub Actions.

- Guion: `scripts/tres/<id>.json` (`lang`, `channel`, `escena`, `title`, `voces`, `lineas`, `plan`). La última línea es el puente al gancho.
- Voz: `python -m yt.tres.voz` (todo el texto de una vez = entonación natural). `python -m yt.tres.audio voz` recorta silencios; `mezcla` arma música y efectos propios y deja -14 LUFS.
- `node yt/tres/render.mjs <escena> <voz.json> <salida.mp4> [--fps 60]`; con `--cuadros 1,2,3 --w 540` saca imágenes para revisar.
- Mundos y personajes: `figura.mjs` (muñeco), `elenco.mjs`, `estadio.mjs`, `barco.mjs`, `anime.mjs` (luchadores), `pelo.mjs` (peinados: cola, volcada, rafaga, larga), `poderes.mjs`.
- `vida.mjs` (automático en todas las escenas): el muñeco de cara más grande que mira a cámara y tiene `boca` ≥ .08 habla con la voz real (la curva la calcula `audio.py voz`) y acompaña los acentos con cabeza y cejas; todos respiran, pestañean y mueven la mirada. `boca` marca cuánto se abre, ya no hace falta animarla con senos. Para apagarlo: `mudo:1` (no habla) o `quieto:1` (nada) en las opciones del muñeco; las estatuas (piel cambiada de material) ya quedan quietas.
- Escena = función del tiempo, sincronizada con palabras de la voz (`pw(linea, /palabra/)`).
- `motor.subs(t, pal, {...})` dibuja los subtítulos y, cuando la voz dice "suscribite/subscribe", el botón animado (`boton:0` lo apaga).

## Dos idiomas con la misma escena
- Escenas nuevas: `EN = voz.lang==='en'`, `tr('texto es','text en')` y anclas con las dos palabras. Que `pw` falle si no encuentra la palabra.
- Escenas viejas (gol, llave, pata, brasa): diccionarios de `ingles.mjs`.

## Fotos vivas (misterios)
- `escena: "fotos"` + `plan: "<nombre>"` → `planes/<nombre>.json`: una lista de tomas con línea `l`, palabra ancla `w`, archivo `f`, movimiento `mov`, carteles, contadores y efectos. Textos y anclas como `[es, en]`.
- Material: `scripts/material/<nombre>.json` → flujo "Material realista" → `previews/material/<nombre>/` (imagen, profundidad y `registro.json` con licencias). Las imágenes propias empiezan con `r-`.
- Cupo gratis: unas 19 imágenes por día; vuelve a las 00:00 UTC.
- Rótulos automáticos: "Recreación con IA" / "Foto real de archivo". Créditos y declaración de contenido sintético también. Nunca imágenes realistas de una persona real haciendo algo.

## Encolar
`scripts/generadores/tres_cola.py`: `encolar(id, "2026-12-24", gancho, descripción, pregunta, hashtags, tags, hora="16:00", serie=("Nombre", 2))`.
`hora` es UTC y fija `publish_at`: dos Shorts del mismo canal separados por 3 horas o más.

## Tiempos en GitHub
- GitHub renderiza ~4 veces más lento que una PC: anime ~30 min por Short, estadio hasta ~100 min. Por eso `render.yml` usa tres máquinas por canal (`PARTE=i/3`, reparto fijo por nombre de archivo) y `PRESUPUESTO_MIN` evita arrancar un video que no llegaría a terminar.
- Encolar con al menos 8 horas de margen antes de `publish_at`.

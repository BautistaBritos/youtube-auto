# youtube-auto

Fábrica automática de videos de YouTube (4 canales: misterios/finanzas × es/en).

- **Línea editorial (leer siempre antes de escribir o cambiar algo): `guias/linea-editorial.md`.**
  Títulos y miniaturas bien llamativos con personajes/cosas famosas, videos dinámicos, curiosidades en auge.
- **Viralidad y retención (leer antes de elegir temas o escribir): `guias/viralidad.md`** — qué usar de las skills `yt-*`, con lo medido en nuestros canales. Datos frescos: `python -m yt.aprende` → `data/aprendizaje.md` (lo nuestro) y `data/outliers/latest.md` (virales de canales chicos). La voz: `guias/voz.md`.
- Escribir guiones del día: seguir `prompts/sesion-diaria.md`.
- Código del render en `yt/` (Python + ffmpeg). Probar sin red: `TTS_ENGINE=fake python -m yt.build --no-upload archivo.json`.
- Validar la cola: `python -m yt.validate`.
- Miniaturas: `yt/miniatura.py` (lista `thumbnails` en el guion). Probar/regenerar con el flujo "Extraer miniaturas" (`scripts=` rutas, `buscar=` búsquedas en Commons).
- GitHub Actions (`.github/workflows/render.yml`) renderiza y sube todo lo que haya en `scripts/queue/` al hacer push.
- Nunca escribir claves ni tokens en el repo: van en GitHub Secrets.

## Estilo nuevo (aprobado por el usuario el 23/12/2026): único que se sube

- Todo Short nuevo usa `"engine": "tres"` (guía: `guias/motor-3d.md`). **No usar más los motores viejos** (`stickman`, `muneco`, imágenes con zoom) ni devolver a la cola los guiones de `scripts/viejos/`: esos temas se rehacen con el estilo nuevo.
- Misterios: casos reales, tono serio, fotos reales de archivo e imágenes realistas (`escena: "fotos"`), sin muñecos.
- Stickman y fútbol: muñecos 3D, escenas propias en `yt/tres/escenas/`.
- Anime Oculto / Anime Uncovered: **curiosidades y casos reales de animes famosos** (Dragon Ball, Pokémon, Naruto, One Piece…; a veces Marvel): cómo se hizo, qué pasó de verdad, por qué algo es así. Lo que se ve tiene que ser lo que se cuenta (el dibujante, el estudio, el chico mirando la tele). Nada de peleas entre personajes que nadie conoce. Se nombra al personaje famoso con la voz y el título, pero no se dibuja, modela ni anima: los muñecos son propios.
- Sonido: la voz siempre adelante; efectos y música sutiles (lo hace `yt/tres/audio.py`, ~18 dB por debajo mientras habla).
- Calidad antes que cantidad: 1 o 2 Shorts muy buenos por canal por día; mirar siempre la hoja de cuadros antes de encolar.

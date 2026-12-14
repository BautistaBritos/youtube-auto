# youtube-auto

Fábrica automática de videos de YouTube (4 canales: misterios/finanzas × es/en).

- **Línea editorial (leer siempre antes de escribir o cambiar algo): `guias/linea-editorial.md`.**
  Títulos y miniaturas bien llamativos con personajes/cosas famosas, videos dinámicos, curiosidades en auge.
- Escribir guiones del día: seguir `prompts/sesion-diaria.md`.
- Código del render en `yt/` (Python + ffmpeg). Probar sin red: `TTS_ENGINE=fake python -m yt.build --no-upload archivo.json`.
- Validar la cola: `python -m yt.validate`.
- Miniaturas: `yt/miniatura.py` (lista `thumbnails` en el guion). Probar/regenerar con el flujo "Extraer miniaturas" (`scripts=` rutas, `buscar=` búsquedas en Commons).
- GitHub Actions (`.github/workflows/render.yml`) renderiza y sube todo lo que haya en `scripts/queue/` al hacer push.
- Nunca escribir claves ni tokens en el repo: van en GitHub Secrets.

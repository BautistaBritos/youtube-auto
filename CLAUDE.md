# youtube-auto

Fábrica automática de videos de YouTube (4 canales: misterios/finanzas × es/en).

- Escribir guiones del día: seguir `prompts/sesion-diaria.md`.
- Código del render en `yt/` (Python + ffmpeg). Probar sin red: `TTS_ENGINE=fake python -m yt.build --no-upload archivo.json`.
- Validar la cola: `python -m yt.validate`.
- GitHub Actions (`.github/workflows/render.yml`) renderiza y sube todo lo que haya en `scripts/queue/` al hacer push.
- Nunca escribir claves ni tokens en el repo: van en GitHub Secrets.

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

## Subidas en pausa (pedido del usuario, 23/12/2026)

- **No subir nada a YouTube sin que el usuario lo apruebe antes.** Los flujos `render.yml` y `dosificar.yml` están desactivados a propósito: no reactivarlos ni lanzarlos hasta que lo pida.
- Los Shorts nuevos se le mandan primero para que los vea; los guiones esperan en `scripts/aprobar/<canal>/` y pasan a `scripts/queue/<canal>/` recién cuando los apruebe.
- Estilo por canal: misterios = casos reales, tono serio, fotos reales e imágenes realistas (sin muñecos); stickman y fútbol = motor 3D (`yt/tres`); anime = peleas 3D con personajes originales nuestros.

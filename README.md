# youtube-auto 🎬

Sistema automático que escribe, produce y sube videos largos + Shorts a YouTube.

```
Claude (sesión programada diaria)          GitHub Actions (gratis)
  tendencias → guiones JSON  ──push──▶  voz (edge-tts) + clips (Pixabay / Wikimedia)
  scripts/queue/<canal>/*.json           → subtítulos animados → video 16:9 + Shorts 9:16
                                          → miniatura → YouTube → scripts/done/
```

## Canales

| Canal | Idioma | Estado |
|---|---|---|
| `misterios-es` | Español | activo |
| `misterios-en` | Inglés | activo |
| `finanzas-es` | Español | fase 2 (`enabled: false`) |
| `finanzas-en` | Inglés | fase 2 (`enabled: false`) |

## Secretos de GitHub (Settings → Secrets and variables → Actions)

| Nombre | Qué es |
|---|---|
| `PIXABAY_API_KEY` | Clave gratis de https://pixabay.com/api/docs/ (con sesión iniciada aparece en la página) |
| `YT_TOKEN_MISTERIOS_ES` | JSON de `python -m yt.get_token` autorizado con el canal Misterios ES |
| `YT_TOKEN_MISTERIOS_EN` | ídem, canal Misterios EN |
| `YT_TOKEN_FINANZAS_ES` / `YT_TOKEN_FINANZAS_EN` | ídem (fase 2) |

Sin token de YouTube, el video igual se renderiza y queda para descargar en la pestaña
**Actions → la ejecución → Artifacts** durante 7 días.

## Ajustes por canal (`channels/*.yaml`)

- `voice`: voz de edge-tts (ej. `es-MX-JorgeNeural`, `es-AR-TomasNeural`, `en-US-ChristopherNeural`).
- `upload.privacy`: `private` mientras probamos; `public` cuando esté todo bien.
- `upload.schedule_utc` (opcional): horarios de publicación, ej.
  `{long: "22:00", shorts: ["15:00", "19:00"]}` (requiere `privacy: public`).

## Música de fondo (opcional)

Poné archivos `.mp3` libres de derechos (por ejemplo de la Biblioteca de audio de YouTube) en
`assets/music/misterios/` o `assets/music/finanzas/`. Si no hay, el video va sólo con voz.

## Uso manual

```bash
pip install -r requirements.txt
python -m yt.validate                 # revisar guiones en cola
python -m yt.build --no-upload        # renderizar localmente (necesita ffmpeg)
```

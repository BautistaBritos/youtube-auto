---
name: shorts
description: Cómo escribir, armar y probar Shorts para los 8 canales (fútbol, stickman, misterios, anime) — gancho, loop, series, CTA, escenarios en contexto y prueba visual antes de subir. Usar siempre que se escriba o edite un guion de Short o un generador en scripts/generadores.
---

# Shorts: escribir y probar

Leer antes `guias/linea-editorial.md` (títulos, hashtags, tags, fondos en contexto).

**Obligatorio en TODOS los Shorts nuevos** (pedido del usuario, 21/12): gancho corto en el 1er bloque (≤16 palabras, ideal ≤12)
y `loop`. Sin eso el validador da ERROR y build.py no lo sube. Temas siempre famosos (ver la guía).

## 1. Estructura de todo Short (50-60 s, 8-14 bloques)
1. **Gancho en el 1er segundo**: la 1ª frase ≤ 12 palabras, con nombre famoso + pregunta o dato imposible
   ("Barbablanca en su prime contra el Barbanegra de hoy. ¿Quién gana?"). Título grande (`pop`/`big`) + `flash` desde el cuadro 0.
2. Desarrollo en ritmo: un dato por bloque, números concretos (267 cortes, 1,68 m), un cambio visual por bloque.
3. **Mitad**: CTA corto (like + suscribite) con `cta: true` en el mismo escenario.
4. **Final**: pregunta para comentar + like + suscribite + "comentá qué querés ver".
5. **Loop** (`loop` en el Short, ES/EN): frase puente que lleva de vuelta a la 1ª frase
   ("Por eso la pregunta sigue siendo esta:" → "...¿Quién gana?"). build.py agrega el bloque puente
   con la misma escena del arranque y corta la música seco: al repetirse empalma y se mira dos veces.
6. `comment_q` siempre (la pone comentar.py como 1er comentario).

## 2. Series
- `"serie": {"name": "Versus imposibles del anime", "n": 3}` en el Short → título con gancho propio,
  descripción con "📺 Serie #N", y build lo agrega a la lista de reproducción de la serie (la crea sola).
- Repartir capítulos con la fecha del nombre de archivo (dosificar no sube nada con fecha posterior a mañana):
  2 hoy, 1 mañana, saltear un día...
- `python -m yt.series` → rendimiento por serie (SEGUIR / probar 1 más / cortar). Seguir sólo las que superan al canal.

## 3. Motores
| engine | canales | qué escribir por bloque |
|---|---|---|
| `stickman` | futbol-*, stickman-* | `scene` + `ai` (fondo IA) en contexto, `actors` con pose/cara, `pop`, `cam` |
| (imágenes) | misterios-* | `visuals`: búsquedas cortas y concretas (2-4 palabras) |
| `muneco` | anime-* | `bg`, `chars`, `shot`, `big`, `sfx_text`, `chip`, `props`, `fx`, `round`/`result` (ver yt/muneco/engine.py) |

### Anime (`muneco`): estilo de los shorts virales de anime
- Muñecos de bloques reconocibles (yt/muneco/chars.py: barbablanca, barbanegra, luffy, ace, zoro, roger, goku, host, marine).
  Personaje nuevo = nueva entrada en `CHARS` con sus rasgos icónicos (pelo, sombrero, bigote, capa, ropa, colores) dibujados desde cero.
- Fondos: `rays:<color>` (por defecto, cambiar de color en cada golpe), `dark:<color>`, `sea:<mood>`, `deck`, `battle`, `city`.
- Formato versus: barra de rondas arriba (`bar.icons`, `round`, `result` con el color del ganador), `chip` "RONDA 1 · FUERZA",
  números 3D en `big`, onomatopeyas en `sfx_text`, enemigos en silueta (`shadow: true`), veredicto al final (ícono "?").
- Datos verificados del canon (manga/anime): nada inventado; si es teoría, decir "mi teoría".
- Nunca usar imágenes, clips ni logos oficiales: sólo nuestros muñecos y fondos.

## 4. Probar ANTES de subir
1. Validar: `python -m yt.validate scripts/pruebas/<archivo>.json` (avisa si falta loop, gancho largo, serie mal escrita).
2. Vista rápida (anime): `MUNECO_STILLS="0.3,5,10,20" TTS_ENGINE=fake python <script de stills>` → cuadros sueltos en segundos.
3. Render completo sin voz: `TTS_ENGINE=fake python -m yt.build --no-upload <archivo>` y revisar una hoja de cuadros
   (ffmpeg `fps=1/2.5,tile=6x6`): encuadre (cabezas enteras, nada tapado por títulos), escenario en contexto, CTA visibles.
4. Con voz real: push a `scripts/queue/<canal>/` con `"solo_render": true` → Actions lo renderiza y deja el mp4 como artefacto, sin subir.
5. Borrar después sólo lo creado para la prueba: out/<canal>/<id>, previews/<canal>/<id>*, scripts/done/<canal>/<archivo>.

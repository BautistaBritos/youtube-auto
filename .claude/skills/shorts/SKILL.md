---
name: shorts
description: Cómo escribir, armar y probar Shorts para los 8 canales (fútbol, stickman, misterios, anime) con el motor 3D (yt/tres) — gancho, loop, retención, comentarios, series y prueba visual antes de subir. Usar siempre que se escriba o edite un guion de Short o una escena.
---

# Shorts: escribir y probar

Leer antes `guias/linea-editorial.md` (títulos, hashtags, tags) y `guias/motor-3d.md` (motor, escenas, fotos vivas, cola).
Los motores `stickman`, `muneco` y las imágenes con zoom están retirados: todo Short nuevo es `"engine": "tres"`.

Antes de elegir tema y escribir: `guias/viralidad.md` y `data/aprendizaje.md` (medido en nuestros canales).

## 1. Estructura (31-37 s = 95-115 palabras, 8-10 líneas, una toma nueva cada 1,5-3 s)
0. **Cinco ganchos, uno queda**: escribirlos con fórmulas distintas (`.claude/skills/yt-script/hooks.json`) y elegir el que tenga el nombre más grande y la idea más rara.
1. **Gancho desde el cuadro 0**: 1ª línea ≤ 12 palabras, con nombre famoso + pregunta o dato imposible, y la imagen más fuerte
   del video ya en movimiento (la pelota cayendo al ángulo, no una presentación). Cartel grande con la misma pregunta.
2. **Contexto en una sola línea**: lugar, año, qué está en juego.
3. **Tensión**: el espectador sabe que algo va a pasar y cuándo; el golpe llega en cámara lenta y con sonido.
4. **Suscribite en el medio, atado a lo que falta** ("Suscribite, que ahora viene la polémica"): el botón animado sale solo al decirlo.
5. **Vuelta de tuerca** después del CTA: nunca dejar lo último que importa antes del 70 % del video.
6. **Pregunta que se contesta en una palabra** (A o B, un número, un bando), con las opciones en pantalla.
7. **Puente**: última línea corta que cae en la 1ª ("Miralo otra vez y decime:" → "¿Ronaldinho le quiso pegar al arco...?").
   La última toma termina en la misma cámara y pose donde arranca el gancho, para que la repetición no se note.
8. `comment_q` siempre (comentar.py la pone como primer comentario).

## 2. Lo que hace que se vea otra vez o se comente
- **Pista escondida** en el gancho que se entiende al final (Sombra vs Escarcha: solo el real proyecta sombra).
- **Debate real con dos lados citados** (Beckham: fue un centro; Ronaldinho: le apunté).
- **Cronómetro o barra** que obliga a esperar el final (serie «¿Cuánto durarías?»).
- **Voto por el próximo capítulo** con opciones en pantalla (Pompeya, el Everest o Marte).
- Series: `"serie": {"name": "...", "n": 2}` → lista de reproducción propia. `python -m yt.series` dice cuáles rinden.

## 3. Por canal
| canal | escena | tono |
|---|---|---|
| futbol-* | muñecos 3D en el estadio (`gol_del_siglo`, `chilena`, `ronaldinho`) | relato con emoción, camisetas del partido |
| stickman-* | muñecos 3D y mundos propios (`llave_titanic`, `pata_de_elefante`, `agua_titanic`) | historia y «qué te pasaría a vos» |
| misterios-* | `fotos` + plan: fotos reales de archivo e imágenes realistas, sin muñecos | serio, casos reales |
| anime-* | curiosidades y casos reales de animes famosos (a veces Marvel) | muñecos **propios** ligados a lo que se cuenta; nada de peleas entre desconocidos; el personaje famoso se nombra, no se dibuja |

Datos: buscar y confirmar cada fecha, cifra y cita antes de escribir. Si las fuentes no coinciden, decir "unos" o "juró que".

## 4. Probar ANTES de encolar
1. Voz: push de `scripts/tres/<id>.json` a la rama `motor-3d` → el flujo "Voz de los guiones 3D" la deja en `previews/tres/voz/<id>/`.
2. Hoja de cuadros de las dos versiones (es y en) con `render.mjs --cuadros`: cabezas enteras, nada tapado por los subtítulos,
   la acción clave visible en el gancho, textos en el idioma correcto.
3. Encolar con `scripts/generadores/tres_cola.py` (`encolar(...)`, hora UTC exacta en `hora`) y correr `python -m yt.validate`.

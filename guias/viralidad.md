# Viralidad: qué tomamos de las 11 skills de YouTube y qué dicen nuestros números

Instaladas en `.claude/skills/yt-*` (repo jakeschincariol/youtube-agent-skill, licencia MIT, pedido del usuario del 28/12/2026).
Son originales sin tocar, pensadas para alguien que se graba hablando. **Acá mandan estas adaptaciones:**
- Ellas cierran preguntando «¿lo subo o lo cambio?». En este proyecto el usuario ya autorizó subir y programar solo: no hace falta preguntar.
- Donde piden `~/.claude/youtube/voice.md`, usar `guias/voz.md`.
- `/yt-plan` propone 3 videos por semana: vale para una persona, no para nosotros (ritmo en `linea-editorial.md`).
- `/yt-viral` menciona `yt-dlp`: no se usa. Los datos salen de la API oficial (`yt/outliers.py`).

## Lo que medimos (28/12/2026, 140 Shorts de los canales que arrancaron; se actualiza solo en `data/aprendizaje.md`)
| Regla | Resultado acá | Qué hacemos |
|---|---|---|
| Duración | 28-31 s rompe la pared de las 1.000 vistas en 5 de 22; 32-37 s, en 1 de 60 (medido el 2/1) | **80-92 palabras en español y 85-98 en inglés (28-31 s).** El validador avisa desde ~35 s y frena desde 42,5 s |
| La pared de las 1.000 | a las 48 h la pasaron por 40 % o más 5 de 15 Shorts 3D de 28-31 s, y sólo 2 de 22 de los más largos (pocos datos) | Ante la duda, sacar una frase. Se sigue solo en la tabla «A igual cantidad de horas» de `data/aprendizaje.md` |
| Nombre gigante en el título | x1,5 | Siempre, y en las primeras palabras (en el celular se ven ~40 letras) |
| Nombre gigante en el gancho | x1,4 (no concluyente) | Siempre que se pueda |
| Puntaje de `hookscore.py` y `title.py` | correlación 0 con nuestras vistas en inglés | **No usarlos para decidir.** Sólo entienden inglés; sirven como lista de control |
| Gancho en pregunta, con número, muy corto | sin diferencia clara | Libre |
| Puntos suspensivos en el gancho | sin diferencia clara | Libre |
Es correlación, no prueba: con pocos videos cambia. Volver a mirar `data/aprendizaje.md` antes de elegir temas.

## Lo que aplicamos de cada skill
- **yt-script**: escribir CINCO ganchos con fórmulas distintas (`hooks.json`: el dato, la contradicción, lo imposible, el origen real, la comparación…) y quedarse con el mejor. Una sola idea. Que confirme el título en la primera frase. La prueba (la imagen fuerte) antes de los 3 s. Una idea y una imagen nueva por línea.
- **yt-viral**: un tema vale por cuántas veces superó a la mediana de SU canal, no por sus vistas. `yt/outliers.py` (lunes y jueves) lo calcula para fútbol, misterios, stickman y anime. Tomar el tema o la estructura, nunca copiar el video.
- **yt-package**: título y miniatura son una sola cosa y no se repiten. Miniatura de los largos: UNA frase de 2-4 palabras que agregue intriga («LO PROHIBIERON», «NUNCA APARECIERON»). El validador avisa si repite.
- **yt-retention**: tres problemas distintos. Se van al principio = arreglar la primera línea. Un escalón = arreglar ese momento. Bajada pareja = sobra texto. Si el usuario manda la curva de Studio (CSV), leerla con `.claude/skills/yt-retention/retention.py`.
- **yt-shorts**: el Short tiene que entenderse sin nada más; hay una vuelta de tuerca y termina en una frase que lleva a la primera. El cartel de los primeros 2 s no dice lo mismo que la voz: suma otra cosa.
- **yt-edit**: sin aire muerto. Ya lo hace el motor (`ajustar_voz`: 0,23 s dentro de una línea y 0,31 s entre líneas); no apretar más.
- **yt-comment**: preguntas primero (son los próximos temas), aceptar correcciones, pocos «gracias» y siempre con algo concreto, no contestar provocaciones, menos de 30 palabras, nunca prometer un video que no esté decidido.
- **yt-seo**: las dos primeras líneas de la descripción dicen qué pasa con las palabras que alguien buscaría. Los tags pesan poco: variantes y nombres, sin relleno.
- **yt-chapters**: los largos ya llevan capítulos automáticos desde 0:00.
- **yt-audit**: cada revisión termina en UN arreglo, el más importante, no en veinte.

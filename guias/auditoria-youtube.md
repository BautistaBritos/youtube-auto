# Auditoría de la API de YouTube (para publicar videos automáticamente)

Mientras el proyecto de Google Cloud no pase esta revisión, los videos subidos por la API quedan
**bloqueados en privado**. La revisión es gratuita.

## Antes de empezar: anotá los números de proyecto
En console.cloud.google.com, elegí cada proyecto y en **Panel / Dashboard → Información del proyecto**
copiá el **Número de proyecto** (son solo dígitos, no el nombre):
- `lo-que-oculto-historia` → número: ____________
- `what-history-hid` → número: ____________

## Dónde se envía
https://support.google.com/youtube/contact/yt_api_form
→ elegí **"YouTube API Services - Audit and Quota Extension Form"** (o "I want to have my API client audited").
Usá el **Gmail del proyecto**. Podés poner los **dos números de proyecto en un solo formulario**
(si el formulario solo acepta uno, mandá uno por cada proyecto con las mismas respuestas).

Copiá y pegá las respuestas de abajo. Donde dice `[...]` completá vos.

---

## Respuestas (copiar y pegar)

**Organization / Company name:**
Lo Que Ocultó la Historia / What History Hid (independent creator)

**Contact name:** [tu nombre]
**Contact email:** [el Gmail del proyecto]
**Country:** Argentina

**Website / URL of the API client:**
https://bautistabritos.github.io/youtube-auto/

**Privacy Policy URL:**
https://bautistabritos.github.io/youtube-auto/privacidad.html

**Terms of Service URL:**
https://bautistabritos.github.io/youtube-auto/terminos.html

**Google Cloud project number(s):**
[número proyecto 1], [número proyecto 2]

**API client name:**
Lo Que Ocultó Uploader / What History Hid Uploader

**Which YouTube API Services does your client use?**
YouTube Data API v3

**Describe your API client and how it uses YouTube API Services:**
This is an internal, server-side publishing tool used only by me, the owner of two YouTube channels
("Lo Que Ocultó la Historia" in Spanish and "What History Hid" in English). I produce original
educational videos about historical mysteries. A scheduled job (GitHub Actions) renders each video and
then uses the YouTube Data API to upload it to my own channel with its title, description, tags and
custom thumbnail. The tool is not offered to other users, has no public interface, and never accesses
any channel other than my own, which I authorized through OAuth.

**API methods / endpoints used:**
- videos.insert — upload my own videos (long-form and Shorts) with snippet and status.
- thumbnails.set — set the custom thumbnail of my own videos.
- channels.list (mine=true) — verify that the authorized account is the correct channel.

**OAuth scopes requested:**
https://www.googleapis.com/auth/youtube.upload
https://www.googleapis.com/auth/youtube

**How many users will use your API client?**
One (only me, the channel owner). There are no external users.

**Do you store or display any YouTube data?**
No YouTube user data is stored or displayed. The only stored item is my own OAuth refresh token,
kept encrypted as a GitHub Actions secret. Uploaded video IDs are saved in my private project log to
link Shorts to their full video. No data is sold or shared with third parties.

**Expected daily usage / quota:**
Around 6 uploads per day per project (1 long video + 2 Shorts per channel, plus thumbnails),
which fits within the default quota of 10,000 units per day. I am not requesting a quota increase at
this time, only the audit so that uploaded videos can be public.

**Why do you need the audit?**
My project was created after July 2020, so videos uploaded through the API are restricted to private.
I need the audit so that the videos I upload to my own channels can be published (public or
scheduled with publishAt).

**Link to documentation / demo (si te lo piden):**
Source code of the uploader: https://github.com/BautistaBritos/youtube-auto (folder `yt/upload.py`).
Si piden un video de demostración: grabá la pantalla 1-2 minutos mostrando GitHub Actions →
"Renderizar y subir videos" → una ejecución terminada (el log con "subido: https://youtu.be/...") y
luego ese video en YouTube Studio.

---

## Después de enviarlo
- Google responde por mail (puede tardar de días a algunas semanas). A veces piden aclaraciones:
  reenviame el mail (sin datos privados) y te preparo la respuesta.
- Cuando aprueben, cambiamos `privacy: private` → `public` en `channels/*.yaml` y listo.

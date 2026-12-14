# Formulario de auditoría de la API de YouTube: respuestas en orden

Formulario: https://support.google.com/youtube/contact/yt_api_form
Un solo formulario para los dos canales (dos proyectos). Completá los `[...]`.

Antes: anotá el **Número de proyecto** (solo dígitos) de cada proyecto en
console.cloud.google.com → elegir proyecto → Panel → "Te damos la bienvenida" / "Información del proyecto".
- lo-que-oculto-historia → [NÚMERO 1]
- what-history-hid → [NÚMERO 2]

---

## Sección 1: Tipo de solicitud
- Motivo: **"Llevar a cabo una auditoría de cumplimiento para solicitar cuota adicional"** (primera opción)

## Sección 2: Contacto y organización
- Nombre: [tu nombre] · Correo: [Gmail del proyecto] · País: Argentina
- Organización: `Lo Que Ocultó la Historia / What History Hid (independent creator)`
- Sitio web: `https://bautistabritos.github.io/youtube-auto/`

## Sección 3 (usuarios, monetización, Google)
- Describe el trabajo de tu organización en relación con YouTube:
  `I am an independent creator who runs two YouTube channels: "Lo Que Ocultó la Historia" (Spanish) and "What History Hid" (English). Both publish original educational videos and Shorts about historical mysteries and little-known history, with narration, licensed stock footage, public-domain archive images and on-screen sources. My API client is an internal publishing tool used only by me: a scheduled job renders each of my own videos and uploads it to my own channels with videos.insert, sets the custom thumbnail with thumbnails.set and confirms the authorized channel with channels.list (mine=true). It has no other users, no public interface, and it does not read, store or display any YouTube data from other users or channels. The value for viewers is a steady schedule of well-researched, original history content in two languages.`
- Usuarios: **solo "Usuarios internos"**
- Modelo de monetización: **solo "Otra opción (especificar)"**:
  `The tool itself is not monetized and has no users. It only uploads my own original videos to my own YouTube channels, which may earn revenue through the YouTube Partner Program.`
- ¿Administrador de socios de Google?: **"No, no tengo ningún representante de Google."**
- ¿Cómo te enteraste de la API?: **Documentación para desarrolladores de Google**
- IDs de propietario del contenido: **vacío**
- URL del canal de YouTube asociado: URL del canal en español; "Add additional field" → URL del canal en inglés
- IDs de cliente de Google Ads: **vacío**

## Sección 4: Cliente de API y acceso
- Nombre del Cliente de API: `Lo Que Ocultó / What History Hid Uploader`
- ¿Contiene "YouTube"?: **No**
- URL de acceso principal: `https://bautistabritos.github.io/youtube-auto/`
- URL de la política de privacidad: `https://bautistabritos.github.io/youtube-auto/privacidad.html`
- URL de las Condiciones del Servicio: `https://bautistabritos.github.io/youtube-auto/terminos.html`
- ¿Se puede acceder públicamente?: **No**
- Usuario / contraseña de demostración: **vacíos** (nunca poner datos reales)
- URL de acceso: `https://github.com/BautistaBritos/youtube-auto`
- Instrucciones especiales:
  `Internal tool with no login or user interface: it runs as a scheduled GitHub Actions job that uploads videos to my own channels. There is no demo account. A full screencast of the upload flow is provided in Section 6 (Other supporting materials). Source code: yt/upload.py in the repository above.`
- Casilla "Se requiere confirmación": **marcar**

## Sección 5: Casos de uso y cuota
- ¿Cuántos números de proyecto?: **2**
- Proyecto 1: [NÚMERO 1] · Proyecto 2: [NÚMERO 2]
- Categoría (en cada proyecto): **solo "Carga de videos y administración de cuentas"**
- Cuota solicitada (si la piden): `20000`
- Descripción / justificación (si la piden):
  `Internal uploader for my own channel. Daily uploads of 1 long video + 2 Shorts with custom thumbnails (~5,000 units), plus re-uploads after processing errors and metadata updates. Only methods used: videos.insert, thumbnails.set, channels.list (mine=true).`
- Descripción general del cliente (si la piden):
  `This is an internal, server-side publishing tool used only by me, the owner of two YouTube channels ("Lo Que Ocultó la Historia" in Spanish and "What History Hid" in English). I produce original educational videos about historical mysteries. A scheduled job (GitHub Actions) renders each video and then uses the YouTube Data API to upload it to my own channel with its title, description, tags and custom thumbnail. The tool is not offered to other users, has no public interface, and never accesses any channel other than my own, which I authorized through OAuth. No YouTube user data is stored or displayed; the only stored item is my own OAuth refresh token, kept encrypted as a GitHub Actions secret.`
- Permisos (si los piden): `https://www.googleapis.com/auth/youtube.upload` y `https://www.googleapis.com/auth/youtube`

## Sección 6: Materiales de apoyo
- Link al video de demostración (Google Drive, "Cualquier persona con el enlace"), 1-2 min mostrando:
  repositorio en GitHub → Actions → ejecución "Renderizar y subir videos" → log con
  `subido: https://youtu.be/...` → ese video en YouTube Studio.

---
Cuando aprueben: cambiar `privacy: private` → `public` en `channels/*.yaml`.

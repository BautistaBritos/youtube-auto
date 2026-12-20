"""Ejecutar UNA vez por canal en tu computadora para autorizar la subida de videos.

  pip install google-auth-oauthlib
  python -m yt.get_token client_secret.json

Se abre el navegador: elegí la cuenta/CANAL de YouTube correcto y aceptá.
Copiá el JSON que se imprime y guardalo como secreto en GitHub
(Settings > Secrets and variables > Actions) con el nombre del canal, p. ej. YT_TOKEN_MISTERIOS_ES.
"""
import json
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

from .upload import FORCE_SSL, SCOPES


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "client_secret.json"
    flow = InstalledAppFlow.from_client_secrets_file(path, SCOPES + [FORCE_SSL])
    creds = flow.run_local_server(port=0, prompt="consent", access_type="offline")
    print("\n===== COPIÁ ESTO COMO SECRETO EN GITHUB =====")
    print(json.dumps({"client_id": creds.client_id, "client_secret": creds.client_secret,
                      "refresh_token": creds.refresh_token}))


if __name__ == "__main__":
    main()

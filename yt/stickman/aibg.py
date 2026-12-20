"""Fondos ilustrados con IA (Cloudflare Workers AI, modelo FLUX.1 [schnell], licencia Apache 2.0).

Cada bloque puede pedir su propio fondo con "ai": "descripción de la escena" (en inglés).
Se le agrega siempre el mismo estilo, así todas las escenas parecen del mismo dibujo y combinan
con el stickman. Necesita los secretos CF_ACCOUNT_ID y CF_API_TOKEN; sin ellos devuelve None
y el motor usa la foto/video o el fondo dibujado de siempre.
"""
import base64
import hashlib
import os
import time
from pathlib import Path

import requests

MODEL = "@cf/black-forest-labs/flux-1-schnell"
STYLE = ("flat 2D cartoon illustration background, clean bold dark outlines, soft muted colors, "
         "simple shapes, storybook animation style, eye-level view, empty scene with no people, "
         "no characters, no text, no letters, no logos, camera at standing eye level looking straight ahead, "
         "flat open ground or floor across the whole bottom 40 percent of the image, nothing big in the foreground")


def _key(prompt):
    return hashlib.sha1(prompt.encode()).hexdigest()[:16]


_SIN_CUPO = []


def generate(prompt, outdir: Path, log=print, seed=7, style=None):
    acc, tok = os.environ.get("CF_ACCOUNT_ID"), os.environ.get("CF_API_TOKEN")
    if not acc or not tok:
        return None
    full = f"{prompt.strip().rstrip('.')}. {style or STYLE}"
    outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / f"ai_{_key(full)}.jpg"
    if out.exists():
        return out
    if _SIN_CUPO:  # ya se gastó el cupo diario gratis: no insistir en esta corrida
        return None
    url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/{MODEL}"
    body = {"prompt": full, "steps": 8}
    for attempt in range(3):
        try:
            r = requests.post(url, headers={"Authorization": f"Bearer {tok}"}, json=body, timeout=90)
            if r.status_code == 200:
                img = (r.json().get("result") or {}).get("image")
                if img:
                    out.write_bytes(base64.b64decode(img))
                    return out
            log(f"   ! fondo IA: HTTP {r.status_code} {r.text[:160]}")
            if r.status_code in (400, 401, 403):
                return None
            if r.status_code == 429 and "daily free allocation" in r.text:
                _SIN_CUPO.append(1)
                return None
        except Exception as e:  # noqa: BLE001
            log(f"   ! fondo IA: {e}")
        time.sleep(3 * (attempt + 1))
    return None

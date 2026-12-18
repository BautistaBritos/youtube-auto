"""Manda los Shorts nuevos (versión TikTok) como BORRADORES a la bandeja de cada cuenta de TikTok.

La cuenta sigue PÚBLICA: el borrador llega como notificación a la app y el dueño solo toca «Publicar»
(pegando el texto que queda en el Release). No hace falta que la app de TikTok esté aprobada.

TikTok frena si hay muchos borradores sin publicar (spam_risk_too_many_pending_share), así que se mandan
como mucho TIKTOK_MAX por cuenta y por corrida (por defecto 4), empezando por los más nuevos.
Lo ya mandado queda anotado en data/tiktok/enviados.txt para no repetirlo.

  python -m yt.tiktok_auto            # renderiza, manda y deja copias en tiktok/ para el Release
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from .config import ROOT
from . import tiktok
from .tiktok_variante import variante

CANALES = ["futbol-es", "misterios-es", "stickman-es"]
LOG = ROOT / "data" / "tiktok" / "enviados.txt"


def enviados():
    return set(LOG.read_text(encoding="utf-8").split()) if LOG.exists() else set()


def anotar(clave):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(clave + "\n")


def main(argv):
    maximo = int(os.environ.get("TIKTOK_MAX", "4"))
    os.environ.setdefault("TIKTOK_MODE", "inbox")
    dest = ROOT / "tiktok"
    dest.mkdir(exist_ok=True)
    ya = enviados()
    # TIKTOK_SOLO="canal/guion/n ...": rehace sólo esos (aunque ya se hayan mandado) y no manda borradores
    solo = set(os.environ.get("TIKTOK_SOLO", "").split())
    if solo:
        ya = set()
    total = 0
    for ch in CANALES:
        if not tiktok.load_state(ch):
            print(f"–  {ch}: sin cuenta de TikTok conectada")
            continue
        n = 0
        if solo:
            maximo = 99
        for f in sorted((ROOT / "scripts" / "done" / ch).glob("*.json"), reverse=True):
            if n >= maximo:
                break
            data = json.loads(f.read_text(encoding="utf-8"))
            k = len(data.get("shorts", []))
            faltan = [j for j in range(k) if f"{ch}/{f.stem}/{j + 1}" not in ya
                      and (not solo or f"{ch}/{f.stem}/{j + 1}" in solo)]
            if not faltan:
                continue
            tt, caps = variante(data)
            tmp = ROOT / "out" / f"tt-{f.stem}.json"
            tmp.parent.mkdir(exist_ok=True)
            tmp.write_text(json.dumps(tt, ensure_ascii=False), encoding="utf-8")
            if subprocess.run([sys.executable, "-m", "yt.build", "--no-upload", str(tmp)]).returncode:
                print(f"✗  {ch}/{f.stem}: falló el render")
                continue
            for j in faltan:
                if n >= maximo:
                    break
                mp4 = ROOT / "out" / ch / tt["id"] / f"short_{j + 1}.mp4"
                if not mp4.exists():
                    continue
                if solo:  # sólo el archivo, para subir a mano
                    shutil.copy(mp4, dest / f"{ch}-{f.stem}-{j + 1}.mp4")
                    with (dest / f"{ch}-textos-para-tiktok.txt").open("a", encoding="utf-8") as fh:
                        fh.write(f"=== {f.stem} (short {j + 1}) ===\n{caps[j]}\n\n")
                    print(f"✓  {ch}/{f.stem} short {j + 1}: rehecho")
                    n += 1
                    total += 1
                    continue
                try:
                    pid = tiktok.publish(ch, mp4, caps[j])
                except Exception as e:  # noqa: BLE001
                    print(f"✗  {ch}/{f.stem} short {j + 1}: {str(e)[:200]}")
                    n = maximo  # TikTok frenó: no insistir con esta cuenta hoy
                    break
                if not pid:
                    break
                anotar(f"{ch}/{f.stem}/{j + 1}")
                shutil.copy(mp4, dest / f"{ch}-{f.stem}-{j + 1}.mp4")
                with (dest / f"{ch}-textos-para-tiktok.txt").open("a", encoding="utf-8") as fh:
                    fh.write(f"=== {f.stem} (short {j + 1}) ===\n{caps[j]}\n\n")
                print(f"✓  {ch}/{f.stem} short {j + 1}: borrador enviado")
                n += 1
                total += 1
    print(f"{total} borradores enviados")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

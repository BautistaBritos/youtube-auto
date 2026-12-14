"""Junta los Shorts de la semana en un paquete listo para programar en TikTok Studio.

Entrada: carpeta con las descargas de los artifacts tiktok-* (estructura <canal>/<id>/tiktok/*.mp4|.txt)
Salida:  paquete/<canal>/NN-<nombre>.mp4 + PUBLICAR.txt con horarios sugeridos y textos listos para copiar.
"""
import datetime as dt
import shutil
import sys
from pathlib import Path

DIAS = {"es": ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"], "en": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]}
HORAS = {"es": ["13:00", "20:00"], "en": ["12:00", "19:00"]}  # hora local sugerida de cada canal


def main(src: str, dst: str):
    src, dst = Path(src), Path(dst)
    by_channel: dict[str, list[Path]] = {}
    for mp4 in sorted(src.rglob("tiktok/*.mp4")):
        channel = mp4.parent.parent.parent.name
        by_channel.setdefault(channel, []).append(mp4)
    if not by_channel:
        print("No hay Shorts nuevos esta semana.")
        return 0
    start = dt.date.today() + dt.timedelta(days=1)
    for channel, vids in by_channel.items():
        lang = channel.split("-")[-1]
        horas = HORAS.get(lang, ["13:00", "20:00"])
        out = dst / channel
        out.mkdir(parents=True, exist_ok=True)
        lines = [f"PAQUETE TIKTOK · {channel} · {len(vids)} videos",
                 "Programalos en tiktok.com/tiktokstudio → Subir → Programar.", ""]
        for i, mp4 in enumerate(vids):
            day = start + dt.timedelta(days=i // len(horas))
            hora = horas[i % len(horas)]
            name = f"{i + 1:02d}-{mp4.name}"
            shutil.copy(mp4, out / name)
            cap = mp4.with_suffix(".txt")
            text = cap.read_text(encoding="utf-8") if cap.exists() else ""
            lines += [f"── {i + 1:02d} · {DIAS.get(lang, DIAS['es'])[day.weekday()]} {day:%d/%m} {hora} ──", f"Archivo: {name}", "Texto para copiar:", text, ""]
        (out / "PUBLICAR.txt").write_text("\n".join(lines), encoding="utf-8")
        print(f"{channel}: {len(vids)} videos")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))

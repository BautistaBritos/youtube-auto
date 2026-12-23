"""Short con el motor 3D dentro de la fábrica: voz -> escena three.js -> mezcla. Lo usa yt.build con "engine": "tres"."""
import json
import os
import subprocess
from pathlib import Path

from ..tts import synthesize
from .audio import ajustar_voz, mezclar
from .voz import por_linea

ESCENAS = Path(__file__).parent / "escenas"


def render_short(sh, ch, work, salida, log):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    voz, rate = sh.get("voz") or [ch["voice"], ch.get("voice_rate_short", "+18%")]
    mp3, js = work / "voz.mp3", work / "voz.json"
    dur, words = synthesize(" ".join(sh["lineas"]), {"voice": voz}, mp3, rate=rate, pitch="+0Hz")
    js.write_text(json.dumps({"voz": voz, "rate": rate, "dur": dur, "texto": sh["lineas"], "palabras": words,
                              "lineas": por_linea(sh["lineas"], words)}, ensure_ascii=False), encoding="utf-8")
    base, mudo = work / "relato", work / "mudo.mp4"
    ajustar_voz(str(mp3), str(js), str(base))
    log(f"   escena 3D {sh['escena']} · voz {voz} {rate}")
    subprocess.run(["node", "yt/tres/render.mjs", sh["escena"], f"{base}.json", str(mudo), "--fps", str(sh.get("fps", 60)),
                    "--crf", "19", "--procs", str(os.cpu_count() or 4)], check=True, timeout=3600)
    info = work / "mudo.info.json"
    mezclar(f"{base}.wav", str(info), str(mudo), str(salida))
    return {"duration": json.loads(info.read_text())["dur"], "credits": sh.get("credits", [])}

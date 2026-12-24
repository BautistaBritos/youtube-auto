"""Short con el motor 3D dentro de la fábrica: voz -> escena three.js -> mezcla. Lo usa yt.build con "engine": "tres"."""
import json
import os
import subprocess
from pathlib import Path

from ..tts import synthesize
from .audio import ajustar_voz, mezclar
from .voz import por_linea

ESCENAS = Path(__file__).parent / "escenas"
PLANES = Path(__file__).parent / "planes"


def material(plan, lang="es"):
    """Créditos de las fotos reales que usa un plan de tomas y si incluye recreaciones hechas con IA."""
    p = json.loads((PLANES / f"{plan}.json").read_text(encoding="utf-8"))
    carpeta = Path(p["dir"].strip("/"))
    reg = json.loads((carpeta / "registro.json").read_text(encoding="utf-8"))
    fotos = {x["archivo"]: x for l in reg.get("commons", {}).values() for x in l}
    usa = list(dict.fromkeys(t["f"] + ".jpg" for t in p["planos"]))
    cr = list(dict.fromkeys(f"{fotos[f]['titulo'].removeprefix('File:').rsplit('.', 1)[0]} · {fotos[f]['autor'] or 'Wikimedia Commons'} · {fotos[f]['licencia']} (Wikimedia Commons)"
                            for f in usa if f in fotos))
    ia = any(f not in fotos for f in usa)
    if ia:
        cr.append("Recreaciones hechas con IA" if lang == "es" else "Recreations made with AI")
    return {"credits": cr, "ia": ia, "faltan": [f for f in usa for q in (f, f[:-4] + ".prof.png") if not (carpeta / q).exists()]}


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
    lang = ch.get("language", "es")
    d = json.loads(Path(f"{base}.json").read_text(encoding="utf-8"))
    Path(f"{base}.json").write_text(json.dumps({**d, "lang": lang, **({"plan": sh["plan"]} if sh.get("plan") else {})}, ensure_ascii=False), encoding="utf-8")
    mat = material(sh["plan"], lang) if sh.get("plan") else {"credits": [], "ia": False}
    log(f"   escena 3D {sh['escena']} · voz {voz} {rate}")
    subprocess.run(["node", "yt/tres/render.mjs", sh["escena"], f"{base}.json", str(mudo), "--fps", str(sh.get("fps", 60)),
                    "--crf", "19", "--procs", str(os.cpu_count() or 4)], check=True, timeout=10800)  # GitHub va ~4 veces más lento que una PC
    info = work / "mudo.info.json"
    mezclar(f"{base}.wav", str(info), str(mudo), str(salida))
    return {"duration": json.loads(info.read_text())["dur"], "credits": sh.get("credits", []) + mat["credits"], "ia": mat["ia"]}

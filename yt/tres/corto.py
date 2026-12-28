"""Short con el motor 3D dentro de la fábrica: voz -> escena three.js -> mezcla. Lo usa yt.build con "engine": "tres"."""
import json
import os
import shutil
import subprocess
from pathlib import Path

from ..ffmpeg import probe_duration
from ..tts import synthesize
from .audio import ajustar_voz, mezclar
from .voz import por_linea

ESCENAS = Path(__file__).parent / "escenas"
PLANES = Path(__file__).parent / "planes"


def _fotos(p):
    """Ficha de Commons de cada foto disponible para un plan. Un plan puede mezclar carpetas (videos largos): "titanic/foto"."""
    carpeta, fotos = Path(p["dir"].strip("/")), {}
    for sub in {str(Path(t["f"]).parent) for t in p["planos"]}:
        reg = json.loads((carpeta / sub / "registro.json").read_text(encoding="utf-8"))
        fotos.update({(x["archivo"] if sub == "." else f"{sub}/{x['archivo']}"): x for l in reg.get("commons", {}).values() for x in l})
    return fotos


def creditos_cortos(planes, lang="es", tope=3300):
    """Créditos de muchos planes en poco texto (la descripción admite 5.000 caracteres): las fotos con licencia, agrupadas por autor."""
    por = {}
    for plan in planes:
        p = json.loads((PLANES / f"{plan}.json").read_text(encoding="utf-8"))
        fotos = _fotos(p)
        for t in p["planos"]:
            x = fotos.get(t["f"] + ".jpg")
            if x and x["licencia"].startswith("CC BY"):
                autor = (x["autor"] or "").strip(" .") or "Wikimedia Commons"
                tit = x["titulo"].removeprefix("File:").rsplit(".", 1)[0].replace("_", " ").split(" - geograph")[0]
                por.setdefault(f"{autor[:42]}, {x['licencia'].replace('CC ', '')}", {})[tit] = 1
    for n in (44, 34, 26, 20):
        ls = [f"{a}: " + "; ".join(t if len(t) <= n else t[:n - 1].rstrip() + "…" for t in ts) for a, ts in sorted(por.items())]
        s = " · ".join(ls)
        if len(s) <= tope:
            break
    assert len(s) <= tope, len(s)
    return ("Fotos de Wikimedia Commons con licencia Creative Commons (autor, licencia: foto): " if lang == "es" else
            "Photos from Wikimedia Commons under Creative Commons licenses (author, license: photo): ") + s.replace("<", "").replace(">", "") + (
            ". El resto son de dominio público." if lang == "es" else ". All others are in the public domain.")


def material(plan, lang="es"):
    """Créditos de las fotos reales que usa un plan de tomas y si incluye recreaciones hechas con IA."""
    p = json.loads((PLANES / f"{plan}.json").read_text(encoding="utf-8"))
    carpeta = Path(p["dir"].strip("/"))
    fotos = _fotos(p)
    usa = list(dict.fromkeys(t["f"] + ".jpg" for t in p["planos"]))
    cr = list(dict.fromkeys(f"{fotos[f]['titulo'].removeprefix('File:').rsplit('.', 1)[0]} · {fotos[f]['autor'] or 'Wikimedia Commons'} · {fotos[f]['licencia']} (Wikimedia Commons)"
                            for f in usa if f in fotos))
    ia = any(f not in fotos for f in usa)
    if ia:
        cr.append("Recreaciones hechas con IA" if lang == "es" else "Recreations made with AI")
    return {"credits": cr, "ia": ia, "faltan": [f for f in usa for q in (f, f[:-4] + ".prof.png") if not (carpeta / q).exists()]}


def voz_guardada(lineas, voz, rate):
    """El mp3 de previews/tres/voz con exactamente este texto, voz y velocidad (y el audio entero), o None."""
    for f in Path("previews/tres/voz").glob(f"*/{voz}.json"):
        d = json.loads(f.read_text(encoding="utf-8"))
        mp3 = f.with_suffix(".mp3")
        if d.get("texto") == lineas and d.get("rate") == rate and mp3.exists():
            try:
                if abs(probe_duration(mp3) - d["dur"]) < .3:
                    return mp3
            except Exception:  # noqa: BLE001 — audio cortado: se pide de nuevo
                pass


def render_short(sh, ch, work, salida, log):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    voz, rate = sh.get("voz") or [ch["voice"], ch.get("voice_rate_short", "+18%")]
    mp3, js = work / "voz.mp3", work / "voz.json"
    ya = voz_guardada(sh["lineas"], voz, rate)
    if ya:   # la misma voz que se revisó al preparar el Short: no depende de que el servicio ande en este momento
        shutil.copy(ya, mp3)
        shutil.copy(ya.with_suffix(".json"), js)
        log(f"   voz ya generada: {ya.parent.name}")
    else:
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

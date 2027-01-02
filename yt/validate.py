"""Valida los guiones JSON de scripts/queue antes de renderizar.

Uso:  python -m yt.validate [archivo.json ...]   (sin argumentos: toda la cola)
"""
import json
import re
import sys
from pathlib import Path

from .config import QUEUE_DIR, CHANNELS_DIR

WPM = {"es": 165, "en": 160}  # palabras por minuto aproximadas de la voz


def _words(segments):
    return sum(len(s.get("text", "").split()) for s in segments)


STICK_TYPES = {"dog", "stickman", "trex", "longneck", "ptero", "mammoth", "sabercat", "lion"}


def _check_segments(segs, where, errors, engine=None):
    if not isinstance(segs, list) or not segs:
        errors.append(f"{where}: 'segments' debe ser una lista no vacía")
        return
    for i, s in enumerate(segs):
        if not isinstance(s.get("text"), str) or len(s["text"].strip()) < 5:
            errors.append(f"{where}.segments[{i}]: falta 'text'")
        if engine == "muneco":
            from .muneco.chars import CHARS, POSES
            for a in s.get("chars", []):
                if a.get("c") not in CHARS:
                    errors.append(f"{where}.segments[{i}]: muñeco desconocido {a.get('c')!r} (opciones: {sorted(CHARS)})")
                if a.get("pose", "idle") not in POSES:
                    errors.append(f"{where}.segments[{i}]: pose desconocida {a.get('pose')!r}")
            continue
        if engine == "stickman":
            from .stickman.scenery import SCENES
            if s.get("scene") and s["scene"] not in SCENES:
                errors.append(f"{where}.segments[{i}]: escena desconocida {s['scene']!r} (opciones: {sorted(SCENES)})")
            for a in s.get("actors", []):
                if a.get("type", "stickman") not in STICK_TYPES:
                    errors.append(f"{where}.segments[{i}]: actor desconocido {a.get('type')!r}")
            continue
        v = s.get("visuals")
        if not isinstance(v, list) or not v or not all(isinstance(x, str) and x.strip() for x in v):
            errors.append(f"{where}.segments[{i}]: 'visuals' debe ser lista de búsquedas (strings)")


def _check_tres(sh, where, errors, warnings):
    """Motor 3D: escena existente + líneas habladas; la última línea es el puente que empalma con la primera."""
    esc = Path(__file__).parent / "tres" / "escenas" / f"{sh.get('escena')}.mjs"
    if str(sh.get("escena", "_")).startswith("_") or not esc.exists():
        errors.append(f"{where}: escena 3D desconocida {sh.get('escena')!r} (ver yt/tres/escenas)")
    if esc.exists():
        fx = set(re.findall(r"\bS\((?:[^()']|\([^()]*\))*?,'([a-z_]+)'", esc.read_text(encoding="utf-8")))
        banco = (Path(__file__).parent / "tres" / "audio.py").read_text(encoding="utf-8")
        banco = set(re.findall(r'"([a-z_]+)": ?(?:_?[a-z]+)', banco[banco.index("\nFX = "):banco.index("def musica(")]))
        if fx - banco:
            errors.append(f"{where}: efectos de sonido que no existen: {', '.join(sorted(fx - banco))}")
    if sh.get("escena") == "fotos":
        from .tres.corto import PLANES, material
        if not (PLANES / f"{sh.get('plan')}.json").exists():
            errors.append(f"{where}: falta el plan de tomas yt/tres/planes/{sh.get('plan')}.json")
        elif material(sh["plan"])["faltan"]:
            errors.append(f"{where}: faltan imágenes del plan: {', '.join(material(sh['plan'])['faltan'])}")
    ls = sh.get("lineas")
    if not isinstance(ls, list) or len(ls) < 4 or not all(isinstance(x, str) and x.strip() for x in ls):
        errors.append(f"{where}: 'lineas' debe ser una lista de frases")
        return
    gancho = re.sub(r"^(y la |and )?(número|number) \S+\. ", "", ls[0], flags=re.I) if where.startswith("partes") else ls[0]  # en un largo, "Número tres." es el puesto
    tope = 12
    if sh.get("historia") or (where.startswith("partes") and where != "partes[0]"):  # cuento de Roblox o capítulo de un largo: cuenta la primera frase, no toda la línea
        gancho, tope = re.split(r"(?<=[.!?])\s", gancho, maxsplit=1)[0], 16
    if len(gancho.split()) > tope:
        errors.append(f"{where}: el gancho tiene {len(gancho.split())} palabras (máximo {tope})")
    if ls[-1].rstrip().endswith((".", "!", "?")):
        warnings.append(f"{where}: la última línea debería quedar abierta para empalmar con la primera")
    # medido el 2/1 en nuestros canales (guias/linea-editorial.md): 28-31 s rompe la pared de las 1.000 vistas en 5 de 22; 32-37 s, en 1 de 60
    pal = sum(len(x.split()) for x in ls)
    en = (sh.get("voz") or ["es"])[0].startswith("en")
    seg = pal * (.305 if en else .33)  # el inglés sale un poco más rápido
    if sh.get("historia"):   # cuentos con principio, nudo y desenlace: en ese rubro los que explotan duran 85-160 s (data/outliers, roblox)
        if seg > 100:
            errors.append(f"{where}: {pal} palabras (~{seg:.0f} s): un cuento va hasta ~95 s")
        return
    if not where.startswith("partes") and seg > 42.5:
        errors.append(f"{where}: {pal} palabras (~{seg:.0f} s): recortar a {120 if en else 112} o menos (~37 s)")
    elif not where.startswith("partes") and seg > 35:
        warnings.append(f"{where}: {pal} palabras (~{seg:.0f} s): lo ideal es 28-31 s")


def validate_script(path: Path) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"JSON inválido: {e}"], []
    ch = data.get("channel")
    if not ch or not (CHANNELS_DIR / f"{ch}.yaml").exists():
        errors.append(f"'channel' inválido: {ch!r}")
    shorts_only = not (data.get("segments") or data.get("partes"))
    if shorts_only and not data.get("shorts"):
        errors.append("el guion no tiene 'segments' (video largo) ni 'shorts'")
    for k in (("id",) if shorts_only else ("id", "title", "description", "thumbnail_text")):
        if not isinstance(data.get(k), str) or not data[k].strip():
            errors.append(f"falta '{k}'")
    if len(data.get("title", "")) > 100:
        errors.append("el título supera 100 caracteres (límite de YouTube)")
    if len(data.get("description", "")) > 4500:
        errors.append("la descripción es demasiado larga")
    tags = data.get("tags", [])
    if not isinstance(tags, list) or len(",".join(tags)) > 480:
        errors.append("'tags' debe ser lista y sumar menos de 480 caracteres")
    if len(data.get("title", "")) > 70:
        warnings.append("título de más de 70 caracteres: en celular se corta (ideal 45-65)")
    thumbs = data.get("thumbnails")
    for tsp in thumbs or []:
        ins = tsp.get("inset") if isinstance(tsp, dict) else None
        first = ins if isinstance(ins, str) else (ins or [None])[0]
        if isinstance(first, str) and first.startswith("wiki:"):
            warnings.append(f"miniatura con inset {first!r}: la búsqueda puede traer una foto equivocada; usá file: con el título exacto (verificá con buscar=)")
    if shorts_only:
        pass
    elif not thumbs:
        warnings.append("sin 'thumbnails': se usará la miniatura simple (menos llamativa)")
    elif not isinstance(thumbs, list) or not all(isinstance(t, dict) and t.get("text") for t in thumbs):
        errors.append("'thumbnails' debe ser una lista de objetos con 'text'")
    else:
        for i, t in enumerate(thumbs):
            if len(t["text"].replace("*", "").replace("/", " ").split()) > 5:
                warnings.append(f"thumbnails[{i}]: más de 5 palabras, en miniatura se lee mal")
    hs = data.get("hashtags", [])
    if not isinstance(hs, list) or len(hs) > 15:
        errors.append("'hashtags' debe ser una lista de hasta 15 (con más, YouTube los ignora todos)")
    elif len(hs) < 10:
        warnings.append("pocos hashtags: usá 12-15 (los 3 primeros son los que se ven)")
    if isinstance(tags, list) and len(",".join(tags)) < 300:
        warnings.append("pocas tags: aprovechá ~450 caracteres (caso, variantes, gancho famoso, nicho)")
    if data.get("partes"):
        for i, p in enumerate(data["partes"]):
            _check_tres({"escena": "fotos", **p}, f"partes[{i}]", errors, [])
        frase = data.get("mini", {}).get("texto", [])
        pals = lambda t: {x for x in re.findall(r"\w{4,}", t.lower())}
        repite = pals(" ".join(frase)) & pals(data.get("title", ""))
        if repite:
            warnings.append(f"mini: la miniatura repite palabras del título ({', '.join(sorted(repite))}): tiene que decir algo distinto")
        if sum(len(x.split()) for x in frase) > 4:
            warnings.append("mini: más de 4 palabras no se leen en el celular")
        if len(frase) not in (1, 2):
            errors.append("falta 'mini' (miniatura): fotos y una frase de 2 a 4 palabras")
        else:
            for f in data["mini"]["fotos"]:
                if not Path(f"previews/material/{f[0]}.jpg").exists():
                    errors.append(f"mini: falta la foto {f[0]}")
    elif not shorts_only:
        _check_segments(data.get("segments"), "video", errors, data.get("engine"))
    lang = (ch or "x-es").split("-")[-1]
    if isinstance(data.get("segments"), list) and data["segments"] or data.get("partes"):
        mins = sum(len(x.split()) for p in data.get("partes", []) for x in p["lineas"]) / WPM.get(lang, 160) or _words(data["segments"]) / WPM.get(lang, 160)
        if mins < 6:
            warnings.append(f"video largo de ~{mins:.1f} min (ideal 8-12 min)")
        if mins > 16:
            warnings.append(f"video largo de ~{mins:.1f} min, ¿demasiado?")
    for j, sh in enumerate(data.get("shorts", []) or []):
        where = f"shorts[{j}]"
        if not isinstance(sh.get("title"), str) or not sh["title"].strip():
            errors.append(f"{where}: falta 'title'")
        if data.get("engine") == "tres":
            _check_tres(sh, where, errors, warnings)
            continue
        _check_segments(sh.get("segments"), where, errors, data.get("engine"))
        if isinstance(sh.get("segments"), list) and not any(sg.get("cta") for sg in sh["segments"]):
            warnings.append(f"{where}: sin bloque 'cta' (llamado a suscribirse a mitad del Short)")
        if not sh.get("loop"):  # obligatorio desde el 21/12 (pedido del usuario): todos los Shorts en loop
            errors.append(f"{where}: sin 'loop' (frase puente final que empalma con la primera: el replay suma retención)")
        if isinstance(sh.get("segments"), list) and sh["segments"]:
            first = sh["segments"][0].get("text", "")
            if len(first.split()) > 16:
                errors.append(f"{where}: el gancho (1ª frase) tiene {len(first.split())} palabras: que pegue en el 1er segundo (≤12)")
        s_ = sh.get("serie") or data.get("serie")
        if s_ and not (isinstance(s_, dict) and s_.get("name") and isinstance(s_.get("n"), int)):
            errors.append(f"{where}: 'serie' debe ser {{\"name\": ..., \"n\": 1}}")
        if isinstance(sh.get("segments"), list):
            speed = 1.0
            try:
                from .config import load_channel
                speed += int(str(load_channel(ch).get("voice_rate_short", "+0%")).strip("%+")) / 100
            except Exception:  # noqa: BLE001
                pass
            secs = _words(sh["segments"]) / (WPM.get(lang, 160) * speed) * 60
            limit = 85 if data.get("engine") in ("stickman", "muneco") else 58  # Shorts admiten hasta 3 min; stickman apunta a ~60s
            if secs > limit:
                errors.append(f"{where}: ~{secs:.0f}s, este Short debe durar menos de {limit + 2}s")
    return errors, warnings


def _repetidos(path, umbral=.36):
    """Shorts 3D del mismo canal (hechos o en cola) que cuentan casi lo mismo que este."""
    def pal(d):
        return {w for w in re.findall(r"\w+", " ".join(d["shorts"][0]["lineas"][:-1] + [d["title"]]).lower()) if len(w) > 4}

    def leer(f):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        return d if d.get("engine") == "tres" and d.get("shorts") and d["shorts"][0].get("lineas") else None
    d = leer(path)
    if not d:
        return []
    a, out = pal(d), []
    for f in sorted((QUEUE_DIR / d["channel"]).glob("*.json")) + sorted((QUEUE_DIR.parent / "done" / d["channel"]).glob("*.json")):
        o = leer(f) if f.stem != Path(path).stem else None
        b = pal(o) if o else set()
        if b and len(a & b) / min(len(a), len(b)) >= umbral:
            out.append(f"¿tema repetido? se parece a {f.name}: «{o['title']}»")
    return out


def main(argv):
    files = [Path(a) for a in argv] or sorted(QUEUE_DIR.rglob("*.json"))
    bad = 0
    for f in files:
        errs, warns = validate_script(f)
        if not errs:
            warns += _repetidos(f)
        status = "OK " if not errs else "ERR"
        print(f"[{status}] {f}")
        for e in errs:
            print(f"   ✗ {e}")
        for w in warns:
            print(f"   ! {w}")
        bad += bool(errs)
    if not files:
        print("Cola vacía.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

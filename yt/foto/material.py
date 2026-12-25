"""Junta material realista para un video: fotos reales de Wikimedia Commons, imágenes de IA (Cloudflare, gratis) y profundidad.

python -m yt.foto.material scripts/material/x.json   -> previews/material/<id>/
"""
import base64
import json
import os
import re
import sys
import time
from pathlib import Path

import requests

from ..media import COMMONS, UA

ACC, TOK = os.environ.get("CF_ACCOUNT_ID", ""), os.environ.get("CF_API_TOKEN", "")
API = f"https://api.cloudflare.com/client/v4/accounts/{ACC}/ai"
H = {"Authorization": f"Bearer {TOK}"}
INICIO, LIMITE = time.time(), 60 * float(os.environ.get("BUSCAR_MIN", "14"))  # pasado el límite no busca más y guarda lo que hay
SIN_CUPO = []


def modelos(out):
    r = requests.get(f"{API}/models/search", headers=H, params={"task": "Text-to-Image", "per_page": 50}, timeout=40)
    ms = [{"name": m.get("name"), "properties": m.get("properties")} for m in (r.json().get("result") or [])] if r.ok else [r.status_code, r.text[:300]]
    (out / "modelos.json").write_text(json.dumps(ms, indent=1))


def imagen(modelo, prompt, p, w=768, h=1344, seed=7, pasos=None):
    """Prueba JSON y, si el modelo lo pide, multipart. Devuelve texto de estado."""
    if p.exists():
        return "ya estaba"
    if SIN_CUPO:
        return "sin cupo (no se intentó)"
    cuerpo = {"prompt": prompt, "width": w, "height": h, "seed": seed}
    if "schnell" in modelo:
        cuerpo = {"prompt": prompt, "steps": 8, "seed": seed}
    elif pasos:
        cuerpo["steps"] = pasos
    res = ""
    for modo in (("form",) if "flux-2" in modelo else ("json", "form")):
        for i in range(2):
            t = time.time()
            kw = {"json": cuerpo} if modo == "json" else {"files": {k: (None, str(v)) for k, v in cuerpo.items()}}
            r = requests.post(f"{API}/run/{modelo}", headers=H, timeout=180, **kw)
            if r.ok:
                if "json" in r.headers.get("content-type", ""):
                    b = (r.json().get("result") or {}).get("image")
                    dato = base64.b64decode(b) if b else b""
                else:
                    dato = r.content
                if len(dato) > 5000:
                    p.write_bytes(dato)
                    return f"ok {modo} {time.time() - t:.1f}s {len(dato) // 1024} KB"
            res = f"HTTP {r.status_code} {modo} {r.text[:260]}"
            if r.status_code == 429 and "daily free allocation" in r.text:
                SIN_CUPO.append(1)
            if r.status_code in (400, 401, 403, 404, 413, 422, 429):
                break
            time.sleep(4)
    return res


def nasa(q, dest, n=4):
    """Fotos del archivo público de la NASA (dominio público)."""
    out = []
    r = requests.get("https://images-api.nasa.gov/search", params={"q": q, "media_type": "image", "page_size": n * 2}, headers=UA, timeout=40)
    r.raise_for_status()
    for it in r.json()["collection"]["items"]:
        if len(out) >= n:
            break
        d = it["data"][0]
        time.sleep(1)
        urls = [u.replace("http://", "https://") for u in requests.get(it["href"].replace("http://", "https://"), headers=UA, timeout=40).json()]
        u = next((x for k in ("~large.jpg", "~medium.jpg", "~orig.jpg") for x in urls if x.endswith(k)), None)
        if not u:
            continue
        f = dest / f"nasa-{re.sub(r'[^a-z0-9]+', '-', d['nasa_id'].lower())[:40].strip('-')}.jpg"
        if not f.exists():
            g = requests.get(u.replace(" ", "%20"), headers=UA, timeout=90)
            if not g.ok or len(g.content) < 20000:
                continue
            f.write_bytes(g.content)
        out.append({"archivo": f.name, "titulo": d.get("title", ""), "licencia": "Public domain", "autor": "NASA", "fecha": d.get("date_created", "")[:10], "desc": d.get("description", "")[:260]})
    return out


def commons(q, dest, n=4):
    """Las n mejores fotos reales de una búsqueda, con licencia y autor.

    q puede ser texto, "File:x", "Category:x" (Commons), "wiki:x" (fotos de un artículo de Wikipedia) o "nasa:x"."""
    if q.startswith("nasa:"):
        return nasa(q[5:], dest, n)
    out = []
    titulo = q[5:] if q.startswith("File:") else None
    pr = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1920}
    pr |= {"titles": q} if titulo else {"generator": "search", "gsrnamespace": 6, "gsrsearch": f"filetype:bitmap {q}", "gsrlimit": n * 3}
    sitio = COMMONS
    if q.startswith("Category:"):  # no usa el buscador, que a veces está saturado
        pr.pop("gsrnamespace", 0), pr.pop("gsrsearch", 0), pr.pop("gsrlimit", 0)
        pr |= {"generator": "categorymembers", "gcmtitle": q, "gcmtype": "file", "gcmlimit": 50}
    elif q.startswith("wiki:"):
        pr.pop("gsrnamespace", 0), pr.pop("gsrsearch", 0), pr.pop("gsrlimit", 0)
        pr |= {"generator": "images", "titles": q[5:], "gimlimit": 50, "redirects": 1}
        sitio = "https://en.wikipedia.org/w/api.php"
    if time.time() - INICIO > LIMITE:
        print("sin tiempo", q)
        return out
    for i in range(5):  # si Commons frena por exceso de pedidos, espera; antes quedaba como "0 fotos" sin avisar
        time.sleep(3 + 30 * i)
        r = requests.get(sitio, params=pr, headers=UA, timeout=40)
        j = r.json() if r.ok and "json" in r.headers.get("content-type", "") else {}
        if r.ok and "error" not in j:
            break
        print("commons", q, r.status_code, str(j.get("error") or r.text)[:160].replace("\n", " "))
    pages = sorted((j.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    vistos = [((g.get("imageinfo") or [{}])[0].get("width"), (g.get("imageinfo") or [{}])[0].get("extmetadata", {}).get("LicenseShortName", {}).get("value")) for g in pages]
    for pg in pages:
        ii = (pg.get("imageinfo") or [{}])[0]
        if ii.get("width", 0) < 480 or len(out) >= n or ii.get("mime", "") not in ("image/jpeg", "image/png", "image/tiff"):
            continue
        m = ii.get("extmetadata", {})
        lic = m.get("LicenseShortName", {}).get("value", "")
        if not re.search(r"public domain|pd|cc0|cc by|no restrictions", lic, re.I):
            continue
        k = len(out) + 1
        raiz = re.sub(r'[^a-z0-9]+', '-', q.lower())[:34].strip('-')
        # si quedó un archivo de una corrida cortada no se sabe de quién es: se usa un número libre, así foto y crédito nunca se cruzan
        while (dest / f"{raiz}-{k}.jpg").exists():
            k += 1
        f = dest / f"{raiz}-{k}.jpg"
        if not f.exists():
            for i in range(3):
                time.sleep(8 if i == 0 else espera)
                g = requests.get(ii.get("thumburl") or ii["url"], headers=UA, timeout=90)
                if g.ok:
                    f.write_bytes(g.content)
                    break
                ra = g.headers.get("retry-after", "")
                espera = min(90, int(ra) if ra.isdigit() else 30 * (i + 1))  # respeta la pausa que pide Wikimedia
                print("bajada", f.name, g.status_code, "espera", espera)
        if f.exists():
            out.append({"archivo": f.name, "titulo": pg["title"], "licencia": lic, "ancho": ii["width"], "alto": ii["height"],
                        "autor": re.sub(r"\s*\((?:e-?mail)[^)]*\)|\S+@\S+", "", re.sub(r"<[^>]+>", "", m.get("Artist", {}).get("value", "")), flags=re.I).strip()[:90],  # sin emails de los autores
                        "fecha": re.sub(r"<[^>]+>", "", m.get("DateTimeOriginal", {}).get("value", ""))[:40],
                        "desc": re.sub(r"<[^>]+>", "", m.get("ImageDescription", {}).get("value", "")).strip()[:260]})
    if not out:
        print("sin fotos", q, vistos)
    return out


def profundidad(carpeta):
    """Depth Anything V2 (small, Apache 2.0) en ONNX: un mapa gris por imagen (claro = cerca)."""
    import numpy as np
    import onnxruntime as ort
    from PIL import Image
    mod = Path("work/depth_anything_v2_small.onnx")
    if not mod.exists():
        mod.parent.mkdir(exist_ok=True)
        r = requests.get("https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx", timeout=300)
        r.raise_for_status()
        mod.write_bytes(r.content)
    s = ort.InferenceSession(str(mod))
    ent = s.get_inputs()[0].name
    for f in sorted(carpeta.glob("*.jpg")):
        d = f.with_suffix(".prof.png")
        if d.exists():
            continue
        im = Image.open(f).convert("RGB")
        k = 770 / max(im.size)
        w, h = (max(14, round(x * k / 14) * 14) for x in im.size)
        a = (np.asarray(im.resize((w, h), Image.BICUBIC), np.float32) / 255 - [.485, .456, .406]) / [.229, .224, .225]
        z = s.run(None, {ent: a.transpose(2, 0, 1)[None].astype(np.float32)})[0].squeeze()
        lo, hi = np.percentile(z, [.5, 99.5])
        Image.fromarray((np.clip((z - lo) / (hi - lo), 0, 1) * 255).astype(np.uint8)).resize((w, h)).save(d)
        print("prof", f.name, w, h)


def main(files):
    for f in files:
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        out = Path("previews/material") / d["id"]
        out.mkdir(parents=True, exist_ok=True)
        rj = out / "registro.json"
        reg = {"ia": {}, "commons": {}, **(json.loads(rj.read_text(encoding="utf-8")) if rj.exists() else {})}  # se suma, no se pisa (licencias)
        try:
            modelos(out)
        except Exception as e:  # noqa: BLE001
            print("modelos:", e)
        for x in d.get("ia", []):
            for m in x.get("modelos", d["modelos"]):
                n = f"{x['n']}--{m.split('/')[-1]}.jpg" if len(x.get("modelos", d["modelos"])) > 1 else f"{x['n']}.jpg"
                if (out / n).exists():
                    continue
                try:
                    reg["ia"][n] = imagen(m, x["p"] + " " + d.get("estilo", ""), out / n, *d.get("medida", [768, 1344]), seed=x.get("semilla", 7))
                except Exception as e:  # noqa: BLE001
                    reg["ia"][n] = str(e)[:200]
                print(n, reg["ia"][n])
        for q in d.get("commons", []):
            if reg["commons"].get(q):
                continue
            try:
                reg["commons"][q] = commons(q, out, 12 if q[:5] in ("wiki:", "Categ") else d.get("por_busqueda", 4))
                print(q, len(reg["commons"][q]))
                rj.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")  # por si se corta: sin esto se pierden autor y licencia
            except Exception as e:  # noqa: BLE001
                print(q, "ERR", str(e)[:200])
        (out / "registro.json").write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
        try:
            profundidad(out)
        except Exception as e:  # noqa: BLE001
            print("prof ERR", str(e)[:300])


if __name__ == "__main__":
    main(sys.argv[1:])

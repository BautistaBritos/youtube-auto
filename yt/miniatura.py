"""Miniatura "llamativa" estilo YouTube: foto real de fondo, recuadro circular con una cara u objeto,
flecha roja, texto enorme con palabras destacadas y etiqueta tipo "CASO REAL".

Spec (en el JSON del guion, lista "thumbnails"; la primera es la que se sube):
  {"bg": "wiki:Dyatlov Pass tent 1959",        # búsqueda (Pixabay o wiki:) o "frame" = cuadro del video
   "inset": "wiki:Dyatlov group 1959",          # opcional: imagen dentro del círculo
   "text": "*FROZEN* LO RESOLVIÓ",              # *palabra* = color destacado; "/" = salto de línea
   "highlight": "#7FDBFF",                      # opcional, color de las palabras destacadas (default: acento)
   "badge": "CASO REAL · 1959",                 # opcional, etiqueta roja arriba
   "arrow": true,                               # opcional (default true si hay inset)
   "inset_crop": [0.05, 0.1, 0.45, 0.9]}        # opcional: recorte (x0,y0,x1,y1 en fracciones) de la imagen del círculo
  bg/inset también aceptan "file:Nombre exacto.jpg" (archivo concreto de Wikimedia Commons).
Uso suelto: python -m yt.miniatura scripts/done/<canal>/<id>.json  -> previews/<canal>/<id>-miniatura-N.jpg
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from .config import FONT_BODY, FONT_TITLE, ROOT, WORK_DIR, load_channel

W, H = 1280, 720
RED = (230, 20, 30)


def _cover(img: Image.Image, w, h, focus_y=0.4) -> Image.Image:
    img = img.convert("RGB")
    s = max(w / img.width, h / img.height)
    img = img.resize((max(w, round(img.width * s)), max(h, round(img.height * s))), Image.LANCZOS)
    x = (img.width - w) // 2
    y = int((img.height - h) * focus_y)
    return img.crop((x, y, x + w, y + h))


def _parse(text: str):
    """'*FROZEN* LO / RESOLVIÓ' -> [[('FROZEN',True),('LO',False)],[('RESOLVIÓ',False)]]"""
    lines = []
    for raw in text.upper().split("/"):
        words, on = [], False
        for tok in raw.split():
            hl = on or tok.startswith("*")
            on = on ^ (tok.count("*") % 2 == 1)
            words.append((tok.replace("*", ""), hl))
        if words:
            lines.append(words)
    if len(lines) == 1 and len(lines[0]) >= 3:  # partir en dos renglones equilibrados
        ws = lines[0]
        best = min(range(1, len(ws)), key=lambda k: abs(sum(len(w) for w, _ in ws[:k]) - sum(len(w) for w, _ in ws[k:])))
        lines = [ws[:best], ws[best:]]
    return lines[:3]


def _arrow(draw: ImageDraw.ImageDraw, p0, p1, width=22, color=RED):
    import math
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    head = width * 2.6
    base = (p1[0] - head * math.cos(ang), p1[1] - head * math.sin(ang))
    for wdt, col in ((width + 12, (0, 0, 0)), (width, color)):
        draw.line([p0, base], fill=col, width=wdt)
    left = (base[0] + head * 0.75 * math.cos(ang + math.pi / 2), base[1] + head * 0.75 * math.sin(ang + math.pi / 2))
    right = (base[0] + head * 0.75 * math.cos(ang - math.pi / 2), base[1] + head * 0.75 * math.sin(ang - math.pi / 2))
    draw.polygon([p1, left, right], fill=color, outline=(0, 0, 0), width=5)


def make_clickbait(bg: Path, out: Path, text: str, accent="#FFD400", inset: Path | None = None,
                   highlight: str | None = None, badge: str | None = None, arrow: bool | None = None,
                   inset_crop: list | None = None) -> Path:
    img = _cover(Image.open(bg), W, H)
    img = ImageEnhance.Contrast(img).enhance(1.35)
    img = ImageEnhance.Color(img).enhance(1.35)
    img = ImageEnhance.Sharpness(img).enhance(1.4)
    # viñeta + oscurecer la izquierda (donde va el texto)
    shade = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(shade)
    for x in range(W):
        d.line([(x, 0), (x, H)], fill=int(170 * max(0, 1 - x / (W * 0.7))))
    vig = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vig).ellipse((-W * 0.2, -H * 0.3, W * 1.2, H * 1.3), fill=255)
    vig = ImageOps.invert(vig.filter(ImageFilter.GaussianBlur(110))).point(lambda v: int(v * 0.8))
    shade = ImageChops.lighter(shade, vig).filter(ImageFilter.GaussianBlur(6))
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, shade)
    draw = ImageDraw.Draw(img)

    # círculo con la imagen secundaria
    circle_c = None
    if inset:
        r = 205
        cx, cy = W - r - 55, H // 2 + 10
        src = Image.open(inset)
        if inset_crop:
            x0, y0, x1, y1 = inset_crop
            src = src.crop((int(x0 * src.width), int(y0 * src.height), int(x1 * src.width), int(y1 * src.height)))
        face = _cover(src, 2 * r, 2 * r, focus_y=0.3)
        face = ImageEnhance.Contrast(face).enhance(1.2)
        mask = Image.new("L", (2 * r, 2 * r), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, 2 * r, 2 * r), fill=255)
        glow = Image.new("L", (W, H), 0)
        ImageDraw.Draw(glow).ellipse((cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30), fill=200)
        img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, glow.filter(ImageFilter.GaussianBlur(25)))
        draw = ImageDraw.Draw(img)
        draw.ellipse((cx - r - 16, cy - r - 16, cx + r + 16, cy + r + 16), fill=RED)
        draw.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), fill=(255, 255, 255))
        img.paste(face, (cx - r, cy - r), mask)
        draw = ImageDraw.Draw(img)
        circle_c = (cx, cy, r)

    # texto
    lines = _parse(text)
    max_w = (W - 2 * 205 - 150) if inset else 880
    size = 190 if len(lines) <= 2 else 140
    font = ImageFont.truetype(str(FONT_TITLE), size)

    def line_w(ws, f):
        return sum(f.getlength(w) for w, _ in ws) + f.getlength(" ") * (len(ws) - 1)

    while max(line_w(l, font) for l in lines) > max_w and size > 80:
        size -= 6
        font = ImageFont.truetype(str(FONT_TITLE), size)
    hl = highlight or accent
    line_h = int(size * 1.1)
    top = 150 if badge else 110
    y = top + max(0, (H - 60 - top - line_h * len(lines)) // 2)
    stroke = max(6, size // 14)
    text_bottom = y
    last_w = 0
    for ws in lines:
        x = 50
        for w, is_hl in ws:
            # sombra
            draw.text((x + 8, y + 10), w, font=font, fill=(0, 0, 0), stroke_width=stroke, stroke_fill=(0, 0, 0))
            draw.text((x, y), w, font=font, fill=hl if is_hl else "#FFFFFF", stroke_width=stroke, stroke_fill="#000000")
            x += font.getlength(w + " ")
        last_w = line_w(ws, font)
        y += line_h
        text_bottom = y

    # etiqueta roja
    if badge:
        bf = ImageFont.truetype(str(FONT_BODY), 40)
        tw = bf.getlength(badge.upper())
        bx, by = 50, 48
        draw.rounded_rectangle((bx + 6, by + 6, bx + tw + 46, by + 72), 12, fill=(0, 0, 0))
        draw.rounded_rectangle((bx, by, bx + tw + 40, by + 66), 12, fill=RED)
        draw.text((bx + 20, by + 9), badge.upper(), font=bf, fill="#FFFFFF")

    # flecha hacia el círculo
    if circle_c and (arrow is None or arrow):
        cx, cy, r = circle_c
        import math
        ex, ey = cx - r * math.cos(math.radians(40)) - 14, cy + r * math.sin(math.radians(40)) + 14
        sx, sy = 50 + last_w + 30, min(H - 45, text_bottom + 5)
        if ex - sx > 70:
            _arrow(draw, (sx, sy), (ex, ey))
        else:  # sin lugar al costado: flecha desde abajo
            _arrow(draw, (ex - 60, H - 25), (ex + 10, ey + 8))

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "JPEG", quality=93)
    return out


def _fetch(lib, query: str) -> Path | None:
    if query.lower().startswith("file:"):
        return _commons_file(lib, query[5:].strip())
    for item in lib.search(query):
        if item["kind"] != "image" or not item.get("url"):
            continue
        p = lib._download(item)
        if p:
            if item.get("credit"):
                lib.credits.append(item["credit"])
            return p
    return None


def _commons_file(lib, name: str) -> Path | None:
    from .media import COMMONS
    data = lib._cached_json(COMMONS, {"action": "query", "format": "json", "titles": "File:" + name,
                                      "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 1600})
    for page in data.get("query", {}).get("pages", {}).values():
        ii = (page.get("imageinfo") or [{}])[0]
        if ii.get("url"):
            meta = ii.get("extmetadata", {})
            artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()[:80]
            item = {"id": f"wc{page.get('pageid')}", "kind": "image", "url": ii.get("thumburl") or ii["url"]}
            p = lib._download(item)
            if p:
                lib.credits.append(f"{name} — {artist or 'Wikimedia Commons'} ({meta.get('LicenseShortName', {}).get('value', '')})")
            return p
    return None


def search_report(queries):
    """Lista lo que hay en Commons para cada búsqueda (para elegir archivos exactos)."""
    from .media import COMMONS, MediaLibrary
    lib = MediaLibrary(WORK_DIR / "_media", vertical=False)
    for q in queries:
        data = lib._cached_json(COMMONS, {"action": "query", "format": "json", "generator": "search",
                                          "gsrnamespace": 6, "gsrsearch": f"filetype:bitmap {q}", "gsrlimit": 40,
                                          "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 400})
        print(f"## {q}")
        for page in sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
            ii = (page.get("imageinfo") or [{}])[0]
            lic = ii.get("extmetadata", {}).get("LicenseShortName", {}).get("value", "")
            print(f"{page['title'][5:]} | {ii.get('width')}x{ii.get('height')} | {lic} | {ii.get('thumburl')}")


def build_all(data: dict, channel: dict, clean_frame: Path | None = None, log=print) -> list[Path]:
    """Genera todas las variantes del guion en previews/<canal>/<id>-miniatura-N.jpg."""
    from .media import MediaLibrary
    specs = data.get("thumbnails") or []
    lib = MediaLibrary(WORK_DIR / "_media", vertical=False, accent=channel["style"]["accent"])
    outs = []
    for i, sp in enumerate(specs, 1):
        try:
            bg = clean_frame if sp.get("bg", "frame") == "frame" else _fetch(lib, sp["bg"])
            bg = bg or clean_frame
            if not bg:
                log(f"   ! miniatura {i}: no encontré imagen de fondo para {sp.get('bg')!r}")
                continue
            inset = None
            for q in ([sp["inset"]] if isinstance(sp.get("inset"), str) else sp.get("inset") or []):
                inset = _fetch(lib, q)  # si es una lista, usa la primera que aparezca
                if inset:
                    break
            out = ROOT / "previews" / channel["id"] / f"{data['id']}-miniatura-{i}.jpg"
            make_clickbait(Path(bg), out, sp["text"], channel["style"]["accent"], inset,
                           sp.get("highlight"), sp.get("badge"), sp.get("arrow"), sp.get("inset_crop"))
            outs.append(out)
            log(f"   miniatura {i}: {out.relative_to(ROOT)}")
        except Exception as e:  # noqa: BLE001
            log(f"   ! miniatura {i} falló: {e}")
    if lib.credits:
        log("   créditos miniaturas: " + " | ".join(dict.fromkeys(lib.credits)))
    return outs


if __name__ == "__main__":
    if sys.argv[1:2] == ["--buscar"]:
        search_report([q for q in " ".join(sys.argv[2:]).split(";") if q.strip()])
        sys.exit(0)
    for f in sys.argv[1:]:
        data = json.loads(Path(f).read_text())
        build_all(data, load_channel(data["channel"]))

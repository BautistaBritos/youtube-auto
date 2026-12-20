"""Busca y descarga material visual libre de derechos.

Fuentes:
  - Pixabay (videos y fotos, sin atribución obligatoria). Requiere PIXABAY_API_KEY.
  - Wikimedia Commons (fotos históricas reales). Prefijo "wiki:" en la búsqueda.
Sin clave o sin resultados se usa un fondo generado (nunca se corta el render).
"""
import hashlib
import math
import time
import json
import os
import re
from pathlib import Path

import requests

UA = {"User-Agent": "youtube-auto-render/1.0 (https://github.com/BautistaBritos/youtube-auto) python-requests"}
PIXABAY = "https://pixabay.com/api/"
COMMONS = "https://commons.wikimedia.org/w/api.php"
PHOTO_STYLE = ("cinematic documentary still, realistic, dramatic but well lit, rich colors, sharp focus, "
               "no text, no letters, no logos, no watermark")


class MediaLibrary:
    def __init__(self, cache_dir: Path, vertical: bool, accent: str = "#FFD400"):
        self.accent = accent
        self.cache = cache_dir
        self.cache.mkdir(parents=True, exist_ok=True)
        self.vertical = vertical
        self.key = os.environ.get("PIXABAY_API_KEY", "").strip()
        self.used: set[str] = set()
        self.results: dict[str, list[dict]] = {}
        self.credits: list[str] = []

    # ---------- búsqueda ----------
    def _cached_json(self, url, params):
        h = hashlib.sha1((url + json.dumps(params, sort_keys=True)).encode()).hexdigest()[:16]
        p = self.cache / f"q_{h}.json"
        if p.exists():
            return json.loads(p.read_text())
        for attempt in range(4):
            r = requests.get(url, params=params, headers=UA, timeout=30)
            if r.status_code != 429:
                break
            time.sleep(min(int(r.headers.get("Retry-After", "10") or 10), 60) + attempt * 5)
        r.raise_for_status()
        data = r.json()
        p.write_text(json.dumps(data))
        return data

    @staticmethod
    def _score(query: str, tags: str) -> int:
        """Cuántas palabras de la búsqueda aparecen en las etiquetas del recurso (compara raíces)."""
        stop = {"of", "the", "in", "a", "an", "and", "at", "on", "with", "old", "de", "la", "el"}
        words = [w for w in re.findall(r"[a-z]+", query.lower()) if w not in stop and len(w) > 2]
        tagw = re.findall(r"[a-z]+", (tags or "").lower())
        return sum(any(t[:4] == w[:4] for t in tagw) for w in words), len(words)

    def _relevant(self, q, hits):
        """Se queda con los resultados que de verdad coinciden con la búsqueda, mejores primero."""
        scored = []
        ex = getattr(self, "exclude", ())
        for h in hits:
            if ex and set(re.findall(r"[a-z]+", (h.get("tags") or "").lower())) & ex:
                continue
            sc, n = self._score(q, h.get("tags", ""))
            if sc >= max(1, math.ceil(n * 0.6)):
                scored.append((sc, h))
        scored.sort(key=lambda x: -x[0])
        return [h for _, h in scored]

    def _pixabay(self, q):
        if not self.key:
            return []
        out = []
        try:
            orient = "vertical" if self.vertical else "horizontal"
            v = self._cached_json(PIXABAY + "videos/", {"key": self.key, "q": q[:100], "per_page": 30,
                                                         "safesearch": "true"})
            for hit in self._relevant(q, v.get("hits", [])):
                vids = hit.get("videos", {})
                pick = vids.get("large") if vids.get("large", {}).get("url") else vids.get("medium")
                if pick and pick.get("url") and hit.get("duration", 0) >= 3:
                    out.append({"id": f"pv{hit['id']}", "kind": "video", "url": pick["url"]})
            im = self._cached_json(PIXABAY, {"key": self.key, "q": q[:100], "per_page": 30, "image_type": "photo",
                                             "orientation": orient, "safesearch": "true"})
            for hit in self._relevant(q, im.get("hits", [])):
                out.append({"id": f"pi{hit['id']}", "kind": "image", "url": hit.get("largeImageURL")})
        except Exception as e:  # noqa: BLE001
            print(f"   [media] Pixabay falló para {q!r}: {e}")
        return out

    def _commons(self, q):
        try:
            data = self._cached_json(COMMONS, {
                "action": "query", "format": "json", "generator": "search", "gsrnamespace": 6,
                "gsrsearch": f"filetype:bitmap {q}", "gsrlimit": 12, "prop": "imageinfo",
                "iiprop": "url|size|extmetadata", "iiurlwidth": 1920})
        except Exception as e:  # noqa: BLE001
            print(f"   [media] Commons falló para {q!r}: {e}")
            return []
        out = []
        for page in sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
            ii = (page.get("imageinfo") or [{}])[0]
            if ii.get("width", 0) < 800:
                continue
            meta = ii.get("extmetadata", {})
            artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "")).strip()[:80]
            lic = meta.get("LicenseShortName", {}).get("value", "")
            title = page.get("title", "").replace("File:", "")
            out.append({"id": f"wc{page['pageid']}", "kind": "image", "url": ii.get("thumburl") or ii.get("url"),
                        "credit": f"{title} — {artist or 'Wikimedia Commons'} ({lic})"})
        return out

    def search(self, query: str) -> list[dict]:
        if query not in self.results:
            if query.lower().startswith("wiki:"):
                q = query[5:].strip()
                res = self._commons(q) or self._pixabay(q)
            else:
                res = self._pixabay(query) or self._commons(query)
            self.results[query] = res
        return self.results[query]

    # ---------- placas de texto ----------
    def _card(self, spec: str) -> Path:
        """'TÍTULO|subtítulo' -> imagen con texto grande para momentos clave."""
        from PIL import Image, ImageDraw, ImageFont

        from .branding import _bg
        from .config import FONT_TITLE, FONT_BODY, LONG_SIZE, SHORT_SIZE

        W, H = SHORT_SIZE if self.vertical else LONG_SIZE
        h = hashlib.sha1(f"{spec}{W}{self.accent}".encode()).hexdigest()[:12]
        p = self.cache / f"card_{h}.jpg"
        if p.exists():
            return p
        title, _, sub = spec.partition("|")
        img = _bg(W, H, seed=len(spec))
        d = ImageDraw.Draw(img)
        maxw = W * 0.84
        size = int(H * (0.12 if self.vertical else 0.2))
        font = ImageFont.truetype(str(FONT_TITLE), size)
        while font.getlength(title.upper()) > maxw and size > 40:
            size -= 4
            font = ImageFont.truetype(str(FONT_TITLE), size)
        sf = ImageFont.truetype(str(FONT_BODY), max(28, int(size * 0.28)))
        tb = d.textbbox((0, 0), title.upper(), font=font)
        th = tb[3] - tb[1]
        y = H / 2 - th / 2 - (size * 0.25 if sub else 0)
        d.text(((W - font.getlength(title.upper())) / 2, y - tb[1]), title.upper(), font=font, fill=self.accent,
               stroke_width=max(3, size // 30), stroke_fill="#000000")
        if sub:
            ly = y + th + size * 0.18
            d.line([(W / 2 - W * 0.12, ly), (W / 2 + W * 0.12, ly)], fill=self.accent, width=5)
            import textwrap
            sf = ImageFont.truetype(str(FONT_BODY), max(44 if self.vertical else 30, int(size * 0.28)))
            lines = textwrap.wrap(sub, 22) if self.vertical else [sub]
            ty = ly + size * 0.15
            for line in lines:
                lf = sf
                while lf.getlength(line) > maxw and lf.size > 20:
                    lf = ImageFont.truetype(str(FONT_BODY), lf.size - 2)
                d.text(((W - lf.getlength(line)) / 2, ty), line, font=lf, fill=(235, 230, 220))
                ty += lf.size * 1.3
        img.save(p, quality=92)
        return p

    # ---------- descarga ----------
    def _download(self, item) -> Path | None:
        ext = ".mp4" if item["kind"] == "video" else ".jpg"
        p = self.cache / f"{item['id']}{ext}"
        if p.exists() and p.stat().st_size > 0:
            return p
        wiki = "wikimedia.org" in item["url"]
        for attempt in range(4):
            if wiki:
                time.sleep(1.2 + attempt * 4)  # Wikimedia limita descargas rápidas: vamos despacio
            try:
                with requests.get(item["url"], headers=UA, timeout=120, stream=True) as r:
                    if r.status_code == 429:
                        wait = min(int(r.headers.get("Retry-After", "10") or 10), 60)
                        time.sleep(wait)
                        continue
                    r.raise_for_status()
                    with open(p, "wb") as f:
                        for chunk in r.iter_content(1 << 16):
                            f.write(chunk)
                return p
            except Exception as e:  # noqa: BLE001
                print(f"   [media] descarga falló ({attempt + 1}/4) {item['id']}: {str(e)[:120]}")
                p.unlink(missing_ok=True)
        return None

    def next_asset(self, queries: list[str], start: int):
        """Devuelve (kind, path) del siguiente recurso no usado, rotando entre las búsquedas."""
        n = len(queries)
        for k in range(n):
            q = queries[(start + k) % n]
            if q.lower().startswith("card:"):
                if q in self.used:
                    continue
                self.used.add(q)
                return "image", self._card(q[5:].strip())
            for item in self.search(q):
                if item["id"] in self.used or not item.get("url"):
                    continue
                self.used.add(item["id"])
                path = self._download(item)
                if path:
                    if item.get("credit"):
                        self.credits.append(item["credit"])
                    return self._keep(item["kind"], path)
        # búsquedas más cortas (las muy específicas no devuelven nada); sólo para el motor de imágenes
        for q in (queries if self.rescue else []):
            if q.lower().startswith("card:"):
                continue
            base = q[5:].strip() if q.lower().startswith("wiki:") else q
            words = base.split()
            for short in ([" ".join(words[:2]), words[0]] if len(words) > 2 else ([words[0]] if len(words) > 1 else [])):
                for item in self.search(short):
                    if item["id"] in self.used or not item.get("url"):
                        continue
                    self.used.add(item["id"])
                    path = self._download(item)
                    if path:
                        if item.get("credit"):
                            self.credits.append(item["credit"])
                        return self._keep(item["kind"], path)
        # ilustración IA de la escena (Cloudflare, gratis) antes que una pantalla vacía
        pics = [q[5:].strip() if q.lower().startswith("wiki:") else q for q in queries if not q.lower().startswith("card:")]
        if pics and self.rescue:
            try:
                from .stickman import aibg
                pr = pics[start % len(pics)]
                p = aibg.generate(pr, self.cache / "_ai", seed=start, style=PHOTO_STYLE)
                if p:
                    return self._keep("image", p)
            except Exception as e:  # noqa: BLE001
                print(f"   [media] IA falló: {e}")
        # permitir repetir antes que quedarnos sin imagen
        for q in queries:
            for item in self.search(q):
                p = self.cache / f"{item['id']}{'.mp4' if item['kind'] == 'video' else '.jpg'}"
                if p.exists():
                    return item["kind"], p
        hist = getattr(self, "history", [])
        if hist and self.rescue:  # repetir una imagen ya usada del video antes que un fondo negro
            return hist[(start * 7 + len(hist)) % len(hist)]
        return "blank", None

    rescue = False  # render.py lo activa: nunca dejar una toma vacía

    def _keep(self, kind, path):
        self.__dict__.setdefault("history", []).append((kind, path))
        return kind, path

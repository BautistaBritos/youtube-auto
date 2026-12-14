"""Busca y descarga material visual libre de derechos.

Fuentes:
  - Pixabay (videos y fotos, sin atribución obligatoria). Requiere PIXABAY_API_KEY.
  - Wikimedia Commons (fotos históricas reales). Prefijo "wiki:" en la búsqueda.
Sin clave o sin resultados se usa un fondo generado (nunca se corta el render).
"""
import hashlib
import time
import json
import os
import re
from pathlib import Path

import requests

UA = {"User-Agent": "youtube-auto-render/1.0 (https://github.com/BautistaBritos/youtube-auto) python-requests"}
PIXABAY = "https://pixabay.com/api/"
COMMONS = "https://commons.wikimedia.org/w/api.php"


class MediaLibrary:
    def __init__(self, cache_dir: Path, vertical: bool):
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
        r = requests.get(url, params=params, headers=UA, timeout=30)
        r.raise_for_status()
        data = r.json()
        p.write_text(json.dumps(data))
        return data

    def _pixabay(self, q):
        if not self.key:
            return []
        out = []
        try:
            orient = "vertical" if self.vertical else "horizontal"
            v = self._cached_json(PIXABAY + "videos/", {"key": self.key, "q": q[:100], "per_page": 15,
                                                         "safesearch": "true"})
            for hit in v.get("hits", []):
                vids = hit.get("videos", {})
                pick = vids.get("large") if vids.get("large", {}).get("url") else vids.get("medium")
                if pick and pick.get("url") and hit.get("duration", 0) >= 3:
                    out.append({"id": f"pv{hit['id']}", "kind": "video", "url": pick["url"]})
            im = self._cached_json(PIXABAY, {"key": self.key, "q": q[:100], "per_page": 10, "image_type": "photo",
                                             "orientation": orient, "safesearch": "true"})
            for hit in im.get("hits", []):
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
            for item in self.search(q):
                if item["id"] in self.used or not item.get("url"):
                    continue
                self.used.add(item["id"])
                path = self._download(item)
                if path:
                    if item.get("credit"):
                        self.credits.append(item["credit"])
                    return item["kind"], path
        # permitir repetir antes que quedarnos sin imagen
        for q in queries:
            for item in self.search(q):
                p = self.cache / f"{item['id']}{'.mp4' if item['kind'] == 'video' else '.jpg'}"
                if p.exists():
                    return item["kind"], p
        return "blank", None

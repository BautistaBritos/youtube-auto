"""Fondos realistas para el motor stickman: fotos o videos libres (Pixabay / Wikimedia Commons) detrás de los dibujos.

Cada bloque del guion puede pedir "bg": "búsqueda" (o lista). Si no, se usa una búsqueda por defecto según la escena.
Las imágenes se ajustan (recorte 9:16, color, leve desenfoque para que el stickman resalte) y los videos se leen
cuadro a cuadro con ffmpeg, en loop.
"""
import os
import subprocess
from pathlib import Path

import cairo
from PIL import Image, ImageEnhance, ImageFilter

from ..config import WORK_DIR
from ..media import MediaLibrary
from .gfx import pil_to_surface

W, H = 1080, 1920
HEAD = 1.16  # margen extra para que la cámara pueda moverse sin mostrar bordes
BW, BH = int(W * HEAD) // 2 * 2, int(H * HEAD) // 2 * 2

# búsquedas por defecto (en inglés: Pixabay responde mejor)
SCENE_QUERIES = {
    "jungle": ["tropical rainforest", "jungle trees"],
    "plains": ["green hills meadow", "fern forest"],
    "river": ["rainforest river", "river forest"],
    "sunset": ["sunset sky clouds", "sunset mountains"],
    "night": ["night forest moon", "starry night landscape"],
    "cave": ["cave interior", "cave"],
    "volcano": ["volcano eruption lava", "volcano"],
    "ice": ["glacier snow mountains", "snow landscape"],
    "storm": ["storm clouds landscape", "thunderstorm"],
    "sea": ["ocean waves", "sea waves"],  # de día: el grado "night" ya lo oscurece
    "deck": ["ocean waves", "calm sea horizon"],
    "arena": ["colosseum rome", "colosseum"],
    "stadium": ["football stadium night", "soccer stadium lights"],
    "pitch": ["football stadium", "soccer field stadium"],
    "iceberg": ["iceberg ocean", "iceberg"],
    "roman": ["pompeii ruins", "roman ruins"],
    "rome": ["roman forum ruins", "ancient rome ruins", "roman ruins"],
    "ashfall": ["volcano ash cloud", "volcanic eruption smoke"],
    "coast": ["mediterranean coast", "bay of naples"],
    "city": ["ancient ruins", "old town street"],
}
GRADES = {  # (saturación, contraste, brillo, tinte RGB, mezcla de tinte)
    "day": (1.18, 1.06, 1.02, (255, 236, 200), 0.06),
    "dawn": (1.1, 1.04, 1.0, (255, 190, 150), 0.12),
    "sunset": (1.25, 1.08, 0.95, (255, 140, 80), 0.18),
    "night": (0.7, 1.1, 0.45, (40, 70, 160), 0.35),
    "lava": (1.25, 1.12, 0.9, (255, 80, 30), 0.22),
    "storm": (0.75, 1.1, 0.75, (90, 110, 140), 0.2),
    "ice": (1.0, 1.05, 1.05, (190, 225, 255), 0.1),
    "cave": (0.9, 1.1, 0.7, (120, 80, 50), 0.2),
    "ai": (1.05, 1.02, 1.0, (255, 255, 255), 0.0),  # ilustración IA: casi sin tocar
}
BG_EXCLUDE = ("elephant", "elephants", "giraffe", "zebra", "lion", "animal", "animals", "wildlife", "safari", "bird",
              "birds", "deer", "antelope", "monkey", "horse", "cow", "cattle", "dog", "cat", "people", "person", "man",
              "woman", "girl", "boy", "tourist", "hiker", "car", "road", "city", "building", "house", "boat", "ship", "cruise", "yacht", "bridge")
PEOPLE = ("people", "person", "man", "woman", "girl", "boy", "tourist", "tourists", "hiker", "crowd", "selfie", "car")
SCENE_TIME = {"deck": "night", "iceberg": "night", "sea": "night", "ashfall": "storm", "night": "night", "sunset": "sunset", "volcano": "lava", "storm": "storm", "ice": "ice", "cave": "cave"}


def _grade_name(seg):
    return seg.get("time") or SCENE_TIME.get(seg.get("scene", ""), "day")


def _ff_grade(g):
    s, c, b, tint, k = GRADES.get(g, GRADES["day"])
    r, gg, bb = (x / 255 for x in tint)
    return (f"eq=saturation={s}:contrast={c}:brightness={(b - 1) * 0.6:.3f},"
            f"colorchannelmixer=rr={1 - k + k * r:.3f}:gg={1 - k + k * gg:.3f}:bb={1 - k + k * bb:.3f},gblur=sigma=1.6")


# fondo ilustrado por defecto de cada escena (si el canal tiene ai_bg y el bloque no trae su "ai")
SCENE_AI = {
    "wasteland": ["rocky wasteland battlefield with craters, broken boulders and dust in the air under a dramatic stormy sky"],
    "space": ["barren alien planet surface with craters, a huge planet and stars in a dark purple sky"],
    "dojo": ["traditional wooden martial arts training hall with paper sliding doors and a polished wooden floor"],
    "city": ["modern city street at sunset with tall buildings, shop signs without text and power lines"],
    "jungle": ["prehistoric jungle with giant ferns, palm trees and a smoking volcano in the distance, daylight"],
    "plains": ["prehistoric grassy plain with distant mountains and a few trees, daylight"],
    "river": ["prehistoric river bank with rocks, ferns and palm trees, daylight"],
    "sunset": ["prehistoric savanna at sunset with orange sky and silhouetted trees"],
    "night": ["prehistoric forest clearing at night with full moon and stars"],
    "cave": ["inside a prehistoric stone cave with a small campfire glow and rock walls"],
    "ice": ["ice age frozen tundra with snow, glaciers and pine trees, cold daylight"],
    "volcano": ["erupting volcano with glowing lava rivers, dark red sky"],
    "storm": ["dark stormy landscape with heavy clouds and rain"],
    "roman": ["ruined streets of ancient Pompeii with stone columns and Mount Vesuvius behind, daylight"],
    "ashfall": ["ancient Roman town street covered in grey volcanic ash under a dark ash cloud"],
    "coast": ["ancient Roman villa terrace by the bay of Naples with blue sea, daylight"],
    "rome": ["ancient Rome street with marble temples, columns and red tile roofs, sunny day",
             "ancient Roman forum square with statues and columns, sunny day"],
    "arena": ["inside the Roman Colosseum arena, sand floor, huge stone stands full of tiny spectators, sunny day",
              "Roman Colosseum arena sand floor in front of a big wooden gate in the stone wall, crowd above, sunny day",
              "Roman Colosseum arena with the emperor's decorated box and red banners in the stands, sand floor"],
    "deck": ["deck of the Titanic ocean liner at night, wooden planks, white railing, lifeboats, dark sea"],
    "iceberg": ["giant iceberg next to an ocean liner at night under the stars"],
    "sea": ["freezing dark ocean at night with floating debris and stars"],
    "stadium": ["football stadium at night with bright floodlights and crowd in the stands, green pitch"],
    "pitch": ["football stadium on a sunny day, green striped pitch, crowd in the stands"],
}


class Backgrounds:
    def __init__(self, log=print, size=(W, H), ai_default=False, ai_style=None):
        self.ai_default = ai_default
        self.ai_style = ai_style  # estilo del canal (p. ej. anime): si no, el de siempre
        self.n = 0
        self.size = size
        self.BW, self.BH = int(size[0] * HEAD) // 2 * 2, int(size[1] * HEAD) // 2 * 2
        self.lib = MediaLibrary(WORK_DIR / "_media", vertical=size[1] > size[0])
        # fondos "vacíos": sin animales reales, gente, autos ni edificios (no encajan con la época)
        self.lib.exclude = set(BG_EXCLUDE)
        self.log = log
        self.picked = {}  # (búsquedas) -> (kind, path)
        self.surfaces = {}

    def resolve(self, seg, prev_key=None):
        """Devuelve (clave, kind, path) del fondo del bloque, o None si no hay fondo realista."""
        self.n += 1
        prompt = seg.get("ai")  # fondo ilustrado con IA: el propio del bloque o el de su escena
        if not prompt and self.ai_default and seg.get("ai") is not False:
            opts = SCENE_AI.get(seg.get("scene", ""))
            if opts:
                prompt = opts[self.n // 4 % len(opts)]
                if seg.get("time") == "night" and "night" not in prompt:
                    prompt += ", at night"
                elif seg.get("time") == "sunset" and "sunset" not in prompt:
                    prompt += ", at sunset"
        if prompt and seg.get("bg") is not False and os.environ.get("CF_API_TOKEN"):
            from .aibg import generate
            p = prompt
            if p not in self.picked:
                path = generate(p, WORK_DIR / "_aibg", self.log, style=self.ai_style)
                self.picked[p] = ("ai", path) if path else None
                self.log(f"   fondo IA: {p[:60]!r} → {'ok' if path else 'falló, sigo con el de siempre'}")
            if self.picked[p]:
                return ((p, "ai"),) + self.picked[p]
        q = seg.get("bg")
        if q is False:
            return None
        if not q:
            q = SCENE_QUERIES.get(seg.get("scene", "jungle"))
        if not q:
            return None
        # con búsqueda propia (p. ej. ruinas) sólo se descartan fotos con gente; si no, todo lo moderno
        self.lib.exclude = set(PEOPLE) if seg.get("bg") else set(BG_EXCLUDE)
        qs = tuple([q] if isinstance(q, str) else q)
        key = (qs, _grade_name(seg))
        if qs not in self.picked:
            kind, path = self.lib.next_asset(list(qs), 0)
            self.picked[qs] = (kind, path) if path else None
            if path:
                self.log(f"   fondo: {qs[0]!r} → {kind}")
            else:
                self.log(f"   ! sin fondo realista para {qs[0]!r}: uso el dibujado")
        if not self.picked[qs]:
            return None
        return (key,) + self.picked[qs]

    def image_surface(self, key, path):
        if key not in self.surfaces:
            im = Image.open(path).convert("RGB")
            BW, BH = self.BW, self.BH
            sc = max(BW / im.width, BH / im.height)
            im = im.resize((int(im.width * sc + 1), int(im.height * sc + 1)), Image.LANCZOS)
            x0, y0 = (im.width - BW) // 2, int((im.height - BH) * 0.55)
            im = im.crop((x0, y0, x0 + BW, y0 + BH))
            s, c, b, tint, k = GRADES.get(key[1], GRADES["day"])
            im = ImageEnhance.Color(im).enhance(s)
            im = ImageEnhance.Contrast(im).enhance(c)
            im = ImageEnhance.Brightness(im).enhance(b)
            im = Image.blend(im, Image.new("RGB", im.size, tint), k)
            if key[1] != "ai":  # la ilustración IA va nítida; las fotos, apenas desenfocadas
                im = im.filter(ImageFilter.GaussianBlur(1.6))
            self.surfaces[key] = pil_to_surface(im)
        return self.surfaces[key]


class VideoStream:
    """Lee un video de fondo cuadro a cuadro (ya recortado 9:16, con color y loop)."""

    def __init__(self, path, grade, size=(W, H)):
        BW, BH = int(size[0] * HEAD) // 2 * 2, int(size[1] * HEAD) // 2 * 2
        self.BW, self.BH = BW, BH
        vf = (f"scale={BW}:{BH}:force_original_aspect_ratio=increase,crop={BW}:{BH},fps=30,"
              f"{_ff_grade(grade)},format=bgra")
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-stream_loop", "-1", "-i", str(path), "-an", "-vf", vf,
                                   "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
        self.n = BW * BH * 4
        self.buf = None
        self.surf = None

    def next(self):
        data = self.p.stdout.read(self.n)
        if len(data) == self.n:
            self.buf = bytearray(data)
            self.surf = cairo.ImageSurface.create_for_data(self.buf, cairo.FORMAT_ARGB32, self.BW, self.BH,
                                                           self.BW * 4)
        return self.surf

    def close(self):
        try:
            self.p.kill()
        except Exception:  # noqa: BLE001
            pass


def paint_bg(ctx, surf, cam, shake, depth=0.55, size=(W, H), vs=1.0):
    """Pinta el fondo en coordenadas del cuadro, con un zoom y paneo suaves que siguen a la cámara."""
    ow, oh = size
    z, cx, cy = cam
    zd = 1 + (z - 1) * depth
    dx = -(cx - W / 2) * depth * vs
    dy = -(cy - H / 2) * depth * vs * 0.5
    ctx.save()
    ctx.translate(ow / 2 + dx + shake[0] * depth, oh / 2 + dy + shake[1] * depth)
    ctx.scale(zd, zd)
    ctx.set_source_surface(surf, -surf.get_width() / 2, -surf.get_height() / 2)
    ctx.paint()
    ctx.restore()


def legibility(ctx, gy, size=(W, H)):
    """Degradés oscuros arriba (HUD) y abajo (subtítulos) para que todo se lea sobre la foto."""
    w, h = size
    top, y0 = h * 0.22, h * 0.615
    g = cairo.LinearGradient(0, 0, 0, top)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.55)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g)
    ctx.rectangle(0, 0, w, top)
    ctx.fill()
    g = cairo.LinearGradient(0, y0, 0, h)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(0.35, 0, 0, 0, 0.35)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.75)
    ctx.set_source(g)
    ctx.rectangle(0, y0, w, h - y0)
    ctx.fill()

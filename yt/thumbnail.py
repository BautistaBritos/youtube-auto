"""Miniatura 1280x720: cuadro del video + texto grande con contorno."""
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

from .config import FONT_TITLE


def make_thumbnail(source: Path, text: str, out: Path, accent="#FFD400"):
    """source: imagen limpia (sin subtítulos) sacada del video."""
    frame = out.with_suffix(".frame.jpg")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(source), "-frames:v", "1",
                    "-vf", "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720", str(frame)], check=True)
    img = Image.open(frame).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(1.25)
    img = ImageEnhance.Color(img).enhance(1.2)
    # degradado oscuro a la izquierda para que el texto se lea
    shade = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(shade)
    for x in range(img.width):
        d.line([(x, 0), (x, img.height)], fill=int(200 * max(0, 1 - x / (img.width * 0.75))))
    img = Image.composite(Image.new("RGB", img.size, (0, 0, 0)), img, shade.filter(ImageFilter.GaussianBlur(4)))

    text = text.upper().strip()
    lines = textwrap.wrap(text, width=max(8, len(text) // 2 + 1)) if len(text) > 12 else [text]
    lines = lines[:3]
    size = 170 if len(lines) <= 2 else 130
    font = ImageFont.truetype(str(FONT_TITLE), size)
    while max(font.getlength(l) for l in lines) > 760 and size > 70:
        size -= 6
        font = ImageFont.truetype(str(FONT_TITLE), size)
    draw = ImageDraw.Draw(img)
    line_h = int(size * 1.05)
    y = (720 - line_h * len(lines)) // 2
    for i, line in enumerate(lines):
        fill = accent if i == len(lines) - 1 else "#FFFFFF"
        draw.text((60, y), line, font=font, fill=fill, stroke_width=max(4, size // 18), stroke_fill="#000000")
        y += line_h
    img.save(out, "JPEG", quality=92)
    frame.unlink(missing_ok=True)
    return out

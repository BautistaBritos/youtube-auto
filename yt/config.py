"""Rutas y carga de configuración de canales."""
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
CHANNELS_DIR = ROOT / "channels"
QUEUE_DIR = ROOT / "scripts" / "queue"
DONE_DIR = ROOT / "scripts" / "done"
FONTS_DIR = ROOT / "assets" / "fonts"
MUSIC_DIR = ROOT / "assets" / "music"
WORK_DIR = ROOT / "work"
OUT_DIR = ROOT / "out"

FONT_TITLE = FONTS_DIR / "Anton-Regular.ttf"      # family "Anton"
FONT_BODY = FONTS_DIR / "ArchivoBlack-Regular.ttf"  # family "Archivo Black"

FPS = 30
LONG_SIZE = (1920, 1080)
SHORT_SIZE = (1080, 1920)


def load_channel(channel_id: str) -> dict:
    path = CHANNELS_DIR / f"{channel_id}.yaml"
    if not path.exists():
        raise FileNotFoundError(f"No existe el canal {channel_id} ({path})")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def all_channels() -> list[dict]:
    return [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted(CHANNELS_DIR.glob("*.yaml"))]

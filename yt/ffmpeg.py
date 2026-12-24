import shutil
import subprocess
from pathlib import Path


def run(args: list, quiet=True):
    cmd = ["ffmpeg", "-y", "-hide_banner"] + (["-loglevel", "error"] if quiet else []) + [str(a) for a in args]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"ffmpeg falló:\n{' '.join(cmd)}\n{r.stderr[-3000:]}")


def probe_duration(path: Path) -> float:
    if not shutil.which("ffprobe") and str(path).endswith(".mp3"):
        return Path(path).stat().st_size * 8 / 48000  # la voz de edge-tts es siempre MP3 de 48 kb/s fijos
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", str(path)], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)

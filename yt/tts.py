"""Texto a voz con edge-tts (gratis) + tiempos por palabra para subtítulos."""
import asyncio
import os
import re
import subprocess
import time
from pathlib import Path

from .ffmpeg import probe_duration


async def _edge(text, voice, rate, pitch, out_mp3: Path):
    import edge_tts

    comm = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    words = []
    with open(out_mp3, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                start = chunk["offset"] / 1e7
                words.append([start, start + chunk["duration"] / 1e7, chunk["text"]])
    return words


def _fake(text, out_mp3: Path):
    """Motor de prueba sin red: silencio con tiempos estimados (TTS_ENGINE=fake)."""
    toks = text.split()
    words, t = [], 0.0
    for w in toks:
        d = 0.12 + 0.055 * len(w)
        words.append([t, t + d, w])
        t += d + 0.05
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    "sine=frequency=220:sample_rate=24000", "-t", f"{t:.2f}",
                    "-af", "volume=0.05", str(out_mp3)], check=True)
    return words


def _align_punctuation(words, text):
    """edge-tts devuelve palabras sin puntuación; la recuperamos del texto original."""
    toks = text.split()
    out, i = [], 0
    for w in words:
        clean = re.sub(r"\W", "", w[2].lower())
        j = i
        while j < len(toks) and j < i + 4:
            if re.sub(r"\W", "", toks[j].lower()).startswith(clean[:3]) and clean:
                w = [w[0], w[1], toks[j]]
                i = j + 1
                break
            j += 1
        out.append(w)
    return out


def synthesize(text: str, channel: dict, out_mp3: Path, retries: int = 5, rate: str | None = None,
               pitch: str | None = None):
    """Genera out_mp3 y devuelve (duración_seg, [[ini, fin, palabra], ...])."""
    engine = os.environ.get("TTS_ENGINE", "edge")
    if engine == "fake":
        words = _fake(text, out_mp3)
    else:
        last = None
        for _ in range(retries):
            try:
                # con tope de tiempo: a veces el servicio deja la conexión abierta sin mandar nada y el trabajo queda colgado
                words = asyncio.run(asyncio.wait_for(_edge(text, channel["voice"], rate or channel.get("voice_rate", "+0%"),
                                                           pitch or channel.get("voice_pitch", "+0Hz"), out_mp3), 60 + len(text) / 20))
                if out_mp3.stat().st_size > 1000:
                    break
            except Exception as e:  # noqa: BLE001
                last = repr(e)
                time.sleep(4)
        else:
            raise RuntimeError(f"TTS falló: {last}")
        words = _align_punctuation(words, text)
    return probe_duration(out_mp3), words

"""Arma la versión TikTok de los Shorts de un guion: mismo video, pero el llamado final invita a SEGUIR la cuenta
y a ver el video completo en YouTube (en TikTok no hay "suscribirse").

  python -m yt.tiktok_variante <guion.json> <salida.json>

También deja <salida>.txt con el texto para pegar en cada publicación de TikTok.
"""
import copy
import json
import re
import sys
from pathlib import Path

from .config import load_channel

YT = {
    "misterios-es": ("Lo Que Ocultó la Historia", "@loqueocultolahistoria"),
    "stickman-es": ("Stickman vs la Historia", "@stickmanvslahistoria"),
    "futbol-es": ("Fútbol Oculto", "@secretosfutboloculto"),
    # enlace por id: sigue sirviendo aunque se cambie el nombre o el @ del canal
    "roblox-es": ("Tino Cubo", "channel/UCUkfwg5n1uZaSYNq6nhj6CA"),
    "roblox-en": ("Tino Cube", "channel/UCETEIYrQq9MowJlSF0I94RQ"),
    "futbol-en": ("Football Uncovered", "@footballuncovered_en"),
}
MID = {"es": "¡Seguinos para más! Y suscribite a {n} en YouTube, que ahí están los videos completos.",
       "en": "Follow for more! And subscribe to {n} on YouTube for the full videos."}
END = {"es": "¡Seguinos acá y suscribite a nuestro canal de YouTube, {n}, para ver el video completo!",
       "en": "Follow us here, and subscribe to our YouTube channel, {n}, to watch the full video!"}
CTA_WORDS = re.compile(r"suscrib|subscrib", re.I)


def variante(data):
    ch = data["channel"]
    lang = "en" if ch.endswith("-en") else "es"
    name, handle = YT.get(ch, (ch, ""))
    out = {k: copy.deepcopy(v) for k, v in data.items() if k not in ("segments", "result", "result_partial")}
    out["id"] = data["id"] + "-tiktok"
    out.pop("thumbnails", None)
    out.pop("stick_thumb", None)
    captions = []
    for sh in out.get("shorts", []):
        segs = sh["segments"]
        cta_idx = [i for i, s in enumerate(segs) if s.get("cta") or CTA_WORDS.search(s.get("text", ""))]
        for i in cta_idx:
            last = i == len(segs) - 1
            segs[i]["text"] = (END if last else MID)[lang].format(n=name)
            if segs[i].get("cta") and isinstance(segs[i]["cta"], str):
                segs[i]["cta"] = "SEGUINOS  +  YOUTUBE" if lang == "es" else "FOLLOW  +  YOUTUBE"
            elif data.get("engine") != "stickman":
                segs[i]["cta"] = "SEGUINOS  +  YOUTUBE" if lang == "es" else "FOLLOW  +  YOUTUBE"
        if not cta_idx or cta_idx[-1] != len(segs) - 1:  # siempre cerrar mandando a YouTube
            last = copy.deepcopy(segs[-1])
            for k in ("pop", "onscreen", "fx"):
                last.pop(k, None)
            last["text"] = END[lang].format(n=name)
            last["cta"] = True if data.get("engine") == "stickman" else ("SEGUINOS  +  YOUTUBE" if lang == "es" else "FOLLOW  +  YOUTUBE")
            segs.append(last)
        sh["cta_lang"] = f"tt-{lang}"
        tags = [h for h in data.get("hashtags", []) if h.lower() not in ("#shorts",)][:6]
        tags += ["#fyp", "#parati"] if lang == "es" else ["#fyp", "#foryou"]
        more = "Video completo en YouTube (suscribite):" if lang == "es" else "Full video on YouTube (subscribe):"
        q = sh.get("comment_q") or data.get("comment_q")
        follow = "👉 Seguinos para más historias así" if lang == "es" else "👉 Follow for more stories like this"
        captions.append("\n".join(x for x in (sh["title"], f"💬 {q}" if q else "", follow, f"{more} {handle}", " ".join(tags)) if x))
    return out, captions


def main(argv):
    src, dst = Path(argv[0]), Path(argv[1])
    data = json.loads(src.read_text(encoding="utf-8"))
    load_channel(data["channel"])  # valida que el canal exista
    out, caps = variante(data)
    dst.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    dst.with_suffix(".txt").write_text("\n\n----------\n\n".join(caps), encoding="utf-8")
    print(dst.name, len(out.get("shorts", [])), "shorts")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

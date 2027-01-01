"""Video largo (16:9) con el motor 3D: capítulos independientes (voz -> escena -> mezcla) pegados sin recomprimir.

Guion: "engine": "tres", "partes": [{"titulo": "...", "escena": "fotos", "plan": "...", "lineas": [...]}], "mini": {...}
"""
import json
import os
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

from ..tts import synthesize
from .audio import ajustar_voz, mezclar
from .corto import creditos_cortos, material
from .voz import por_linea

ANTON = "assets/fonts/Anton-Regular.ttf"


def parte(p, k, voz, lang, work, log, fps=24, w=1920):
    """Renderiza un capítulo. Si ya está hecho (corrida anterior en la misma máquina) no lo repite."""
    base, sal = work / f"p{k}", work / f"p{k}.mp4"
    info = work / f"p{k}-mudo.info.json"
    if sal.exists() and info.exists():
        return sal, json.loads(info.read_text())["dur"]
    mp3, js = work / f"p{k}-voz.mp3", work / f"p{k}-voz.json"
    if p.get("audio"):  # voz ya generada (previews/tres/voz/<id>/<voz>)
        mp3, js = Path(p["audio"] + ".mp3"), Path(p["audio"] + ".json")
    else:
        dur, words = synthesize(" ".join(p["lineas"]), {"voice": voz[0]}, mp3, rate=voz[1], pitch="+0Hz")
        js.write_text(json.dumps({"voz": voz[0], "rate": voz[1], "dur": dur, "texto": p["lineas"], "palabras": words,
                                  "lineas": por_linea(p["lineas"], words)}, ensure_ascii=False), encoding="utf-8")
    ajustar_voz(str(mp3), str(js), str(base), pausa=.34, entre=.5)  # más aire que en un Short
    d = json.loads(Path(f"{base}.json").read_text(encoding="utf-8"))
    Path(f"{base}.json").write_text(json.dumps({**d, "lang": lang, **{k2: p[k2] for k2 in ("plan", "monta", "num", "rotulo", "sello") if p.get(k2)}}, ensure_ascii=False), encoding="utf-8")
    mudo = work / f"p{k}-mudo.mp4"
    subprocess.run(["node", "yt/tres/render.mjs", p.get("escena", "fotos"), f"{base}.json", str(mudo), "--fps", str(fps), "--w", str(w), "--h", str(w * 9 // 16),
                    "--crf", "19", "--procs", str(os.cpu_count() or 4)], check=True, timeout=10800)
    mezclar(f"{base}.wav", str(info), str(mudo), str(sal))
    mudo.unlink()
    if "corta" in p:
        cortar(sal, info, json.loads(Path(f"{base}.json").read_text(encoding="utf-8"))["lineas"], p["corta"], fps)
    seg = json.loads(info.read_text())["dur"]
    log(f"   capítulo {k + 1}: {p.get('titulo', '')} · {seg:.0f} s")
    return sal, seg


def cortar(sal, info, lineas, quita, fps):
    """Historias que también son Shorts: en el largo sobran la frase puente del final (-1) y algún «suscribite» (su número de línea). Corta esas líneas enteras."""
    n, i = len(lineas), json.loads(info.read_text(encoding="utf-8"))
    ini = [ln[0][0] - .06 for ln in lineas] + [i["dur"]]
    ini[0], tramos, a = 0., [], 0.
    for q in sorted(x % n for x in quita):
        if ini[q] > a:
            tramos.append((a, ini[q]))
        a = ini[q + 1]
    if i["dur"] - a > .1:
        tramos.append((a, i["dur"]))
    dur = sum(z - a for a, z in tramos)
    f = "".join(f"[0:v]trim={a:.3f}:{z:.3f},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={a:.3f}:{z:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={z - a - .03:.3f}:d=0.03[a{k}];" for k, (a, z) in enumerate(tramos))
    f += "".join(f"[v{k}][a{k}]" for k in range(len(tramos))) + f"concat=n={len(tramos)}:v=1:a=1[v][w];[w]afade=t=out:st={dur - .3:.3f}:d=0.3[a]"
    tmp = sal.with_name(sal.stem + "-c.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(sal), "-filter_complex", f, "-map", "[v]", "-map", "[a]", "-r", str(fps), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(tmp)], check=True)
    tmp.replace(sal)
    info.write_text(json.dumps({**i, "dur": dur}), encoding="utf-8")


def reloj(s):
    return f"{int(s) // 60}:{int(s) % 60:02d}"


def render_largo(data, ch, work, salida, log, fps=24, w=1920):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    lang = ch.get("language", "es")
    voz = data.get("voz") or [ch["voice"], ch.get("voice_rate", "+5%")]
    t, clips, caps, cr, ia = 0., [], [], [], False
    for k, p in enumerate(data["partes"]):
        c, seg = parte(p, k, voz, lang, work, log, fps, w)
        clips.append(c)
        caps.append((t, p.get("titulo", "")))
        t += seg
        if p.get("plan"):
            m = material(p["plan"], lang)
            cr += m["credits"]
            ia = ia or m["ia"]
    lista = work / "lista.txt"
    lista.write_text("".join(f"file '{c.resolve()}'\n" for c in clips))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", "-movflags", "+faststart", str(salida)], check=True)
    planes = [p["plan"] for p in data["partes"] if p.get("plan")]
    texto = creditos_cortos(planes, lang) if planes else ""
    ult = {"es": "Recreaciones hechas con IA", "en": "Recreations made with AI"}.get(lang)
    cr = [c for c in dict.fromkeys(cr) if c != ult] + ([ult] if ia else [])
    if texto:
        cr, texto = [], texto + (f"\n{ult}." if ia else "")
    return {"duration": t, "credits": cr, "ia": ia, "creditos_texto": texto, "capitulos": "\n".join(f"{reloj(a)} {n}" for a, n in caps)}


def miniatura(m, salida, lang="es"):
    """Miniatura 1280x720: hasta 3 fotos en franjas inclinadas y una frase enorme (o dos renglones). m = {"fotos": [[archivo, x, y, zoom]], "texto": [frase] o [arriba, abajo]}"""
    W, H = 1280, 720
    lona, n = Image.new("RGB", (W, H), "#0a0b10"), len(m["fotos"])
    paso, inc = W / n, 60
    for i, (f, x, y, z) in enumerate(m["fotos"]):
        im = Image.open(f"previews/material/{f}.jpg").convert("RGB")
        an = int(paso + 2 * inc)
        k = max(an / im.width, H / im.height) * z
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        a, b = [round(min(max(c * t - q / 2, 0), t - q)) for c, t, q in ((x, im.width, an), (y, im.height, H))]
        im = ImageEnhance.Contrast(im.crop((a, b, a + an, b + H))).enhance(1.18)
        x0 = round(i * paso - inc)
        ma = Image.new("L", (an, H), 0)
        izq, der = (0 if i == 0 else inc * 1.5), (an if i == n - 1 else an - inc * .5)
        ImageDraw.Draw(ma).polygon([(izq if i else 0, 0), (der if i < n - 1 else an, 0), (der - (inc if i < n - 1 else 0), H), (izq - (inc if i else 0), H)], fill=255)
        lona.paste(im, (x0, 0), ma)
        if i:
            ImageDraw.Draw(lona).line([(x0 + inc * 1.5, 0), (x0 + inc * .5, H)], fill="#ffcf5a", width=9)
    som = Image.new("L", (W, H), 0)
    ImageDraw.Draw(som).rectangle([0, H * .56, W, H], fill=225)
    lona.paste(Image.new("RGB", (W, H), "#07080c"), (0, 0), som.filter(ImageFilter.GaussianBlur(70)))
    d = ImageDraw.Draw(lona)
    if len(m["texto"]) == 1:  # una sola frase, enorme: 2-4 palabras que NO repitan el título (se lee chica en el celular)
        renglones = ((m["texto"][0], H * .815, 230, "#ffcf5a"),)
    else:
        renglones = ((m["texto"][0], H * .69, 104, "#ffffff"), (m["texto"][1], H * .865, 138, "#ffcf5a"))
    for s, y, tam, col in renglones:
        while ImageFont.truetype(ANTON, tam).getlength(s) > W * .94:
            tam -= 4
        d.text((W / 2, y), s, font=ImageFont.truetype(ANTON, tam), fill=col, anchor="mm", stroke_width=9, stroke_fill="#07080c")
    lona.save(salida, quality=93)
    return salida


if __name__ == "__main__":  # un solo capítulo: python -m yt.tres.largo guion.json 2  -> work/<id>/long/p2.mp4 (lo junta render_largo)
    import sys

    from ..config import WORK_DIR, load_channel
    d, i = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), int(sys.argv[2])
    c, wk = load_channel(d["channel"]), WORK_DIR / d["id"] / "long"
    wk.mkdir(parents=True, exist_ok=True)
    parte(d["partes"][i], i, d.get("voz") or [c["voice"], c.get("voice_rate", "+5%")], c.get("language", "es"), wk, lambda *a: print(*a, flush=True))

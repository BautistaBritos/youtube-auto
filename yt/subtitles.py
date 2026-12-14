"""Genera subtítulos .ass estilo 'karaoke': grupos de palabras con la palabra actual resaltada."""
from pathlib import Path


def _ts(t: float) -> str:
    t = max(t, 0)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def _ass_color(hex_color: str) -> str:
    h = hex_color.lstrip("#")
    r, g, b = h[0:2], h[2:4], h[4:6]
    return f"&H00{b}{g}{r}".upper()


def _esc(w: str) -> str:
    return w.replace("\\", "").replace("{", "(").replace("}", ")")


def build_ass(words, out: Path, size, vertical: bool, accent="#FFD400"):
    """words: [[ini, fin, palabra], ...] en tiempo global del video."""
    W, H = size
    if vertical:
        font, fsize, per, margin_v, align, outline = "Anton", 110, 3, int(H * 0.30), 2, 6
    else:
        font, fsize, per, margin_v, align, outline = "Archivo Black", 58, 6, 70, 2, 4
    acc = _ass_color(accent)
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},{fsize},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,{outline},2,{align},80,80,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    groups, cur = [], []
    for w in words:
        cur.append(w)
        ends_sentence = w[2][-1:] in ".?!;:"
        if len(cur) >= per or ends_sentence:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    for gi, g in enumerate(groups):
        g_end = groups[gi + 1][0][0] if gi + 1 < len(groups) else g[-1][1] + 0.4
        g_end = min(g_end, g[-1][1] + 0.8)
        for wi, w in enumerate(g):
            start = w[0]
            end = g[wi + 1][0] if wi + 1 < len(g) else g_end
            if end <= start:
                continue
            parts = []
            for k, x in enumerate(g):
                txt = _esc(x[2].upper() if vertical else x[2])
                parts.append(f"{{\\c{acc}}}{txt}{{\\c&H00FFFFFF&}}" if k == wi else txt)
            pop = "{\\fscx108\\fscy108}" if vertical else ""
            lines.append(f"Dialogue: 0,{_ts(start)},{_ts(end)},Cap,,0,0,0,,{pop}{' '.join(parts)}")
    out.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")

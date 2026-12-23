"""Genera subtítulos .ass estilo 'karaoke': grupos de palabras con la palabra actual resaltada."""
from pathlib import Path

from .numeros import digitos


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


def build_ass(words, out: Path, size, vertical: bool, accent="#FFD400", cards=(), flashes=(), ctas=(), margin_v=None,
              lang=None):
    """words: [[ini, fin, palabra], ...] en tiempo global del video.
    cards: [(t, texto)] títulos animados en pantalla. flashes: [t] destellos en cambios de bloque.
    lang: "es"/"en" -> los números dichos con letras se muestran en cifras ("dos mil diecisiete" -> 2017)."""
    if lang:
        words = digitos(words, lang)
    W, H = size
    mv_override = margin_v
    if vertical:
        font, fsize, per, margin_v, align, outline = "Anton", 124, 2, int(H * 0.30), 2, 6
    else:
        font, fsize, per, margin_v, align, outline = "Archivo Black", 58, 6, 70, 2, 4
    if mv_override is not None:
        margin_v = int(mv_override)
    acc = _ass_color(accent)
    hi = 114 if vertical else 108  # tamaño (%) de la palabra resaltada
    if vertical:  # etiqueta tipo "hook" con fondo de color
        card_size, card_fg, card_outline, card_bg, card_border, card_ol, card_mv = 112, "&H00000000", acc, acc, 3, 18, int(H * 0.13)
    else:
        card_size, card_fg, card_outline, card_bg, card_border, card_ol, card_mv = 110, "&H00FFFFFF", "&H00000000", "&H80000000", 1, 6, 80
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},{fsize},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,{outline},2,{align},80,80,{margin_v},1
Style: Card,Anton,{card_size},{card_fg},&H00FFFFFF,{card_outline},{card_bg},0,0,0,0,100,100,2,0,{card_border},{card_ol},0,8,90,90,{card_mv},1
Style: Sub,Anton,{96 if vertical else 64},&H00FFFFFF,&H00FFFFFF,&H001E14E6,&H001E14E6,0,0,0,0,100,100,2,0,3,{22 if vertical else 14},0,5,0,0,0,1
Style: Chip,Anton,{84 if vertical else 54},&H00141414,&H00FFFFFF,&H00FFFFFF,&H00FFFFFF,0,0,0,0,100,100,2,0,3,{16 if vertical else 10},0,5,0,0,0,1
Style: Flash,Arial,10,&H00FFFFFF,&H00FFFFFF,&H00FFFFFF,&H00FFFFFF,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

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
            def scale(pct):  # el grupo entra con un pequeño "pop"; la palabra actual queda un poco más grande
                if wi:
                    return f"\\fscx{pct}\\fscy{pct}"
                a, b = int(pct * 0.8), int(pct * 1.06)
                return f"\\fscx{a}\\fscy{a}\\t(0,110,\\fscx{b}\\fscy{b})\\t(110,190,\\fscx{pct}\\fscy{pct})"

            parts = []
            for k, x in enumerate(g):
                txt = _esc(x[2].upper() if vertical else x[2])
                if k == wi:  # palabra que se está diciendo: color de acento y más grande
                    parts.append(f"{{\\c{acc}{scale(hi)}}}{txt}{{\\c&H00FFFFFF&{scale(100)}}}")
                else:
                    parts.append(txt)
            pop = "{" + scale(100) + "}" if wi == 0 else ""
            lines.append(f"Dialogue: 0,{_ts(start)},{_ts(end)},Cap,,0,0,0,,{pop}{' '.join(parts)}")
    for t0, text in cards:
        dur = 3.6 if vertical else 3.2
        anim = "{\\fad(200,350)\\fscx70\\fscy70\\t(0,220,\\fscx104\\fscy104)\\t(220,320,\\fscx100\\fscy100)}"
        lines.append(f"Dialogue: 2,{_ts(t0)},{_ts(t0 + dur)},Card,,0,0,0,,{anim}{_esc(text.upper())}")
    for cta in ctas:  # botón rojo "SUSCRIBITE + LIKE" que entra con pop y late (+ chip opcional "Y COMENTÁ")
        t0, t1, text = cta[:3]
        sub = cta[3] if len(cta) > 3 else None
        # en vertical va arriba del centro (en el centro están las placas 'card:' y debajo los subtítulos)
        x, y = (W // 2, int(H * 0.25)) if vertical else (int(W * 0.80), int(H * 0.16))
        pulse = "".join(f"\\t({a},{a + 300},\\fscx108\\fscy108)\\t({a + 300},{a + 600},\\fscx100\\fscy100)"
                        for a in range(400, int((t1 - t0) * 1000) - 600, 600))
        anim = f"{{\\an5\\pos({x},{y})\\fad(120,200)\\fscx40\\fscy40\\t(0,180,\\fscx112\\fscy112)\\t(180,320,\\fscx100\\fscy100){pulse}}}"
        lines.append(f"Dialogue: 4,{_ts(t0)},{_ts(t1)},Sub,,0,0,0,,{anim}{_esc(text)}")
        if sub and t1 - t0 > 1.4:
            ts = t0 + 0.7
            y2 = y + (150 if vertical else 100)
            anim = (f"{{\\an5\\pos({x},{y2})\\fad(100,200)\\fscx30\\fscy30\\t(0,160,\\fscx110\\fscy110)"
                    f"\\t(160,280,\\fscx100\\fscy100)\\frz-4}}")
            lines.append(f"Dialogue: 4,{_ts(ts)},{_ts(t1)},Chip,,0,0,0,,{anim}{_esc(sub)}")
    for t0 in flashes:
        box = f"{{\\an7\\pos(0,0)\\1a&H70&\\fad(0,260)\\p1}}m 0 0 l {W} 0 {W} {H} 0 {H}{{\\p0}}"
        lines.append(f"Dialogue: 3,{_ts(t0)},{_ts(t0 + 0.28)},Flash,,0,0,0,,{box}")
    out.write_text(header + "\n".join(lines) + "\n", encoding="utf-8")

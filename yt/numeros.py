"""Números en cifras en los subtítulos.

Los guiones escriben los números con letras para que el TTS los lea bien ("dos mil diecisiete",
"seiscientos mil euros", "cuatro a cero"), pero en pantalla eso son 2-3 grupos de subtítulos
ilegibles ("DOS MIL" / "DIECISIETE"). Acá se juntan esas palabras en un solo token con cifras
("2017", "600.000", "4-0", "100%") que dura lo mismo que las palabras dichas: el dato se lee de un
vistazo, como en los Shorts virales. Sólo cambia lo que se ve; la voz sigue leyendo el texto original.

    digitos([[ini, fin, palabra], ...], "es") -> misma lista con los números agrupados
"""
from __future__ import annotations

import unicodedata

# categoría: u = 0-9, t = 10-29 (dos cifras completas), T = decenas 30-90, h = centenas (es),
# H = "hundred" (en, multiplica), k = mil / thousand, M = millón, B = billion (en)
_ES = {
    "cero": ("u", 0), "uno": ("u", 1), "un": ("u", 1), "una": ("u", 1), "dos": ("u", 2), "tres": ("u", 3),
    "cuatro": ("u", 4), "cinco": ("u", 5), "seis": ("u", 6), "siete": ("u", 7), "ocho": ("u", 8),
    "nueve": ("u", 9), "diez": ("t", 10), "once": ("t", 11), "doce": ("t", 12), "trece": ("t", 13),
    "catorce": ("t", 14), "quince": ("t", 15), "dieciseis": ("t", 16), "diecisiete": ("t", 17),
    "dieciocho": ("t", 18), "diecinueve": ("t", 19), "veinte": ("t", 20), "veintiuno": ("t", 21),
    "veintiun": ("t", 21), "veintiuna": ("t", 21), "veintidos": ("t", 22), "veintitres": ("t", 23),
    "veinticuatro": ("t", 24), "veinticinco": ("t", 25), "veintiseis": ("t", 26), "veintisiete": ("t", 27),
    "veintiocho": ("t", 28), "veintinueve": ("t", 29), "treinta": ("T", 30), "cuarenta": ("T", 40),
    "cincuenta": ("T", 50), "sesenta": ("T", 60), "setenta": ("T", 70), "ochenta": ("T", 80),
    "noventa": ("T", 90), "cien": ("h", 100), "ciento": ("h", 100), "mil": ("k", 1000),
    "millon": ("M", 10 ** 6), "millones": ("M", 10 ** 6),
}
for _n, _v in (("doscient", 200), ("trescient", 300), ("cuatrocient", 400), ("quinient", 500),
               ("seiscient", 600), ("setecient", 700), ("ochocient", 800), ("novecient", 900)):
    _ES[_n + "os"] = _ES[_n + "as"] = ("h", _v)

_EN = {
    "zero": ("u", 0), "one": ("u", 1), "two": ("u", 2), "three": ("u", 3), "four": ("u", 4), "five": ("u", 5),
    "six": ("u", 6), "seven": ("u", 7), "eight": ("u", 8), "nine": ("u", 9), "ten": ("t", 10),
    "eleven": ("t", 11), "twelve": ("t", 12), "thirteen": ("t", 13), "fourteen": ("t", 14),
    "fifteen": ("t", 15), "sixteen": ("t", 16), "seventeen": ("t", 17), "eighteen": ("t", 18),
    "nineteen": ("t", 19), "twenty": ("T", 20), "thirty": ("T", 30), "forty": ("T", 40), "fifty": ("T", 50),
    "sixty": ("T", 60), "seventy": ("T", 70), "eighty": ("T", 80), "ninety": ("T", 90),
    "hundred": ("H", 100), "thousand": ("k", 1000), "million": ("M", 10 ** 6), "millions": ("M", 10 ** 6),
    "billion": ("B", 10 ** 9),
}
_TABLES = {"es": _ES, "en": _EN}
_AND = {"es": "y", "en": "and"}
_TO = {"es": "a", "en": "to"}
_POINT = {"es": "coma", "en": "point"}
_SEP = {"es": ".", "en": ","}
_DEC = {"es": ",", "en": "."}
_ONES = {"un", "uno", "una", "one", "cero", "zero"}  # solos son artículos o frases ("bajo cero"): quedan en letras
# "Ronda uno", "Round one", "capítulo uno": ahí "uno" sí es un número (queda igual que "Ronda 2")
_LABEL = {"ronda", "round", "numero", "number", "capitulo", "chapter", "episodio", "episode", "parte", "part",
          "teoria", "theory", "mito", "myth", "dato", "fact", "temporada", "season", "nivel", "level", "paso", "step",
          "puesto", "top", "epoca", "era", "pregunta", "question", "regla", "rule", "opcion", "option"}
_LEAD = "¿¡«\"'“‘(["
_TRAIL = ".,;:!?…»\"'”’)]"


def _norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    return "".join(c for c in w if unicodedata.category(c) != "Mn")


def _split(tok):
    """'¿veintidós?' -> ('¿', 'veintidós', '?')"""
    i, j = 0, len(tok)
    while i < j and tok[i] in _LEAD:
        i += 1
    while j > i and tok[j - 1] in _TRAIL:
        j -= 1
    return tok[:i], tok[i:j], tok[j:]


def _cat(core, lang):
    """Categoría y valor de una palabra-número (o None). En inglés acepta 'forty-five'."""
    tab = _TABLES[lang]
    n = _norm(core)
    if n in tab:
        return [tab[n]]
    if lang == "en" and "-" in n:
        parts = [tab.get(p) for p in n.split("-")]
        if len(parts) == 2 and all(parts) and parts[0][0] == "T" and parts[1][0] == "u" and parts[1][1]:
            return parts
    return None


def _fmt(n, lang):
    s = str(n)
    if n < 10000:  # años y cifras de 4 dígitos sin separador (2017, 1945, 5000)
        return s
    out = ""
    while len(s) > 3:
        out = _SEP[lang] + s[-3:] + out
        s = s[:-3]
    return s + out


class _Acc:
    """Acumulador de un número dicho con palabras (gramática simple, corta en cuanto algo no encaja)."""

    def __init__(self):
        self.total, self.cur, self.last, self.n = 0, 0, None, 0
        self.mult_word = None  # "millones" si el número termina en millón(es): se muestra "3 MILLONES"
        self.only_one = True

    def feed(self, cat, v, word):
        c, t = self.cur, self.total
        if cat == "u":
            if not (c % 100 == 0 or (self.last == "T" and c % 10 == 0)) or self.last in ("u", "t"):
                return False
            self.cur += v
        elif cat in ("t", "T"):
            if c % 100 or self.last in ("u", "t", "T"):
                return False
            self.cur += v
        elif cat == "h":
            if c:
                return False
            self.cur += v
        elif cat == "H":
            if not 0 < c < 100 or self.last == "H":
                return False
            self.cur *= 100
        elif cat == "k":
            if t % 10 ** 6 or self.last == "k":
                return False
            self.total += (c or 1) * 1000
            self.cur = 0
        elif cat in ("M", "B"):
            if t >= v or self.last in ("M", "B"):
                return False
            pre = (t + c) or 1
            self.total = pre * v
            self.cur = 0
            self.mult_word = (word, pre)
        if self.mult_word and cat not in ("M", "B"):
            self.mult_word = None
        if _norm(word) not in _ONES:
            self.only_one = False
        self.last, self.n = cat, self.n + 1
        return True

    @property
    def value(self):
        return self.total + self.cur

    def text(self, lang):
        if self.mult_word:
            word, pre = self.mult_word
            return f"{_fmt(pre, lang)} {word}"
        return _fmt(self.value, lang)


def _parse(toks, i, lang):
    """Intenta leer un número desde toks[i]. Devuelve (acumulador, índice siguiente) o None."""
    acc = _Acc()
    j = i
    while j < len(toks):
        lead, core, trail = toks[j]
        if j > i and lead:
            break
        cats = _cat(core, lang)
        n = _norm(core)
        if cats is None:
            nxt = _cat(toks[j + 1][1], lang) if j + 1 < len(toks) else None
            if acc.n and not toks[j - 1][2] and not trail and nxt and not toks[j + 1][0]:
                # "treinta y cinco", "two hundred and fifty"
                if n == _AND[lang] and ((lang == "es" and acc.last == "T" and nxt[0][0] == "u")
                                        or (lang == "en" and acc.last in ("H", "k") and nxt[0][0] in "utT")):
                    j += 1
                    continue
            # "a hundred years", "a thousand", "a million"
            if lang == "en" and not acc.n and n == "a" and not trail and nxt and nxt[0][0] in "HkMB" \
                    and not toks[j + 1][0]:
                acc.cur, acc.n, acc.last = 1, 1, "u"
                acc.only_one = False
                j += 1
                continue
            break
        ok = True
        for cat, v in cats:
            if not acc.feed(cat, v, core):
                ok = False
                break
        if not ok:
            break
        j += 1
        if trail:
            break
    if not acc.n:
        return None
    # un "y"/"and" colgando al final no forma parte del número
    while j > i and _cat(toks[j - 1][1], lang) is None and not (lang == "en" and _norm(toks[j - 1][1]) == "a"):
        j -= 1
    return acc, j


def digitos(words, lang):
    """Junta los números dichos con palabras en un solo token con cifras (ver docstring del módulo).
    Nunca rompe un render: ante cualquier error devuelve las palabras tal cual."""
    if lang not in _TABLES or not words:
        return words
    try:
        return _digitos(words, lang)
    except Exception:  # noqa: BLE001
        return words


def _digitos(words, lang):
    toks = [_split(str(w[2])) for w in words]
    out, i = [], 0
    while i < len(words):
        p = _parse(toks, i, lang)
        if not p or (p[0].only_one and p[0].n == 1 and not _score_after(toks, p[1], lang)
                     and not (i and not toks[i - 1][2] and _norm(toks[i - 1][1]) in _LABEL
                              and _norm(toks[i][1]) not in ("un", "una"))):
            out.append(list(words[i]))
            i += 1
            continue
        acc, j = p
        txt = acc.text(lang)
        end = j
        trail = toks[j - 1][2]
        if not trail and j < len(toks):
            n1 = _norm(toks[j][1])
            # "cien por ciento" / "fifty percent" -> 100% / 50%
            if lang == "es" and n1 == "por" and not toks[j][2] and j + 1 < len(toks) \
                    and _norm(toks[j + 1][1]) == "ciento" and not acc.mult_word:
                txt, end, trail = txt + "%", j + 2, toks[j + 1][2]
            elif lang == "en" and n1 in ("percent", "per") and not acc.mult_word:
                if n1 == "per" and j + 1 < len(toks) and _norm(toks[j + 1][1]) == "cent":
                    txt, end, trail = txt + "%", j + 2, toks[j + 1][2]
                elif n1 == "percent":
                    txt, end, trail = txt + "%", j + 1, toks[j][2]
            # "cuatro a cero" / "seven to one" -> 4-0 / 7-1 (marcadores)
            elif n1 == _TO[lang] and not toks[j][2] and not acc.mult_word and acc.value <= 20:
                q = _parse(toks, j + 1, lang) if j + 1 < len(toks) and not toks[j + 1][0] else None
                if q and q[0].value <= 20 and not q[0].mult_word and not (
                        _norm(toks[i][1]) == "una" and _norm(toks[j + 1][1]) == "una"):
                    txt, end, trail = f"{acc.value}-{q[0].value}", q[1], toks[q[1] - 1][2]
            # "dos coma cinco" / "two point five" -> 2,5 / 2.5
            elif n1 == _POINT[lang] and not toks[j][2] and not acc.mult_word and j + 1 < len(toks):
                digs, k = "", j + 1
                while k < len(toks) and not toks[k][0]:
                    c = _cat(toks[k][1], lang)
                    if not c or len(c) > 1 or c[0][0] != "u":
                        break
                    digs += str(c[0][1])
                    k += 1
                    if toks[k - 1][2]:
                        break
                if digs:
                    txt, end, trail = f"{_fmt(acc.value, lang)}{_DEC[lang]}{digs}", k, toks[k - 1][2]
                    # "dos coma cinco millones" -> "2,5 millones"
                    if not trail and k < len(toks):
                        c = _cat(toks[k][1], lang)
                        if c and c[0][0] in "MB" and not toks[k][0]:
                            txt, end, trail = f"{txt} {toks[k][1]}", k + 1, toks[k][2]
        # años en inglés dichos de a pares: "nineteen forty-five" -> 1945
        if lang == "en" and txt.isdigit() and 10 <= int(txt) <= 20 and acc.n == 1 and end < len(toks) \
                and not toks[end - 1][2] and not toks[end][0]:
            q = _parse(toks, end, lang)
            if q and 10 <= q[0].value <= 99 and not q[0].mult_word and q[0].last in ("t", "T", "u") \
                    and q[0].n <= 2:
                txt, end, trail = str(int(txt) * 100 + q[0].value), q[1], toks[q[1] - 1][2]
        if trail and not txt.endswith(trail):
            txt += trail
        out.append([words[i][0], words[end - 1][1], toks[i][0] + txt])
        i = end
    return out


def _score_after(toks, j, lang):
    """¿Sigue un 'a'/'to' + número (marcador)? Así 'uno a cero' se convierte aunque 'uno' solo no."""
    if j + 1 >= len(toks) or toks[j - 1][2] or _norm(toks[j][1]) != _TO[lang] or toks[j][2]:
        return False
    q = _parse(toks, j + 1, lang)
    return bool(q) and q[0].value <= 20 and _norm(toks[j - 1][1]) != "una"


def digitos_texto(text, lang):
    """Atajo para probar: digitos_texto("dos mil diecisiete", "es") -> "2017"."""
    toks = text.split()
    return " ".join(w[2] for w in digitos([[k, k + 1, t] for k, t in enumerate(toks)], lang))


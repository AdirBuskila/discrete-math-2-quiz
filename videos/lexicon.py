# -*- coding: utf-8 -*-
"""Pronunciation lexicon for the בדידה 2 videos (counting, derangements, inclusion-exclusion, function counting,
recurrences, graphs): the shared machinery (tools/video/lexicon_base.py) plus the subject's own terms.
TeX is spoken token by token (TEX_TOKENS, longest first); a span with any token outside the table is refused, and the
script must give P(..., say=...) — the usual case for real formulas (binomials, sums, P(n,k), recurrences).
Per-course additions go in videos/lex_<course>.py (WORDS, HOMOPHONES, TEX_TOKENS), merged below.
Latin letters in say= text are misread by the voice: write them in Hebrew letters (אֶן, קֵיי, אֵיי, דִּי).
"""
import re
from lexicon_base import *          # noqa: F401,F403
from lexicon_base import WORDS, SYMBOL, base_tex_say

# acronyms and Latin names that appear in subtitles (bank wording): spoken in full / in Hebrew letters
WORDS.update({
    "חח״ע": "חד חד ערכית",
    "Havel-Hakimi": "האבל חקימי",
    "Dirac": "דיראק",
    "Euler": "אוילר",
    "EULER": "אוילר",
    "Hamilton": "המילטון",
})

# meaning-flipping mishearings to flag in the STT report: {what the recognizer wrote: what was said}
HOMOPHONES = {"שלא": "שלו", "הקלה": "הכלה", "לו": "לא"}

TEX_TOKENS = {
    r"\infty": "אינסוף", r"\to": "ל", r"\rightarrow": "ל", r"\Rightarrow": "גורר", r"\iff": "אם ורק אם",
    r"\in": "שייך ל", r"\notin": "לא שייך ל", r"\ne": "שונה מ", r"\neq": "שונה מ",
    r"=": "שווה", r"<": "קטן מ", r">": "גדול מ", r"\le": "קטן או שווה ל", r"\leq": "קטן או שווה ל",
    r"\ge": "גדול או שווה ל", r"\geq": "גדול או שווה ל", r"\cdot": "כפול", r"\times": "כפול", r"+": "ועוד", r"-": "פחות",
    r",": ",", r"^2": "בריבוע", r"^3": "בשלישית", r"!": "עצרת", r"\cdots": "וכן הלאה", r"\dots": "וכן הלאה",
    r"\ldots": "וכן הלאה", r"\{": "הקבוצה", r"\}": "", r"\emptyset": "הקבוצה הריקה",
    "x": "אִקְס", "y": "וַואי", "z": "זֶד", "n": "אֶן", "m": "אֶם", "k": "קֵיי", "r": "אָר", "s": "אֶס", "t": "טִי",
    "u": "יוּ", "v": "וִי", "w": "דַּאבֶּל יוּ",
    "a": "אֵיי", "b": "בִּי", "c": "סִי", "d": "דִּי", "e": "אִי", "f": "אֶף", "g": "גִ'י", "p": "פִּי", "q": "קְיוּ",
    "A": "אֵיי", "B": "בִּי", "C": "סִי", "D": "דִּי", "G": "גִ'י", "T": "טִי", "V": "וִי", "E": "אִי", "K": "קֵיי",
    "P": "פִּי",
    r"D_n": "דִּי אֶן", r"a_n": "אֵיי אֶן", r"a_{n-1}": "אֵיי אֶן פחות אחת", r"a_{n-2}": "אֵיי אֶן פחות שתיים",
    r"K_n": "קֵיי אֶן", r"C_n": "סִי אֶן", r"P_n": "פִּי אֶן", r"\deg": "הדרגה",
}
import importlib, pathlib
for _f in sorted(pathlib.Path(__file__).parent.glob("lex_*.py")):   # per-course additions: lex_perm_ie.py, …
    _m = importlib.import_module(_f.stem)
    WORDS.update(getattr(_m, "WORDS", {}))
    HOMOPHONES.update(getattr(_m, "HOMOPHONES", {}))
    TEX_TOKENS.update(getattr(_m, "TEX_TOKENS", {}))
for d, s in DIGIT.items():                       # noqa: F405
    TEX_TOKENS[d] = s
_TOK = sorted(TEX_TOKENS, key=len, reverse=True)


def _spell(t):
    """speak a TeX span token by token; None if a token is unknown"""
    t = t.replace(r"\,", " ").replace(r"\ ", " ").replace(r"\mathrm", "").replace(r"\text", "")
    out, i = [], 0
    t = re.sub(r"\\overline\{([^{}]+)\}", r"⟨overline⟩{\1}", t)
    while i < len(t):
        c = t[i]
        if c in " {}":
            i += 1
            continue
        if t.startswith("⟨overline⟩", i):
            out.append("המשלים של")
            i += len("⟨overline⟩")
            continue
        m = re.match(r"\^\{?([0-9]+|[a-z])\}?", t[i:])
        if m and m.group(1) not in ("2", "3"):  # 3^5, n^k: "בחזקת"; ^2 / ^3 stay "בריבוע" / "בשלישית"
            e = m.group(1)
            out.append("בחזקת " + (" ".join(DIGIT[d] for d in e) if len(e) == 1 and e.isdigit()   # noqa: F405
                                   else e if e.isdigit() else TEX_TOKENS[e]))
            i += m.end()
            continue
        hit = next((k for k in _TOK if len(k) > 1 and t.startswith(k, i)), None)
        if hit is None:
            m = re.match(r"_\{?(\d+)\}?", t[i:])
            if m:                                # x_1, a_0: the index as a number word
                out.append(" ".join(DIGIT[d] for d in m.group(1)))   # noqa: F405
                i += m.end()
                continue
            if c == "(" and out:                 # f(x), P(5,3): "של"
                out.append("של")
                i += 1
                continue
            if c == ")":
                i += 1
                continue
            m = re.match(r"\d+(?:\.\d+)?", t[i:])
            if m and len(m.group(0)) > 1:        # 120, 3024: as a number (the voice reads numerals well)
                out.append(m.group(0))
                i += m.end()
                continue
            hit = next((k for k in _TOK if t.startswith(k, i)), None)
        if hit is None:
            return None
        out.append(TEX_TOKENS[hit])
        i += len(hit)
    s = " ".join(x for x in out if x).replace(" ,", ",")
    s = re.sub(r"(^|\s)([לבמ])\s+", r"\1\2", s)      # "שייך ל" + "אֵיי": one word, not the letter's name
    return re.sub(r"\s+", " ", s).strip() or None


def tex_say(tex):
    t = tex.strip()
    return _spell(t)

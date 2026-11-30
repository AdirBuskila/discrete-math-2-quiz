# -*- coding: utf-8 -*-
"""F02 · פונקציות עולות ממש ויורדות ממש — video script (build: tools/video/vid.py F02).

Source: courses/func_count/C02.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}), since the
only bank item of this topic (20B-A-Q4b) is a quiz id: Ω = {f:{1,2,3}→{1,…,8}}, (1) the strictly increasing ones
(C(8,3) = 56), (2) the injective ones that are neither strictly increasing nor strictly decreasing (336 − 2·56 = 224).
Avoided on purpose: every quiz case of the func_count course (C02: increasing 3→6, decreasing 4→8, injective not
increasing 4→6, increasing 5→4, increasing 4→9 with f(1)=1, 20B-A-Q4b 4→6; the other levels' cases) and the
lesson's own example (increasing 3→5 with {2,4,5}). A decreasing 3→6 example was dropped: its count is C02-Q1's.
Worked examples: strictly increasing {1,2}→{1,…,5} listed (10 = C(5,2), against 20 injective); strictly decreasing
{1,2,3}→{1,…,7} (C(7,3) = 35) from the subset {2,5,6}; P(7,3) = 3!·C(7,3). Everything brute-forced.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide
import stage as st
import w_perm_ie as pm
import w_func_count as w


def funcs(m, n):
    return list(it.product(range(1, n + 1), repeat=m))


def inj(f):
    return len(set(f)) == len(f)


def inc(f):
    return all(a < b for a, b in zip(f, f[1:]))


def dec(f):
    return all(a > b for a, b in zip(f, f[1:]))


# ---------------------------------------------------------------- numbers (verified)
INC25 = [f for f in funcs(2, 5) if inc(f)]
assert len(INC25) == math.comb(5, 2) == 10
assert sum(1 for f in funcs(2, 5) if inj(f)) == math.perm(5, 2) == 20
assert sorted(frozenset(f) for f in INC25) == sorted(frozenset(s) for s in it.combinations(range(1, 6), 2))

DEC37 = [f for f in funcs(3, 7) if dec(f)]
assert len(DEC37) == math.comb(7, 3) == 35
assert [f for f in DEC37 if set(f) == {2, 5, 6}] == [(6, 5, 2)]
assert sum(1 for f in funcs(3, 7) if inj(f)) == math.perm(7, 3) == 210 == math.factorial(3) * 35
assert all(inj(f) for f in DEC37)
assert sum(1 for f in funcs(4, 3) if inc(f)) == 0 == math.comb(3, 4)       # m > n

# exam (original): f:{1,2,3} -> {1..8}
E = funcs(3, 8)
E_INC = sum(1 for f in E if inc(f))
E_DEC = sum(1 for f in E if dec(f))
E_INJ = sum(1 for f in E if inj(f))
assert E_INC == E_DEC == math.comb(8, 3) == 56
assert E_INJ == math.perm(8, 3) == 336
assert not any(inc(f) and dec(f) for f in E)                              # disjoint for m >= 2
E_ANS = sum(1 for f in E if inj(f) and not inc(f) and not dec(f))
assert E_ANS == 336 - 56 - 56 == 224
assert 336 - 56 == 280                                                   # the trap: forgetting the decreasing ones

# ---------------------------------------------------------------- figures
LIST = w.chips("ls", [f"({a},{b})" for a, b in INC25], 2)
ARR = w.arrows("ar", [1, 2], [1, 2, 3, 4, 5], {"f": {1: 2, 2: 4}, "g": {1: 4, 2: 2}}, scale=0.85)
assert inc((2, 4)) and not inc((4, 2))
ARR2 = w.arrows("ad", [1, 2, 3], [1, 2, 3, 4, 5, 6, 7], {"d": {1: 6, 2: 5, 3: 2}}, scale=0.85)
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>תהי $\\Omega$ קבוצת הפונקציות '
        '$f:\\{1,2,3\\}\\to\\{1,\\dots,8\\}$.<br>(1) כמה פונקציות ב-$\\Omega$ עולות ממש?<br>'
        '(2) כמה פונקציות ב-$\\Omega$ הן חח״ע, אבל לא עולות ממש ולא יורדות ממש?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור פונקציות עולות ממש, ויורדות ממש."),
    P("נראה שפונקציה כזאת נקבעת לגמרי על ידי קבוצת הערכים שלה."),
    P("ובסוף נפתור שאלה בסגנון המבחן.", hold=0.4),
], stage='<div class="kicker">F02 · ספירת פונקציות</div><h1>פונקציות עולות ממש ויורדות ממש</h1>'
         '<p>מסדרות לתתי-קבוצות: כל קבוצת ערכים נותנת פונקציה עולה אחת בדיוק.</p>', layout="title")

idea = Scene("idea", "עולה ממש", [
    P("פונקציה **עולה ממש** אם הערכים שלה גדלים: הערך של אחת קטן מהערך של שתיים, וכן הלאה.",
      do=show("i-c1")),
    P("נסתכל על פונקציות מאחת, שתיים אל אחת עד חמש."),
    P("הפונקציה ששולחת את אחת לשתיים ואת שתיים לארבע, עולה ממש.", do=show(*w.arrow_ids("ar", "f", 2))),
    P("והפונקציה שמחליפה ביניהם, אחת לארבע ושתיים לשתיים, משתמשת באותם ערכים. אבל היא יורדת.",
      do=hide(*w.arrow_ids("ar", "f", 2)) + show(*w.arrow_ids("ar", "g", 2))),
    P("כלומר מכל קבוצה של שני ערכים יש שני סידורים, ורק אחד מהם עולה: הקטן קודם.",
      do=hide(*w.arrow_ids("ar", "g", 2)), hold=0.3),
    P("הנה כל הפונקציות העולות ממש, כזוגות של הערך של אחת והערך של שתיים.",
      do=show(*[f"ls-{i}" for i in range(10)])),
    P("יש עשר, בדיוק כמו מספר תתי הקבוצות בגודל שתיים של אחת עד חמש.", do=show("i-c2")),
    P("וזה לא מקרה: בוחרים אילו ערכים יופיעו, והסדר נקבע מעצמו, מהקטן לגדול.", do=show("i-r1")),
    P("לכן מספר הפונקציות העולות ממש הוא $\\binom nm$: בוחרים $m$ ערכים מתוך $n$.",
      say="לכן מספר הפונקציות העולות ממש הוא אֶן מעל אֶם: בוחרים אֶם ערכים מתוך אֶן."),
    P("ולשם השוואה: יש עשרים פונקציות חד חד ערכיות כאלה. רק חצי מהן עולות.", hold=0.4),
], stage=f'<div class="fc-row">{ARR}{LIST}</div>',
   panel=st.card("i-c1", "plain", "עולה ממש: $f(1)<f(2)<\\dots<f(m)$")
         + st.card("i-c2", "plain", "$\\binom52=10$ עולות, מתוך $P(5,2)=20$ חח״ע")
         + st.card("i-r1", "rule", "🔑 עולה ממש ⟷ תת-קבוצה של הטווח בגודל $m$:<br>$\\binom nm$"))

ex1 = Scene("ex1", "יורדת ממש", [
    P("ומה עם פונקציות **יורדות ממש**? בדיוק אותו רעיון, רק בסדר הפוך.", do=show("d-c1")),
    P("נספור יורדות ממש מאחת, שתיים, שלוש, אל אחת עד שבע."),
    P("נבחר, למשל, את הערכים שתיים, חמש ושש.", do=show("ad-hc-1", "ad-hc-4", "ad-hc-5")),
    P("יש רק דרך אחת לסדר אותם בירידה: אחת הולכת לשש, שתיים לחמש, ושלוש לשתיים.",
      do=show(*w.arrow_ids("ad", "d", 3))),
    P("אז שוב, כל בחירה של שלושה ערכים נותנת פונקציה יורדת אחת בדיוק.", do=show("d-r1")),
    P("ויש $\\binom73=35$ פונקציות יורדות ממש.",
      say="ויש שבע מעל שלוש, כלומר שלושים וחמש פונקציות יורדות ממש.", do=show("d-c2"), hold=0.3),
    P("כמה חד חד ערכיות יש? שבע כפול שש כפול חמש, מאתיים ועשר."),
    P("וכל בחירה של שלושה ערכים מופיעה שם בשלוש עצרת סדרים, שש. מאתיים ועשר חלקי שש זה בדיוק שלושים וחמש.",
      do=show("d-c3")),
    P("כלומר, מתוך החד חד ערכיות, רק חלק אחד מתוך $m!$ עולות ממש, ורק חלק אחד מתוך $m!$ יורדות ממש.",
      say="כלומר, מתוך החד חד ערכיות, רק חלק אחד מתוך אֶם עצרת עולות ממש, ורק חלק אחד מתוך אֶם עצרת יורדות ממש."),
    P("ועוד דבר: עולה ממש היא תמיד חד חד ערכית. לכן אם בתחום יותר איברים מבטווח, אין אף אחת.",
      do=show("d-t1"), hold=0.4),
], stage=ARR2,
   panel=st.card("d-c1", "plain", "יורדת ממש: $f(1)>f(2)>\\dots>f(m)$")
         + st.card("d-r1", "rule", "🔑 גם יורדות ממש: $\\binom nm$")
         + st.card("d-c2", "plain", "$\\binom73=35$")
         + st.card("d-c3", "plain", "$P(7,3)=3!\\cdot\\binom73$<br>$210=6\\cdot35$")
         + st.card("d-t1", "trap", "⚠️ $m>n$: אין עולות ממש ואין יורדות ממש"))

exam = Scene("exam", "בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון המבחן. אומגה היא קבוצת הפונקציות מאחת, שתיים, שלוש אל אחת עד שמונה."),
    P("בסעיף הראשון: כמה מהן עולות ממש?"),
    P("בוחרים שלושה ערכים מתוך שמונה, והסדר נקבע מעצמו.", do=show("x-c1")),
    P("לכן יש $\\binom83=56$ פונקציות עולות ממש.",
      say="לכן יש שמונה מעל שלוש, כלומר חמישים ושש פונקציות עולות ממש.", hold=0.3),
    P("בסעיף השני: כמה פונקציות הן חד חד ערכיות, אבל לא עולות ממש ולא יורדות ממש?"),
    P("נתחיל מכל החד חד ערכיות: שמונה כפול שבע כפול שש, שלוש מאות שלושים ושש.", do=show("x-c2")),
    P("מהן מורידים את העולות ממש: חמישים ושש."),
    P("ומורידים גם את היורדות ממש: עוד חמישים ושש, מאותה סיבה בדיוק."),
    P("האם הורדנו פונקציה פעמיים? לא. פונקציה לא יכולה לעלות ממש ולרדת ממש באותו זמן.", do=show("x-c3")),
    P("לכן התשובה: שלוש מאות שלושים ושש פחות פעמיים חמישים ושש, כלומר מאתיים עשרים וארבע.",
      do=show("x-c4"), hold=0.4),
    P("המלכודת: להוריד רק את העולות ממש, ולקבל מאתיים שמונים. אלה כוללות עדיין את היורדות.",
      do=show("x-t1"), hold=0.6),
], stage=STEM + st.card("x-t1", "trap", "⚠️ $336-56=280$ שוכח את היורדות ממש"),
   panel=st.card("x-c1", "plain", "(1) $\\binom83=56$")
         + st.card("x-c2", "plain", "(2) חח״ע: $P(8,3)=336$")
         + st.card("x-c3", "plain", "עולה ממש וגם יורדת ממש: אין")
         + st.card("x-c4", "plain", "$336-56-56=224$"),
   layout="split")

ROWS = [("עולות ממש", "$\\binom nm$"),
        ("יורדות ממש", "$\\binom nm$"),
        ("חח״ע", "$P(n,m)=m!\\binom nm$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה עולה ממש נקבעת לגמרי על ידי קבוצת הערכים שלה.", do=show("t-r0")),
    P("לכן סופרים תתי קבוצות של הטווח, ולא סדרות. ואותו דבר ליורדות ממש.", do=show("t-r1")),
    P("מכל קבוצת ערכים יש $m!$ סדרים חד חד ערכיים, ורק אחד מהם עולה.", do=show("t-r2"),
      say="מכל קבוצת ערכים יש אֶם עצרת סדרים חד חד ערכיים, ורק אחד מהם עולה."),
    P("וכשהתחום גדול מהטווח, אין אף אחת. נתראה ברמה הבאה.", do=show("r-1"), hold=0.6),
], stage=pm.table("t", ROWS, ["מה סופרים", "כמה"]),
   panel=st.card("r-1", "trap", "⚠️ עולה ממש היא חח״ע: $m>n$ נותן $0$"))

VIDEO = Video("F02", "func_count", "פונקציות עולות ממש ויורדות ממש", [title, idea, ex1, exam, recap], bank={})

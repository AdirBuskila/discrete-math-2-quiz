# -*- coding: utf-8 -*-
"""F01 · כמה פונקציות יש? כל הפונקציות, חח"ע והפיכות — video script (build: tools/video/vid.py F01).

Source: courses/func_count/C01.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}): every
function-counting bank item of this level is a quiz id (23B-B-Q3b) or a twin of one, so the exam part is
Ω = {f:{1,2,3}→{1,…,7}}: |Ω|, the injective ones and the non-injective ones (343, 210, 133).
Avoided on purpose: every quiz case of the func_count course (C01: 4→3 all, injective 4→7, injective 5→4,
bijections of 5, non-injective 4→6, 23B-B-Q3b non-injective 3→6; C02..C08 cases) and the lesson's own example
(injective 3→5 = 60).
Worked examples: all functions {1,2}→{1,2,3} drawn as arrows (9, against the swapped 2^3 = 8); injective
{1,2,3}→{1,2,3,4} (24) and {1,2,3}→{1,2} (none); bijections of {1,2,3,4} (4! = 24); non-injective {1,2,3}→{1,2,3,4}
(64 − 24 = 40). Every count is brute-forced with itertools and compared with the formula.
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


# ---------------------------------------------------------------- numbers (verified)
ALL = funcs(2, 3)
assert len(ALL) == 3 ** 2 == 9 and 2 ** 3 == 8
INJ = [f for f in funcs(3, 4) if inj(f)]
assert len(INJ) == 4 * 3 * 2 == math.perm(4, 3) == 24
assert sum(1 for f in funcs(3, 2) if inj(f)) == 0
BIJ = [f for f in funcs(4, 4) if inj(f)]
assert len(BIJ) == math.factorial(4) == 24
assert all(set(f) == {1, 2, 3, 4} for f in BIJ)                       # injective 4 -> 4 is onto
NOTINJ = [f for f in funcs(3, 4) if not inj(f)]
assert len(NOTINJ) == 4 ** 3 - 24 == 40

# exam (original): f:{1,2,3} -> {1..7}
E_ALL = funcs(3, 7)
E_INJ = sum(1 for f in E_ALL if inj(f))
assert len(E_ALL) == 7 ** 3 == 343
assert E_INJ == math.perm(7, 3) == 7 * 6 * 5 == 210
assert len(E_ALL) - E_INJ == 133 == sum(1 for f in E_ALL if not inj(f))
assert 3 ** 7 == 2187                                                  # the swapped trap

# ---------------------------------------------------------------- figures
# three of the nine functions {1,2} -> {1,2,3}
MAPS = {"f": {1: 1, 2: 3}, "g": {1: 2, 2: 2}, "h": {1: 3, 2: 1}}
for m in MAPS.values():
    assert tuple(m[x] for x in (1, 2)) in ALL
ARR = w.arrows("ar", [1, 2], [1, 2, 3], MAPS)
NINE = w.chips("nn", [f"({a},{b})" for a, b in ALL], 3, size="sm")
SLOT9 = pm.slots("s9", ["3", "3"], labels=["$f(1)$", "$f(2)$"], result="$3\\cdot3=3^2=9$")

INJ_MAP = {"q": {1: 2, 2: 4, 3: 1}}
assert inj(tuple(INJ_MAP["q"][x] for x in (1, 2, 3)))
ARR2 = w.arrows("ai", [1, 2, 3], [1, 2, 3, 4], INJ_MAP)
SLOT24 = pm.slots("s4", ["4", "3", "2"], labels=["$f(1)$", "$f(2)$", "$f(3)$"], result="$4\\cdot3\\cdot2=24$")

SLOTB = pm.slots("sb", list("4321"), labels=["$f(1)$", "$f(2)$", "$f(3)$", "$f(4)$"], result="$4!=24$")
SLOTA = pm.slots("sa", list("444"), labels=["$f(1)$", "$f(2)$", "$f(3)$"], result="$4^3=64$")

E_SLOT = pm.slots("xe", list("765"), labels=["$f(1)$", "$f(2)$", "$f(3)$"], result="$7\\cdot6\\cdot5=210$")
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>תהי $\\Omega$ קבוצת הפונקציות '
        '$f:\\{1,2,3\\}\\to\\{1,\\dots,7\\}$. חשבו את $|\\Omega|$, וכמה פונקציות ב-$\\Omega$ <b>אינן</b> חח״ע.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור פונקציות בין שתי קבוצות סופיות."),
    P("נספור את כל הפונקציות, את החד חד ערכיות ואת ההפיכות."),
    P("ובסוף נפתור שאלה בסגנון המבחן.", hold=0.4),
], stage='<div class="kicker">F01 · ספירת פונקציות</div><h1>כמה פונקציות יש?</h1>'
         '<p>כל הפונקציות, הפונקציות החד-חד-ערכיות וההפיכות, והמשלים שלהן.</p>', layout="title")

idea = Scene("idea", "כל הפונקציות", [
    P("פונקציה מ-$A$ ל-$B$ נותנת לכל איבר של $A$ ערך אחד בדיוק ב-$B$.",
      say="פונקציה מאֵיי לבִּי נותנת לכל איבר של אֵיי ערך אחד בדיוק בבִּי.", do=show("i-c1")),
    P("נתחיל מקטן: התחום הוא אחת ושתיים, והטווח הוא אחת, שתיים ושלוש."),
    P("הנה פונקציה אחת: אחת הולכת לאחת, ושתיים הולכת לשלוש.", do=show(*w.arrow_ids("ar", "f", 2))),
    P("והנה עוד אחת: שני האיברים הולכים לשתיים. גם זו פונקציה, מותר לחזור על ערך.",
      do=hide(*w.arrow_ids("ar", "f", 2)) + show(*w.arrow_ids("ar", "g", 2), "ar-hc-1")),
    P("ואפשר גם להפוך: אחת הולכת לשלוש, ושתיים הולכת לאחת.",
      do=hide(*w.arrow_ids("ar", "g", 2), "ar-hc-1") + show(*w.arrow_ids("ar", "h", 2))),
    P("כדי לספור את כולן, מחליטים איבר אחרי איבר."),
    P("לערך של אחת יש שלוש אפשרויות, ולערך של שתיים יש שוב שלוש אפשרויות.",
      do=show("s9-v0", "s9-t0", "s9-v1")),
    P("לפי עקרון הכפל: שלוש כפול שלוש, כלומר תשע פונקציות.", do=show("s9-eq"), hold=0.3),
    P("והנה כל התשע, כזוגות של הערך של אחת והערך של שתיים.", do=show(*[f"nn-{i}" for i in range(9)])),
    P("באופן כללי, אם בתחום יש $m$ איברים ובטווח יש $n$, יש $n^m$ פונקציות.",
      say="באופן כללי, אם בתחום יש אֶם איברים ובטווח יש אֶן, יש אֶן בחזקת אֶם פונקציות.", do=show("i-r1")),
    P("והמלכודת: להחליף ביניהם. כאן זה היה נותן שתיים בחזקת שלוש, כלומר שמונה, וזה לא נכון.",
      do=show("i-t1")),
    P("זכרו: הטווח הוא הבסיס, כי ממנו בוחרים. והתחום הוא המעריך, כי הוא סופר כמה בחירות יש.", hold=0.4),
], stage=f'<div class="fc-row">{ARR}<div class="fc-col">{SLOT9}{NINE}</div></div>',
   panel=st.card("i-c1", "plain", "$f:A\\to B$: לכל $x\\in A$ ערך אחד $f(x)\\in B$")
         + st.card("i-r1", "rule", "🔑 $|A|=m,\\ |B|=n$: יש $n^m$ פונקציות")
         + st.card("i-t1", "trap", "⚠️ הטווח בבסיס: $3^2=9$, לא $2^3=8$"))

ex1 = Scene("ex1", "חד-חד-ערכיות", [
    P("פונקציה נקראת **חד חד ערכית** אם שני איברים שונים מקבלים תמיד ערכים שונים.", do=show("j-c1")),
    P("נספור פונקציות כאלה מאחת, שתיים, שלוש אל אחת עד ארבע."),
    P("הנה דוגמה: אחת לשתיים, שתיים לארבע, שלוש לאחת. אין ערך שמקבל שני חצים.",
      do=show(*w.arrow_ids("ai", "q", 3))),
    P("לערך של אחת יש ארבע אפשרויות.", do=show("s4-v0")),
    P("לערך של שתיים נשארו שלוש, כי אסור לחזור על הערך שכבר נבחר.", do=show("s4-t0", "s4-v1")),
    P("ולערך של שלוש נשארו שתיים.", do=show("s4-t1", "s4-v2")),
    P("סך הכל ארבע כפול שלוש כפול שתיים, כלומר עשרים וארבע פונקציות.", do=show("s4-eq"), hold=0.3),
    P("זו בדיוק חליפה בגודל שלוש מתוך ארבע: סדרה של ערכים שונים, שבה הסדר חשוב.", do=show("j-r1")),
    P("באופן כללי, יש $P(n,m)$ פונקציות חד חד ערכיות: מכפלה של $m$ גורמים יורדים, החל מ-$n$.",
      say="באופן כללי, יש פִּי של אֶן ואֶם פונקציות חד חד ערכיות: מכפלה של אֶם גורמים יורדים, החל מאֶן."),
    P("ואם בתחום יש יותר איברים מבטווח? למשל משלושה איברים אל שני ערכים.", do=show("j-t1")),
    P("אז שני איברים חייבים לחלוק ערך, ואין אף פונקציה חד חד ערכית.", hold=0.4),
], stage=f'<div class="fc-row">{ARR2}{SLOT24}</div>',
   panel=st.card("j-c1", "plain", "חח״ע: $x\\ne y\\ \\Rightarrow\\ f(x)\\ne f(y)$")
         + st.card("j-r1", "rule", "🔑 חח״ע: $P(n,m)=n(n-1)\\cdots(n-m+1)$")
         + st.card("j-t1", "trap", "⚠️ $m>n$: אין אף פונקציה חח״ע"))

ex2 = Scene("ex2", "הפיכות ומשלים", [
    P("מה קורה כשהתחום והטווח באותו גודל? למשל מאחת עד ארבע, אל אחת עד ארבע."),
    P("פונקציה חד חד ערכית מקבלת אז ארבעה ערכים שונים, כלומר את כל הטווח. היא גם **על**, ולכן הפיכה."),
    P("הספירה: ארבע, שלוש, שתיים, אחת. כלומר ארבע עצרת, עשרים וארבע פונקציות הפיכות.",
      do=show("sb-v0", "sb-t0", "sb-v1", "sb-t1", "sb-v2", "sb-t2", "sb-v3", "sb-eq"), hold=0.3),
    P("ובאופן כללי: בין שתי קבוצות בגודל $n$ יש $n!$ פונקציות הפיכות.",
      say="ובאופן כללי: בין שתי קבוצות בגודל אֶן יש אֶן עצרת פונקציות הפיכות.", do=show("h-r1")),
    P("ועכשיו שאלה הפוכה: כמה פונקציות מאחת, שתיים, שלוש אל אחת עד ארבע **אינן** חד חד ערכיות?"),
    P("לספור אותן ישירות קשה: צריך לדעת אילו ערכים חוזרים, וכמה פעמים."),
    P("לכן סופרים את המשלים. כל הפונקציות: ארבע בחזקת שלוש, שישים וארבע.",
      do=show("sa-v0", "sa-t0", "sa-v1", "sa-t1", "sa-v2", "sa-eq")),
    P("את החד חד ערכיות כבר ספרנו: עשרים וארבע. אז אלה שאינן: שישים וארבע פחות עשרים וארבע, ארבעים.",
      do=show("h-eq"), hold=0.3),
    P("כשהשאלה אומרת **אינן**, סופרים את כולן ומחסרים את אלה שכן.", do=show("h-r2"), hold=0.4),
], stage=f'<div class="pm-stack">{SLOTB}{SLOTA}' + w.formula("h-eq", "$64-24=40$") + "</div>",
   panel=st.card("h-r1", "rule", "🔑 הפיכות בין קבוצות בגודל $n$: $n!$")
         + st.card("h-r2", "rule", "🔑 אינן חח״ע:<br>$n^m-P(n,m)$"))

exam = Scene("exam", "בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון המבחן. אומגה היא קבוצת הפונקציות מאחת, שתיים, שלוש אל אחת עד שבע."),
    P("צריך לחשב את גודל אומגה, וכמה מהפונקציות שבה אינן חד חד ערכיות.", hold=0.3),
    P("קודם גודל אומגה. בתחום שלושה איברים, ולכל אחד שבעה ערכים אפשריים.", do=show("x-c1")),
    P("לכן יש $7^3=343$ פונקציות.", say="לכן יש שבע בחזקת שלוש, כלומר שלוש מאות ארבעים ושלוש פונקציות."),
    P("עכשיו החד חד ערכיות: שבע אפשרויות לערך של אחת, שש לערך של שתיים, וחמש לערך של שלוש.",
      do=show("xe-v0", "xe-t0", "xe-v1", "xe-t1", "xe-v2")),
    P("כלומר מאתיים ועשר פונקציות חד חד ערכיות.", do=show("xe-eq", "x-c2")),
    P("ולכן אלה שאינן: שלוש מאות ארבעים ושלוש פחות מאתיים ועשר, כלומר מאה שלושים ושלוש.",
      do=show("x-c3"), hold=0.4),
    P("המלכודת הראשונה: לכתוב שלוש בחזקת שבע. זה מחליף את התחום והטווח.", do=show("x-t1")),
    P("והמלכודת השנייה: לעצור במאתיים ועשר. זה מספר הפונקציות שכן חד חד ערכיות, לא התשובה.",
      hold=0.6),
], stage=f'<div class="pm-stack">{E_SLOT}'
         + st.card("x-t1", "trap", "⚠️ $3^7$ מחליף בין התחום לטווח. $210$ הן אלה שכן חח״ע") + "</div>",
   panel=STEM
         + st.card("x-c1", "plain", "$|\\Omega|=7^3=343$")
         + st.card("x-c2", "plain", "חח״ע: $P(7,3)=210$")
         + st.card("x-c3", "plain", "אינן חח״ע: $343-210=133$"))

ROWS = [("כל הפונקציות", "$n^m$"),
        ("חד-חד-ערכיות", "$P(n,m)$"),
        ("הפיכות ($m=n$)", "$n!$"),
        ("אינן חח״ע", "$n^m-P(n,m)$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: את כל הפונקציות סופרים בחזקה. הטווח בבסיס, והתחום במעריך.", do=show("t-r0")),
    P("חד חד ערכיות: חליפה, גורמים יורדים, ואם התחום גדול מהטווח, אין אף אחת.", do=show("t-r1")),
    P("כשהתחום והטווח באותו גודל, חד חד ערכית היא הפיכה, ויש אֶן עצרת כאלה.", do=show("t-r2")),
    P("ו״אינן״ פירושו משלים: כולן פחות אלה שכן. נתראה ברמה הבאה.", do=show("t-r3", "r-1"), hold=0.6),
], stage=pm.table("t", ROWS, ["מה סופרים", "כמה"]),
   panel=st.card("r-1", "trap", "⚠️ $|A|=m$ הוא המעריך, $|B|=n$ הוא הבסיס"))

VIDEO = Video("F01", "func_count", "כמה פונקציות יש? כל הפונקציות, חח״ע והפיכות",
              [title, idea, ex1, ex2, exam, recap], bank={})

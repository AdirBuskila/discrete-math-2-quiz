# -*- coding: utf-8 -*-
"""F04 · פונקציות על והכלה-והדחה — video script (build: tools/video/vid.py F04).

Source: courses/func_count/C04.js (lesson + goal). Exam anchor: 23B-A-Q3b (functions {1,…,10}→{1,2} that are not
onto: 2), an open question (bank key None) that no guided quiz uses; it is not a twin of a quiz item (C04-Q1 asks
onto 4→2, a different count, and the video never states a closed form for "onto into two values").
Avoided on purpose: every quiz case of the func_count course (C04: onto 4→2, 4→3 (the plan's 36 example, dropped:
it is C04-Q2), 5→3 by the formula, 3→4, 5→5, 25S-A-Q1a 6→4, 22B-A-Q3b not onto 5→3; the other levels' cases) and
the lesson's examples (4→2, 5→3).
Worked examples: onto {1,2,3}→{1,2} by the complement (8 − 2 = 6); onto {1,…,5}→{1,2,3,4} by inclusion-exclusion
(1024 − 972 + 192 − 4 + 0 = 240). Everything brute-forced.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_perm_ie as pm
import w_func_count as w


def funcs(m, n):
    return list(it.product(range(1, n + 1), repeat=m))


def onto(f, n):
    return len(set(f)) == n


def sur(m, n):
    return sum((-1) ** k * math.comb(n, k) * (n - k) ** m for k in range(n + 1))


# ---------------------------------------------------------------- numbers (verified)
F32 = funcs(3, 2)
assert len(F32) == 8 and sum(1 for f in F32 if not onto(f, 2)) == 2 == sum(1 for f in F32 if len(set(f)) == 1)
assert sum(1 for f in F32 if onto(f, 2)) == 6 == sur(3, 2)

TERMS = [(k, (-1) ** k * math.comb(4, k) * (4 - k) ** 5) for k in range(5)]
assert [t for _, t in TERMS] == [1024, -972, 192, -4, 0]
S54 = sum(1 for f in funcs(5, 4) if onto(f, 4))
assert S54 == sum(t for _, t in TERMS) == sur(5, 4) == 240
miss12 = sum(1 for f in funcs(5, 4) if 1 not in f and 2 not in f)
assert miss12 == 2 ** 5 == 32                                            # subtracted twice, added back once
assert sum(1 for f in funcs(5, 4) if 1 not in f) == 3 ** 5 == 243

# exam 23B-A-Q3b
Q = BANK["23B-A-Q3b"]
assert Q.get("correctId") is None and "10" in Q["question"] and "\\{1,2\\}" in Q["question"]
assert "התשובה היא $2$" in Q["solution"]
F102 = funcs(10, 2)
NOT = [f for f in F102 if not onto(f, 2)]
assert len(F102) == 2 ** 10 == 1024 and len(NOT) == 2 and sorted(NOT) == [(1,) * 10, (2,) * 10]
assert sur(10, 2) == 2 ** 10 - 2 * 1 ** 10 + 0 == 1022                    # the trap: the onto count

# ---------------------------------------------------------------- figures
ARR = w.arrows("ar", [1, 2, 3], [1, 2], {"o": {1: 1, 2: 2, 3: 1}, "c": {1: 2, 2: 2, 3: 2}})
assert onto((1, 2, 1), 2) and not onto((2, 2, 2), 2)
IE_ROWS = [("$+\\binom40\\cdot4^5$", "$1024$"),
           ("$-\\binom41\\cdot3^5$", "$-972$"),
           ("$+\\binom42\\cdot2^5$", "$+192$"),
           ("$-\\binom43\\cdot1^5$", "$-4$"),
           ("$+\\binom44\\cdot0^5$", "$0$")]
IE = pm.table("ie", IE_ROWS, ["איבר", "ערך"]) + w.formula("ie-eq", "$1024-972+192-4=240$")
STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>כמה פונקציות $f:\\{{1,2,\\dots,10\\}}\\to\\{{1,2\\}}$ '
        'הן <b>לא</b> על?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור פונקציות **על**."),
    P("נראה למה קשה לספור אותן ישירות, ואיך הכלה והדחה פותרת את זה."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">F04 · ספירת פונקציות</div><h1>פונקציות על והכלה-והדחה</h1>'
         '<p>סופרים את הפונקציות שמחסרות ערך, ומורידים אותן מכל הפונקציות.</p>', layout="title")

idea = Scene("idea", "פונקציה על", [
    P("פונקציה היא **על** אם כל ערך בטווח מתקבל לפחות פעם אחת.", do=show("i-c1")),
    P("למשל מאחת, שתיים, שלוש, אל אחת, שתיים."),
    P("הפונקציה הזאת היא על: גם אחת וגם שתיים מקבלים חץ.",
      do=show(*w.arrow_ids("ar", "o", 3), "ar-hc-0", "ar-hc-1")),
    P("והפונקציה ששולחת הכל לשתיים, היא לא על: הערך אחת לא מתקבל.",
      do=hide(*w.arrow_ids("ar", "o", 3), "ar-hc-0", "ar-hc-1") + show(*w.arrow_ids("ar", "c", 3), "ar-bc-0")),
    P("כמה פונקציות על יש כאן? קל יותר לספור את אלה ש**לא**."),
    P("פונקציה שאינה על מחסירה ערך, ולכן שולחת הכל לאותו ערך. יש רק שתיים כאלה.", do=show("i-c2")),
    P("כל הפונקציות: שתיים בחזקת שלוש, שמונה. לכן יש שמונה פחות שתיים, שש פונקציות על.", do=show("i-c3"),
      hold=0.3),
    P("ושימו לב: אם בתחום יש פחות איברים מבטווח, אין אף פונקציה על. אין מספיק חצים.", do=show("i-t1"),
      hold=0.4),
], stage=ARR,
   panel=st.card("i-c1", "plain", "על: לכל $y\\in B$ יש $x\\in A$ עם $f(x)=y$")
         + st.card("i-c2", "plain", "לא על = מחסירה ערך = קבועה (כאן)")
         + st.card("i-c3", "plain", "$2^3-2=6$")
         + st.card("i-t1", "trap", "⚠️ $m<n$: אין פונקציה על"))

ex1 = Scene("ex1", "הכלה והדחה", [
    P("עכשיו מקרה גדול יותר: פונקציות על מאחת עד חמש, אל אחת עד ארבע."),
    P("כאן פונקציה שאינה על יכולה להחסיר ערך אחד, שניים או שלושה. צריך שיטה."),
    P("נסמן ב-$A_i$ את הפונקציות שהערך $i$ לא מתקבל בהן.", do=show("e-c1"),
      say="נסמן באֵיי אַיי את הפונקציות שהערך אַיי לא מתקבל בהן."),
    P("פונקציה ב-$A_i$ שולחת כל איבר לאחד משלושת הערכים האחרים, ולכן יש בה $3^5$ פונקציות.",
      say="פונקציה באֵיי אַיי שולחת כל איבר לאחד משלושת הערכים האחרים, ולכן יש בה שלוש בחזקת חמש פונקציות."),
    P("מתחילים מכל הפונקציות: ארבע בחזקת חמש, אלף עשרים וארבע.", do=show("ie-r0")),
    P("מורידים ארבע פעמים שלוש בחזקת חמש: פעם אחת לכל ערך שחסר.", do=show("ie-r1")),
    P("אבל פונקציה שמחסירה גם את אחת וגם את שתיים, הורדנו פעמיים. לכן מחזירים את הזוגות.",
      do=show("e-c2")),
    P("יש $\\binom42=6$ זוגות, ולכל זוג $2^5$ פונקציות.", do=show("ie-r2"),
      say="יש ארבע מעל שתיים זוגות, כלומר שישה, ולכל זוג שתיים בחזקת חמש פונקציות."),
    P("וכך ממשיכים: מורידים את השלשות, ומחזירים את הרביעייה, שתורמת אפס.", do=show("ie-r3", "ie-r4")),
    P("סך הכל: מאתיים וארבעים פונקציות על.", do=show("ie-eq"), hold=0.3),
    P("זו הנוסחה הכללית: סכום עם סימנים מתחלפים, שמתחיל ב-$n^m$.", do=show("e-r1"),
      say="זו הנוסחה הכללית: סכום עם סימנים מתחלפים, שמתחיל באֶן בחזקת אֶם."),
    P("ובחזקה תמיד נמצא $m$, גודל התחום, כי כל איבר בתחום בוחר ערך.", do=show("e-t1"),
      say="ובחזקה תמיד נמצא אֶם, גודל התחום, כי כל איבר בתחום בוחר ערך.", hold=0.4),
], stage=IE,
   panel=st.card("e-c1", "plain", "$A_i$: הערך $i$ לא מתקבל. $|A_i|=3^5$")
         + st.card("e-c2", "plain", "ב-$A_1\\cap A_2$ יש $2^5$ פונקציות")
         + st.card("e-r1", "rule", "🔑 על:<br>$\\sum_{k=0}^{n}(-1)^k\\binom nk(n-k)^m$")
         + st.card("e-t1", "trap", "⚠️ בחזקה: $m$, גודל התחום"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן: כמה פונקציות מאחת עד עשר, אל אחת, שתיים, הן **לא** על?", hold=0.3),
    P("כל הפונקציות: שתיים בחזקת עשר, אלף עשרים וארבע.", do=show("x-c1")),
    P("פונקציה שאינה על מחסירה לפחות ערך אחד. אבל בטווח יש רק שני ערכים."),
    P("אם חסר הערך אחת, כל האיברים הולכים לשתיים. ואם חסר הערך שתיים, כולם הולכים לאחת.",
      do=show("x-c2")),
    P("ושני הערכים לא יכולים לחסור ביחד: כל איבר חייב ללכת למקום כלשהו."),
    P("לכן יש בדיוק שתי פונקציות שאינן על: שתי הפונקציות הקבועות.", do=show("x-c3"), hold=0.3),
    P("ואותו דבר לפי הנוסחה: על הן אלף עשרים וארבע, פחות שתיים, ועוד אפס. כלומר אלף עשרים ושתיים.",
      do=show("x-c4")),
    P("ולכן אלה שאינן על: אלף עשרים וארבע פחות אלף עשרים ושתיים, שתיים.", hold=0.4),
    P("המלכודת: לחשב את מספר הפונקציות על, ולענות אלף עשרים ושתיים. אבל השאלה שואלת על אלה ש**לא**.",
      do=show("x-t1"), hold=0.6),
], stage=STEM + st.card("x-t1", "trap", "⚠️ $1022$ הן הפונקציות שכן על"),
   panel=st.card("x-c1", "plain", "כל הפונקציות: $2^{10}=1024$")
         + st.card("x-c2", "plain", "חסר $1$: הכל ל-$2$. חסר $2$: הכל ל-$1$")
         + st.card("x-c3", "plain", "לא על: $2$ (הקבועות)")
         + st.card("x-c4", "plain", "על: $2^{10}-\\binom21\\cdot1^{10}=1022$"))

ROWS = [("כל הפונקציות", "$n^m$"),
        ("מחסירות ערך מסוים", "$(n-1)^m$"),
        ("על", "$\\sum_k(-1)^k\\binom nk(n-k)^m$"),
        ("אינן על", "$n^m-\\mathrm{Sur}$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה על מקבלת כל ערך בטווח, ואם התחום קטן מהטווח אין כאלה.", do=show("t-r0")),
    P("את אלה שמחסירות ערך מסוים קל לספור: $(n-1)^m$.", do=show("t-r1"),
      say="את אלה שמחסירות ערך מסוים קל לספור: אֶן פחות אחת, בחזקת אֶם."),
    P("הכלה והדחה מורידה אותן, ומתקנת את מה שהורד פעמיים, בסימנים מתחלפים.", do=show("t-r2")),
    P("ו״לא על״ סופרים במשלים. נתראה ברמה הבאה.", do=show("t-r3", "r-1"), hold=0.6),
], stage=pm.table("t", ROWS, ["מה סופרים", "כמה"]),
   panel=st.card("r-1", "trap", "⚠️ ״לא על״: כולן פחות הפונקציות על"))

VIDEO = Video("F04", "func_count", "פונקציות על והכלה-והדחה", [title, idea, ex1, exam, recap],
              bank={"23B-A-Q3b": None})

# -*- coding: utf-8 -*-
"""F03 · פונקציות עולות (לא בהכרח ממש) והמשלים שלהן — video script (build: tools/video/vid.py F03).

Source: courses/func_count/C03.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}), since the
only bank item of this topic (21B-B-Q3b) is a quiz id: Ω = {f:{1,2,3}→{1,…,6}}, (1) the (weakly) increasing ones
(C(8,3) = 56), (2) the ones that are neither increasing nor decreasing (216 − 56 − 56 + 6 = 110; the 6 constant
functions are both).
Avoided on purpose: every quiz case of the func_count course (C03: increasing 3→4, 4→3, not increasing 3→3,
increasing-not-strictly 4→5, decreasing 2→6, 21B-B-Q3b 5→5 = 3125 − C(9,4); the other levels' cases). Ω = 4→6 was
dropped (its C(9,4) = 126 is 21B-B-Q3b's middle step) and so was 4→5 (C(8,4) = 70 is C03-Q4's).
Worked examples: increasing {1,2}→{1,2,3} listed (6 = C(4,2), the lesson's), the shift g(i) = f(i)+i−1 on
{1,2,3}→{1,…,5} (35 = C(7,3)), and {1,…,5}→{1,2} (C(6,5) = 6, more domain than range). Everything brute-forced.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide
import stage as st
import w_perm_ie as pm
import w_func_count as w


def funcs(m, n):
    return list(it.product(range(1, n + 1), repeat=m))


def inc(f):
    return all(a < b for a, b in zip(f, f[1:]))


def winc(f):
    return all(a <= b for a, b in zip(f, f[1:]))


def wdec(f):
    return all(a >= b for a, b in zip(f, f[1:]))


def shift(f):
    return tuple(v + i for i, v in enumerate(f))


# ---------------------------------------------------------------- numbers (verified)
W23 = [f for f in funcs(2, 3) if winc(f)]
assert W23 == [(1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)] and len(W23) == math.comb(4, 2) == 6
assert sum(1 for f in W23 if inc(f)) == math.comb(3, 2) == 3

W35 = [f for f in funcs(3, 5) if winc(f)]
assert len(W35) == math.comb(7, 3) == 35
G = sorted(shift(f) for f in W35)
assert G == sorted(f for f in funcs(3, 7) if inc(f))                      # a bijection onto increasing 3 -> 7
EX_F, EX_G = (2, 2, 4), (2, 3, 6)
assert winc(EX_F) and shift(EX_F) == EX_G and inc(EX_G)
BK_G, BK_F = (1, 4, 7), (1, 3, 5)
assert shift(BK_F) == BK_G and winc(BK_F)

W52 = [f for f in funcs(5, 2) if winc(f)]
assert len(W52) == math.comb(2 + 5 - 1, 5) == 6 and math.comb(2, 5) == 0

# exam (original): f:{1,2,3} -> {1..6}
E = funcs(3, 6)
E_W = sum(1 for f in E if winc(f))
E_D = sum(1 for f in E if wdec(f))
E_BOTH = sum(1 for f in E if winc(f) and wdec(f))
assert E_W == E_D == math.comb(8, 3) == 56 and len(E) == 216
assert E_BOTH == 6 and all(len(set(f)) == 1 for f in E if winc(f) and wdec(f))
E_ANS = sum(1 for f in E if not winc(f) and not wdec(f))
assert E_ANS == 216 - 56 - 56 + 6 == 110
assert 216 - 56 - 56 == 104                                               # the trap: constants removed twice

# ---------------------------------------------------------------- figures
LIST = w.chips("ls", [f"({a},{b})" for a, b in W23], 3)
SHIFT = ('<div class="fc-col">'
         + w.chips("sf", ["$f$", "2", "2", "4"], 4, shown=True)
         + w.formula("sh-a", "$+0\\qquad+1\\qquad+2$", "sm")
         + '<div class="h" id="sg-w">' + w.chips("sg", ["$g$", "2", "3", "6"], 4, shown=True) + "</div>"
         + w.formula("sh-b", "$f(i)\\le f(i+1)$<br>$\\Longleftrightarrow\\ g(i)<g(i+1)$", "sm")
         + "</div>")
ARR52 = w.arrows("ab", [1, 2, 3, 4, 5], [1, 2], {"f": {1: 1, 2: 1, 3: 2, 4: 2, 5: 2}}, scale=0.65)
assert winc((1, 1, 2, 2, 2))
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>תהי $\\Omega$ קבוצת הפונקציות '
        '$f:\\{1,2,3\\}\\to\\{1,\\dots,6\\}$.<br>(1) כמה פונקציות ב-$\\Omega$ עולות (לא בהכרח ממש)?<br>'
        '(2) כמה פונקציות ב-$\\Omega$ אינן עולות וגם אינן יורדות?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור פונקציות עולות, כשמותר לחזור על ערך."),
    P("נראה נוסחה חדשה, ונבין מאיפה היא באה."),
    P("ובסוף נפתור שאלה בסגנון המבחן, עם משלים.", hold=0.4),
], stage='<div class="kicker">F03 · ספירת פונקציות</div><h1>פונקציות עולות (לא בהכרח ממש)</h1>'
         '<p>בחירה עם חזרות, ההזזה שהופכת אותה לבחירה בלי חזרות, והמשלים.</p>', layout="title")

idea = Scene("idea", "עולה, לא בהכרח ממש", [
    P("פונקציה **עולה**, בלי המילה ממש, היא פונקציה שהערכים שלה לא יורדים אף פעם.", do=show("i-c1")),
    P("מותר לחזור על ערך. אבל אסור לרדת."),
    P("נסתכל על פונקציות עולות מאחת, שתיים, אל אחת, שתיים, שלוש."),
    P("הנה כולן: אחת אחת, אחת שתיים, אחת שלוש, שתיים שתיים, שתיים שלוש, ושלוש שלוש.",
      do=show(*[f"ls-{i}" for i in range(6)])),
    P("יש שש. שלוש מהן עולות ממש, ושלוש חוזרות על ערך.", do=show("ls-k0", "ls-k3", "ls-k5")),
    P("גם כאן, הפונקציה נקבעת לפי הערכים שלה: לפי כמה פעמים מופיע כל ערך.", hold=0.3),
    P("הנוסחה היא $\\binom{n+m-1}{m}$, ומסמנים אותה גם $D(n,m)$.", do=show("i-r1"),
      say="הנוסחה היא אֶן ועוד אֶם פחות אחת, מעל אֶם. ומסמנים אותה גם דִּי של אֶן ואֶם."),
    P("כאן $n=3$ ו-$m=2$, ולכן $\\binom42=6$. בדיוק מה שספרנו.",
      say="כאן אֶן שווה שלוש ואֶם שווה שתיים, ולכן ארבע מעל שתיים, שש. בדיוק מה שספרנו.",
      do=show("i-c2"), hold=0.4),
], stage=LIST,
   panel=st.card("i-c1", "plain", "עולה: $f(1)\\le f(2)\\le\\dots\\le f(m)$")
         + st.card("i-r1", "rule", "🔑 עולות (חלש):<br>$D(n,m)=\\binom{n+m-1}{m}$")
         + st.card("i-c2", "plain", "$\\binom{3+2-1}{2}=\\binom42=6$"))

ex1 = Scene("ex1", "למה הנוסחה נכונה", [
    P("למה דווקא $n+m-1$? בואו נראה את ההזזה.",
      say="למה דווקא אֶן ועוד אֶם פחות אחת? בואו נראה את ההזזה."),
    P("ניקח פונקציה עולה מאחת, שתיים, שלוש, אל אחת עד חמש. למשל שתיים, שתיים, ארבע."),
    P("לערך הראשון נוסיף אפס, לשני נוסיף אחת, ולשלישי נוסיף שתיים.", do=show("sh-a")),
    P("ונקבל שתיים, שלוש, שש. הערך שחזר נפרד, והסדרה עכשיו עולה ממש.", do=show("sg-w")),
    P("זה תמיד עובד: אם שני ערכים שכנים שווים או עולים, אחרי ההזזה השני גדול ממש.", do=show("sh-b")),
    P("והערך הגדול ביותר יכול להגיע עד חמש ועוד שתיים, כלומר שבע.", do=show("e-c1")),
    P("וההזזה הפיכה: משלוש, ארבע, שבע, מחסירים אפס, אחת ושתיים, ומקבלים אחת, שלוש, חמש.",
      do=show("e-c2")),
    P("אז העולות אל חמישה ערכים, הן בדיוק כמו העולות ממש אל שבעה ערכים.", do=show("e-r1")),
    P("ואת אלה כבר יודעים לספור: $\\binom73=35$.", say="ואת אלה כבר יודעים לספור: שבע מעל שלוש, שלושים וחמש.",
      hold=0.3),
    P("ושימו לב: כאן אין הגבלה שהתחום יהיה קטן מהטווח."),
    P("למשל מאחת עד חמש אל אחת, שתיים: הפונקציה נקבעת לפי כמה איברים הולכים לאחת.",
      do=hide("sf", "sg-w", "sh-a", "sh-b") + show("ab-w", *w.arrow_ids("ab", "f", 5))),
    P("זה יכול להיות אפס, אחת, וכן הלאה עד חמש. שש פונקציות, וגם הנוסחה נותנת שש מעל חמש, שש.",
      do=show("e-t1"), hold=0.4),
], stage=f'<div class="fc-row">{SHIFT}<div class="h" id="ab-w">{ARR52}</div></div>',
   panel=st.card("e-c1", "plain", "$g(i)=f(i)+i-1$, ערכים עד $5+2=7$")
         + st.card("e-c2", "plain", "$(1,4,7)\\ \\to\\ (1,3,5)$")
         + st.card("e-r1", "rule", "🔑 עולות אל $n$ ⟷ עולות ממש אל $n+m-1$")
         + st.card("e-t1", "trap", "⚠️ בלי ״ממש״ מותר $m>n$: $\\binom{6}{5}=6$"))

exam = Scene("exam", "בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון המבחן. אומגה היא קבוצת הפונקציות מאחת, שתיים, שלוש אל אחת עד שש."),
    P("בסעיף הראשון: כמה מהן עולות, לא בהכרח ממש?"),
    P("כאן $n=6$ ו-$m=3$. לפי הנוסחה: $\\binom83=56$.", do=show("x-c1"),
      say="כאן אֶן שש ואֶם שלוש. לפי הנוסחה: שמונה מעל שלוש, כלומר חמישים ושש.", hold=0.3),
    P("בסעיף השני: כמה פונקציות אינן עולות, וגם אינן יורדות?"),
    P("סופרים במשלים. כל הפונקציות: שש בחזקת שלוש, מאתיים שש עשרה.", do=show("x-c2")),
    P("מורידים את העולות, חמישים ושש. ואת היורדות, גם הן חמישים ושש."),
    P("אבל רגע: האם יש פונקציה שהיא גם עולה וגם יורדת?"),
    P("כן! פונקציה קבועה, כמו ארבע, ארבע, ארבע. היא עולה, לא ממש, וגם יורדת, לא ממש.", do=show("x-c3")),
    P("יש שש פונקציות קבועות, והורדנו כל אחת מהן פעמיים. לכן מחזירים אותן פעם אחת.", do=show("x-c4")),
    P("התשובה: מאתיים שש עשרה, פחות חמישים ושש, פחות חמישים ושש, ועוד שש. כלומר מאה ועשר.",
      do=show("x-c5"), hold=0.4),
    P("המלכודת: לשכוח את הקבועות, ולקבל מאה וארבע. כאן ״לא ממש״ משנה הכל.", do=show("x-t1"), hold=0.6),
], stage=STEM + st.card("x-t1", "trap", "⚠️ $216-56-56=104$ מוריד את הקבועות פעמיים"),
   panel=st.card("x-c1", "plain", "(1) $\\binom{6+3-1}{3}=\\binom83=56$")
         + st.card("x-c2", "plain", "(2) כולן: $6^3=216$")
         + st.card("x-c3", "plain", "עולה וגם יורדת = קבועה")
         + st.card("x-c4", "plain", "קבועות: $6$")
         + st.card("x-c5", "plain", "$216-56-56+6=110$"))

ROWS = [("עולות ממש", "$\\binom nm$"),
        ("עולות (חלש)", "$\\binom{n+m-1}{m}$"),
        ("אינן עולות", "$n^m-\\binom{n+m-1}{m}$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: עולה ממש בוחרת ערכים שונים, ולכן $\\binom nm$.", do=show("t-r0"),
      say="לסיכום: עולה ממש בוחרת ערכים שונים, ולכן אֶן מעל אֶם."),
    P("עולה, לא בהכרח ממש, בוחרת עם חזרות. ההזזה הופכת אותה לעולה ממש, ולכן $\\binom{n+m-1}{m}$.",
      say="עולה, לא בהכרח ממש, בוחרת עם חזרות. ההזזה הופכת אותה לעולה ממש, ולכן אֶן ועוד אֶם פחות אחת, מעל אֶם.",
      do=show("t-r1")),
    P("״אינן עולות״ סופרים במשלים: כל הפונקציות פחות העולות.", do=show("t-r2")),
    P("וכשמורידים גם את העולות וגם את היורדות, זכרו את הקבועות. נתראה ברמה הבאה.", do=show("r-1"), hold=0.6),
], stage=pm.table("t", ROWS, ["מה סופרים", "כמה"]),
   panel=st.card("r-1", "trap", "⚠️ קבועה היא גם עולה וגם יורדת"))

VIDEO = Video("F03", "func_count", "פונקציות עולות (לא בהכרח ממש) והמשלים שלהן", [title, idea, ex1, exam, recap],
              bank={})

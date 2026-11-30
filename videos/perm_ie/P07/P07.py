# -*- coding: utf-8 -*-
"""P07 · נקודות שבת וקידומת קבועה — video script (build: tools/video/vid.py P07).

Source: courses/perm_ie/C07.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}): permutations of
{1..7} with exactly 4 fixed points (C(7,4)·D_3 = 70). The bank candidates are quiz twins or quiz ids: 24B-B-Q1a
(= C07-Q4), 21B-B-Q1a (= C07-Q3 with 5), 24B-A-Q2a and 25B-B-Q1b (C08 boss ids).
Avoided on purpose: every quiz case of the perm_ie course (C07: exactly 2 fixed points in {1..6}, exactly 1 in
{1..5}, at least one in {1..5}, prefix 1234 in {1..6}, prefix 12 and 123 in {1..7}; C06: D_4..D_7; C08: 1234 prefix in
{1..8} and {1..7}) and the lesson's own examples (exactly 3 in {1..6}, prefix 12 in {1..5}). Only D_1, D_2, D_3 are
used, and the general closed forms are said in words only (their plug-ins answer C07 quiz items).
Worked examples: exactly one fixed point in {1..4} (4·D_3 = 8, all 8 listed); derangements of {1..6} with 1,2,3 in
the first three places (D_3·D_3 = 4, all 4 listed). Every count is brute-forced with itertools.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide
import stage as st
import w_perm_ie as w


def fixed(p):
    return [i for i, x in enumerate(p) if x == i + 1]


def D(n):
    return sum(1 for p in it.permutations(range(1, n + 1)) if not fixed(p))


# ---------------------------------------------------------------- numbers (verified)
assert (D(1), D(2), D(3)) == (0, 1, 2)
ONE4 = [p for p in it.permutations(range(1, 5)) if len(fixed(p)) == 1]
assert len(ONE4) == math.comb(4, 1) * D(3) == 4 * 2 == 8
ONE4.sort(key=lambda p: (fixed(p)[0], p))                       # grouped by the fixed point: 2 rows per choice
assert [fixed(p)[0] for p in ONE4] == [0, 0, 1, 1, 2, 2, 3, 3]
assert sum(1 for p in it.permutations(range(1, 5)) if p[0] == 1) == 6 != 2   # "1 fixed, rest anything" is too many

PRE = [p for p in it.permutations(range(1, 7)) if not fixed(p) and set(p[:3]) == {1, 2, 3}]
assert len(PRE) == D(3) * D(3) == 4
assert all(not fixed(p[:3]) and all(p[i] != i + 1 for i in range(3, 6)) for p in PRE)
PRE.sort()
# without the derangement condition on the tail there would be D_3·3! of them: the tail matters too
assert sum(1 for p in it.permutations(range(1, 7)) if set(p[:3]) == {1, 2, 3} and not fixed(p[:3])) == 2 * 6 == 12

# exam (original): permutations of {1..7} with exactly 4 fixed points
GOOD = [p for p in it.permutations(range(1, 8)) if len(fixed(p)) == 4]
assert len(GOOD) == math.comb(7, 4) * D(3) == 35 * 2 == 70
TRAP = math.comb(7, 4) * math.factorial(3)
assert TRAP == 210 != len(GOOD)
assert sum(1 for p in it.permutations(range(1, 8)) if len(fixed(p)) >= 4) == 70 + math.comb(7, 5) * D(2) + 1 == 92
assert sum(1 for p in it.permutations(range(1, 8)) if len(fixed(p)) == 6) == math.comb(7, 6) * D(1) == 0

# ---------------------------------------------------------------- figures
def mark_fix(i, j, x):
    return "fix" if x == j + 1 else None


def mark_pre(i, j, x):
    return "blk" if j < 3 else None


LIST1 = w.perms("l", ONE4, mark=mark_fix, cols=2, title="בדיוק נקודת שבת אחת (מסומנת)")
LISTP = w.perms("p", PRE, mark=mark_pre, cols=1, title="שלושת המקומות הראשונים מסומנים")
EX7 = w.slots("x", ["", "", "", "", "", "", ""], fixed=(0, 2, 3, 5),
              result="$\\binom74\\cdot D_3=35\\cdot2=70$", caption="למשל: 1, 3, 4, 6 במקומם")

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>כמה תמורות של $\\{1,2,\\dots,7\\}$ יש בהן '
        '<b>בדיוק</b> 4 נקודות שבת?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור תמורות עם מספר נתון של נקודות שבת."),
    P("ונספור תמורות אי-סדר מלא שבהן קבוצה מסוימת יושבת בהתחלה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P07 · תמורות, אי-סדר מלא והכלה והדחה</div><h1>נקודות שבת וקידומת קבועה</h1>'
         '<p>תמורות עם מספר נתון של נקודות שבת, ואי-סדר מלא עם קבוצה קבועה בהתחלה.</p>', layout="title")

idea = Scene("idea", "בדיוק נקודת שבת אחת", [
    P("כמה תמורות של אחת עד ארבע יש בהן **בדיוק** נקודת שבת אחת?"),
    P("שני שלבים. קודם בוחרים איזה איבר נשאר במקומו: ארבע אפשרויות.", do=show("i-1")),
    P("ושלושת האחרים? אסור שגם אחד מהם יישאר במקומו, אחרת יהיו שתי נקודות שבת.", do=show("i-2")),
    P("כלומר הם צריכים להיות אי-סדר מלא של שלושה איברים: דִּי שלוש, שתי אפשרויות."),
    P("סך הכל ארבע כפול שתיים: שמונה תמורות.", do=show("i-3"), hold=0.3),
    P("הנה כולן. כל זוג שורות שייך לבחירה אחרת של נקודת השבת.",
      do=show("l-ttl", "l-r0", "l-r1", "l-r2", "l-r3", "l-r4", "l-r5", "l-r6", "l-r7")),
    P("בכל שורה מסומן מקום אחד בלבד, בדיוק כמו שרצינו.", hold=0.3),
    P("והמלכודת: לסדר את שלושת האחרים בכל דרך, שלוש עצרת. אז נוספות נקודות שבת.", do=show("i-t1"), hold=0.4),
], stage=LIST1,
   panel=st.card("i-1", "plain", "איזו נקודת שבת: $\\binom41=4$")
         + st.card("i-2", "rule", "🔑 בדיוק $j$ נקודות שבת: בוחרים אותן, ואת השאר מסדרים <b>באי-סדר מלא</b>")
         + st.card("i-3", "plain", "$4\\cdot D_3=4\\cdot2=8$")
         + st.card("i-t1", "trap", "⚠️ $4\\cdot3!$ סופר גם תמורות עם יותר נקודות שבת"))

ex = Scene("ex", "קידומת קבועה", [
    P("רעיון שני: תמורות אי-סדר מלא של אחת עד שש, שבהן אחת, שתיים ושלוש נמצאים בשלושת המקומות הראשונים."),
    P("אם אחת, שתיים ושלוש תופסים את שלושת המקומות הראשונים, אז ארבע, חמש ושש תופסים את שלושת האחרונים.",
      do=show("e-1")),
    P("ההתחלה היא סידור של אחת, שתיים, שלוש, וכדי שלא תהיה נקודת שבת, הוא חייב להיות אי-סדר מלא."),
    P("וגם הסוף: ארבע חייב לא לשבת במקום הרביעי, וכן הלאה. גם הוא אי-סדר מלא, בגודל שלוש.", do=show("e-r1")),
    P("שני החלקים לא תלויים זה בזה, ולכן כופלים: שתיים כפול שתיים, ארבע תמורות.", do=show("e-2")),
    P("הנה הארבע.", do=show("p-ttl", "p-r0", "p-r1", "p-r2", "p-r3")),
    P("והמלכודת: לדרוש אי-סדר מלא רק בהתחלה, ולשכוח שגם בסוף אסור לאיבר לשבת במקומו.",
      do=show("e-t1"), hold=0.4),
], stage=LISTP,
   panel=st.card("e-1", "plain", "מקומות 1-3: $\\{1,2,3\\}$. מקומות 4-6: $\\{4,5,6\\}$")
         + st.card("e-r1", "rule", "🔑 קידומת קבועה: <b>כל</b> חלק הוא אי-סדר מלא בגודל שלו, וכופלים")
         + st.card("e-2", "plain", "$D_3\\cdot D_3=2\\cdot2=4$")
         + st.card("e-t1", "trap", "⚠️ $D_3\\cdot3!=12$ מתעלם מהתנאי על הסוף"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: כמה תמורות של אחת עד שבע יש בהן **בדיוק** ארבע נקודות שבת?"),
    P("שלב ראשון: בוחרים אילו ארבעה איברים נשארים במקומם.", do=show("x-c1")),
    P("זו בחירה של תת-קבוצה בגודל ארבע מתוך שבע, בלי סדר: שלושים וחמש אפשרויות.", do=show("x-1")),
    P("שלב שני: שלושת האיברים שנשארו חייבים לזוז כולם. אחרת יהיו יותר מארבע נקודות שבת.", do=show("x-c2")),
    P("זה אי-סדר מלא של שלושה: שתי אפשרויות."),
    P("סך הכל: שלושים וחמש כפול שתיים, כלומר שבעים.", do=show("x-eq"), hold=0.4),
    P("המלכודת: לכפול בשלוש עצרת, ולקבל מאתיים ועשר.", do=show("x-tr")),
    P("אז זהות, למשל, נספרת שלושים וחמש פעמים: פעם לכל בחירה של ארבעה מקומות. והיא בכלל לא בדיוק ארבע.",
      hold=0.3),
    P("ועוד הערה: ״בדיוק ארבע״ שונה מ״לפחות ארבע״. בלפחות, מוסיפים גם חמש, שש ושבע נקודות שבת.",
      say="ועוד הערה: בדיוק ארבע, שונה מלפחות ארבע. בלפחות, מוסיפים גם חמש, שש ושבע נקודות שבת.", hold=0.6),
], stage=f'<div class="pm-stack">{EX7}'
         + st.card("x-tr", "trap", "⚠️ $35\\cdot3!=210$: גם תמורות עם יותר מ-4 נקודות שבת") + "</div>",
   panel=STEM
         + st.card("x-c1", "plain", "אילו 4 במקומם: $\\binom74=35$")
         + st.card("x-1", "plain", "$\\binom74=\\dfrac{7\\cdot6\\cdot5}{3!}=35$")
         + st.card("x-c2", "plain", "3 האחרים: אי-סדר מלא, $D_3=2$"))

ROWS = [("בדיוק $j$ נקודות שבת", "בוחרים אותן, השאר באי-סדר מלא"),
        ("לפחות נקודת שבת אחת", "הכל פחות אי-סדר מלא"),
        ("קידומת קבועה", "שני חלקים, כל אחד אי-סדר מלא")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: בדיוק כמה נקודות שבת? בוחרים אותן, ואת כל השאר מסדרים באי-סדר מלא.", do=show("t-r0", "r-1")),
    P("לפחות נקודת שבת אחת הוא המשלים של אי-סדר מלא.", do=show("t-r1")),
    P("ובאי-סדר מלא עם קבוצה קבועה בהתחלה: כל חלק הוא אי-סדר מלא בגודל שלו, ומכפילים.", do=show("t-r2")),
    P("ואל תשכחו: גם הצד השני חייב להיות בלי נקודות שבת. נתראה ברמה הבאה.", do=show("r-2"), hold=0.6),
], stage=w.table("t", ROWS, ["מה סופרים", "איך"]),
   panel=st.card("r-1", "rule", "🔑 השאר: אי-סדר מלא, לא סידור חופשי")
         + st.card("r-2", "trap", "⚠️ מכפילים את שני החלקים, לא מחברים"))

VIDEO = Video("P07", "perm_ie", "נקודות שבת וקידומת קבועה", [title, idea, ex, exam, recap], bank={})

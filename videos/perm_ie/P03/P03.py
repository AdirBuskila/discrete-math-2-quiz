# -*- coding: utf-8 -*-
"""P03 · סמיכות: הדבקה לבלוק — video script (build: tools/video/vid.py P03).

Source: courses/perm_ie/C03.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}): permutations of
{1..8} in which 1,2 are adjacent (any order) and 3 stands before 4 (2·7!/2 = 5040). No bank part fits without
answering a quiz item: 20B-A-Q2a (א1 = C03-Q2, א2 is "1 before 2", the C03-Q4 method with 7 for 6) and 25B-A-Q1b
(a C08 boss id).
Avoided on purpose: every quiz case of the perm_ie course (C03: block 1,2 in {1..6}, block 1,2,3 in {1..7}, two
blocks in {1..6}, 1 before 2 in {1..6}, block 123 with 1 first in {1..6}, Dan and Eli among 8; C04-Q5: 1,2 not
adjacent in {1..5}) and the lesson's own examples ({1..5} with 1,2 adjacent, two blocks in {1..6}). No closed formula
for a block of m elements is shown (its plug-in answers C03-Q1/Q2).
Worked examples: {1..4} with 1,2 adjacent (2·3! = 12, all 12 listed); 1 before 2 in {1..5} by the swap pairing
(5!/2 = 60). Every count is brute-forced with itertools.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide
import stage as st
import w_perm_ie as w


def adj(p, a, b):
    return abs(p.index(a) - p.index(b)) == 1


# ---------------------------------------------------------------- numbers (verified)
ADJ4 = [p for p in it.permutations(range(1, 5)) if adj(p, 1, 2)]
assert len(ADJ4) == 2 * math.factorial(3) == 12
# the listing: one row per order of the objects [12], 3, 4; left the block as 12, right as 21
ORDERS = list(it.permutations(["B", 3, 4]))
LIST = []
for o in ORDERS:
    for blk in ((1, 2), (2, 1)):
        LIST.append(tuple(x for y in o for x in (blk if y == "B" else (y,))))
assert len(LIST) == 12 and sorted(LIST) == sorted(ADJ4)

BEF5 = [p for p in it.permutations(range(1, 6)) if p.index(1) < p.index(2)]
assert len(BEF5) == math.factorial(5) // 2 == 60


def swap12(p):
    return tuple({1: 2, 2: 1}.get(x, x) for x in p)


assert all(swap12(p).index(2) < swap12(p).index(1) for p in BEF5)          # the swap sends "1 before 2" to "2 before 1"
assert len({swap12(p) for p in BEF5}) == 60 and all(swap12(swap12(p)) == p for p in BEF5)   # a bijection
PAIR = [(3, 1, 5, 2, 4), (3, 2, 5, 1, 4)]
assert swap12(PAIR[0]) == PAIR[1]

# exam (original): {1..8}, 1,2 adjacent and 3 before 4
ADJ8 = [p for p in it.permutations(range(1, 9)) if adj(p, 1, 2)]
assert len(ADJ8) == 2 * math.factorial(7) == 10080


def swap34(p):
    return tuple({3: 4, 4: 3}.get(x, x) for x in p)


GOOD = [p for p in ADJ8 if p.index(3) < p.index(4)]
assert all(adj(swap34(p), 1, 2) and swap34(p).index(4) < swap34(p).index(3) for p in GOOD)   # swap keeps 1,2 adjacent
assert len(GOOD) == len(ADJ8) // 2 == 5040 == math.factorial(7)
TRAP = math.factorial(7) // 2                                                  # forgot the inner order of the block
assert TRAP == 2520 != len(GOOD)

# ---------------------------------------------------------------- figures
OBJ4 = w.blocks("b", [["1", "2"], ["3"], ["4"]], result="$3!\\cdot2=12$")


def mark12(i, j, x):
    return "blk" if x in (1, 2) else None


LIST4 = w.perms("l", LIST, mark=mark12, cols=2)
PAIRS = w.perms("s", PAIR, mark=mark12, cols=1, tags={0: "1 לפני 2", 1: "2 לפני 1"})
OBJ8 = w.blocks("x", [["1", "2"], ["3"], ["4"], ["5"], ["6"], ["7"], ["8"]], result="$2\\cdot7!=10080$")

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>בכמה תמורות של $\\{1,2,\\dots,8\\}$ המספרים $1,2$ '
        'נמצאים <b>בסמיכות</b> (בסדר כלשהו), וגם המספר 3 נמצא <b>לפני</b> המספר 4?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור תמורות שבהן איברים מסוימים צמודים זה לזה."),
    P("נכיר את השיטה של הדבקה לבלוק, ונראה למה בדיוק מחצית מהתמורות מציבות איבר אחד לפני אחר."),
    P("ובסוף נפתור שאלה בסגנון מבחן שמשלבת את שני הרעיונות.", hold=0.4),
], stage='<div class="kicker">P03 · תמורות, אי-סדר מלא והכלה והדחה</div><h1>סמיכות: הדבקה לבלוק</h1>'
         '<p>תמורות שבהן איברים מסוימים צמודים, ותמורות שבהן איבר אחד לפני אחר.</p>', layout="title")

idea = Scene("idea", "הדבקה לבלוק", [
    P("נתחיל קטן: תמורות של אחת, שתיים, שלוש וארבע, שבהן אחת ושתיים **בסמיכות**."),
    P("בסמיכות פירושו צמודים: אין שום איבר ביניהם.", do=show("i-c1")),
    P("הרעיון: מדביקים את אחת ושתיים לבלוק אחד, וחושבים עליו כעל איבר יחיד.", do=show("b-g0")),
    P("עכשיו יש שלושה אובייקטים: הבלוק, שלוש וארבע.", do=show("b-g1", "b-g2")),
    P("את שלושתם מסדרים בשלוש עצרת, כלומר שש דרכים."),
    P("אבל בתוך הבלוק יש שני סידורים: אחת ואז שתיים, או שתיים ואז אחת.", do=show("i-r1")),
    P("לכן מכפילים בשתיים, ומקבלים שתים עשרה תמורות.", do=show("b-eq"), hold=0.3),
    P("הנה כולן. כל שורה היא סידור אחד של האובייקטים.",
      do=show("l-r0", "l-r2", "l-r4", "l-r6", "l-r8", "l-r10")),
    P("ובכל שורה הבלוק מופיע פעמיים: פעם כאחת שתיים, ופעם כשתיים אחת.",
      do=show("l-r1", "l-r3", "l-r5", "l-r7", "l-r9", "l-r11")),
    P("שש שורות, בכל אחת שתי תמורות. בדיוק שתים עשרה, ואף אחת לא נספרה פעמיים.", hold=0.3),
    P("ואם הבלוק גדול יותר, מכפילים בכל הסידורים הפנימיים שלו, לא רק בשתיים.", do=show("i-t1"), hold=0.4),
], stage=f'<div class="pm-stack">{OBJ4}{LIST4}</div>',
   panel=st.card("i-c1", "plain", "בסמיכות = צמודים, בלי איבר ביניהם")
         + st.card("i-r1", "rule", "🔑 מתכון: מדביקים לבלוק, מסדרים את האובייקטים, וכופלים בסידורים הפנימיים")
         + st.card("i-t1", "trap", "⚠️ בלוק של שלושה: $3!=6$ סידורים פנימיים, לא 2"))

ex = Scene("ex", "איבר לפני איבר", [
    P("רעיון שני: בכמה תמורות של אחת עד חמש, המספר אחת נמצא **לפני** שתיים?"),
    P("לא צמוד, רק לפניו, במקום כלשהו."),
    P("ניקח תמורה שבה אחת לפני שתיים, ונחליף בין המקומות של אחת ושל שתיים.", do=show("s-r0", "s-k0")),
    P("קיבלנו תמורה שבה שתיים לפני אחת.", do=show("s-r1", "s-k1")),
    P("ההחלפה הזאת היא התאמה חד חד ערכית ועל: כל תמורה מהסוג הראשון מקבלת בת זוג אחת מהסוג השני.", do=show("e-r1")),
    P("ואם מחליפים שוב, חוזרים בדיוק לתמורה שהתחלנו ממנה."),
    P("לכן שני הסוגים שווים בגודלם, וכל אחד הוא בדיוק חצי מכל התמורות.", do=show("e-r2")),
    P("חמש עצרת הוא מאה ועשרים, וחצי מזה הוא שישים.", do=show("e-1"), hold=0.3),
    P("שימו לב: הנימוק עובד כי ההחלפה לא קלקלה שום תנאי אחר. בשאלה הבאה זה יהיה חשוב.", do=show("e-t1"), hold=0.4),
], stage=PAIRS,
   panel=st.card("e-r1", "rule", "🔑 החלפת 1 ו-2: התאמה חד-חד-ערכית ועל בין ״1 לפני 2״ ל״2 לפני 1״")
         + st.card("e-r2", "rule", "🔑 לכן בדיוק חצי מהתמורות")
         + st.card("e-1", "plain", "$\\dfrac{5!}{2}=\\dfrac{120}{2}=60$")
         + st.card("e-t1", "trap", "⚠️ החצי נכון רק אם ההחלפה שומרת על שאר התנאים"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: תמורות של אחת עד שמונה."),
    P("התנאי הראשון: אחת ושתיים בסמיכות, בסדר כלשהו. התנאי השני: שלוש נמצא לפני ארבע.", hold=0.3),
    P("נתחיל בסמיכות. מדביקים את אחת ושתיים לבלוק.", do=show("x-g0")),
    P("יחד עם שש המספרים האחרים יש שבעה אובייקטים.", do=show("x-g1", "x-g2", "x-g3", "x-g4", "x-g5", "x-g6")),
    P("מסדרים אותם בשבע עצרת, וכופלים בשניים הסידורים של הבלוק: עשרת אלפים שמונים.", do=show("x-eq", "x-c1")),
    P("עכשיו התנאי השני. בכמה מהן שלוש לפני ארבע?"),
    P("נחליף בין שלוש לארבע. הבלוק של אחת ושתיים לא זז, ולכן הם נשארים צמודים.", do=show("x-c2")),
    P("כלומר ההחלפה מתאימה בין תמורות שבהן שלוש לפני ארבע, לבין אלה שבהן ארבע לפני שלוש."),
    P("לכן בדיוק חצי: חמשת אלפים ארבעים תמורות.", do=show("x-c3"), hold=0.4),
    P("והמלכודת: לשכוח את שני הסידורים של הבלוק, ולקבל חצי מזה.", do=show("x-tr")),
    P("ושימו לב: התשובה יצאה שבע עצרת, כי הכפל בשתיים והחלוקה בשתיים מבטלים זה את זה.", hold=0.6),
], stage=f'<div class="pm-stack">{OBJ8}'
         + st.card("x-tr", "trap", "⚠️ $\\dfrac{7!}{2}=2520$ שוכח את הסדר הפנימי של הבלוק") + "</div>",
   panel=STEM
         + st.card("x-c1", "plain", "סמיכות: $2\\cdot7!=10080$")
         + st.card("x-c2", "plain", "החלפת 3 ו-4 לא נוגעת בבלוק $\\{1,2\\}$")
         + st.card("x-c3", "plain", "$\\dfrac{10080}{2}=5040$"))

ROWS = [("איברים צמודים", "בלוק, וכפל בסידורים הפנימיים"),
        ("$x$ לפני $y$", "חצי, בזכות ההחלפה"),
        ("שניהם יחד", "בלוק, ואז חצי")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: איברים שחייבים להיות צמודים מדביקים לבלוק, ומסדרים את האובייקטים.", do=show("t-r0", "r-1")),
    P("ואז כופלים בכל הסידורים הפנימיים של כל בלוק."),
    P("״איבר לפני איבר״ הוא בדיוק חצי, כי החלפה של שניהם היא התאמה חד חד ערכית ועל.",
      say="איבר לפני איבר הוא בדיוק חצי, כי החלפה של שניהם היא התאמה חד חד ערכית ועל.", do=show("t-r1")),
    P("וכשהם מופיעים יחד, בודקים שההחלפה לא שוברת את הבלוק. נתראה ברמה הבאה.", do=show("t-r2", "r-2"), hold=0.6),
], stage=w.table("t", ROWS, ["תנאי", "מה עושים"]),
   panel=st.card("r-1", "rule", "🔑 בלוק: מדביקים, מסדרים, כופלים בסידורים הפנימיים")
         + st.card("r-2", "trap", "⚠️ החצי נכון רק כשההחלפה שומרת על שאר התנאים"))

VIDEO = Video("P03", "perm_ie", "סמיכות: הדבקה לבלוק", [title, idea, ex, exam, recap], bank={})

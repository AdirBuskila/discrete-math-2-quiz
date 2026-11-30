# -*- coding: utf-8 -*-
"""P06 · תמורות אי-סדר מלא — video script (build: tools/video/vid.py P06).

Source: courses/perm_ie/C06.js (lesson + goal). Exam anchor: 25S-A-Q5a (the definition of a derangement, and D_8 =
14833), an open question (bank key None) that no guided quiz uses; no quiz item asks for D_8.
Avoided on purpose: every quiz case of the perm_ie course (C06: D_4 by the formula, D_5 / D_6 / D_7 by the recursions,
4!−D_4, which of four permutations is a derangement; C07: fixed-point and prefix counts; 21B-B-Q1a = 5!−D_5). So the
video never computes D_4..D_7: D_8 is done by the formula alone (the recursion route would show D_7), and the
recursion is demonstrated on D_3 only. The plan's "D_5 by the formula" example was dropped because D_5 = 44 is the
answer of C06-Q2.
Worked examples: the 6 permutations of {1,2,3} with their fixed points (D_3 = 2); D_3 by the formula
(6−6+3−1 = 2) and by both recursions. Every value is brute-forced and the formula is evaluated with exact fractions.
"""
import itertools as it
import math
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_perm_ie as w


def fixed(p):
    return [i for i, x in enumerate(p) if x == i + 1]


def D(n):
    return sum(1 for p in it.permutations(range(1, n + 1)) if not fixed(p))


def formula(n):
    return math.factorial(n) * sum(Fr((-1) ** k, math.factorial(k)) for k in range(n + 1))


# ---------------------------------------------------------------- numbers (verified)
P3 = list(it.permutations((1, 2, 3)))
DER3 = [p for p in P3 if not fixed(p)]
assert DER3 == [(2, 3, 1), (3, 1, 2)] and D(3) == 2
assert sum(1 for p in P3 if len(fixed(p)) == 1) == 3 and sum(1 for p in P3 if len(fixed(p)) == 3) == 1
assert (D(1), D(2)) == (0, 1)
assert formula(3) == 6 - 6 + 3 - 1 == 2
assert (3 - 1) * (D(2) + D(1)) == 2 and 3 * D(2) + (-1) ** 3 == 2           # both recursions give D_3
# the inclusion-exclusion behind the formula: j chosen places fixed -> (n-j)! permutations, C(n,j) ways to choose
for n in range(1, 8):
    assert all(math.comb(n, j) * math.factorial(n - j) == math.factorial(n) // math.factorial(j) for j in range(n + 1))
    assert formula(n) == D(n)
# the recursion argument: n goes to place k (n-1 ways); k goes to place n (D_{n-2}) or not (D_{n-1})
for n in range(3, 8):
    assert D(n) == (n - 1) * (D(n - 1) + D(n - 2))

# exam 25S-A-Q5a
Q = BANK["25S-A-Q5a"]
assert "14833" in Q["solution"] and Q.get("correctId") is None
TERMS = [(-1) ** k * math.factorial(8) // math.factorial(k) for k in range(9)]
assert TERMS == [40320, -40320, 20160, -6720, 1680, -336, 56, -8, 1]
D8 = sum(TERMS)
assert D8 == formula(8) == D(8) == 14833
assert round(math.factorial(8) / math.e) == D8 and abs(math.factorial(8) / math.e - D8) < 0.5

# ---------------------------------------------------------------- figures
def mark_fix(i, j, x):
    return "fix" if x == j + 1 else None


TAGS = {i: ("אי-סדר מלא ✓" if not fixed(p) else "נקודות שבת: " + ", ".join(str(j + 1) for j in fixed(p)))
        for i, p in enumerate(P3)}
LIST3 = w.perms("l", P3, mark=mark_fix, cols=1, tags=TAGS, title="מקומות: 1 2 3")
FORM3 = w.terms("f", ["$D_3=3!\\left(1-1+\\frac12-\\frac16\\right)$", "$=6-6+3-1=2$"])
REC = w.terms("r", ["$D_3=2\\cdot(D_2+D_1)=2\\cdot(1+0)=2$", "$D_3=3\\cdot D_2-1=2$"])
T8 = ["$40320$", "$-\\,40320$", "$+\\,20160$", "$-\\,6720$", "$+\\,1680$", "$-\\,336$", "$+\\,56$", "$-\\,8$", "$+\\,1$"]
SUM8 = w.terms("x", T8, result="$D_8=14833$")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>א1. המונח: תמורה אי-סדר מלא.<br>'
        'א2. מצאו את מספר התמורות אי-סדר מלא של $A=\\{1,2,\\dots,8\\}$.</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר תמורות שבהן אף איבר לא נמצא במקום שלו: תמורות אי-סדר מלא."),
    P("נראה נוסחה למספר שלהן, ונוסחת נסיגה."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">P06 · תמורות, אי-סדר מלא והכלה והדחה</div><h1>תמורות אי-סדר מלא</h1>'
         '<p>מהי תמורת אי-סדר מלא, ואיך מחשבים את מספרן בנוסחה ובנסיגה.</p>', layout="title")

idea = Scene("idea", "נקודת שבת", [
    P("תמורה של $1,\\dots,n$ נכתוב כסדרה: במקום הראשון האיבר $j_1$, במקום השני $j_2$, וכן הלאה.",
      say="תמורה של אחת עד אֶן נכתוב כסדרה: במקום הראשון האיבר גֵ'יי אחת, במקום השני גֵ'יי שתיים, וכן הלאה.",
      do=show("i-c1")),
    P("אם במקום ה-$i$ יושב בדיוק האיבר $i$, המקום הזה נקרא **נקודת שבת**.",
      say="אם במקום האַיי יושב בדיוק האיבר אַיי, המקום הזה נקרא נקודת שבת.", do=show("i-c2")),
    P("תמורה בלי אף נקודת שבת נקראת **תמורת אי-סדר מלא**. את מספרן מסמנים $D_n$.",
      say="תמורה בלי אף נקודת שבת נקראת תמורת אי-סדר מלא. את מספרן מסמנים דִּי אֶן.", do=show("i-r1")),
    P("נעבור על כל שש התמורות של אחת, שתיים, שלוש, ונסמן נקודות שבת.", do=show("l-ttl")),
    P("אחת, שתיים, שלוש: כל המקומות הם נקודות שבת.", do=show("l-r0", "l-k0")),
    P("שלוש תמורות נוספות מחליפות זוג אחד בלבד, ומשאירות נקודת שבת אחת.",
      do=show("l-r1", "l-k1", "l-r2", "l-k2", "l-r5", "l-k5")),
    P("ושתיים נשארו: שתיים, שלוש, אחת, ושלוש, אחת, שתיים. בהן אף איבר לא במקומו.",
      do=show("l-r3", "l-k3", "l-r4", "l-k4")),
    P("לכן דִּי שלוש שווה שתיים.", do=show("i-1"), hold=0.4),
], stage=LIST3,
   panel=st.card("i-c1", "plain", "תמורה: $(j_1,j_2,\\dots,j_n)$")
         + st.card("i-c2", "plain", "נקודת שבת: מקום $i$ שבו $j_i=i$")
         + st.card("i-r1", "rule", "🔑 אי-סדר מלא: $j_i\\ne i$ לכל $i$. מספרן: $D_n$")
         + st.card("i-1", "plain", "$D_3=2$"))

ex = Scene("ex", "נוסחה ונסיגה", [
    P("מאיפה באה נוסחה? מהכלה והדחה. נגדיר לכל מקום את הקבוצה של התמורות שבהן הוא נקודת שבת."),
    P("אי-סדר מלא הוא תמורה שלא נמצאת באף אחת מהן: המשלים של האיחוד."),
    P("אם קובעים $j$ מקומות מסוימים, השאר מסודרים בכל דרך: $(n-j)!$ תמורות.",
      say="אם קובעים גֵ'יי מקומות מסוימים, השאר מסודרים בכל דרך: אֶן פחות גֵ'יי, עצרת, תמורות."),
    P("וכשכופלים במספר הדרכים לבחור את המקומות, מקבלים $\\frac{n!}{j!}$. מכאן הנוסחה.",
      say="וכשכופלים במספר הדרכים לבחור את המקומות, מקבלים אֶן עצרת חלקי גֵ'יי עצרת. מכאן הנוסחה.", do=show("e-r1")),
    P("נבדוק אותה על שלוש: שש פחות שש, ועוד שלוש, פחות אחת. שתיים, כמו שספרנו.", do=show("f-i0", "f-i1"), hold=0.3),
    P("ויש גם נסיגה: דִּי אֶן שווה אֶן פחות אחת, כפול הסכום של שני האיברים הקודמים.", do=show("e-r2")),
    P("הסיבה: האיבר אֶן הולך למקום כלשהו קֵיי, ויש לזה אֶן פחות אחת אפשרויות."),
    P("אם קֵיי עובר למקום אֶן, הם החליפו מקומות, ושאר האיברים הם אי-סדר מלא בגודל אֶן פחות שתיים."),
    P("ואם לא, מקום אֶן הוא מקום אסור לקֵיי, ויש אי-סדר מלא בגודל אֶן פחות אחת."),
    P("עם דִּי אחת שווה אפס ודִּי שתיים שווה אחת, מקבלים שוב דִּי שלוש שווה שתיים.", do=show("r-i0", "r-i1", "e-r3"),
      hold=0.4),
], stage=f'<div class="pm-stack">{FORM3}{REC}</div>',
   panel=st.card("e-r1", "rule", "🔑 $D_n=n!\\left(\\frac1{0!}-\\frac1{1!}+\\frac1{2!}-\\dots+\\frac{(-1)^n}{n!}\\right)$")
         + st.card("e-r2", "rule", "🔑 $D_n=(n-1)(D_{n-1}+D_{n-2})$")
         + st.card("e-r3", "plain", "וגם $D_n=nD_{n-1}+(-1)^n$, עם $D_1=0$, $D_2=1$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן. החלק הראשון: להגדיר תמורה אי-סדר מלא."),
    P("ההגדרה: תמורה של $1,\\dots,n$, שבה $j_i\\ne i$ לכל מקום $i$.",
      say="ההגדרה: תמורה של אחת עד אֶן, שבה לכל מקום אַיי, גֵ'יי אַיי שונה מאַיי.", do=show("x-c1")),
    P("החלק השני: כמה תמורות אי-סדר מלא יש לאחת עד שמונה?", hold=0.3),
    P("נציב בנוסחה. כל איבר הוא שמונה עצרת חלקי קֵיי עצרת, עם סימן מתחלף.", do=show("x-c2")),
    P("שמונה עצרת: ארבעים אלף שלוש מאות ועשרים. ואז פחות אותו מספר.", do=show("x-i0", "x-i1")),
    P("ועוד חצי ממנו: עשרים אלף מאה שישים. ופחות שישית: ששת אלפים שבע מאות ועשרים.", do=show("x-i2", "x-i3")),
    P("ועוד אלף שש מאות ושמונים, פחות שלוש מאות שלושים ושש.", do=show("x-i4", "x-i5")),
    P("ועוד חמישים ושש, פחות שמונה, ועוד אחת.", do=show("x-i6", "x-i7", "x-i8")),
    P("הסכום: ארבעה עשר אלף שמונה מאות שלושים ושלוש.", do=show("x-eq"), hold=0.4),
    P("המלכודת: לטעות בסימנים, או לשכוח את האיבר האחרון, ועוד אחת. אז יוצא מספר אחר.", do=show("x-tr")),
    P("ובדיקה מהירה: שמונה עצרת חלקי המספר אִי, מעוגל, נותן את אותו מספר. אבל במבחן כותבים את החישוב המדויק.",
      do=show("x-c3"), hold=0.6),
], stage=SUM8,
   panel=STEM
         + st.card("x-c1", "plain", "א1: $(j_1,\\dots,j_n)$ עם $j_i\\ne i$ לכל $1\\le i\\le n$")
         + st.card("x-c2", "plain", "האיבר ה-$k$: $(-1)^k\\dfrac{8!}{k!}$")
         + st.card("x-tr", "trap", "⚠️ הסימנים מתחלפים, והאיבר האחרון הוא $+\\frac{8!}{8!}=+1$")
         + st.card("x-c3", "plain", "בדיקה: $\\frac{8!}{e}\\approx14832.9$"))

ROWS = [("נקודת שבת", "$j_i=i$"),
        ("אי-סדר מלא", "אין אף נקודת שבת"),
        ("נוסחה", "$n!\\sum_k\\frac{(-1)^k}{k!}$"),
        ("נסיגה", "$(n-1)(D_{n-1}+D_{n-2})$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: נקודת שבת היא מקום שבו האיבר יושב במקומו, ובאי-סדר מלא אין אף אחת.", do=show("t-r0", "t-r1")),
    P("הנוסחה באה מהכלה והדחה: סכום עם סימנים מתחלפים של אֶן עצרת חלקי קֵיי עצרת.", do=show("t-r2", "r-1")),
    P("והנסיגה מחשבת את הטבלה צעד אחרי צעד, מדִּי אחת ודִּי שתיים.", do=show("t-r3")),
    P("ובמבחן כותבים ערך מדויק, לא קירוב. נתראה ברמה הבאה.", do=show("r-2"), hold=0.6),
], stage=w.table("t", ROWS, ["מושג", "מה זה"]),
   panel=st.card("r-1", "rule", "🔑 אי-סדר מלא = המשלים של ״יש נקודת שבת״")
         + st.card("r-2", "trap", "⚠️ $\\frac{n!}{e}$ הוא רק בדיקה. התשובה: ערך מדויק"))

VIDEO = Video("P06", "perm_ie", "תמורות אי-סדר מלא", [title, idea, ex, exam, recap], bank={"25S-A-Q5a": None})

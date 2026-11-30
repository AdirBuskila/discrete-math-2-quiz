# -*- coding: utf-8 -*-
"""P04 · משלים: "לא מופיע" ו"לא תמורה" — video script (build: tools/video/vid.py P04).

Source: courses/perm_ie/C04.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}): permutations of
{a,...,g} in which a,b are adjacent (any order) but the run "cde" does not appear (|A|−|A∩B| = 1440−48 = 1392).
Every bank candidate is a quiz twin: 22B-B-Q1a / 24B-A-Q1a / 21B-A-Q1a ("ab", "123", "abc" not appearing = C04-Q1/Q2),
23B-B-Q1a (sequences that are not permutations = C04-Q3).
Avoided on purpose: every quiz case of the perm_ie course (C04: "ab" in 6 letters, "123" in {1..6}, 5^5−5!, at least
one a in length 4 over a,b,c, 1,2 not adjacent in {1..5}, 1,2,3 adjacent but not "123" in {1..6}) and the lesson's
own examples ("ab" in 5 letters, 1,2 adjacent but 3,4 not in {1..5}). No closed formula with a plug-in that answers a
quiz item is shown.
Worked examples: length-3 sequences over {1,2,3,4} with a repeated digit (4^3−P(4,3) = 40, cross-checked by cases);
permutations of {1..5} without the run "345" (5!−3! = 114). Every count is brute-forced with itertools.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide
import stage as st
import w_perm_ie as w


def has_run(p, s):
    k = len(s)
    return any(tuple(p[i:i + k]) == tuple(s) for i in range(len(p) - k + 1))


def adj(p, a, b):
    return abs(p.index(a) - p.index(b)) == 1


# ---------------------------------------------------------------- numbers (verified)
SEQ = list(it.product(range(1, 5), repeat=3))
REP = [s for s in SEQ if len(set(s)) < 3]
assert len(SEQ) == 4 ** 3 == 64 and math.perm(4, 3) == 24 and len(REP) == 64 - 24 == 40
assert sum(1 for s in SEQ if len(set(s)) == 1) == 4                         # all three equal
assert sum(1 for s in SEQ if len(set(s)) == 2) == math.comb(3, 2) * 4 * 3 == 36   # exactly two equal
assert 4 + 36 == 40

RUN = [p for p in it.permutations(range(1, 6)) if has_run(p, (3, 4, 5))]
assert len(RUN) == math.factorial(3) == 6
NORUN = 120 - len(RUN)
assert NORUN == sum(1 for p in it.permutations(range(1, 6)) if not has_run(p, (3, 4, 5))) == 114
ADJ345 = sum(1 for p in it.permutations(range(1, 6))
             if max(p.index(x) for x in (3, 4, 5)) - min(p.index(x) for x in (3, 4, 5)) == 2)
assert ADJ345 == math.factorial(3) * math.factorial(3) == 36                  # "adjacent in any order" is a different count

# exam (original): permutations of a..g, a,b adjacent but no run "cde"
L = "abcdefg"
PER = list(it.permutations(L))
A = [p for p in PER if adj(p, "a", "b")]
AB = [p for p in A if has_run(p, "cde")]
GOOD = [p for p in A if not has_run(p, "cde")]
assert len(A) == 2 * math.factorial(6) == 1440
assert len(AB) == math.factorial(4) * 2 == 48
assert len(GOOD) == 1440 - 48 == 1392
BALL = sum(1 for p in PER if has_run(p, "cde"))
assert BALL == math.factorial(5) == 120 and 1440 - BALL == 1320 != len(GOOD)   # the trap: B is not inside A
assert any(has_run(p, "cde") and not adj(p, "a", "b") for p in PER)            # why: B has members outside A

# ---------------------------------------------------------------- figures
ALL = w.slots("u", ["4", "4", "4"], result="$4^3=64$", caption="כל הסדרות")
DIF = w.slots("d", ["4", "3", "2"], result="$4\\cdot3\\cdot2=24$", caption="בלי חזרה")
RUN5 = w.blocks("b", [["3", "4", "5"], ["1"], ["2"]], result="$3!=6$", caption="הרצף ״345״: סדר פנימי אחד בלבד")
EXA = w.blocks("x", [["a", "b"], ["c"], ["d"], ["e"], ["f"], ["g"]], result="$|A|=2\\cdot6!=1440$")
EXB = w.blocks("y", [["a", "b"], ["c", "d", "e"], ["f"], ["g"]], result="$|A\\cap B|=2\\cdot4!=48$")

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>בכמה תמורות של $\\{a,b,c,d,e,f,g\\}$ האותיות $a,b$ '
        'נמצאות <b>בסמיכות</b> (בסדר כלשהו), אך הרצף ״cde״ <b>לא</b> מופיע?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לספור את מה שלא רוצים, ולהחסיר אותו מהכל."),
    P("נשתמש בזה לשאלות של ״לא מופיע״, ״לא תמורה״, ו״תנאי אחד בלי השני״.",
      say="נשתמש בזה לשאלות של לא מופיע, לא תמורה, ותנאי אחד בלי השני."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P04 · תמורות, אי-סדר מלא והכלה והדחה</div><h1>משלים: ״לא מופיע״ ו״לא תמורה״</h1>'
         '<p>לספור את מה שלא רוצים ולהחסיר מהכל.</p>', layout="title")

idea = Scene("idea", "עקרון המשלים", [
    P("נספור סדרות באורך שלוש מהספרות אחת עד ארבע, שיש בהן ספרה שחוזרת על עצמה."),
    P("ספירה ישירה מסובכת: אולי שתי ספרות שוות, אולי שלוש, ובאילו מקומות?"),
    P("אז הופכים את השאלה: סופרים את הסדרות **בלי** חזרה, ומחסירים מהכל.", do=show("i-r1")),
    P("כל הסדרות: ארבע אפשרויות בכל מקום, כלומר ארבע בשלישית, שישים וארבע.",
      do=show("u-v0", "u-t0", "u-v1", "u-t1", "u-v2", "u-eq")),
    P("בלי חזרה: ארבע, ואז שלוש, ואז שתיים. עשרים וארבע.",
      do=show("d-v0", "d-t0", "d-v1", "d-t1", "d-v2", "d-eq")),
    P("לכן יש שישים וארבע פחות עשרים וארבע, כלומר ארבעים סדרות עם חזרה.", do=show("i-1"), hold=0.3),
    P("נבדוק בספירה ישירה. שלוש ספרות שוות: ארבע סדרות.", do=show("i-2")),
    P("בדיוק שתיים שוות: בוחרים את שני המקומות שלהן, את הספרה שלהן, ואת הספרה השונה."),
    P("שלוש, כפול ארבע, כפול שלוש: שלושים ושש. ועם הארבע, ארבעים. אותה תשובה.", hold=0.4),
], stage=f'<div class="pm-stack">{ALL}{DIF}</div>',
   panel=st.card("i-r1", "rule", "🔑 משלים: $|\\overline{A}|=|U|-|A|$")
         + st.card("i-1", "plain", "$64-24=40$")
         + st.card("i-2", "plain", "בדיקה: $4+3\\cdot4\\cdot3=4+36=40$"))

ex = Scene("ex", "רצף שלא מופיע", [
    P("דוגמה שנייה: בכמה תמורות של אחת עד חמש **לא** מופיע הרצף שלוש, ארבע, חמש?"),
    P("רצף פירושו בדיוק הסדר הזה, צמוד: שלוש, מיד אחריו ארבע, ומיד אחריו חמש.", do=show("e-c1")),
    P("נספור את המשלים: תמורות שבהן הרצף **כן** מופיע. מדביקים אותו לבלוק.", do=show("b-g0")),
    P("יחד עם אחת ושתיים יש שלושה אובייקטים, ושלוש עצרת סידורים שלהם.", do=show("b-g1", "b-g2")),
    P("ובתוך הבלוק אין מה לסדר: הסדר שלו קבוע. לכן שש תמורות בלבד.", do=show("b-eq"), hold=0.3),
    P("מכל מאה ועשרים התמורות מחסירים שש, ונשארות מאה ארבע עשרה.", do=show("e-1"), hold=0.3),
    P("והמלכודת: לכפול בשלוש עצרת, כאילו כתוב ״שלוש, ארבע וחמש בסמיכות, בסדר כלשהו״.",
      say="והמלכודת: לכפול בשלוש עצרת, כאילו כתוב שלוש, ארבע וחמש בסמיכות, בסדר כלשהו.", do=show("e-t1")),
    P("רצף הוא סדר אחד בלבד. ״בסמיכות״ בלי סדר נותן גם את כל שאר הסידורים.",
      say="רצף הוא סדר אחד בלבד. בסמיכות בלי סדר נותן גם את כל שאר הסידורים.", hold=0.4),
], stage=RUN5,
   panel=st.card("e-c1", "plain", "רצף ״345״: 3, מיד אחריו 4, מיד אחריו 5")
         + st.card("e-1", "plain", "$5!-3!=120-6=114$")
         + st.card("e-t1", "trap", "⚠️ רצף: סדר פנימי אחד. ״בסמיכות״: כל הסידורים"))

exam = Scene("exam", "תנאי אחד בלי השני", [
    P("ועכשיו שאלה בסגנון מבחן, על תמורות של שבע האותיות אֵיי עד גִ'י."),
    P("אֵיי ובִּי בסמיכות, בסדר כלשהו, **אבל** הרצף סִי, דִּי, אִי לא מופיע.", hold=0.3),
    P("נסמן ב-$A$ את התמורות שבהן אֵיי ובִּי צמודות. בלוק אחד ועוד חמש אותיות: שש עצרת, כפול שתיים.",
      say="נסמן באֵיי את התמורות שבהן אֵיי ובִּי צמודות. בלוק אחד ועוד חמש אותיות: שש עצרת, כפול שתיים.",
      do=show("x-g0", "x-g1", "x-g2", "x-g3", "x-g4", "x-g5", "x-eq")),
    P("כלומר אלף ארבע מאות וארבעים.", do=show("x-c1")),
    P("ונסמן ב-$B$ את התמורות שבהן הרצף מופיע. אנחנו רוצים את מה שב-$A$ ולא ב-$B$.",
      say="ונסמן בבִּי את התמורות שבהן הרצף מופיע. אנחנו רוצים את מה שבאֵיי ולא בבִּי."),
    P("מה צריך להחסיר? רק את התמורות שנמצאות **בשתיהן**: החיתוך.", do=show("x-r1")),
    P("בחיתוך יש שני בלוקים: אֵיי בִּי בשני סדרים, וסִי דִּי אִי בסדר אחד. ועוד אֶף וגִ'י.",
      do=show("y-g0", "y-g1", "y-g2", "y-g3")),
    P("ארבעה אובייקטים: ארבע עצרת, כפול שתיים. ארבעים ושמונה.", do=show("y-eq")),
    P("התשובה: אלף ארבע מאות וארבעים, פחות ארבעים ושמונה. אלף שלוש מאות תשעים ושתיים.", do=show("x-c2"), hold=0.4),
    P("והמלכודת: להחסיר את **כל** התמורות עם הרצף, מאה ועשרים.", do=show("x-tr")),
    P("אבל ברבות מהן אֵיי ובִּי לא צמודות, והן בכלל לא נספרו ב-$A$. מחסירים רק את החיתוך.",
      say="אבל ברבות מהן אֵיי ובִּי לא צמודות, והן בכלל לא נספרו באֵיי. מחסירים רק את החיתוך.", hold=0.6),
], stage=f'<div class="pm-stack">{EXA}{EXB}'
         + st.card("x-tr", "trap", "⚠️ $1440-5!$: $B$ לא מוכלת ב-$A$") + "</div>",
   panel=STEM
         + st.card("x-c1", "plain", "$A$: $a,b$ בסמיכות")
         + st.card("x-r1", "rule", "🔑 $|A|-|A\\cap B|$: ב-$A$ אך לא ב-$B$")
         + st.card("x-c2", "plain", "$1440-48=1392$"))

ROWS = [("״יש חזרה״, ״לפחות אחד״", "הכל פחות ״אין בכלל״"),
        ("״הרצף לא מופיע״", "הכל פחות הבלוק בסדר קבוע"),
        ("״$A$ אך לא $B$״", "$|A|-|A\\cap B|$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: כשקשה לספור ישירות, סופרים את המשלים ומחסירים מהכל.", do=show("t-r0", "r-1")),
    P("רצף שלא מופיע: מחסירים את התמורות עם הבלוק, והבלוק בסדר אחד בלבד.", do=show("t-r1")),
    P("ותנאי אחד בלי השני: מחסירים רק את החיתוך, את מה שמקיים את שניהם.", do=show("t-r2")),
    P("וכשהקבוצה השנייה מוכלת בראשונה, החיתוך הוא כל הקבוצה השנייה. נתראה ברמה הבאה.", do=show("r-2"), hold=0.6),
], stage=w.table("t", ROWS, ["השאלה", "מה סופרים"]),
   panel=st.card("r-1", "rule", "🔑 $|\\overline{A}|=|U|-|A|$")
         + st.card("r-2", "trap", "⚠️ מחסירים רק מה שבאמת נספר: את החיתוך"))

VIDEO = Video("P04", "perm_ie", "משלים: \"לא מופיע\" ו\"לא תמורה\"", [title, idea, ex, exam, recap], bank={})

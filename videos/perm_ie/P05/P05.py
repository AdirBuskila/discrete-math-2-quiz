# -*- coding: utf-8 -*-
"""P05 · הכלה והדחה — video script (build: tools/video/vid.py P05).

Source: courses/perm_ie/C05.js (lesson + goal). Exam anchor: 20B-A-Q3a (numbers in 1..100 divisible by none of
3, 5, 7: 100−67+12−0 = 45), an open question (bank key None) that no guided quiz uses. It is not a content twin of any
quiz item: C05-Q2 is 2 or 3 (union), C05-Q6 is 2, 3 or 5 (union), and the boss items are adjacency/subset/derangement
counts. 25S-A-Q2a (another "none of three" range question) is left to P08.
Avoided on purpose: every quiz case of the perm_ie course (C05: |A∪B| from 30,25,10; 2 or 3 in 1..100; 1,2 or 3,4
adjacent in {1..6}; size-4 subsets of {1..7} with 1,2 or 6,7; neither adjacency in {1..6}; 2, 3 or 5 in 1..100;
C08: 24B-B-Q2a, 24B-A-Q2b) and the lesson's own examples (adjacency in {1..5}, 4 or 6 in 1..100).
Worked examples: 1..60 divisible by 2 or 5 (30+12−6 = 36); size-3 subsets of {1..6} containing 1 or 2
(10+10−4 = 16, cross-checked by the complement 20−4). Every count is brute-forced.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_perm_ie as w

# ---------------------------------------------------------------- numbers (verified)
R60 = range(1, 61)
A2 = {x for x in R60 if x % 2 == 0}
A5 = {x for x in R60 if x % 5 == 0}
assert (len(A2), len(A5), len(A2 & A5)) == (60 // 2, 60 // 5, 60 // 10) == (30, 12, 6)
assert len(A2 | A5) == 30 + 12 - 6 == 36
assert (len(A2 - A5), len(A5 - A2)) == (24, 6) and 24 + 6 + 6 == 36

SUB = list(it.combinations(range(1, 7), 3))
S1 = [s for s in SUB if 1 in s]
S2 = [s for s in SUB if 2 in s]
S12 = [s for s in SUB if 1 in s and 2 in s]
assert (len(S1), len(S2), len(S12)) == (math.comb(5, 2), math.comb(5, 2), math.comb(4, 1)) == (10, 10, 4)
assert len([s for s in SUB if 1 in s or 2 in s]) == 10 + 10 - 4 == 16 == math.comb(6, 3) - math.comb(4, 3)
assert 10 + 10 == 20 == len(SUB)                     # the trap 10+10 would claim that every subset qualifies

# exam 20B-A-Q3a
Q = BANK["20B-A-Q3a"]
assert "45" in Q["solution"] and Q.get("correctId") is None
U = range(1, 101)
M = {d: {x for x in U if x % d == 0} for d in (3, 5, 7)}
assert [len(M[d]) for d in (3, 5, 7)] == [100 // 3, 100 // 5, 100 // 7] == [33, 20, 14]
assert [len(M[a] & M[b]) for a, b in ((3, 5), (3, 7), (5, 7))] == [100 // 15, 100 // 21, 100 // 35] == [6, 4, 2]
assert len(M[3] & M[5] & M[7]) == 100 // 105 == 0
UNION = len(M[3] | M[5] | M[7])
assert UNION == 67 - 12 + 0 == 55
NONE = sum(1 for x in U if all(x % d for d in (3, 5, 7)))
assert NONE == 100 - UNION == 100 - 67 + 12 - 0 == 45
assert 100 - 67 == 33 != NONE                        # the trap: stopping after the singles

# ---------------------------------------------------------------- figures
V60 = w.venn("v", {"A": "מתחלקים ב-2", "B": "מתחלקים ב-5"}, {"a": "24", "b": "6", "ab": "6"}, w=640)
SUBT = w.terms("s", ["$\\binom52$", "$+$", "$\\binom52$", "$-$", "$\\binom41$", "$=$", "$10+10-4=16$"])
EROWS = [("$|A_1|$: מתחלקים ב-3", "$33$"), ("$|A_2|$: מתחלקים ב-5", "$20$"), ("$|A_3|$: מתחלקים ב-7", "$14$"),
         ("$|A_1\\cap A_2|$: ב-15", "$6$"), ("$|A_1\\cap A_3|$: ב-21", "$4$"), ("$|A_2\\cap A_3|$: ב-35", "$2$"),
         ("$|A_1\\cap A_2\\cap A_3|$: ב-105", "$0$")]
ETAB = w.table("t", EROWS, ["קבוצה", "גודל"])

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>כמה מספרים מהקבוצה $\\{{1,2,\\dots,100\\}}$ '
        '<b>אינם</b> מתחלקים ב-3 או ב-5 או ב-7?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לספור איחוד של כמה תנאים: ״לפחות אחד מהם״, או ״אף אחד מהם״.",
      say="בסרטון הזה נלמד לספור איחוד של כמה תנאים: לפחות אחד מהם, או אף אחד מהם."),
    P("הכלי הוא עקרון ההכלה וההדחה, לשתי קבוצות ולשלוש."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">P05 · תמורות, אי-סדר מלא והכלה והדחה</div><h1>הכלה והדחה</h1>'
         '<p>לספור איחוד של תנאים: ״לפחות אחד מהם״ או ״אף אחד מהם״, בשתיים ובשלוש קבוצות.</p>', layout="title")

idea = Scene("idea", "שתי קבוצות", [
    P("כמה מספרים מאחת עד שישים מתחלקים בשתיים **או** בחמש?"),
    P("המתחלקים בשתיים: שישים חלקי שתיים, כלומר שלושים.", do=show("i-1")),
    P("המתחלקים בחמש: שישים חלקי חמש, כלומר שתים עשרה."),
    P("אבל שלושים ועוד שתים עשרה זו טעות. למה?", hold=0.3),
    P("כי מספר כמו עשר, או עשרים, מתחלק בשניהם. הוא נספר פעמיים.", do=show("v-ab")),
    P("מספר מתחלק בשתיים ובחמש בדיוק כשהוא מתחלק בעשר. יש שישה כאלה.", do=show("i-2")),
    P("בציור: עשרים וארבעה מתחלקים רק בשתיים, ושישה רק בחמש.", do=show("v-a", "v-b")),
    P("כשמחברים שלושים ושתים עשרה, השישה שבאמצע נכנסים פעמיים. לכן מחסירים אותם פעם אחת.", do=show("i-r1")),
    P("שלושים ועוד שתים עשרה פחות שש: שלושים ושישה מספרים.", do=show("i-3"), hold=0.4),
], stage=V60,
   panel=st.card("i-1", "plain", "$|A|=\\lfloor60/2\\rfloor=30$, $|B|=\\lfloor60/5\\rfloor=12$")
         + st.card("i-2", "plain", "$|A\\cap B|$: מתחלקים ב-10, $\\lfloor60/10\\rfloor=6$")
         + st.card("i-r1", "rule", "🔑 $|A\\cup B|=|A|+|B|-|A\\cap B|$")
         + st.card("i-3", "plain", "$30+12-6=36$"))

ex = Scene("ex", "תתי-קבוצות", [
    P("אותו רעיון עובד על כל דבר שסופרים. נספור תתי-קבוצות בגודל שלוש של אחת עד שש, שמכילות את אחת **או** את שתיים."),
    P("מכילות את אחת: אחת כבר בפנים, ובוחרים עוד שניים מחמשת האחרים. עשר.", do=show("s-i0")),
    P("מכילות את שתיים: גם כן עשר.", do=show("s-i1", "s-i2")),
    P("החיתוך: מכילות את שניהם. בוחרים רק עוד איבר אחד מתוך ארבעה: ארבע.", do=show("s-i3", "s-i4")),
    P("עשר ועוד עשר פחות ארבע: שש עשרה.", do=show("s-i5", "s-i6"), hold=0.3),
    P("ובלי ההדחה היינו מקבלים עשרים, כלומר כל תתי-הקבוצות. אבל שלוש, ארבע, חמש לא מכילה אף אחד מהם.",
      do=show("e-t1")),
    P("ובדיקה דרך המשלים: עשרים, פחות ארבע שאין בהן לא אחת ולא שתיים. שוב שש עשרה.", do=show("e-1"), hold=0.4),
], stage=SUBT,
   panel=st.card("e-t1", "trap", "⚠️ $10+10=20$ סופר פעמיים את 4 הקבוצות שמכילות את שניהם")
         + st.card("e-1", "plain", "בדיקה: $\\binom63-\\binom43=20-4=16$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן: כמה מספרים מאחת עד מאה **אינם** מתחלקים בשלוש, בחמש או בשבע?"),
    P("עם שלוש קבוצות: מחברים את הבודדות, מחסירים את החיתוכים בזוגות, ומוסיפים את החיתוך של שלושתן.", do=show("x-r1")),
    P("נגדיר שלוש קבוצות: המתחלקים בשלוש, בחמש ובשבע.", do=show("t-r0", "t-r1", "t-r2")),
    P("מאה חלקי שלוש, בעיגול כלפי מטה, זה שלושים ושלוש. ובאותו אופן עשרים וארבע עשרה."),
    P("ביחד שישים ושבעה.", do=show("x-1")),
    P("חיתוך של שתיים: שלוש, חמש ושבע ראשוניים, לכן מתחלק בשניים מהם פירושו מתחלק במכפלה.",
      do=show("t-r3", "t-r4", "t-r5")),
    P("חמש עשרה: שישה מספרים. עשרים ואחת: ארבעה. שלושים וחמש: שניים. ביחד שתים עשרה.", do=show("x-2")),
    P("ומתחלק בשלושתם פירושו מתחלק במאה וחמש. אין כזה עד מאה.", do=show("t-r6")),
    P("האיחוד: שישים ושבע פחות שתים עשרה ועוד אפס, כלומר חמישים וחמישה.", hold=0.3),
    P("אבל השאלה שואלת על מספרים שאינם מתחלקים. זה המשלים: מאה פחות חמישים וחמישה. ארבעים וחמישה.",
      do=show("x-3"), hold=0.4),
    P("המלכודת: לענות חמישים וחמישה, את האיחוד עצמו, ולשכוח את המילה ״אינם״.",
      say="המלכודת: לענות חמישים וחמישה, את האיחוד עצמו, ולשכוח את המילה אינם.", do=show("x-tr"), hold=0.6),
], stage=ETAB,
   panel=STEM
         + st.card("x-r1", "rule", "🔑 $+$ בודדות, $-$ זוגות, $+$ שלשה")
         + st.card("x-1", "plain", "$33+20+14=67$")
         + st.card("x-2", "plain", "$6+4+2=12$")
         + st.card("x-3", "plain", "$100-(67-12+0)=45$")
         + st.card("x-tr", "trap", "⚠️ 55 הוא האיחוד. ״אינם״: מחסירים מ-100"))

ROWS = [("שתי קבוצות", "$|A|+|B|-|A\\cap B|$"),
        ("שלוש קבוצות", "$+$ בודדות $-$ זוגות $+$ שלשה"),
        ("״אף אחד מהם״", "הכל פחות האיחוד")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: ״או״ ו״לפחות אחד״ הם איחוד. מחברים את הקבוצות, ומחסירים את מה שנספר פעמיים.",
      say="לסיכום: או, ולפחות אחד, הם איחוד. מחברים את הקבוצות, ומחסירים את מה שנספר פעמיים.", do=show("u-r0", "r-1")),
    P("בשלוש קבוצות: מוסיפים בודדות, מחסירים זוגות, ומוסיפים את החיתוך של שלושתן.", do=show("u-r1")),
    P("את כל חיתוך מחשבים לבד. בכפולות, החיתוך הוא הכפולות של הכפולה המשותפת הקטנה ביותר.", do=show("r-2")),
    P("ו״אף אחד מהם״ הוא המשלים של האיחוד. נתראה ברמה הבאה.",
      say="ואף אחד מהם, הוא המשלים של האיחוד. נתראה ברמה הבאה.", do=show("u-r2"), hold=0.6),
], stage=w.table("u", ROWS, ["מה סופרים", "איך"]),
   panel=st.card("r-1", "rule", "🔑 $|A\\cup B|=|A|+|B|-|A\\cap B|$")
         + st.card("r-2", "trap", "⚠️ חיתוך של ״מתחלק ב-$a$ וב-$b$״: כפולות של $\\mathrm{lcm}(a,b)$"))

VIDEO = Video("P05", "perm_ie", "הכלה והדחה", [title, idea, ex, exam, recap], bank={"20B-A-Q3a": None})

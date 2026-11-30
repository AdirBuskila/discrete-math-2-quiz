# -*- coding: utf-8 -*-
"""P08 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py P08).

Source: courses/perm_ie/C08.js (boss: lesson + goal). A walkthrough of three exam-level questions:
  1. 20B-A-Q1a (definition of a permutation; permutations of {1..5} starting with 1 or 2: 2·4! = 48),
  2. 25S-A-Q2a (numbers in 100..300 divisible by none of 11, 6, 5: 201−93+14−0 = 122),
  3. an original "בסגנון מבחן" part: derangements of {1..8} with 1,2,3 in the first three places (D_3·D_5 = 88).
Both bank anchors are open questions (bank key None), not quiz/boss ids, and no quiz item is a content twin of them
(C02-Q1 is "starts with 7" in {1..7}; C05-Q2/Q6 are unions in 1..100 starting at 1). The original part is none of the
C07 / C08 prefix cases (1234 in {1..6}, {1..7}, {1..8}; 12 and 123 in {1..7}); it uses D_5 = 44 as the value from
the table that the C08 lesson itself hands out (it is not recomputed on screen).
Avoided on purpose: every C08 boss item (24B-B-Q2a, 24B-A-Q2b, 24B-C-Q1a, 25B-A-Q1b, 24B-A-Q2a, 25B-B-Q1b) and every
quiz case of the earlier levels. Every count is brute-forced.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_perm_ie as w


def fixed(p):
    return [i for i, x in enumerate(p) if x == i + 1]


def D(n):
    return sum(1 for p in it.permutations(range(1, n + 1)) if not fixed(p))


# ---------------------------------------------------------------- numbers (verified)
Q1 = BANK["20B-A-Q1a"]
assert "48" in Q1["solution"] and Q1.get("correctId") is None
G1 = [p for p in it.permutations(range(1, 6)) if p[0] in (1, 2)]
assert len(G1) == 2 * math.factorial(4) == w.product("24321") == 48
assert 2 * math.factorial(5) == 240 != 48                                 # the trap: 2·5!

Q2 = BANK["25S-A-Q2a"]
assert "122" in Q2["solution"] and Q2.get("correctId") is None
U = range(100, 301)


def cnt(d):
    return sum(1 for x in U if x % d == 0)


assert len(U) == 201
assert [cnt(d) for d in (11, 6, 5)] == [300 // 11 - 99 // 11, 300 // 6 - 99 // 6, 300 // 5 - 99 // 5] == [18, 34, 41]
assert [math.lcm(*p) for p in ((11, 6), (11, 5), (6, 5))] == [66, 55, 30] and math.lcm(11, 6, 5) == 330
assert [cnt(66), cnt(55), cnt(30), cnt(330)] == [3, 4, 7, 0]
NONE2 = sum(1 for x in U if x % 11 and x % 6 and x % 5)
assert NONE2 == 201 - (18 + 34 + 41) + (3 + 4 + 7) - 0 == 122
assert 300 // 6 == 50 and 50 != 34                                       # the trap: counting multiples from 1, not 100

G3 = [p for p in it.permutations(range(1, 9)) if not fixed(p) and set(p[:3]) == {1, 2, 3}]
assert (D(3), D(5)) == (2, 44)
assert len(G3) == D(3) * D(5) == 88
assert D(3) + D(5) == 46 and D(8) != 88                                  # traps: adding, or all derangements

# ---------------------------------------------------------------- figures
S1 = w.slots("a", ["2", "4", "3", "2", "1"], fixed=(0,), labels=["1 או 2", "2", "3", "4", "5"],
             result="$2\\cdot4!=48$")
ROWS2 = [("$|U|$", "$201$"), ("ב-11", "$27-9=18$"), ("ב-6", "$50-16=34$"), ("ב-5", "$60-19=41$"),
         ("ב-66, ב-55, ב-30", "$3,\\ 4,\\ 7$"), ("ב-330", "$0$")]
T2 = w.table("t", ROWS2, ["מתחלקים", "כמה"])
S3 = w.blocks("x", [["1", "2", "3"], ["4", "5", "6", "7", "8"]], result="$D_3\\cdot D_5=2\\cdot44=88$")

STEM1 = (f'<div class="qstem"><span class="qid">{Q1["id"]}</span>א1. המונח: תמורה של קבוצה.<br>'
         'א2. כמה תמורות של $\\{1,2,3,4,5\\}$ מתחילות ב-1 או ב-2?</div>')
STEM2 = (f'<div class="qstem"><span class="qid">{Q2["id"]}</span>$U=\\{{100,101,\\dots,300\\}}$. כמה מספרים מ-$U$ '
         '<b>לא</b> מתחלקים ב-11, וגם לא ב-6, וגם לא ב-5?</div>')
STEM3 = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>כמה תמורות אי-סדר מלא של $\\{1,\\dots,8\\}$ יש, '
         'שבהן $1,2,3$ נמצאים בשלושת המקומות הראשונים?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זו רמת הבוס של הקורס: שאלות ברמת מבחן, משלושה נושאים."),
    P("מקום מוגבל בתמורה, הכלה והדחה על טווח של מספרים, ואי-סדר מלא עם קבוצה קבועה בהתחלה."),
    P("לפני כל שאלה נשאל: איזה כלי מתאים כאן?", hold=0.4),
], stage='<div class="kicker">P08 · תמורות, אי-סדר מלא והכלה והדחה</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>שאלות מבחן שמשלבות מקום מוגבל, הכלה והדחה ואי-סדר מלא.</p>', layout="title")

q1 = Scene("q1", "שאלה 1: מקום מוגבל", [
    P("שאלה ראשונה, ממבחן. קודם הגדרה: מהי תמורה של קבוצה?"),
    P("תמורה של קבוצה בת אֶן איברים היא סדרה בלי חזרות של כל האיברים שלה.", do=show("a-c1")),
    P("ועכשיו: כמה תמורות של אחת עד חמש מתחילות באחת או בשתיים?", hold=0.3),
    P("המקום הראשון מוגבל, לכן ממלאים אותו קודם: שתי אפשרויות.", do=show("a-v0")),
    P("ארבעת המקומות האחרים מקבלים את ארבעת האיברים שנשארו, בכל סדר.",
      do=show("a-t0", "a-v1", "a-t1", "a-v2", "a-t2", "a-v3", "a-t3", "a-v4")),
    P("זו תמורה שלהם: ארבע עצרת, עשרים וארבע. סך הכל ארבעים ושמונה.", do=show("a-eq"), hold=0.3),
    P("המלכודת: לכתוב שתיים כפול חמש עצרת. אבל איבר אחד כבר במקום הראשון, ונשארו רק ארבעה.",
      do=show("a-tr"), hold=0.5),
], stage=f'<div class="pm-stack">{S1}' + st.card("a-tr", "trap", "⚠️ לא $2\\cdot5!$: נשארו 4 איברים") + "</div>",
   panel=STEM1 + st.card("a-c1", "plain", "תמורה: סדרה בלי חזרות של <b>כל</b> האיברים"))

q2 = Scene("q2", "שאלה 2: הכלה והדחה", [
    P("שאלה שנייה, ממבחן: המספרים ממאה עד שלוש מאות."),
    P("כמה מהם לא מתחלקים באחת עשרה, וגם לא בשש, וגם לא בחמש?", hold=0.3),
    P("״וגם לא״ על שלושה תנאים: זה המשלים של האיחוד. הכלה והדחה.",
      say="וגם לא, על שלושה תנאים: זה המשלים של האיחוד. הכלה והדחה.", do=show("b-r1")),
    P("קודם הגודל: ממאה עד שלוש מאות יש מאתיים ואחד מספרים. לא מאתיים.", do=show("t-r0")),
    P("כמה מתחלקים באחת עשרה? הכפולות עד שלוש מאות, פחות הכפולות עד תשעים ותשע.", do=show("b-c1")),
    P("עשרים ושבע פחות תשע: שמונה עשרה. ובאותה דרך: שלושים וארבע בשש, וארבעים ואחת בחמש.",
      do=show("t-r1", "t-r2", "t-r3")),
    P("ועכשיו החיתוכים. שש איננו ראשוני, לכן לוקחים את הכפולה המשותפת הקטנה ביותר.", do=show("b-c2")),
    P("שש וחמש: שלושים. אחת עשרה ושש: שישים ושש. אחת עשרה וחמש: חמישים וחמש."),
    P("בטווח יש שלוש, ארבע ושבע כפולות שלהן. ושל שלוש מאות שלושים אין אף אחת.", do=show("t-r4", "t-r5")),
    P("מאתיים ואחת, פחות תשעים ושלוש, ועוד ארבע עשרה, פחות אפס: מאה עשרים ושתיים.", do=show("b-c3"), hold=0.4),
    P("המלכודת: לספור כפולות מאחת. בשש, למשל, יש חמישים עד שלוש מאות, אבל רק שלושים וארבע מהן בטווח.",
      do=show("b-tr"), hold=0.5),
], stage=T2,
   panel=STEM2
         + st.card("b-r1", "rule", "🔑 $|U|-$ בודדות $+$ זוגות $-$ שלשה")
         + st.card("b-c1", "plain", "$\\lfloor300/d\\rfloor-\\lfloor99/d\\rfloor$")
         + st.card("b-c2", "plain", "חיתוך: כפולות של $\\mathrm{lcm}$")
         + st.card("b-c3", "plain", "$201-93+14-0=122$")
         + st.card("b-tr", "trap", "⚠️ הטווח מתחיל ב-100: מחסירים את הכפולות עד 99"))

q3 = Scene("q3", "שאלה 3: קידומת קבועה", [
    P("שאלה שלישית, בסגנון מבחן: תמורות אי-סדר מלא של אחת עד שמונה."),
    P("ובנוסף, אחת, שתיים ושלוש נמצאים בשלושת המקומות הראשונים.", hold=0.3),
    P("אז ארבע עד שמונה נמצאים בחמשת המקומות האחרונים. התמורה מתפרקת לשני חלקים.", do=show("x-g0", "x-g1")),
    P("בהתחלה: אחת, שתיים, שלוש, ואף אחד מהם לא במקומו. אי-סדר מלא של שלושה: שתיים.", do=show("c-1")),
    P("בסוף: חמשת האחרים, וגם הם לא במקומם. אי-סדר מלא של חמישה.", do=show("c-2")),
    P("מהטבלה, דִּי חמש שווה ארבעים וארבע."),
    P("החלקים בלתי תלויים, לכן כופלים: שתיים כפול ארבעים וארבע, שמונים ושמונה.", do=show("x-eq"), hold=0.4),
    P("המלכודות: לחבר במקום לכפול, או לענות את כל תמורות אי-הסדר המלא של שמונה.", do=show("c-tr")),
    P("ובדיקה: התשובה קטנה בהרבה ממספר כל התמורות, כמו שצריך.", hold=0.5),
], stage=S3,
   panel=STEM3
         + st.card("c-1", "plain", "מקומות 1-3: $D_3=2$")
         + st.card("c-2", "plain", "מקומות 4-8: $D_5=44$")
         + st.card("c-tr", "trap", "⚠️ לא $D_3+D_5$ ולא $D_8$"))

ROWS = [("מקום מוגבל", "ממלאים אותו ראשון"),
        ("״אף אחד מהתנאים״", "המשלים של האיחוד"),
        ("טווח שלא מתחיל ב-1", "$\\lfloor b/d\\rfloor-\\lfloor (a-1)/d\\rfloor$"),
        ("אי-סדר מלא עם קידומת", "מכפלה של שני אי-סדר מלא")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: מקום מוגבל ממלאים ראשון, ואת השאר בתמורה של מה שנשאר.", do=show("u-r0")),
    P("״אף אחד מהתנאים״ הוא המשלים של האיחוד, וכל חיתוך מחשבים לבד.",
      say="אף אחד מהתנאים, הוא המשלים של האיחוד, וכל חיתוך מחשבים לבד.", do=show("u-r1")),
    P("בטווח שלא מתחיל באחת, מחסירים את הכפולות שלפני הטווח.", do=show("u-r2")),
    P("ואי-סדר מלא עם קבוצה קבועה בהתחלה: מכפילים את שני החלקים. בהצלחה במבחן!", do=show("u-r3", "r-1"), hold=0.6),
], stage=w.table("u", ROWS, ["מצב", "מה עושים"]),
   panel=st.card("r-1", "rule", "🔑 לפני כל שאלה: לזהות את הכלי, ובסוף לבדוק שהתשובה קטנה מגודל המרחב"))

VIDEO = Video("P08", "perm_ie", "בוס: שאלות מבחן אמיתיות", [title, q1, q2, q3, recap],
              bank={"20B-A-Q1a": None, "25S-A-Q2a": None})

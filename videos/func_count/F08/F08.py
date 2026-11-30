# -*- coding: utf-8 -*-
"""F08 · בוס: שאלות מבחן — walkthrough video script (build: tools/video/vid.py F08).

Source: courses/func_count/C08.js (boss level). Every function-counting bank question is a quiz/boss id or a twin of
one (the boss quiz itself holds 21B-A-Q4b, 22B-B-Q3b, 23B-A-Q1a, 25B-A-Q6b, 25B-A-Q2c), so the walkthrough is three
original "בסגנון מבחן" parts (bank={}):
  (1) onto f:{1,…,7}→{1,…,4} with f^{-1}({4}) = {7}: 1·Sur(6,3) = 540 (traps: 3^6 = 729, forgetting "onto");
  (2) increasing (not strictly) f:{1,…,4}→{1,…,6} with f(2) = 3: 3·C(5,2) = 30;
  (3) f:{1,…,5}→{1,…,5} not injective with f(1) = 1: 5^4 − 4! = 601 (trap: 5^4 − 5! = 505).
The plan's 20B-A-Q2b ב2 was not used: its ב1 is the P02 quiz item (abcd then xyz), and solving ב2 builds exactly
that count. Part (1) avoids the quiz numbers Sur(4,3) = 36 and Sur(5,3) = 150 (C04) and 22B-B-Q3b's set-up.
Every number is brute-forced.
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


def winc(f):
    return all(a <= b for a, b in zip(f, f[1:]))


def sur(m, n):
    return sum((-1) ** k * math.comb(n, k) * (n - k) ** m for k in range(n + 1))


# ---------------------------------------------------------------- numbers (verified)
Q1 = sum(1 for f in funcs(7, 4) if set(f) == {1, 2, 3, 4} and {i + 1 for i, v in enumerate(f) if v == 4} == {7})
assert Q1 == sur(6, 3) == 729 - 3 * 64 + 3 * 1 == 540
assert sum(1 for g in funcs(6, 3) if set(g) == {1, 2, 3}) == 540
assert 3 ** 6 == 729                                                     # trap: the rest not required onto

Q2 = sum(1 for f in funcs(4, 6) if winc(f) and f[1] == 3)
assert Q2 == 3 * math.comb(4 + 2 - 1, 2) == 3 * 10 == 30
assert sum(1 for a in range(1, 7) if a <= 3) == 3
assert sum(1 for b, c in it.product(range(3, 7), repeat=2) if b <= c) == 10

Q3 = sum(1 for f in funcs(5, 5) if not inj(f) and f[0] == 1)
assert Q3 == 5 ** 4 - math.factorial(4) == 625 - 24 == 601
assert 5 ** 4 - math.factorial(5) == 505                                 # trap

# ---------------------------------------------------------------- figures
TOOLS = [("כל הפונקציות", "$n^m$"), ("חח״ע", "$P(n,m)$"), ("עולות ממש", "$\\binom nm$"),
         ("עולות (חלש)", "$\\binom{n+m-1}{m}$"), ("על", "$\\mathrm{Sur}(m,n)$")]
S1 = ('<div class="qstem"><span class="qid">חלק 1</span>כמה פונקציות <b>על</b> '
      '$f:\\{1,\\dots,7\\}\\to\\{1,2,3,4\\}$ מקיימות $f^{-1}(\\{4\\})=\\{7\\}$?</div>')
S2 = ('<div class="qstem"><span class="qid">חלק 2</span>כמה פונקציות <b>עולות</b> (לא בהכרח ממש) '
      '$f:\\{1,2,3,4\\}\\to\\{1,\\dots,6\\}$ מקיימות $f(2)=3$?</div>')
S3 = ('<div class="qstem"><span class="qid">חלק 3</span>כמה פונקציות $f:\\{1,\\dots,5\\}\\to\\{1,\\dots,5\\}$ '
      '<b>אינן</b> חח״ע ומקיימות $f(1)=1$?</div>')
IE6 = w.formula("a-ie", "$3^6-3\\cdot2^6+3\\cdot1^6$", "sm") + w.formula("a-eq", "$729-192+3=540$")
SL2 = pm.slots("b", ["3", "1", "10"], labels=["$f(1)$", "$f(2)=3$", "$f(3)\\le f(4)$"], fixed=(1,),
               result="$3\\cdot1\\cdot10=30$")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה סרטון הבוס של ספירת פונקציות."),
    P("נפתור שלוש שאלות בסגנון המבחן, ובכל אחת נחבר שני כלים מהרמות הקודמות."),
    P("לפני כל פתרון, נסו לעצור ולפתור לבד.", hold=0.4),
], stage='<div class="kicker">F08 · ספירת פונקציות</div><h1>בוס: שאלות בסגנון המבחן</h1>'
         '<p>על עם תנאי מקור, עולה עם ערך קבוע, ומשלים עם ערך קבוע.</p>', layout="title")

tools = Scene("tools", "ארגז הכלים", [
    P("קודם נזכיר את הכלים: כל הפונקציות, חד חד ערכיות ועולות ממש.", do=show("t-r0", "t-r1", "t-r2")),
    P("עולות לא בהכרח ממש, ופונקציות על בהכלה והדחה.", do=show("t-r3", "t-r4")),
    P("ובכל שאלה שואלים שתי שאלות: איזה סוג פונקציה זה? ומה התנאי הנוסף עושה לתחום ולטווח?", do=show("k-1"),
      hold=0.4),
], stage=pm.table("t", TOOLS, ["סוג", "כמה"]),
   panel=st.card("k-1", "rule", "🔑 קודם הסוג, אחר כך התנאי: מפצלים, מקבעים, או משלימים"))

q1 = Scene("q1", "חלק 1", [
    P("חלק ראשון: פונקציות על, מאחת עד שבע, אל אחת עד ארבע, שהמקור של ארבע הוא בדיוק שבע.", hold=0.3),
    P("המקור קובע שני דברים: שבע הולכת לארבע, ואף איבר אחר לא הולך לארבע.", do=show("a-c1")),
    P("אז החלק הראשון: לשבע יש אפשרות אחת."),
    P("והחלק השני: אחת עד שש הולכים רק לאחת, שתיים או שלוש."),
    P("ועכשיו התנאי **על**: ארבע כבר מתקבל. אבל אחת, שתיים ושלוש חייבים להתקבל מתוך אחת עד שש.",
      do=show("a-c2")),
    P("כלומר צריך פונקציה על, משישה איברים אל שלושה ערכים. הכלה והדחה:", do=show("a-ie")),
    P("שלוש בחזקת שש, פחות שלוש כפול שתיים בחזקת שש, ועוד שלוש. כלומר חמש מאות וארבעים.", do=show("a-eq"),
      hold=0.3),
    P("המלכודת: לשכוח את התנאי על ולכתוב שלוש בחזקת שש, שבע מאות עשרים ותשע.", do=show("a-t1")),
    P("אז נספרות גם פונקציות שבהן, למשל, אף איבר לא הולך לאחת.", hold=0.5),
], stage=f'<div class="fc-col">{IE6}</div>',
   panel=S1
         + st.card("a-c1", "plain", "$f(7)=4$, ו-$f(i)\\ne4$ לכל $i\\le6$")
         + st.card("a-c2", "plain", "$f:\\{1,\\dots,6\\}\\to\\{1,2,3\\}$ על")
         + st.card("a-t1", "trap", "⚠️ $3^6=729$ שוכח את ״על״"))

q2 = Scene("q2", "חלק 2", [
    P("חלק שני: פונקציות עולות, לא בהכרח ממש, מאחת עד ארבע, אל אחת עד שש, שבהן שתיים הולכת לשלוש.", hold=0.3),
    P("הערך באמצע מפצל את הפונקציה לשתי בחירות בלתי תלויות: מה שלפניו, ומה שאחריו.", do=show("b-v1", "b-c1")),
    P("לפניו: הערך של אחת קטן או שווה לשלוש. כלומר אחת, שתיים או שלוש: שלוש אפשרויות.",
      do=show("b-v0", "b-t0")),
    P("שימו לב: גם שלוש מותר, כי זו עולה לא ממש."),
    P("אחריו: הערכים של שלוש וארבע הם זוג עולה, לא ממש, מתוך שלוש עד שש. ארבעה ערכים.",
      do=show("b-c2")),
    P("זו פונקציה עולה משני איברים אל ארבעה ערכים: חמש מעל שתיים, עשר.", do=show("b-t1", "b-v2")),
    P("סך הכל: שלוש כפול עשר, שלושים.", do=show("b-eq"), hold=0.3),
    P("המלכודת: לחשוב כמו בעולה ממש, ולהוציא את הערך שלוש מהבחירות. כאן חזרה על ערך מותרת.",
      do=show("b-t"), hold=0.5),
], stage=SL2,
   panel=S2
         + st.card("b-c1", "plain", "$f(1)\\le3\\le f(3)\\le f(4)$")
         + st.card("b-c2", "plain", "$3\\le f(3)\\le f(4)\\le6$: $\\binom{4+2-1}{2}=10$")
         + st.card("b-t", "trap", "⚠️ ״עולה״ בלי ״ממש״: $f(1)=3$ מותר"))

q3 = Scene("q3", "חלק 3", [
    P("חלק שלישי: פונקציות מאחת עד חמש אל עצמה, שאינן חד חד ערכיות, ושבהן אחת הולכת לאחת.", hold=0.3),
    P("״אינן״: משלים. אבל המשלים הוא בתוך הפונקציות שבהן אחת הולכת לאחת.", do=show("c-c1")),
    P("כמה פונקציות שולחות את אחת לאחת? לאחת אפשרות אחת, ולכל אחד מהארבעה האחרים חמש: חמש בחזקת ארבע.",
      do=show("c-c2")),
    P("כמה מהן חד חד ערכיות? אחת תפוסה, ושתיים עד חמש מתחלקים בין שתיים עד חמש: ארבע עצרת.",
      do=show("c-c3")),
    P("לכן: שש מאות עשרים וחמש, פחות עשרים וארבע. כלומר שש מאות ואחת.", do=show("c-c4"), hold=0.3),
    P("המלכודת: להחסיר חמש עצרת. אבל חמש עצרת סופרת גם חד חד ערכיות שבהן אחת לא הולכת לאחת.",
      do=show("c-t1")),
    P("את המשלים לוקחים תמיד בתוך אותו עולם: אותו תנאי בשני האגפים.", hold=0.5),
], stage=S3 + st.card("c-t1", "trap", "⚠️ $5^4-5!=505$ מחסיר גם פונקציות עם $f(1)\\ne1$"),
   panel=st.card("c-c1", "plain", "עולם: $f(1)=1$")
         + st.card("c-c2", "plain", "בו: $5^4=625$")
         + st.card("c-c3", "plain", "חח״ע בו: $4!=24$")
         + st.card("c-c4", "plain", "$625-24=601$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בחלק הראשון, המקור פיצל את הפונקציה, והתנאי על נשאר בחלק השני.", do=show("r-1")),
    P("בחלק השני, ערך קבוע באמצע פיצל עולה לשתי בחירות. ובלי ממש, הערך עצמו מותר.", do=show("r-2")),
    P("ובחלק השלישי, המשלים נלקח בתוך העולם של התנאי. בהצלחה במבחן!", do=show("r-3"), hold=0.6),
], stage=st.card("r-1", "ex", "1. $f^{-1}(\\{4\\})=\\{7\\}$ ועל: $\\mathrm{Sur}(6,3)=540$")
         + st.card("r-2", "ex", "2. עולה עם $f(2)=3$: $3\\cdot10=30$")
         + st.card("r-3", "ex", "3. לא חח״ע עם $f(1)=1$: $5^4-4!=601$"),
   layout="full")

VIDEO = Video("F08", "func_count", "בוס: שאלות מבחן אמיתיות", [title, tools, q1, q2, q3, recap], bank={})

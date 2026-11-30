# -*- coding: utf-8 -*-
"""P02 · תנאי מיקום: ראשון, אחרון ואיבר חובה — video script (build: tools/video/vid.py P02).

Source: courses/perm_ie/C02.js (lesson + goal). Exam: an original "בסגנון מבחן" question (bank={}): 6 distinct
letters of A∪B, A={a,b,c,d,e}, B={x,y,z}, first and last letter from B (3·2·P(6,4)=2160).
Why not the planned anchor 21B-A-Q4a: it is a content twin of the C02-Q2 quiz item (7 elements split 4+3, first from
one part and last from the other, 4·3·5!=1440), so solving it on screen would answer C02-Q2. 20B-A-Q1a fits too but
the plan gives it to P08; 20B-A-Q2b is a twin of C02-Q3 (ב1) and planned for F08 (ב2).
Avoided on purpose: every quiz case of the perm_ie course (C02: starts with 7, odd first/even last of {1..7}, abcd
then xyz, size 4 of 6 containing 1, size 3 of 5 containing 1, 25B-B-Q5a size 5 of 8 containing 1) and the lesson's
own examples (start with 1 or 2 in {1..5}, odd first/even last of {1..5}, size 3 of 6 containing 2).
Worked examples: permutations of {1..6} with an even first and an odd last (3·3·4!=216); arrangements of size 3 of
{1..7} that contain 7 (3·P(6,2)=90, cross-checked as P(7,3)−P(6,3)). Every count is brute-forced with itertools.
"""
import itertools as it
import math
from vid import P, Scene, Video, show, hide
import stage as st
import w_perm_ie as w

# ---------------------------------------------------------------- numbers (verified)
EO = [p for p in it.permutations(range(1, 7)) if p[0] % 2 == 0 and p[-1] % 2 == 1]
assert len(EO) == 3 * 3 * math.factorial(4) == w.product("334321") == 216
# filling left to right does not work: the options for the last place depend on the middle
left_to_right = {sum(1 for x in p[1:5] if x % 2) for p in it.permutations(range(1, 7)) if p[0] % 2 == 0}
assert len(left_to_right) > 1          # how many odds the middle used up varies, so "odds left for the last" varies

WITH7 = [p for p in it.permutations(range(1, 8), 3) if 7 in p]
assert len(WITH7) == 3 * math.perm(6, 2) == 3 * 30 == 90
assert math.perm(7, 3) - math.perm(6, 3) == 210 - 120 == 90          # the complement check
assert math.perm(6, 2) == 30 and 30 != 90                             # the trap: forgetting the place of 7

# exam (original): A = {a,b,c,d,e}, B = {x,y,z}, 6 distinct letters of A ∪ B, first and last from B
A, B = "abcde", "xyz"
GOOD = [s for s in it.permutations(A + B, 6) if s[0] in B and s[-1] in B]
assert len(GOOD) == 3 * 2 * math.perm(6, 4) == 3 * 2 * 360 == 2160 == w.product("365432")
TRAP1 = 3 * 3 * math.perm(6, 4)                                       # last letter again from all of B
TRAP2 = 3 * 2 * math.factorial(6)                                     # the middle as a full permutation of 6
assert TRAP1 == 3240 and TRAP2 == 4320 and len(GOOD) not in (TRAP1, TRAP2)
assert len(set(s[0] for s in GOOD) | set(s[-1] for s in GOOD)) == 3 and all(s[0] != s[-1] for s in GOOD)

# ---------------------------------------------------------------- figures
EVOD = w.slots("e", ["3", "4", "3", "2", "1", "3"], fixed=(0, 5),
               labels=["זוגי", "2", "3", "4", "5", "אי-זוגי"], result="$3\\cdot3\\cdot4!=216$")
ARR = w.slots("r", ["3", "6", "5"], labels=["מקום ל-7", "", ""], fixed=(0,),
              result="$3\\cdot P(6,2)=3\\cdot30=90$")
SEQ = w.slots("x", ["3", "6", "5", "4", "3", "2"], fixed=(0, 5),
              labels=["מ-$B$", "2", "3", "4", "5", "מ-$B$"], result="$3\\cdot P(6,4)\\cdot2=2160$")

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$A=\\{a,b,c,d,e\\}$, $B=\\{x,y,z\\}$. '
        'כמה סדרות בנות 6 אותיות <b>שונות</b> מ-$A\\cup B$ מתחילות באות מ-$B$ ומסתיימות באות מ-$B$?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור סידורים שבהם מקום מסוים מוגבל, למשל המקום הראשון או האחרון."),
    P("ונראה גם איך סופרים חליפות שחייבות להכיל איבר מסוים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">P02 · תמורות, אי-סדר מלא והכלה והדחה</div><h1>תנאי מיקום: ראשון, אחרון ואיבר חובה</h1>'
         '<p>לספור סידורים שבהם מקום מסוים מוגבל, או שאיבר מסוים חייב להופיע.</p>', layout="title")

idea = Scene("idea", "קודם המקומות המוגבלים", [
    P("נספור תמורות של המספרים אחת עד שש, שמתחילות במספר זוגי, ומסתיימות במספר אי-זוגי."),
    P("נצייר שש משבצות. הראשונה מוגבלת, וגם האחרונה."),
    P("הכלל: ממלאים **קודם** את המקומות המוגבלים, ורק אחר כך את השאר.", do=show("i-r1")),
    P("לראשון יש שלוש אפשרויות: שתיים, ארבע או שש.", do=show("e-v0")),
    P("לאחרון יש שלוש אפשרויות: אחת, שלוש או חמש. הבחירה בראשון לא נגעה בהן.", do=show("e-v5")),
    P("נשארו ארבעה מספרים לארבעת המקומות שבאמצע, בלי שום תנאי.",
      do=show("e-v1", "e-t0", "e-t1", "e-v2", "e-t2", "e-v3", "e-t3", "e-v4", "e-t4")),
    P("זו תמורה שלהם: ארבע עצרת, כלומר עשרים וארבע."),
    P("סך הכל: שלוש כפול שלוש כפול עשרים וארבע, כלומר מאתיים שש עשרה.", do=show("e-eq"), hold=0.4),
    P("ולמה לא למלא משמאל לימין? נניח שבחרנו את הראשון ואחר כך את האמצע.", do=show("i-t1")),
    P("כמה אי-זוגיים נשארו לאחרון? זה תלוי בכמה מהם כבר הונחו באמצע."),
    P("מספר האפשרויות משתנה, ועקרון הכפל לא עובד. לכן מתחילים במוגבלים.", hold=0.4),
], stage=EVOD,
   panel=st.card("i-r1", "rule", "🔑 ממלאים קודם את המקום המוגבל ביותר, ואחר כך את השאר")
         + st.card("i-t1", "trap", "⚠️ משמאל לימין: האפשרויות לאחרון תלויות באמצע. עקרון הכפל נשבר"))

ex = Scene("ex", "איבר חובה", [
    P("דוגמה שנייה: חליפות בגודל שלוש, מתוך המספרים אחת עד שבע, שמכילות את שבע."),
    P("התנאי הוא על **איבר**, לא על מקום. שבע חייב להופיע, אבל לא נאמר איפה."),
    P("אז קודם בוחרים לו מקום: שלוש אפשרויות.", do=show("r-v0")),
    P("ואת שני המקומות הנותרים ממלאים מתוך שישה המספרים האחרים, בלי חזרות.", do=show("r-t0", "r-v1", "r-t1", "r-v2")),
    P("זו חליפה בגודל שתיים מתוך שש: שש כפול חמש, כלומר שלושים.", do=show("c-1")),
    P("ביחד: שלוש כפול שלושים, כלומר תשעים חליפות.", do=show("r-eq", "c-r1"), hold=0.3),
    P("והמלכודת: לכתוב רק שלושים, ולשכוח ששבע יכול לשבת בכל אחד משלושת המקומות.", do=show("c-t1")),
    P("נבדוק בדרך אחרת. כל החליפות בגודל שלוש מתוך שבע: מאתיים ועשר.", do=show("c-2")),
    P("אלה שאין בהן שבע: חליפות מתוך שישה מספרים בלבד, מאה ועשרים."),
    P("ההפרש הוא תשעים. אותה תשובה.", hold=0.4),
], stage=ARR,
   panel=st.card("c-1", "plain", "$P(6,2)=6\\cdot5=30$")
         + st.card("c-r1", "rule", "🔑 איבר חובה: קודם בוחרים לו מקום, ואחר כך ממלאים את שאר המקומות")
         + st.card("c-t1", "trap", "⚠️ 30 בלבד: שוכחים לבחור מקום ל-7")
         + st.card("c-2", "plain", "בדיקה: $P(7,3)-P(6,3)=210-120=90$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן. נתונות שתי קבוצות של אותיות."),
    P("באחת יש חמש אותיות, ובשנייה, שנקרא לה $B$, יש שלוש.", say="באחת יש חמש אותיות, ובשנייה, שנקרא לה בִּי, יש שלוש."),
    P("כמה סדרות של שש אותיות **שונות** מתחילות באות מ-$B$, ומסתיימות באות מ-$B$?",
      say="כמה סדרות של שש אותיות שונות מתחילות באות מבִּי, ומסתיימות באות מבִּי?", hold=0.3),
    P("שני הקצוות מוגבלים, לכן מתחילים בהם. לראשון יש שלוש אפשרויות.", do=show("x-v0")),
    P("לאחרון נשארו רק **שתיים**: האותיות שונות, ואת אחת מאותיות $B$ כבר שמנו בהתחלה.",
      say="לאחרון נשארו רק שתיים: האותיות שונות, ואת אחת מאותיות בִּי כבר שמנו בהתחלה.", do=show("x-v5", "x-c1")),
    P("נשארו שש אותיות: חמש מהקבוצה הראשונה, ועוד אות אחת מ-$B$ שלא השתמשנו בה.",
      say="נשארו שש אותיות: חמש מהקבוצה הראשונה, ועוד אות אחת מבִּי שלא השתמשנו בה."),
    P("ובאמצע יש ארבעה מקומות. לכן זו חליפה בגודל ארבע מתוך שש, ולא תמורה של כולן.",
      do=show("x-t0", "x-v1", "x-t1", "x-v2", "x-t2", "x-v3", "x-t3", "x-v4", "x-t4", "x-c2")),
    P("שש כפול חמש כפול ארבע כפול שלוש: שלוש מאות ושישים."),
    P("ולפי עקרון הכפל: שלוש, כפול שלוש מאות ושישים, כפול שתיים. כלומר אלפיים מאה ושישים.", do=show("x-eq"), hold=0.4),
    P("יש כאן שתי מלכודות. הראשונה: לתת לאחרון שוב שלוש אפשרויות.", do=show("x-tr")),
    P("השנייה: לכתוב שש עצרת לאמצע, אף על פי שיש בו רק ארבעה מקומות.", hold=0.6),
], stage=f'<div class="pm-stack">{SEQ}'
         + st.card("x-tr", "trap", "⚠️ לא $3\\cdot3$ לקצוות, ולא $6!$ לאמצע") + "</div>",
   panel=STEM
         + st.card("x-c1", "plain", "האותיות שונות: לאחרון נשארו 2 אותיות מ-$B$")
         + st.card("x-c2", "plain", "באמצע: 4 מקומות מתוך 6 אותיות, $P(6,4)=360$"))

ROWS = [("מקום מוגבל", "ממלאים אותו ראשון"),
        ("שני קצוות", "שניהם קודם, ואז האמצע"),
        ("איבר חובה בחליפה", "מקום לאיבר, ואז השאר")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: כשיש מקום מוגבל, ממלאים אותו ראשון, ואת השאר בעקרון הכפל.", do=show("t-r0", "r-1")),
    P("כשיש שני מקומות מוגבלים, ממלאים את שניהם, ובודקים אם הבחירה בראשון מקטינה את השני.", do=show("t-r1")),
    P("ואיבר שחייב להופיע: קודם בוחרים לו מקום, ואחר כך ממלאים את השאר.", do=show("t-r2")),
    P("ותמיד בודקים כמה מקומות נשארו באמצע: תמורה, או חליפה. נתראה ברמה הבאה.", do=show("r-2"), hold=0.6),
], stage=w.table("t", ROWS, ["מצב", "מה עושים"]),
   panel=st.card("r-1", "rule", "🔑 קודם המוגבלים, אחר כך השאר")
         + st.card("r-2", "trap", "⚠️ ״שונות״: מה שנבחר בקצה כבר לא זמין באמצע ובקצה השני"))

VIDEO = Video("P02", "perm_ie", "תנאי מיקום: ראשון, אחרון ואיבר חובה", [title, idea, ex, exam, recap], bank={})

# -*- coding: utf-8 -*-
"""F07 · מכפלה קרטזית ובחירה של זוגות — video script (build: tools/video/vid.py F07).

Source: courses/func_count/C07.js (lesson + goal). Exam anchor: 21B-B-Q4a (A={1,…,6}, B={1,…,5}: subsets of A×B
that contain only pairs with a+b odd), an open question (bank key None) that no guided quiz uses and that is not a
twin of a quiz item (C07's quiz counts subsets of a fixed size, 24B-B-Q2b too). The 15 good pairs give 2^15 subsets
counting the empty one; the official solution (and the bank key) excludes the empty set: 2^15 − 1 = 32767. The
video says both, and why.
Avoided on purpose: every quiz case of the func_count course (C07: {1,2,3}×{a,b,c,d} subsets of size 5, without d,
functions of size 3, 4 distinct letters of {a,…,f} starting with a or b, with ab or cd, 24B-B-Q2b; the other levels'
cases) and the lesson's example (ab-prefix over {a,…,e}).
Worked examples: {1,2}×{a,b,c}: subsets of size 2 (C(6,2) = 15), without c (C(4,2) = 6), and the 9 of them that are
functions {1,2}→{a,b,c}; 4 distinct letters of {a,…,e}: starting with a (P(4,3) = 24), starting with a or ending
with e (24 + 24 − 6 = 42). Everything brute-forced.
"""
import itertools as it
import math
import re
from vid import P as _P, Scene, Video, show, hide, BANK

_NAMES = {"אֵיי": "a", "בִּי": "b", "סִי": "c", "דִּי": "d", "אִי": "e", "אֶם": "m", "אֶן": "n", "קֵיי": "k"}
_NRE = re.compile(r"(?<![֐-׿])([בלמוה]?)(" + "|".join(_NAMES) + r")")


def P(sub, say=None, **kw):
    """letter names spoken in Hebrew are shown as math in the subtitle: "באֵיי" -> "ב-$a$" (voice keeps the text)"""
    if say is None and _NRE.search(sub):
        say = sub.replace("**", "")
        sub = _NRE.sub(lambda m: (m.group(1) + "-" if m.group(1) else "") + f"${_NAMES[m.group(2)]}$", sub)
    return _P(sub, say=say, **kw)
import stage as st
import w_perm_ie as pm
import w_func_count as w

# ---------------------------------------------------------------- numbers (verified)
PAIRS = [(x, y) for x in (1, 2) for y in "abc"]
SUB2 = list(it.combinations(PAIRS, 2))
assert len(PAIRS) == 6 and len(SUB2) == math.comb(6, 2) == 15
assert sum(1 for s in SUB2 if all(p[1] != "c" for p in s)) == math.comb(4, 2) == 6
FUN = [s for s in SUB2 if {p[0] for p in s} == {1, 2}]
assert len(FUN) == 3 ** 2 == 9

SEQ = list(it.permutations("abcde", 4))
SA = [s for s in SEQ if s[0] == "a"]
SE = [s for s in SEQ if s[-1] == "e"]
assert len(SA) == len(SE) == math.perm(4, 3) == 24
assert sum(1 for s in SEQ if s[0] == "a" and s[-1] == "e") == math.perm(3, 2) == 6
assert sum(1 for s in SEQ if s[0] == "a" or s[-1] == "e") == 24 + 24 - 6 == 42

# exam 21B-B-Q4a
Q = BANK["21B-B-Q4a"]
assert Q.get("correctId") is None and "2^{15}-1=32767" in Q["solution"]
A, B = range(1, 7), range(1, 6)
GOOD = [(a, b) for a in A for b in B if (a + b) % 2 == 1]
assert len(GOOD) == 15 == 3 * 2 + 3 * 3
assert set(GOOD) == {(a, b) for a in (1, 3, 5) for b in (2, 4)} | {(a, b) for a in (2, 4, 6) for b in (1, 3, 5)}
assert 2 ** 15 == 32768 and 2 ** 15 - 1 == 32767
# small sanity check of "subsets of A×B using only good pairs = subsets of the good pairs"
small = [(a, b) for a in (1, 2) for b in (1, 2)]
sg = [p for p in small if sum(p) % 2]
cnt = sum(1 for r in range(5) for s in it.combinations(small, r) if all(sum(p) % 2 for p in s))
assert cnt == 2 ** len(sg) == 4

# ---------------------------------------------------------------- figures
G1 = w.pairgrid("g1", [1, 2], ["a", "b", "c"], corner="A×B")
G2 = w.pairgrid("g2", list(A), list(B), cell=lambda a, b: f"{a + b}", corner="a+b")
SA_SL = pm.slots("sa", ["$a$", "4", "3", "2"], fixed=(0,), result="$1\\cdot4\\cdot3\\cdot2=24$")
STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>תהיינה $A=\\{{1,\\dots,6\\}}$ ו-$B=\\{{1,\\dots,5\\}}$. '
        'כמה תתי-קבוצות של $A\\times B$ מכילות רק זוגות $(a,b)$ שבהם $a+b$ אי-זוגי?</div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור תתי קבוצות של מכפלה קרטזית."),
    P("ונספור סדרות של אותיות שונות, עם תנאי על ההתחלה והסוף."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">F07 · ספירת פונקציות</div><h1>מכפלה קרטזית ובחירה של זוגות</h1>'
         '<p>זוגות כאיברים שבוחרים מהם, פונקציה כקבוצת זוגות, וסדרות עם התחלה קבועה.</p>', layout="title")

idea = Scene("idea", "תתי-קבוצות של A×B", [
    P("**המכפלה הקרטזית** של $A$ ו-$B$ היא קבוצת כל הזוגות: איבר מ-$A$, ואחריו איבר מ-$B$.",
      say="המכפלה הקרטזית של אֵיי ובִּי היא קבוצת כל הזוגות: איבר מאֵיי, ואחריו איבר מבִּי.", do=show("i-c1")),
    P("למשל אחת, שתיים, כפול אֵיי, בִּי, סִי. יש שתיים כפול שלוש, שישה זוגות.", do=show("i-c2")),
    P("תת קבוצה בגודל שתיים היא בחירה של שני זוגות מתוך השישה, בלי סדר."),
    P("לכן יש $\\binom62=15$ כאלה.", say="לכן יש שש מעל שתיים, כלומר חמש עשרה כאלה.", do=show("i-r1")),
    P("ואם אסור להשתמש בזוגות עם סִי? מסלקים אותם קודם.", do=show("g1-s0-2", "g1-s1-2")),
    P("נשארו ארבעה זוגות, ובוחרים מהם שניים: ארבע מעל שתיים, שש.", do=show("i-c3"), hold=0.3),
    P("ועכשיו קשר לפונקציות: פונקציה מאחת, שתיים, אל אֵיי, בִּי, סִי היא קבוצה של זוגות."),
    P("למשל הפונקציה ששולחת את אחת לבִּי ואת שתיים לסִי, היא הקבוצה של שני הזוגות האלה.",
      do=hide("g1-s0-2", "g1-s1-2") + show("g1-k0-1", "g1-k1-2")),
    P("אבל לא כל קבוצה של שני זוגות היא פונקציה: צריך **בדיוק זוג אחד** לכל איבר בתחום.", do=show("i-r2")),
    P("הזוגות $(1,a)$ ו-$(1,b)$, למשל, לא מגדירים פונקציה: לאחת יש שני ערכים, ולשתיים אין.",
      say="הזוגות אחת אֵיי ואחת בִּי, למשל, לא מגדירים פונקציה: לאחת יש שני ערכים, ולשתיים אין.",
      do=hide("g1-k1-2") + show("g1-k0-0")),
    P("מתוך חמש עשרה הקבוצות, רק תשע הן פונקציות: שלוש בריבוע.", do=hide("g1-k0-0", "g1-k0-1") + show("i-c4"),
      hold=0.4),
], stage=G1,
   panel=st.card("i-c1", "plain", "$A\\times B=\\{(a,b):a\\in A,\\ b\\in B\\}$")
         + st.card("i-c2", "plain", "$|A\\times B|=2\\cdot3=6$")
         + st.card("i-r1", "rule", "🔑 תתי-קבוצות בגודל $k$: $\\binom{|A|\\cdot|B|}{k}$")
         + st.card("i-c3", "plain", "בלי $c$: $\\binom42=6$")
         + st.card("i-r2", "rule", "🔑 פונקציה: זוג אחד בדיוק לכל איבר בתחום")
         + st.card("i-c4", "plain", "פונקציות: $3^2=9$ מתוך $15$"))

ex1 = Scene("ex1", "סדרות עם התחלה", [
    P("עכשיו סדרות: כמה סדרות של ארבע אותיות שונות, מתוך אֵיי עד אִי, מתחילות באֵיי?"),
    P("את המקום הראשון מקבעים: אֵיי. יש לו אפשרות אחת.", do=show("sa-v0")),
    P("לשלושת המקומות הבאים נשארו ארבע אותיות. ארבע, שלוש ושתיים.",
      do=show("sa-t0", "sa-v1", "sa-t1", "sa-v2", "sa-t2", "sa-v3")),
    P("כלומר חליפה בגודל שלוש מתוך ארבע: עשרים וארבע סדרות.", do=show("sa-eq", "s-r1"), hold=0.3),
    P("ועכשיו: כמה מתחילות באֵיי, **או** מסתיימות באִי?"),
    P("מסתיימות באִי: גם עשרים וארבע, מאותה סיבה.", do=show("s-c1")),
    P("אבל כאן יש סדרות שמקיימות את שני התנאים: מתחילות באֵיי ומסתיימות באִי."),
    P("בהן שני מקומות קבועים, ולשני האמצעיים נשארו שלוש אותיות: שלוש כפול שתיים, שש.", do=show("s-c2")),
    P("לפי הכלה והדחה: עשרים וארבע ועוד עשרים וארבע, פחות שש. ארבעים ושתיים.", do=show("s-c3"), hold=0.3),
    P("מתי מחברים בלי להוריד? רק כששני התנאים לא יכולים להתקיים ביחד. למשל מתחילות באֵיי או מתחילות בבִּי.",
      do=show("s-t1"), hold=0.4),
], stage=SA_SL,
   panel=st.card("s-r1", "rule", "🔑 מקבעים את ההתחלה, וסופרים חליפה על השאר")
         + st.card("s-c1", "plain", "מתחילות ב-$a$: $24$. מסתיימות ב-$e$: $24$")
         + st.card("s-c2", "plain", "גם וגם: $P(3,2)=6$")
         + st.card("s-c3", "plain", "$24+24-6=42$")
         + st.card("s-t1", "trap", "⚠️ מחברים בלי חיתוך רק כשהתנאים זרים"))

ODD = [(i, j) for i, a in enumerate(A) for j, b in enumerate(B) if (a + b) % 2]
assert len(ODD) == 15
exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן. $A$ היא אחת עד שש, ו-$B$ היא אחת עד חמש.",
      say="ועכשיו סעיף ממבחן. אֵיי היא אחת עד שש, ובִּי היא אחת עד חמש."),
    P("כמה תתי קבוצות של המכפלה הקרטזית מכילות רק זוגות שסכומם אי זוגי?", hold=0.3),
    P("בטבלה רשום הסכום של כל זוג. נסמן את הסכומים האי זוגיים.", do=show(*[f"g2-k{i}-{j}" for i, j in ODD])),
    P("סכום אי זוגי מתקבל כשאחד המספרים זוגי והשני אי זוגי.", do=show("x-c1")),
    P("ראשון אי זוגי ושני זוגי: שלוש כפול שתיים, שישה זוגות. ראשון זוגי ושני אי זוגי: שלוש כפול שלוש, תשעה.",
      do=show("x-c2")),
    P("ביחד חמישה עשר זוגות טובים."),
    P("ותת קבוצה שמכילה רק זוגות טובים היא פשוט תת קבוצה של חמישה עשר הזוגות האלה.", do=show("x-c3")),
    P("כאן אין גודל קבוע! לכל זוג מחליטים אם הוא בפנים או בחוץ. כלומר שתיים בחזקת חמש עשרה.",
      do=show("x-c4"), hold=0.3),
    P("וזה כולל את הקבוצה הריקה, שגם היא לא מכילה אף זוג רע."),
    P("בפתרון הרשמי לא סופרים את הקבוצה הריקה, ולכן התשובה שם היא שתיים בחזקת חמש עשרה, פחות אחת.",
      do=show("x-c5"), hold=0.3),
    P("המלכודת: לחפש גודל, ולכתוב חמש עשרה מעל משהו. כשאין גודל, סופרים את כל תתי הקבוצות.",
      do=show("x-t1"), hold=0.6),
], stage=G2,
   panel=STEM
         + st.card("x-c1", "plain", "$\\{1,3,5\\}\\times\\{2,4\\}$ ו-$\\{2,4,6\\}\\times\\{1,3,5\\}$")
         + st.card("x-c2", "plain", "$6+9=15$ זוגות")
         + st.card("x-c3", "plain", "תתי-קבוצות של $15$ זוגות: $2^{15}$")
         + st.card("x-c4", "plain", "$2^{15}=32768$, עם הריקה")
         + st.card("x-c5", "plain", "בלי הריקה: $2^{15}-1=32767$")
         + st.card("x-t1", "trap", "⚠️ אין גודל קבוע: $2^{15}$, לא $\\binom{15}{k}$"))

ROWS = [("תתי-קבוצות בגודל $k$", "$\\binom{mn}{k}$"),
        ("כל תתי-הקבוצות", "$2^{mn}$"),
        ("פונקציות $A\\to B$", "$n^m$"),
        ("סדרות עם התחלה קבועה", "חליפה על השאר")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: במכפלה הקרטזית יש אֶם כפול אֶן זוגות, ובוחרים מהם כמו מכל קבוצה.", do=show("t-r0")),
    P("עם גודל נתון, $\\binom{mn}{k}$. בלי גודל, שתיים בחזקת מספר הזוגות. ותנאי אוסר? מסלקים קודם.",
      say="עם גודל נתון, אֶם כפול אֶן, מעל קֵיי. בלי גודל, שתיים בחזקת מספר הזוגות. ותנאי אוסר? מסלקים קודם.",
      do=show("t-r1")),
    P("פונקציה היא קבוצת זוגות עם זוג אחד לכל איבר בתחום.", do=show("t-r2")),
    P("ובסדרות, מקבעים את ההתחלה, ומשתמשים בהכלה והדחה כשהתנאים נפגשים. נתראה ברמה הבאה.",
      do=show("t-r3", "r-1"), hold=0.6),
], stage=pm.table("t", ROWS, ["מה סופרים", "כמה"]),
   panel=st.card("r-1", "trap", "⚠️ שימו לב אם הקבוצה הריקה נספרת"))

VIDEO = Video("F07", "func_count", "מכפלה קרטזית ובחירה של זוגות", [title, idea, ex1, exam, recap],
              bank={"21B-B-Q4a": None})

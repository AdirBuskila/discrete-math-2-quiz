# -*- coding: utf-8 -*-
"""G05 · עצים ויערות — video script (build: tools/video/vid.py G05).

Source: courses/graphs/C05.js (lesson + goal). Exam anchor: 22B-B-Q1c (define tree and forest; a forest with n vertices
and k components has |E| = n-k), an open question (bank key None) that no guided quiz uses; the quiz items C05-Q2/Q3
apply the formula to other numbers (20/3, 30/24), none is a twin.
Avoided on purpose: the quiz numbers of C05 (15 vertices, 20 and 3, 30 and 24), and the facts that answer C05-Q4..Q6
on their own: which extra condition makes "n-1 edges" a tree, removing a leaf, the minimum number of leaves.
Worked examples: a tree on 6 vertices (5 edges), a forest on 7 vertices in 2 trees (5 edges), a forest on 12
vertices with 9 edges (3 trees). Everything is asserted with networkx.
"""
import networkx as nx
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_graphs as w

# ---------------------------------------------------------------- graphs (verified)
TP = {1: (250, 0), 2: (110, 170), 3: (390, 170), 4: (20, 350), 5: (200, 350), 6: (390, 350)}
TE = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6)]
T = w.Graph("tr", TP, TE, kinds=("hl", "bad"), extra=[(5, 6)])
assert nx.is_tree(T.nx) and T.nx.number_of_edges() == 6 - 1
LEAVES = sorted(v for v in T.nx if T.nx.degree(v) == 1)
assert LEAVES == [4, 5, 6]
assert not nx.is_forest(T.nx_all)                     # adding 5-6 closes the cycle 5-2-1-3-6-5
assert nx.find_cycle(T.nx_all)

# forest on 7 vertices: a tree on 4 and a tree on 3
FP = {"a": (100, 0), "b": (0, 170), "c": (100, 170), "d": (200, 170),
      "e": (420, 0), "f": (420, 170), "g": (420, 340)}
FE = [("a", "b"), ("a", "c"), ("a", "d"), ("e", "f"), ("f", "g")]
F = w.Graph("f", FP, FE)
assert nx.is_forest(F.nx) and nx.number_connected_components(F.nx) == 2
assert F.nx.number_of_edges() == (4 - 1) + (3 - 1) == 7 - 2 == 5

# forest on 12 vertices, 9 edges: 12 - 9 = 3 trees (sizes 5, 4, 3)
BP = {}
for i, (x, y) in enumerate([(80, 0), (0, 150), (160, 150), (0, 300), (160, 300)]):
    BP[f"p{i}"] = (x, y)
for i, (x, y) in enumerate([(360, 0), (360, 150), (360, 300), (460, 300)]):
    BP[f"q{i}"] = (x, y)
for i, (x, y) in enumerate([(620, 0), (620, 150), (620, 300)]):
    BP[f"r{i}"] = (x, y)
BE = [("p0", "p1"), ("p0", "p2"), ("p1", "p3"), ("p2", "p4"), ("q0", "q1"), ("q1", "q2"), ("q1", "q3"),
      ("r0", "r1"), ("r1", "r2")]
B = w.Graph("b", BP, BE, r=26, names={v: "" for v in BP})
assert B.nx.number_of_nodes() == 12 and B.nx.number_of_edges() == 9 and nx.is_forest(B.nx)
COMPS = sorted(len(c) for c in nx.connected_components(B.nx))
assert COMPS == [3, 4, 5] and 12 - 9 == 3
assert sum(c - 1 for c in COMPS) == 9

# exam 22B-B-Q1c: |E| = n - k for every forest (brute force over all forests up to 7 vertices)
Q = BANK["22B-B-Q1c"]
assert Q.get("correctId") is None and "n-k" in Q["solution"]
for g in nx.graph_atlas_g()[1:]:
    if nx.is_forest(g):
        assert g.number_of_edges() == g.number_of_nodes() - nx.number_connected_components(g)
# trap: n-1 is wrong as soon as k >= 2
assert 12 - 1 != 9

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר עצים ויערות, הגרפים שאין בהם מעגלים."),
    P("נראה כמה צלעות יש בעץ, וכמה ביער, ואיך מזה מגלים את מספר הרכיבים."),
    P("ובסוף נוכיח נוסחה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">G05 · גרפים: עצים, משלים, אוילר והמילטון</div><h1>עצים ויערות</h1>'
         '<p>לזהות עץ, ולחשב מספר צלעות, רכיבים ועלים לפי מספר הצמתים.</p>', layout="title")

idea = Scene("idea", "עץ", [
    P("**עץ** הוא גרף קשיר שאין בו מעגלים.", do=show("i-c1")),
    P("קשיר: יש מסלול בין כל שני צמתים. ובלי מעגלים: אי אפשר לצאת מצומת ולחזור אליו בלי לחזור על צלע."),
    P("הנה עץ על שישה צמתים. הצמתים בדרגה אחת נקראים **עלים**. כאן יש שלושה.",
      do=show(T.m(4), T.m(5), T.m(6), "i-c2")),
    P("אם נוסיף לעץ צלע אחת, למשל בין $5$ ל-$6$, ייסגר מעגל.",
      say="אם נוסיף לעץ צלע אחת, למשל בין חמש לשש, ייסגר מעגל.", do=hide(T.m(4), T.m(5), T.m(6)) + show(T.x(5, 6))),
    P("המעגל עובר דרך $5$, $2$, $1$, $3$, $6$, וחוזר ל-$5$. זה כבר לא עץ.",
      say="המעגל עובר דרך חמש, שתיים, אחת, שלוש, שש, וחוזר לחמש. זה כבר לא עץ.",
      do=show(*T.walk([5, 2, 1, 3, 6], "bad"), T.e(5, 6, "bad"))),
    P("ונספור צלעות: בעץ הזה שישה צמתים, וחמש צלעות.",
      do=hide(T.x(5, 6), *T.walk([5, 2, 1, 3, 6], "bad"), T.e(5, 6, "bad")) + show("i-c3")),
    P("וזה נכון לכל עץ: בעץ על $n$ צמתים יש בדיוק $n$ פחות אחת צלעות. זה משפט שהוכח בהרצאה.",
      say="וזה נכון לכל עץ: בעץ על אֶן צמתים יש בדיוק אֶן פחות אחת צלעות. זה משפט שהוכח בהרצאה.", do=show("i-r"),
      hold=0.5),
], stage=T.html(),
   panel=st.card("i-c1", "rule", "🔑 עץ: קשיר ובלי מעגלים")
         + st.card("i-c2", "plain", "עלה: צומת בדרגה 1")
         + st.card("i-c3", "ex", "6 צמתים, 5 צלעות")
         + st.card("i-r", "rule", "🔑 בעץ על $n$ צמתים: $|E|=n-1$"))

ex1 = Scene("ex1", "יער", [
    P("ומה אם מוותרים על הקשירות? גרף בלי מעגלים נקרא **יער**.", do=show("f-c1")),
    P("כל רכיב קשירות של יער הוא קשיר, ואין בו מעגלים. כלומר, כל רכיב הוא עץ."),
    P("כאן יער על שבעה צמתים, עם שני רכיבים: עץ על ארבעה צמתים, ועץ על שלושה.",
      do=show(*[F.A(v) for v in "abcd"], *[F.B(v) for v in "efg"])),
    P("בעץ הראשון שלוש צלעות, ובשני שתיים. סך הכול חמש.", do=show("f-c2")),
    P("וזה שבע פחות שתיים: מספר הצמתים, פחות מספר הרכיבים.", do=show("f-c3"), hold=0.5),
], stage=F.html(),
   panel=st.card("f-c1", "rule", "🔑 יער: בלי מעגלים. כל רכיב שלו הוא עץ")
         + st.card("f-c2", "ex", "$(4-1)+(3-1)=5$")
         + st.card("f-c3", "ex", "$5=7-2$"))

ex2 = Scene("ex2", "כמה רכיבים?", [
    P("דוגמה הפוכה: ביער שתים עשרה צמתים ותשע צלעות. כמה רכיבים יש בו?", do=show("b-q")),
    P("כל רכיב הוא עץ, ולכל עץ יש צלע אחת פחות ממספר הצמתים שלו.", do=show("b-c1")),
    P("כלומר, כל רכיב ״מפסיד״ צלע אחת. ביחד חסרות שלוש צלעות: שתים עשרה פחות תשע.", do=show("b-c2")),
    P("לכן יש בדיוק שלושה רכיבים. והנה יער כזה: עצים על חמישה, ארבעה ושלושה צמתים.",
      do=show("b-w", *[B.A(v) for v in BP if v[0] == "p"], *[B.B(v) for v in BP if v[0] == "r"])),
    P("ארבע ועוד שלוש ועוד שתיים: תשע צלעות, כמו שצריך."),
    P("ובאופן כללי: ביער, מספר הרכיבים הוא מספר הצמתים פחות מספר הצלעות. את זה נוכיח עכשיו.", hold=0.5),
], stage=f'<div id="b-w" class="h">{B.html()}</div>',
   panel=st.card("b-q", "ex", "יער: 12 צמתים, 9 צלעות. כמה רכיבים?")
         + st.card("b-c1", "plain", "כל רכיב: צלע אחת פחות מצמתים")
         + st.card("b-c2", "ex", "$k=12-9=3$"))

STEPS = ["$T_1,\\dots,T_k$ רכיבי הקשירות, $T_i=(V_i,E_i)$",
         "$G$ יער, לכן כל $T_i$ עץ: $|E_i|=|V_i|-1$",
         "$|E|=\\sum_{i=1}^k|E_i|=\\sum_{i=1}^k(|V_i|-1)$",
         "$=\\sum_{i=1}^k|V_i|-k=n-k$"]
exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן. בחלק הראשון מגדירים עץ ויער: עץ קשיר ובלי מעגלים, ויער בלי מעגלים."),
    P("ובחלק השני: גרף על $n$ צמתים, עם $k$ רכיבי קשירות, ו-$k$ לפחות שתיים.",
      say="ובחלק השני: גרף על אֶן צמתים, עם קֵיי רכיבי קשירות, וקֵיי לפחות שתיים."),
    P("אם הגרף הוא יער, צריך לחשב את מספר הצלעות בעזרת $n$ ו-$k$.",
      say="אם הגרף הוא יער, צריך לחשב את מספר הצלעות בעזרת אֶן וקֵיי.", hold=0.3),
    P("נסמן את רכיבי הקשירות בטִי אחת עד טִי $k$.", say="נסמן את רכיבי הקשירות בטִי אחת עד טִי קֵיי.", do=show("e-s0")),
    P("הגרף יער, אז כל רכיב קשיר ובלי מעגלים, כלומר עץ. ובכל עץ יש צלע אחת פחות ממספר הצמתים.",
      do=show("e-s1")),
    P("כל צלע נמצאת ברכיב אחד בדיוק, ולכן מספר הצלעות הוא סכום הצלעות ברכיבים.", do=show("e-s2")),
    P("בסכום מופיע מינוס אחת $k$ פעמים, וסכום הצמתים של כל הרכיבים הוא $n$.",
      say="בסכום מופיע מינוס אחת קֵיי פעמים, וסכום הצמתים של כל הרכיבים הוא אֶן.", do=show("e-s3")),
    P("לכן מספר הצלעות הוא $n$ פחות $k$.", say="לכן מספר הצלעות הוא אֶן פחות קֵיי.", do=show("e-r")),
    P("ובדיקה: כשיש רכיב אחד בלבד, היער הוא עץ, והנוסחה נותנת $n$ פחות אחת, כמו שצריך.",
      say="ובדיקה: כשיש רכיב אחד בלבד, היער הוא עץ, והנוסחה נותנת אֶן פחות אחת, כמו שצריך.", hold=0.4),
    P("והמלכודת: לכתוב $n$ פחות אחת. זו הנוסחה לעץ, כלומר רק כשיש רכיב אחד.",
      say="והמלכודת: לכתוב אֶן פחות אחת. זו הנוסחה לעץ, כלומר רק כשיש רכיב אחד.", do=show("e-t")),
    P("וצריך לנמק למה כל רכיב הוא עץ: הוא קשיר כי הוא רכיב קשירות, ובלי מעגלים כי הגרף כולו בלי מעגלים.",
      hold=0.6),
], stage=w.steps("e", STEPS),
   panel=w.stem(Q["id"], "<b>ג1.</b> הגדירו: עץ ויער.<br><b>ג2.</b> $G=(V,E)$ גרף בעל $n$ צמתים ו-$k\\ge2$ רכיבי קשירות. "
                "אם $G$ יער, חשבו את $|E|$ כביטוי של $n$ ו-$k$.")
         + st.card("e-r", "rule", "🔑 יער: $|E|=n-k$")
         + st.card("e-t", "trap", "⚠️ $n-1$ רק לעץ, כלומר $k=1$"))

ROWS = [("עץ", "קשיר ובלי מעגלים"),
        ("יער", "בלי מעגלים, כל רכיב עץ"),
        ("עץ על $n$ צמתים", "$|E|=n-1$"),
        ("יער עם $k$ רכיבים", "$|E|=n-k$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: עץ הוא גרף קשיר בלי מעגלים, ויער הוא גרף בלי מעגלים.", do=show("t-r0", "t-r1")),
    P("בעץ על $n$ צמתים יש $n$ פחות אחת צלעות.", say="בעץ על אֶן צמתים יש אֶן פחות אחת צלעות.", do=show("t-r2")),
    P("וביער כל רכיב מפסיד צלע אחת, ולכן יש $n$ פחות $k$ צלעות. נתראה ברמה הבאה.",
      say="וביער כל רכיב מפסיד צלע אחת, ולכן יש אֶן פחות קֵיי צלעות. נתראה ברמה הבאה.", do=show("t-r3", "r-1"),
      hold=0.6),
], stage=w.table("t", ROWS, ["מה", "הכלל"]),
   panel=st.card("r-1", "rule", "🔑 מספר הרכיבים ביער: $k=n-|E|$"))

VIDEO = Video("G05", "graphs", "עצים ויערות", [title, idea, ex1, ex2, exam, recap], bank={"22B-B-Q1c": None})

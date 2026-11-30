# -*- coding: utf-8 -*-
"""G02 · הגרף המשלים — video script (build: tools/video/vid.py G02).

Source: courses/graphs/C02.js (lesson + goal). Exam anchor: 23B-A-Q3c (V={0..20}, x~y iff same parity: G=K_11 ∪ K_10,
H = complement = K_{11,10}; induced K_4 in G: 540, induced P_3 in H: 1045), an open question (bank key None) that no
guided quiz uses; it is not a twin of C02-Q3 (edges of the complement of K_{3,4}) or of 20B-A-Q1c.
Avoided on purpose: every quiz case of C02 (7 vertices/8 edges, degree 2 of 9, K_{3,4}, the complement of C_5,
"G disconnected => complement connected", G ≅ complement on 13 vertices) and C_6 (the G04 exam).
Worked examples: the "house" graph on 5 vertices (6 edges; complement 4 edges, a path), and 8 vertices/10 edges with
a vertex of degree 3. Every count is asserted with networkx / brute force.
"""
import itertools as it
import math
import networkx as nx
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_graphs as w

# ---------------------------------------------------------------- numbers (verified)
POS = {"e": (300, 0), "a": (130, 190), "b": (470, 190), "c": (470, 470), "d": (130, 470)}
EDGES = [("e", "a"), ("e", "b"), ("a", "b"), ("b", "c"), ("c", "d"), ("d", "a")]
COMP = [("a", "c"), ("b", "d"), ("e", "c"), ("e", "d")]
G = w.Graph("g", POS, EDGES, extra=COMP)
GC = nx.complement(G.nx)
assert sorted(map(sorted, GC.edges())) == sorted(map(sorted, COMP))
assert nx.is_isomorphic(GC, nx.path_graph(5))
assert math.comb(5, 2) == 10 == len(EDGES) + len(COMP)

H2 = w.Graph("h", POS, EDGES)
DG = H2.deg_labels("d", at={"c": (0, 64), "d": (0, 64)})
DC = H2.deg_labels("c", graph=GC, cls="gr-c2", at={"e": (54, -40), "a": (-62, 0), "b": (62, 0), "c": (0, 104),
                                                    "d": (0, 104)})
DEG = dict(G.nx.degree())
assert DEG == {"e": 2, "a": 3, "b": 3, "c": 2, "d": 2}
for v in POS:
    assert GC.degree(v) == 5 - 1 - DEG[v]
assert DEG["a"] == 3 and GC.degree("a") == 1

# 8 vertices, 10 edges, a vertex of degree 3
assert math.comb(8, 2) == 28 and 28 - 10 == 18 and 8 - 1 - 3 == 4

# exam 23B-A-Q3c
Q = BANK["23B-A-Q3c"]
assert Q.get("correctId") is None and "540" in Q["solution"] and "1045" in Q["solution"]
V = range(21)
GE = nx.Graph()
GE.add_nodes_from(V)
GE.add_edges_from((x, y) for x, y in it.combinations(V, 2) if x % 2 == y % 2)
HE = nx.complement(GE)
EV, OD = [x for x in V if x % 2 == 0], [x for x in V if x % 2]
assert len(EV) == 11 and len(OD) == 10
assert nx.is_isomorphic(GE, nx.disjoint_union(nx.complete_graph(11), nx.complete_graph(10)))
assert nx.is_isomorphic(HE, nx.complete_bipartite_graph(11, 10))
K4 = sum(1 for S in it.combinations(V, 4) if GE.subgraph(S).number_of_edges() == 6)
assert K4 == math.comb(11, 4) + math.comb(10, 4) == 330 + 210 == 540
P3 = sum(1 for S in it.combinations(V, 3)
         if nx.is_isomorphic(HE.subgraph(S), nx.path_graph(3)))
assert P3 == 10 * math.comb(11, 2) + 11 * math.comb(10, 2) == 550 + 495 == 1045
assert 10 * 11 * 10 == 2 * 550                                   # 11·10 ordered pairs of evens = 2·C(11,2)

# the model on {0..5}: G = K_3 ∪ K_3, H = K_{3,3}
MPOS = {0: (100, 90), 2: (300, 0), 4: (500, 90), 1: (100, 400), 3: (300, 490), 5: (500, 400)}
ME = [(x, y) for x, y in it.combinations(range(6), 2) if x % 2 == y % 2]
MX = [(x, y) for x, y in it.combinations(range(6), 2) if x % 2 != y % 2]
M = w.Graph("m", MPOS, ME, extra=MX, r=32)
assert nx.is_isomorphic(nx.complement(M.nx), nx.complete_bipartite_graph(3, 3))
assert M.nx_all.has_edge(0, 1) and M.nx_all.has_edge(1, 2) and not M.nx.has_edge(0, 1)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את הגרף המשלים: אותם צמתים, והצלעות ההפוכות."),
    P("נראה מה קורה במשלים לדרגות ולמספר הצלעות, ואיך מזהים משלים של גרף מוכר."),
    P("ובסוף נפתור שאלת ספירה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">G02 · גרפים: עצים, משלים, אוילר והמילטון</div><h1>הגרף המשלים</h1>'
         '<p>לחשב דרגות ומספר צלעות במשלים, ולזהות משלימים של גרפים מוכרים.</p>', layout="title")

idea = Scene("idea", "מהו המשלים", [
    P("המשלים של גרף הוא גרף על אותם צמתים, עם הצלעות ההפוכות.", do=show("i-c1")),
    P("כל זוג צמתים שמחובר בגרף, לא מחובר במשלים. וכל זוג שלא מחובר, מחובר במשלים."),
    P("הנה גרף על חמישה צמתים, שנראה כמו בית עם גג."),
    P("בין $a$ ל-$c$ אין צלע. לכן במשלים יש צלע ביניהם.", do=show(G.x("a", "c"))),
    P("כך גם בין $b$ ל-$d$, בין $e$ ל-$c$, ובין $e$ ל-$d$.", do=show(G.x("b", "d"), G.x("e", "c"), G.x("e", "d"))),
    P("ועכשיו נמחק את כל הצלעות המקוריות. מה שנשאר הוא המשלים.", do=hide(*[G.b(u, v) for u, v in EDGES])),
    P("כאן המשלים הוא מסלול: מ-$a$ ל-$c$, משם ל-$e$, ל-$d$ ול-$b$.",
      do=show(*G.walk(["a", "c", "e", "d", "b"]))),
    P("שימו לב: הצמתים לא זזו. רק הצלעות התחלפו.", do=show("i-c2"), hold=0.5),
], stage=G.html(),
   panel=st.card("i-c1", "rule", "🔑 $\\overline G$: אותם צמתים. $u,v$ שכנים ב-$\\overline G$ ⟺ הם <b>לא</b> שכנים ב-$G$")
         + st.card("i-c2", "plain", "המשלים של הבית: המסלול $a,c,e,d,b$"))

deg = Scene("deg", "דרגות וצלעות", [
    P("מה קורה לדרגות? בגרף המקורי, הצומת $a$ בדרגה שלוש.", do=show(DG["a"], H2.m("a"))),
    P("יש עוד ארבעה צמתים, ו-$a$ מחובר לשלושה מהם. במשלים הוא מחובר רק לצומת שנשאר.", do=show(DC["a"])),
    P("ובאופן כללי: בגרף על $n$ צמתים, הדרגה במשלים היא $n$ פחות אחת, פחות הדרגה המקורית.",
      say="ובאופן כללי: בגרף על אֶן צמתים, הדרגה במשלים היא אֶן פחות אחת, פחות הדרגה המקורית.",
      do=hide(H2.m("a")) + show("d-r1", *[DG[v] for v in "bcde"], *[DC[v] for v in "bcde"])),
    P("והמלכודת: לא $n$ פחות הדרגה. צומת לא שכן של עצמו, ולכן יש לו רק $n$ פחות אחת שכנים אפשריים.",
      say="והמלכודת: לא אֶן פחות הדרגה. צומת לא שכן של עצמו, ולכן יש לו רק אֶן פחות אחת שכנים אפשריים.",
      do=show("d-t")),
    P("ומה עם מספר הצלעות? כל זוג צמתים מחובר בדיוק באחד משני הגרפים: בגרף, או במשלים.", hold=0.2),
    P("מספר הזוגות כאן הוא חמש מעל שתיים, כלומר עשר. בגרף יש שש צלעות, ולכן במשלים ארבע.", do=show("d-r2")),
    P("וכך בכל גרף: מספר הצלעות בגרף ועוד מספר הצלעות במשלים שווה ל-$n$ מעל שתיים.",
      say="וכך בכל גרף: מספר הצלעות בגרף ועוד מספר הצלעות במשלים שווה לאֶן מעל שתיים.", hold=0.5),
], stage=H2.html(),
   panel=st.card("d-r1", "rule", "🔑 $\\deg_{\\overline G}(v)=n-1-\\deg_G(v)$")
         + st.card("d-t", "trap", "⚠️ $n-1-d$, לא $n-d$")
         + st.card("d-r2", "rule", "🔑 $|E(G)|+|E(\\overline G)|=\\binom n2$<br>כאן: $6+4=\\binom52=10$"))

ex2 = Scene("ex2", "דוגמה במספרים", [
    P("דוגמה במספרים: בגרף שמונה צמתים ועשר צלעות. כמה צלעות יש במשלים?", do=show("x-q")),
    P("מספר הזוגות הוא שמונה מעל שתיים, כלומר עשרים ושמונה.", do=show("x-s0")),
    P("עשר מהזוגות מחוברים בגרף, ולכן במשלים עשרים ושמונה פחות עשר: שמונה עשרה צלעות.", do=show("x-s1")),
    P("ואם בגרף יש צומת בדרגה שלוש? במשלים הוא בדרגה שבע פחות שלוש, כלומר ארבע.", do=show("x-s2")),
    P("כי יש לו שבעה שכנים אפשריים, ושלושה מהם כבר תפוסים בגרף המקורי.", hold=0.5),
], stage=w.steps("x", ["$\\binom82=28$ זוגות", "$|E(\\overline G)|=28-10=18$", "$\\deg_{\\overline G}(v)=8-1-3=4$"]),
   panel=st.card("x-q", "ex", "8 צמתים, 10 צלעות, וצומת $v$ בדרגה 3"))

e1 = Scene("exam", "שאלה ממבחן: הגרף", [
    P("ועכשיו שאלה ממבחן. הצמתים הם המספרים מאפס עד עשרים."),
    P("ושני מספרים שונים מחוברים בדיוק כשיש להם אותה זוגיות: שניהם זוגיים, או שניהם אי-זוגיים."),
    P("המשלים של הגרף מסומן באות $H$. נבין קודם איך הגרף נראה.",
      say="המשלים של הגרף מסומן באות אֵייץ'. נבין קודם איך הגרף נראה."),
    P("נצייר אותו רק על המספרים מאפס עד חמש.", do=show("m-w")),
    P("הזוגיים מחוברים כולם זה לזה, והאי-זוגיים כולם זה לזה. ובין שתי הקבוצות אין אף צלע."),
    P("מאפס עד עשרים יש אחד עשר מספרים זוגיים, ועשרה אי-זוגיים.", do=show("q-s0")),
    P("לכן הגרף הוא שני גרפים שלמים זרים: על אחד עשר צמתים, ועל עשרה.", do=show("q-s1")),
    P("ובמשלים הכול מתהפך: אין צלעות בתוך קבוצה, וכל זוגי מחובר לכל אי-זוגי.",
      do=show(*[M.x(u, v) for u, v in MX]) + hide(*[M.b(u, v) for u, v in ME]) + show("q-s2"), hold=0.5),
], stage=f'<div id="m-w" class="h">{M.html()}</div>',
   panel=w.stem(Q["id"], "$V=\\{0,1,\\dots,20\\}$, ו-$x,y$ שכנים ⟺ $x\\ne y$ ו-$x,y$ מאותה זוגיות. $H=\\overline G$. חשבו:<br>"
                "<b>ג1.</b> כמה תתי-גרפים מושרים של $G$ איזומורפיים ל-$K_4$?<br>"
                "<b>ג2.</b> כמה תתי-גרפים מושרים של $H$ איזומורפיים ל-$P_3$?")
         + w.steps("q", ["$G=K_{11}\\cup K_{10}$", "זוגיים: 11, אי-זוגיים: 10", "$H$: כל זוגי שכן של כל אי-זוגי"], cls="gr-sm"))

e2 = Scene("count", "שאלה ממבחן: הספירה", [
    P("סעיף ראשון: כמה תתי-גרפים מושרים של הגרף איזומורפיים לגרף השלם על ארבעה צמתים?"),
    P("תת-גרף מושרה: בוחרים קבוצת צמתים, ולוקחים את **כל** הצלעות שביניהם.", do=show("c-d")),
    P("ארבעה צמתים יוצרים גרף שלם רק אם כל זוג מהם מחובר, כלומר כולם מאותה זוגיות.", do=show("c-s0")),
    P("ארבעה זוגיים: אחת עשרה מעל ארבע, שלוש מאות שלושים. ארבעה אי-זוגיים: עשר מעל ארבע, מאתיים ועשר.",
      do=show("c-s1")),
    P("ביחד: חמש מאות ארבעים.", hold=0.4),
    P("סעיף שני: כמה תתי-גרפים מושרים של $H$ הם מסלול על שלושה צמתים?",
      say="סעיף שני: כמה תתי-גרפים מושרים של אֵייץ' הם מסלול על שלושה צמתים?"),
    P("שלושה צמתים מאותה זוגיות לא מחוברים בכלל ב-$H$. זה לא מסלול.",
      say="שלושה צמתים מאותה זוגיות לא מחוברים בכלל באֵייץ'. זה לא מסלול."),
    P("לכן בוחרים שניים מצד אחד ואחד מהצד השני. האחד הוא אמצע המסלול, והשניים הם הקצוות.", do=show("c-s2")),
    P("שני זוגיים ואי-זוגי אחד: אחת עשרה מעל שתיים, כפול עשר. חמש מאות חמישים.", do=show("c-s3")),
    P("שני אי-זוגיים וזוגי אחד: עשר מעל שתיים, כפול אחת עשרה. ארבע מאות תשעים וחמש.", do=show("c-s4")),
    P("ביחד: אלף ארבעים וחמש.", hold=0.3),
    P("והמלכודת: לבחור את שני הקצוות לפי סדר, אחת עשרה כפול עשר. כך כל מסלול נספר פעמיים.", do=show("c-t")),
    P("הקצוות הם קבוצה בלי סדר, ולכן בוחרים אותם במקדם בינומי.", hold=0.6),
], stage=w.steps("c", ["4 צמתים מאותה זוגיות",
                       "$\\binom{11}4+\\binom{10}4=330+210=540$",
                       "$P_3$ ב-$H$: שניים מצד אחד, אחד מהשני",
                       "$\\binom{11}2\\cdot10=550$",
                       "$\\binom{10}2\\cdot11=495$, ביחד $1045$"]),
   panel=st.card("c-d", "rule", "🔑 תת-גרף מושרה על $S$: הצמתים של $S$ וכל הצלעות ביניהם")
         + st.card("c-t", "trap", "⚠️ קצוות לפי סדר ($11\\cdot10$) סופרים כל מסלול פעמיים"))

ROWS = [("דרגה במשלים", "$n-1-d$"),
        ("צלעות במשלים", "$\\binom n2-|E|$"),
        ("$K_m\\cup K_n$", "משלים: כל צד מחובר לכל הצד השני")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: המשלים שומר על הצמתים, ומחליף צלעות בזוגות שלא מחוברים.", do=show("r-1")),
    P("הדרגה במשלים היא $n$ פחות אחת, פחות הדרגה. לא $n$ פחות הדרגה.", do=show("t-r0"),
      say="הדרגה במשלים היא אֶן פחות אחת, פחות הדרגה. לא אֶן פחות הדרגה."),
    P("מספר הצלעות במשלים הוא מספר הזוגות פחות מספר הצלעות בגרף.", do=show("t-r1")),
    P("ושתי קליקות זרות הופכות במשלים לגרף שבו כל צומת בצד אחד מחובר לכל הצד השני. נתראה ברמה הבאה.",
      say="ושתי קליקות זרות הופכות במשלים לגרף שבו כל צומת בצד אחד מחובר לכל הצד השני. נתראה ברמה הבאה.",
      do=show("t-r2"), hold=0.6),
], stage=w.table("t", ROWS, ["מה", "במשלים"]),
   panel=st.card("r-1", "rule", "🔑 כל זוג צמתים מחובר בדיוק באחד מ-$G$, $\\overline G$"))

VIDEO = Video("G02", "graphs", "הגרף המשלים", [title, idea, deg, ex2, e1, e2, recap], bank={"23B-A-Q3c": None})

# -*- coding: utf-8 -*-
"""G07 · עצים והמשלים שלהם — video script (build: tools/video/vid.py G07).

Source: courses/graphs/C07.js (lesson + goal). Exam anchor: 24B-C-Q3c part (1): a forest with 3 connected components
has a complement that is not bipartite (one vertex from each component -> a triangle). An open question (bank key
None) that no guided quiz uses. The plan's candidate 24B-C-Q4c (Σdeg = 10 -> a tree on 6 vertices, complement not
bipartite) was NOT used: it is a content twin of C07-Q5 (any tree on 6 vertices) and of the boss item 25B-A-Q4b.
Part (2) of 24B-C-Q3c (the unique forest whose complement is a tree, K_1 ∪ K_2) is not solved: it is close to the
"complement is a tree" quiz items (C07-Q2, 21B-A-Q2c, 24B-B-Q1c).
Avoided on purpose: every quiz case of C07 (8 vertices, P_4 / K_{1,3}, K_{1,5}, 9 vertices and its sides, any tree on
6 vertices), trees on 4, 5 or 6 vertices, and the general "every tree with n >= 5" statement.
Worked example: one tree on 7 vertices (a spider): complement has 15 edges (not a tree), sides 3 and 4, the side of 4
becomes K_4 in the complement (not bipartite). Everything is asserted with networkx.
"""
import itertools as it
import math
import networkx as nx
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_graphs as w

# ---------------------------------------------------------------- the tree (verified)
TP = {1: (300, 190), 2: (140, 60), 3: (0, -30), 4: (460, 60), 5: (600, -30), 6: (180, 400), 7: (420, 400)}
TE = [(1, 2), (2, 3), (1, 4), (4, 5), (1, 6), (1, 7)]
SA, SB = [1, 3, 5], [2, 4, 6, 7]
KB = [(u, v) for u, v in it.combinations(SB, 2)]
T = w.Graph("tq", TP, TE, extra=KB, kinds=("hl",))
assert nx.is_tree(T.nx) and T.nx.number_of_nodes() == 7
assert math.comb(7, 2) - 6 == 15 and nx.complement(T.nx).number_of_edges() == 15 and 15 != 6
assert all((u in SA) != (v in SA) for u, v in TE)                 # the 2-colouring by distance from 1
TC = nx.complement(T.nx)
assert all(TC.has_edge(u, v) for u, v in KB)                      # side B is a K_4 in the complement
assert not nx.is_bipartite(TC) and TC.has_edge(2, 6) and TC.has_edge(6, 7) and TC.has_edge(2, 7)

# ---------------------------------------------------------------- exam 24B-C-Q3c (1)
Q = BANK["24B-C-Q3c"]
assert Q.get("correctId") is None and "C_3" in Q["solution"]
for g in nx.graph_atlas_g()[1:]:                                  # every forest with 3 components, up to 7 vertices
    if nx.is_forest(g) and nx.number_connected_components(g) == 3:
        assert not nx.is_bipartite(nx.complement(g))
FP = {"a": (0, 0), "b": (0, 170), "c": (0, 340), "d": (280, 80), "e": (280, 260), "f": (540, 320)}
FE = [("a", "b"), ("b", "c"), ("d", "e")]
TRI = [("a", "d"), ("d", "f"), ("a", "f")]
F = w.Graph("fq", FP, FE, extra=TRI, kinds=("hl",), scale=0.62)
assert nx.is_forest(F.nx) and nx.number_connected_components(F.nx) == 3
FC = nx.complement(F.nx)
assert all(FC.has_edge(u, v) for u, v in TRI) and not nx.is_bipartite(FC)
# a component may be a single vertex (f): the argument still works
assert F.nx.degree("f") == 0
# two components are not enough: K_1 ∪ K_1 has complement K_2 (bipartite)
assert nx.is_bipartite(nx.complement(nx.empty_graph(2)))

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחבר שני נושאים: עצים, והגרף המשלים."),
    P("נספור צלעות במשלים של עץ, ונראה למה המשלים של עץ גדול הוא לא דו-צדדי."),
    P("ובסוף נוכיח טענה אמיתית ממבחן, על יערות.", hold=0.4),
], stage='<div class="kicker">G07 · גרפים: עצים, משלים, אוילר והמילטון</div><h1>עצים והמשלים שלהם</h1>'
         '<p>לחשב צלעות במשלים של עץ, ולהוכיח שהמשלים של עץ גדול איננו עץ ואיננו דו-צדדי.</p>', layout="title")

idea = Scene("idea", "צלעות במשלים של עץ", [
    P("הנה עץ על שבעה צמתים. יש בו שש צלעות, כמו בכל עץ על שבעה צמתים.", do=show("i-c1")),
    P("כמה צלעות יש במשלים? מספר הזוגות הוא שבע מעל שתיים, עשרים ואחד.", do=show("i-c2")),
    P("שש מהן בעץ, ולכן במשלים חמש עשרה צלעות."),
    P("והמשלים לא יכול להיות עץ: לעץ על שבעה צמתים יש שש צלעות בדיוק, ולא חמש עשרה.", do=show("i-c3")),
    P("באופן כללי, במשלים של עץ על $n$ צמתים יש $n$ מעל שתיים, פחות $n$ פחות אחת, צלעות.",
      say="באופן כללי, במשלים של עץ על אֶן צמתים יש אֶן מעל שתיים, פחות, בסוגריים, אֶן פחות אחת, צלעות.",
      do=show("i-r"), hold=0.5),
], stage=T.html(id_="tq"),
   panel=st.card("i-c1", "plain", "עץ על 7 צמתים: 6 צלעות")
         + st.card("i-c2", "ex", "$\\binom72-6=21-6=15$")
         + st.card("i-c3", "plain", "15 צלעות, ולא 6: המשלים אינו עץ")
         + st.card("i-r", "rule", "🔑 $|E(\\overline T)|=\\binom n2-(n-1)$"))

T3 = w.Graph("td", TP, TE)
D3 = T3.deg_labels("d")
DC3 = T3.deg_labels("c", graph=TC, cls="gr-c2", at={v: (0, 62) for v in TP})
assert [T.nx.degree(v) for v in TP] == [4, 2, 1, 2, 1, 1, 1] and [TC.degree(v) for v in TP] == [2, 4, 5, 4, 5, 5, 5]
assert sum(d for _, d in TC.degree()) == 30 == 2 * 15
deg = Scene("deg", "דרגות במשלים", [
    P("אפשר לבדוק את זה גם דרך הדרגות. אלה הדרגות בעץ, בכתום.", do=show(*D3.values())),
    P("במשלים, בירוק, כל דרגה נהפכת לשש פחות הדרגה, כי לכל צומת יש שישה שכנים אפשריים.", do=show(*DC3.values())),
    P("המרכז, בדרגה ארבע, יורד לשתיים. וכל עלה, בדרגה אחת, עולה לחמש.", do=show(T3.m(1))),
    P("סכום הדרגות במשלים הוא שלושים, ולפי משפט הדרגות זה פעמיים חמש עשרה. אותה תשובה.",
      do=hide(T3.m(1)) + show("dg-c1")),
    P("ושימו לב: במשלים כמעט כל הצמתים בדרגה גבוהה. זה רמז שיש בו הרבה משולשים.", hold=0.5),
], stage=T3.html(id_="td"),
   panel=st.card("dg-c1", "ex", "במשלים: $2+4+5+4+5+5+5=30=2\\cdot15$")
         + st.card("dg-r", "rule", "🔑 $\\deg_{\\overline T}(v)=n-1-\\deg_T(v)$").replace(" h\"", "\""))

T2 = w.Graph("tb", TP, TE, extra=KB, kinds=("hl",))
bip = Scene("bip", "למה לא דו-צדדי", [
    P("עכשיו שאלה קשה יותר: האם המשלים של העץ הזה דו-צדדי?"),
    P("נתחיל מהעץ עצמו. בעץ אין מעגלים בכלל, ובפרט אין מעגל אי-זוגי. לכן כל עץ הוא דו-צדדי.", do=show("b-c1")),
    P("הצביעה פשוטה: מתחילים מצומת אחד, וצובעים לסירוגין לפי המרחק ממנו.",
      do=show(*[T2.A(v) for v in SA], *[T2.B(v) for v in SB])),
    P("כאן הצד הכתום גדול: ארבעה צמתים. ובתוך צד אין אף צלע של העץ.", do=show("b-c2")),
    P("לכן במשלים, כל ארבעת הצמתים האלה מחוברים זה לזה. הם גרף שלם על ארבעה צמתים.",
      do=show(*[T2.x(u, v) for u, v in KB])),
    P("ובגרף שלם על ארבעה צמתים יש משולש. למשל $2$, $6$ ו-$7$.", say="ובגרף שלם על ארבעה צמתים יש משולש. למשל שתיים, שש ושבע.",
      do=show(*T2.walk([2, 6, 7, 2]))),
    P("משולש הוא מעגל אי-זוגי, ולכן המשלים **אינו** דו-צדדי.", do=show("b-r")),
    P("ומה צריך בשביל זה? רק צד אחד עם שלושה צמתים לפחות. אז הם נהפכים במשלים למשולש.", do=show("b-t"),
      hold=0.5),
], stage=T2.html(id_="tb"),
   panel=st.card("b-c1", "rule", "🔑 כל עץ הוא דו-צדדי: אין בו מעגלים")
         + st.card("b-c2", "ex", "צדדים: $\\{1,3,5\\}$ ו-$\\{2,4,6,7\\}$")
         + st.card("b-r", "rule", "🔑 3 צמתים בלי צלעות ביניהם ⟸ משולש במשלים")
         + st.card("b-t", "trap", "⚠️ צריך צד עם 3 צמתים לפחות"))

STEPS = ["נניח ש-$F$ יער עם 3 רכיבי קשירות",
         "בוחרים צומת אחד מכל רכיב: $x,y,z$",
         "צמתים מרכיבים שונים אינם שכנים ב-$F$",
         "לכן ב-$\\overline F$: $x,y,z$ שכנים זה לזה, משולש",
         "משולש = מעגל אי-זוגי ⟸ $\\overline F$ אינו דו-צדדי"]
exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן: הוכיחו או הפריכו. אין יער עם שלושה רכיבי קשירות, שהמשלים שלו דו-צדדי."),
    P("הנה יער כזה: מסלול על שלושה צמתים, צלע אחת, וצומת בודד. נסו להבין מה משותף לכל היערות האלה.",
      do=show("q-w")),
    P("הטענה נכונה. נבחר צומת אחד מכל רכיב.", do=show("e-s0", "e-s1", F.m("a"), F.m("d"), F.m("f"))),
    P("שני צמתים מרכיבים שונים לא מחוברים ביער. אחרת, הם היו באותו רכיב.", do=show("e-s2")),
    P("ולכן במשלים כל שלושת הצמתים שבחרנו מחוברים זה לזה. יש במשלים משולש.",
      do=show(*[F.x(u, v) for u, v in TRI], *[F.e(u, v) for u, v in TRI], "e-s3")),
    P("משולש הוא מעגל אי-זוגי, ולכן המשלים לא דו-צדדי.", do=show("e-s4"), hold=0.3),
    P("שימו לב שלא השתמשנו בכך שהרכיבים הם עצים. מספיקים שלושה רכיבים."),
    P("והמלכודת: לשכוח רכיב שהוא צומת בודד. גם אותו אפשר לבחור, בדיוק כמו כאן.", do=show("e-t")),
    P("ולמה שלושה? עם שני רכיבים יש רק שני צמתים כאלה, ושני צמתים לא יוצרים משולש.", hold=0.6),
], stage=f'<div class="gr-stack"><div id="q-w" class="h">{F.html(id_="fq")}</div>{w.steps("e", STEPS, cls="gr-sm")}</div>',
   panel=w.stem(Q["id"], "הוכיחו או הפריכו: לא קיים יער $F=(V,E)$ בעל 3 רכיבי קשירות כך שהמשלים של $F$ "
                "הוא גרף דו-צדדי.")
         + st.card("e-t", "trap", "⚠️ רכיב יכול להיות צומת בודד"))

ROWS = [("צלעות במשלים של עץ", "$\\binom n2-(n-1)$"),
        ("עץ", "תמיד דו-צדדי"),
        ("3 צמתים בלי צלעות", "משולש במשלים"),
        ("3 רכיבים", "צומת מכל רכיב: משולש")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: במשלים של עץ יש $n$ מעל שתיים, פחות $n$ פחות אחת, צלעות.",
      say="לסיכום: במשלים של עץ יש אֶן מעל שתיים, פחות, בסוגריים, אֶן פחות אחת, צלעות.", do=show("t-r0")),
    P("כל עץ הוא דו-צדדי, ובצד אחד אין צלעות בכלל.", do=show("t-r1")),
    P("שלושה צמתים בלי צלעות ביניהם יוצרים משולש במשלים, והמשלים כבר לא דו-צדדי.", do=show("t-r2")),
    P("ואת שלושת הצמתים מוצאים בצד גדול של עץ, או אחד מכל רכיב. נתראה ברמה הבאה.", do=show("t-r3"), hold=0.6),
], stage=w.table("t", ROWS, ["מה", "מה יוצא"]),
   panel=st.card("r-1", "rule", "🔑 משולש במשלים פוסל דו-צדדיות").replace(" h\"", "\""))

VIDEO = Video("G07", "graphs", "עצים והמשלים שלהם", [title, idea, deg, bip, exam, recap], bank={"24B-C-Q3c": None})

# -*- coding: utf-8 -*-
"""G04 · גרפים דו-צדדיים — video script (build: tools/video/vid.py G04).

Source: courses/graphs/C04.js (lesson + goal). Exam anchor: 25S-A-Q1c (define a bipartite graph; is the complement of
C_6 bipartite? No: v_1,v_3,v_5 form a triangle), an open question (bank key None) that no guided quiz uses; it is
not a twin of C04-Q4 (complement of K_{2,5}) or of the C07 tree-complement items.
Avoided on purpose: every quiz case of C04 (K_{5,7}, C_7/C_8/K_4/K_5, |A|=4 deg 3 with |B|=6, the complement of
K_{2,5}, the maximum on 9 vertices, the degrees 4,3,3,2 / 3,3,2,2,x), and the lesson's |A|=3, |B|=6 example.
Worked examples: C_6 coloured in two colours, C_5 failing, K_{2,4} (8 edges, both side sums 8).
Everything is asserted with networkx.
"""
import networkx as nx
from networkx.algorithms import bipartite
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_graphs as w

# ---------------------------------------------------------------- graphs (verified)
V6 = [f"v_{i}" for i in range(1, 7)]
C6E = [(V6[i], V6[(i + 1) % 6]) for i in range(6)]
P6 = w.circle_pos(V6, 250, 230, 210)
C6 = w.Graph("s", P6, C6E)
assert nx.is_bipartite(C6.nx) and nx.cycle_basis(C6.nx)
SA, SB = V6[0::2], V6[1::2]
assert all((u in SA) != (v in SA) for u, v in C6E)

V5 = [f"v_{i}" for i in range(1, 6)]
C5E = [(V5[i], V5[(i + 1) % 5]) for i in range(5)]
C5 = w.Graph("f", w.circle_pos(V5, 230, 220, 200), C5E, kinds=("hl", "bad"))
assert not nx.is_bipartite(C5.nx)
# greedy colouring around the cycle: v1 A, v2 B, v3 A, v4 B, v5 A -> v5 and v1 both A, but adjacent
COL = {v: "AB"[i % 2] for i, v in enumerate(V5)}
assert COL["v_5"] == COL["v_1"] == "A" and C5.nx.has_edge("v_5", "v_1")

KA, KB = ["a_1", "a_2"], ["b_1", "b_2", "b_3", "b_4"]
KPOS = {"a_1": (170, 0), "a_2": (430, 0)}
KPOS.update({b: (i * 200, 360) for i, b in enumerate(KB)})
K24 = w.Graph("k", KPOS, [(a, b) for a in KA for b in KB])
assert nx.is_isomorphic(K24.nx, nx.complete_bipartite_graph(2, 4)) and K24.nx.number_of_edges() == 8
assert sum(K24.nx.degree(a) for a in KA) == sum(K24.nx.degree(b) for b in KB) == 8
KD = {v: K24.lab(v, "d", str(K24.nx.degree(v)), dy=(-56 if v in KA else 58)) for v in KA + KB}

# exam 25S-A-Q1c: the complement of C_6
Q = BANK["25S-A-Q1c"]
assert Q.get("correctId") is None and "C_3" in Q["solution"]
COMP = sorted(tuple(e) for e in nx.complement(C6.nx).edges())
X = w.Graph("x", P6, C6E, extra=COMP, kinds=("hl",))
XC = nx.complement(X.nx)
assert XC.number_of_edges() == 9 and not nx.is_bipartite(XC)
TRI = ["v_1", "v_3", "v_5"]
assert all(XC.has_edge(u, v) for u in TRI for v in TRI if u != v)
assert all(not X.nx.has_edge(u, v) for u in TRI for v in TRI if u != v)          # one side of C_6
assert {d for _, d in XC.degree()} == {3}

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מהו גרף דו-צדדי, ואיך מזהים אותו."),
    P("נראה את המבחן של מעגלים אי-זוגיים, נספור צלעות לפי הצדדים, ונבין מה קורה במשלים."),
    P("ובסוף נפתור סעיף אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">G04 · גרפים: עצים, משלים, אוילר והמילטון</div><h1>גרפים דו-צדדיים</h1>'
         '<p>לזהות גרף דו-צדדי, לספור צלעות לפי הצדדים, ולהסביר למה המשלים שלו כמעט אף פעם לא דו-צדדי.</p>',
   layout="title")

idea = Scene("idea", "שני צדדים", [
    P("גרף הוא **דו-צדדי** אם אפשר לחלק את הצמתים לשתי קבוצות זרות ולא ריקות.", do=show("i-c1")),
    P("כך שכל צלע מחברת צומת מקבוצה אחת לצומת מהקבוצה השנייה. אין אף צלע בתוך קבוצה."),
    P("נוח לחשוב על זה כצביעה בשני צבעים, כך שלכל צלע יש קצה בכל צבע."),
    P("הנה מעגל על שישה צמתים. נצבע את $v_1$ בירוק, ואת השכן שלו בכתום.",
      say="הנה מעגל על שישה צמתים. נצבע את וִי אחת בירוק, ואת השכן שלו בכתום.", do=show(C6.A("v_1"), C6.B("v_2"))),
    P("וממשיכים לסירוגין לאורך המעגל: ירוק, כתום, ירוק, כתום.",
      do=show(C6.A("v_3"), C6.B("v_4"), C6.A("v_5"), C6.B("v_6"))),
    P("כל צלע מחברת ירוק לכתום. לכן המעגל הזה דו-צדדי: צד אחד הוא האי-זוגיים, והשני הזוגיים.", do=show("i-c2"),
      hold=0.5),
], stage=C6.html(),
   panel=st.card("i-c1", "rule", "🔑 דו-צדדי: $V=A\\cup B$ זרות ולא ריקות, וכל צלע בין $A$ ל-$B$")
         + st.card("i-c2", "ex", "$A=\\{v_1,v_3,v_5\\}$, $B=\\{v_2,v_4,v_6\\}$"))

odd = Scene("odd", "מעגל אי-זוגי", [
    P("ועכשיו מעגל על חמישה צמתים. נצבע באותה שיטה, החל מ-$v_1$.",
      say="ועכשיו מעגל על חמישה צמתים. נצבע באותה שיטה, החל מוִי אחת.", do=show(C5.A("v_1"))),
    P("השכן כתום, אחריו ירוק, אחריו כתום, ואז ירוק.", do=show(C5.B("v_2"), C5.A("v_3"), C5.B("v_4"), C5.A("v_5"))),
    P("אבל $v_5$ ו-$v_1$ שכנים, ושניהם ירוקים. הצביעה נתקעה.",
      say="אבל וִי חמש ווִי אחת שכנים, ושניהם ירוקים. הצביעה נתקעה.", do=show(C5.e("v_5", "v_1", "bad"))),
    P("ולא הייתה ברירה באף שלב: כל צבע נקבע על ידי הצבע של השכן הקודם."),
    P("זה המשפט: גרף הוא דו-צדדי אם ורק אם אין בו מעגל באורך אי-זוגי.", do=show("o-r")),
    P("ובפרט, גרף עם משולש אף פעם לא דו-צדדי. משולש הוא מעגל באורך שלוש.", do=show("o-t"), hold=0.5),
], stage=C5.html(),
   panel=st.card("o-r", "rule", "🔑 דו-צדדי ⟺ אין מעגל באורך אי-זוגי")
         + st.card("o-t", "trap", "⚠️ משולש = מעגל אי-זוגי: מיד לא דו-צדדי"))

ex2 = Scene("ex2", "ספירה לפי צדדים", [
    P("בגרף **דו-צדדי שלם**, כל צומת בצד אחד מחובר לכל צומת בצד השני.", do=show("k-c1")),
    P("כאן יש שני צמתים למעלה וארבעה למטה. לכן יש שתיים כפול ארבע, כלומר שמונה צלעות.", do=show("k-c2")),
    P("עכשיו נסתכל על הדרגות. כל צומת למעלה בדרגה ארבע, וכל צומת למטה בדרגה שתיים.", do=show(*KD.values())),
    P("סכום הדרגות למעלה: פעמיים ארבע, שמונה. וסכום הדרגות למטה: ארבע פעמים שתיים, גם שמונה.", do=show("k-c3")),
    P("זה נכון בכל גרף דו-צדדי: כל צלע נוגעת בדיוק בצומת אחד מכל צד.", do=show("k-r")),
    P("לכן סכום הדרגות בכל צד שווה בדיוק למספר הצלעות. לא לפעמיים מספר הצלעות.", hold=0.5),
], stage=K24.html(),
   panel=st.card("k-c1", "plain", "$K_{m,n}$: כל צומת של $A$ מחובר לכל צומת של $B$")
         + st.card("k-c2", "ex", "$|E(K_{2,4})|=2\\cdot4=8$")
         + st.card("k-c3", "ex", "$2\\cdot4=8=4\\cdot2$")
         + st.card("k-r", "rule", "🔑 $\\sum_{a\\in A}\\deg(a)=\\sum_{b\\in B}\\deg(b)=|E|$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן. בחלק הראשון מגדירים גרף דו-צדדי, כמו שראינו."),
    P("ובחלק השני שואלים: האם המשלים של המעגל על שישה צמתים הוא דו-צדדי?"),
    P("נתחיל מהמעגל. ראינו שהוא דו-צדדי, עם הצדדים האי-זוגיים והזוגיים.",
      do=show(X.A("v_1"), X.A("v_3"), X.A("v_5"))),
    P("עכשיו נבנה את המשלים: מוסיפים כל צלע שחסרה, ומוחקים את צלעות המעגל.",
      do=show(*[X.x(u, v) for u, v in COMP])),
    P("במשלים כל צומת מחובר לשלושה צמתים: כל מי שלא היה השכן שלו במעגל.",
      do=hide(*[X.b(u, v) for u, v in C6E])),
    P("ועכשיו הנקודה: $v_1$, $v_3$ ו-$v_5$ היו באותו צד, ולכן במעגל אין ביניהם אף צלע.",
      say="ועכשיו הנקודה: וִי אחת, וִי שלוש ווִי חמש היו באותו צד, ולכן במעגל אין ביניהם אף צלע."),
    P("במשלים, לכן, כל שלושתם מחוברים זה לזה. זה משולש.",
      do=show(X.e("v_1", "v_3"), X.e("v_3", "v_5"), X.e("v_1", "v_5"), "e-c1")),
    P("משולש הוא מעגל באורך שלוש, אי-זוגי. לכן המשלים **אינו** דו-צדדי.", do=show("e-c2"), hold=0.4),
    P("והמלכודת: לחשוב שאם הגרף דו-צדדי, גם המשלים שלו כזה. זה הפוך.", do=show("e-t")),
    P("צד עם שלושה צמתים או יותר, שאין בו צלעות בגרף, נהפך במשלים לגרף שלם, ובו משולש.", hold=0.6),
], stage=X.html(),
   panel=w.stem(Q["id"], "<b>ג1.</b> הגדירו: גרף דו-צדדי.<br><b>ג2.</b> האם המשלים של $C_6$ הוא דו-צדדי? נמקו.")
         + st.card("e-c1", "ex", "ב-$\\overline{C_6}$: משולש $v_1,v_3,v_5$")
         + st.card("e-c2", "rule", "🔑 יש מעגל אי-זוגי ⟸ לא דו-צדדי")
         + st.card("e-t", "trap", "⚠️ צד עם 3 צמתים נהפך במשלים למשולש"))

ROWS = [("דו-צדדי", "אין מעגל אי-זוגי"),
        ("$|E(K_{m,n})|$", "$mn$"),
        ("סכום דרגות בצד", "$|E|$"),
        ("צד עם 3 צמתים", "משולש במשלים")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: גרף דו-צדדי הוא גרף שאפשר לצבוע בשני צבעים, כך שכל צלע מחברת צבעים שונים.", do=show("t-r0")),
    P("והוא דו-צדדי בדיוק כשאין בו מעגל באורך אי-זוגי.", do=show("r-1")),
    P("בדו-צדדי שלם יש $m$ כפול $n$ צלעות, ובכל צד סכום הדרגות שווה למספר הצלעות.",
      say="בדו-צדדי שלם יש אֶם כפול אֶן צלעות, ובכל צד סכום הדרגות שווה למספר הצלעות.", do=show("t-r1", "t-r2")),
    P("ובמשלים, צד עם שלושה צמתים נהפך למשולש. נתראה ברמה הבאה.", do=show("t-r3"), hold=0.6),
], stage=w.table("t", ROWS, ["מה", "הכלל"]),
   panel=st.card("r-1", "rule", "🔑 מעגל אי-זוגי פוסל דו-צדדיות"))

VIDEO = Video("G04", "graphs", "גרפים דו-צדדיים", [title, idea, odd, ex2, exam, recap], bank={"25S-A-Q1c": None})

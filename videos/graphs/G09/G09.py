# -*- coding: utf-8 -*-
"""G09 · גרפי המילטון — video script (build: tools/video/vid.py G09).

Source: courses/graphs/C09.js (lesson + goal). Exam anchor: 23B-B-Q4a part א1 (there is no Hamiltonian bipartite graph
with |A|+|B| odd: true, a Hamiltonian cycle alternates sides, so it has 2|A| vertices), an open question (bank key
None) that no guided quiz uses. Part א2 (regular Euler graph with |V| even and |E| odd) is not solved here.
Avoided on purpose: every quiz case of C09 (K_{3,4}, K_{2,5}, K_{3,3}, K_{4,6}, 10 vertices with degrees >= 5, the
complement of a 3-regular graph on 10, P_5, two triangles sharing a vertex), the complement of P_n (boss 25S-A-Q3c),
"Hamiltonian path when the sides differ by one" (C09-Q6), and the lesson's K_{2,3}.
Worked examples: the triangular prism (Dirac applies, cycle drawn), the cube (Dirac does not apply, still
Hamiltonian), K_4 with a pendant vertex (a leaf kills the cycle). Every cycle is checked; the claim is brute-forced
on all bipartite graphs up to 7 vertices.
"""
import itertools as it
import networkx as nx
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_graphs as w


def ham_cycle(g, cyc):
    assert cyc[0] == cyc[-1] and len(set(cyc[:-1])) == g.number_of_nodes() == len(cyc) - 1
    assert all(g.has_edge(a, b) for a, b in zip(cyc, cyc[1:]))
    return True


def hamiltonian(g):
    vs = list(g)
    if len(vs) < 3:
        return False
    for perm in it.permutations(vs[1:]):
        c = [vs[0], *perm, vs[0]]
        if all(g.has_edge(a, b) for a, b in zip(c, c[1:])):
            return True
    return False


# ---------------------------------------------------------------- graphs (verified)
PP = {1: (250, 0), 2: (500, 420), 3: (0, 420), 4: (250, 150), 5: (370, 340), 6: (130, 340)}
PE = [(1, 2), (2, 3), (1, 3), (4, 5), (5, 6), (4, 6), (1, 4), (2, 5), (3, 6)]
PR = w.Graph("pr", PP, PE)
assert all(d >= 6 / 2 for _, d in PR.nx.degree())                    # Dirac: n = 6, every degree 3
CP = [1, 2, 3, 6, 5, 4, 1]
assert ham_cycle(PR.nx, CP)

QP = {"o0": (0, 0), "o1": (460, 0), "o2": (460, 460), "o3": (0, 460),
      "i0": (130, 130), "i1": (330, 130), "i2": (330, 330), "i3": (130, 330)}
QE = [("o0", "o1"), ("o1", "o2"), ("o2", "o3"), ("o3", "o0"), ("i0", "i1"), ("i1", "i2"), ("i2", "i3"),
      ("i3", "i0"), ("o0", "i0"), ("o1", "i1"), ("o2", "i2"), ("o3", "i3")]
CU = w.Graph("cu", QP, QE, names={v: "" for v in QP}, r=28)
assert nx.is_isomorphic(CU.nx, nx.hypercube_graph(3))
assert {d for _, d in CU.nx.degree()} == {3} and 3 < 8 / 2                   # Dirac does not apply
CC = ["o0", "o1", "o2", "o3", "i3", "i2", "i1", "i0", "o0"]
assert ham_cycle(CU.nx, CC)

LP = {"a": (230, 160), "b": (0, 0), "c": (0, 330), "d": (230, 400), "e": (520, 160)}
LE = [("a", "b"), ("a", "c"), ("a", "d"), ("b", "c"), ("b", "d"), ("c", "d"), ("a", "e")]
LO = w.Graph("lo", LP, LE, kinds=("hl", "bad"))
assert LO.nx.degree("e") == 1 and not hamiltonian(LO.nx) and nx.is_connected(LO.nx)

# ---------------------------------------------------------------- exam 23B-B-Q4a (א1)
Q = BANK["23B-B-Q4a"]
assert Q.get("correctId") is None and "2|A|" in Q["solution"]
for g in nx.graph_atlas_g()[3:]:
    if nx.is_connected(g) and nx.is_bipartite(g) and g.number_of_nodes() % 2 == 1:
        assert not hamiltonian(g)
COL = {"o0": "A", "o1": "B", "o2": "A", "o3": "B", "i0": "B", "i1": "A", "i2": "B", "i3": "A"}
assert all(COL[u] != COL[v] for u, v in QE)
assert [COL[v] for v in CC[:-1]] == ["A", "B"] * 4
CU2 = w.Graph("cb", QP, QE, names={v: "" for v in QP}, r=28, scale=0.75)
STEPI = {v: CU2.lab(v, "k", str(i + 1), dx=(-46 if v[0] == "o" and QP[v][0] == 0 else 46),
                    dy=(-40 if QP[v][1] in (0, 130) else 44)) for i, v in enumerate(CC[:-1])}

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבור מצלעות לצמתים: מעגל שעובר בכל צומת בדיוק פעם אחת."),
    P("נכיר את משפט Dirac, ונלמד גם איך מראים שמעגל כזה **לא** קיים.",
      say="נכיר את משפט דיראק, ונלמד גם איך מראים שמעגל כזה לא קיים."),
    P("ובסוף נוכיח טענה אמיתית ממבחן על גרפים דו-צדדיים.", hold=0.4),
], stage='<div class="kicker">G09 · גרפים: עצים, משלים, אוילר והמילטון</div><h1>גרפי המילטון</h1>'
         '<p>להחליט אם בגרף יש מעגל המילטון או מסלול המילטון, בעזרת משפט Dirac ותנאים הכרחיים.</p>', layout="title")

idea = Scene("idea", "מעגל המילטון", [
    P("**מעגל המילטון** הוא מעגל שעובר בכל צומת של הגרף בדיוק פעם אחת, וחוזר להתחלה.", do=show("i-c1")),
    P("לא צריך לעבור בכל הצלעות. וזה ההבדל מאוילר: אוילר עוסק בצלעות, והמילטון בצמתים.", do=show("i-c2")),
    P("גרף שיש בו מעגל כזה נקרא **גרף המילטון**. ואין כלל פשוט שמכריע תמיד, כמו אצל אוילר."),
    P("יש תנאי מספיק: משפט Dirac. אם יש לפחות שלושה צמתים, וכל דרגה היא לפחות חצי ממספר הצמתים, הגרף המילטון.",
      say="יש תנאי מספיק: משפט דיראק. אם יש לפחות שלושה צמתים, וכל דרגה היא לפחות חצי ממספר הצמתים, הגרף המילטון.",
      do=show("i-r")),
    P("הנה מנסרה: שני משולשים, וכל קודקוד מחובר לקודקוד המתאים במשולש השני."),
    P("יש בה שישה צמתים, וכל דרגה שלוש. שלוש זה בדיוק חצי משש, ולכן לפי Dirac יש מעגל המילטון.",
      say="יש בה שישה צמתים, וכל דרגה שלוש. שלוש זה בדיוק חצי משש, ולכן לפי דיראק יש מעגל המילטון.", do=show("i-c3")),
    P("והנה הוא: מ-$1$ ל-$2$ ול-$3$, יורדים ל-$6$, ממשיכים ל-$5$ ול-$4$, וחוזרים ל-$1$.",
      say="והנה הוא: מאחת לשתיים ולשלוש, יורדים לשש, ממשיכים לחמש ולארבע, וחוזרים לאחת.",
      do=show(*PR.walk(CP)), hold=0.5),
], stage=PR.html(),
   panel=st.card("i-c1", "rule", "מעגל המילטון: עובר בכל <b>צומת</b> בדיוק פעם אחת")
         + st.card("i-c2", "plain", "אוילר: צלעות. המילטון: צמתים")
         + st.card("i-r", "rule", "🔑 Dirac: $n\\ge3$ ו-$\\deg(v)\\ge\\frac n2$ לכל $v$ ⟸ המילטון")
         + st.card("i-c3", "ex", "מנסרה: $n=6$, כל הדרגות $3\\ge3$"))

ex1 = Scene("ex1", "כש-Dirac לא עוזר", [
    P("אבל Dirac הוא תנאי מספיק בלבד. כשהוא לא מתקיים, אי אפשר להסיק ממנו כלום.",
      say="אבל דיראק הוא תנאי מספיק בלבד. כשהוא לא מתקיים, אי אפשר להסיק ממנו כלום.", do=show("c-t")),
    P("הנה הקובייה: שמונה צמתים, וכל דרגה שלוש. שלוש קטן מארבע, אז Dirac לא חל.",
      say="הנה הקובייה: שמונה צמתים, וכל דרגה שלוש. שלוש קטן מארבע, אז דיראק לא חל."),
    P("ובכל זאת יש מעגל המילטון: מקיפים את הריבוע החיצוני, נכנסים פנימה, מקיפים את הפנימי, ויוצאים.",
      do=show(*CU.walk(CC))),
    P("כלומר דרגות נמוכות לא מוכיחות שאין מעגל. כדי להראות שיש, מציגים מעגל.", do=show("c-c1"), hold=0.5),
], stage=CU.html(),
   panel=st.card("c-t", "trap", "⚠️ Dirac לא מתקיים ⟸ לא אומר כלום")
         + st.card("c-c1", "rule", "🔑 כדי להוכיח שיש: מציגים מעגל"))

ex2 = Scene("ex2", "להפריך", [
    P("ואיך מראים שאין מעגל המילטון? מחפשים מכשול שכל מעגל חייב להיתקל בו.", do=show("l-c0")),
    P("בגרף הזה יש ארבעה צמתים שמחוברים כולם זה לזה, ועוד צומת $e$ שמחובר רק ל-$a$.",
      say="בגרף הזה יש ארבעה צמתים שמחוברים כולם זה לזה, ועוד צומת אִי שמחובר רק לאֵיי.", do=show(LO.m("e"))),
    P("במעגל, כל צומת צריך שני שכנים: אחד שממנו נכנסים, ואחד שאליו יוצאים.", do=show("l-c1")),
    P("ל-$e$ יש שכן אחד בלבד. לכן אף מעגל לא יכול לעבור דרכו, ואין מעגל המילטון.",
      say="לאִי יש שכן אחד בלבד. לכן אף מעגל לא יכול לעבור דרכו, ואין מעגל המילטון.",
      do=show(LO.e("a", "e", "bad"), "l-v")),
    P("עוד מכשולים: צומת שבלעדיו הגרף מתפרק, או גרף דו-צדדי עם מספר אי-זוגי של צמתים. את האחרון נוכיח עכשיו.",
      hold=0.5),
], stage=LO.html(),
   panel=st.card("l-c0", "plain", "להפריך: מכשול שכל מעגל נתקל בו")
         + st.card("l-c1", "rule", "🔑 במעגל לכל צומת שני שכנים")
         + st.card("l-v", "trap", "⚠️ צומת בדרגה 1 ⟸ אין מעגל המילטון"))

STEPS = ["נניח בשלילה: $C=x_1,x_2,\\dots,x_k$ מעגל המילטון, $k=|A|+|B|$",
         "בלי הגבלת הכלליות $x_1\\in A$, ואז $x_2\\in B$, $x_3\\in A$, ...",
         "$x_k$ שכן של $x_1$, לכן $x_k\\in B$: הצדדים מתחלפים",
         "כל המקומות האי-זוגיים ב-$A$, הזוגיים ב-$B$ ⟸ $k$ זוגי",
         "$k=2|A|$, בסתירה ל-$|A|+|B|$ אי-זוגי. הטענה נכונה"]
exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן: הוכיחו או הפריכו. לא קיים גרף המילטון דו-צדדי שבו מספר הצמתים אי-זוגי."),
    P("נסתכל קודם על הקובייה. היא דו-צדדית: נצבע בירוק ובכתום, וכל צלע מחברת שני צבעים.",
      do=show(*[CU2.A(v) for v in QP if COL[v] == "A"], *[CU2.B(v) for v in QP if COL[v] == "B"])),
    P("נעבור לאורך מעגל ההמילטון שלה. הצבעים מתחלפים: ירוק, כתום, ירוק, כתום.",
      do=show(*CU2.walk(CC), *STEPI.values())),
    P("ההוכחה הכללית: נניח בשלילה שיש מעגל המילטון, ובו $k$ צמתים, כלומר כל הצמתים.",
      say="ההוכחה הכללית: נניח בשלילה שיש מעגל המילטון, ובו קֵיי צמתים, כלומר כל הצמתים.", do=show("e-s0")),
    P("הצומת הראשון בצד אחד. אז השני בצד השני, כי ביניהם צלע. וכך הלאה, לסירוגין.", do=show("e-s1")),
    P("הצומת האחרון שכן של הראשון, כי המעגל נסגר. לכן גם הוא בצד השני.", do=show("e-s2")),
    P("כלומר הצמתים במקומות האי-זוגיים בצד אחד, ובמקומות הזוגיים בצד השני, ו-$k$ זוגי.",
      say="כלומר הצמתים במקומות האי-זוגיים בצד אחד, ובמקומות הזוגיים בצד השני, וקֵיי זוגי.", do=show("e-s3")),
    P("אבל $k$ הוא מספר כל הצמתים, שלפי ההנחה אי-זוגי. סתירה, ולכן הטענה נכונה.",
      say="אבל קֵיי הוא מספר כל הצמתים, שלפי ההנחה אי-זוגי. סתירה, ולכן הטענה נכונה.", do=show("e-s4"), hold=0.4),
    P("והמלכודת: לבדוק כמה גרפים קטנים ולהכריז שזה נכון. בהוכחה צריך את טיעון הסירוגין, שעובד לכל גרף.",
      do=show("e-t"), hold=0.6),
], stage=f'<div class="gr-row">{CU2.html()}{w.steps("e", STEPS, cls="gr-sm")}</div>',
   panel=w.stem(Q["id"], "הוכיחו או הפריכו: לא קיים גרף Hamilton דו-צדדי $G=(A,B,E)$ כך ש-$|A|+|B|$ הוא מספר אי-זוגי.")
         + st.card("e-t", "trap", "⚠️ דוגמאות הן לא הוכחה: הטיעון הוא הסירוגין בין הצדדים"))

ROWS = [("Dirac", "$\\deg(v)\\ge\\frac n2$ ⟸ המילטון"),
        ("Dirac לא מתקיים", "לא מסיקים כלום"),
        ("צומת בדרגה 1", "אין מעגל"),
        ("דו-צדדי המילטון", "מספר הצמתים זוגי")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: מעגל המילטון עובר בכל צומת פעם אחת.", do=show("r-1")),
    P("לפי Dirac, אם כל דרגה היא לפחות חצי ממספר הצמתים, יש מעגל כזה. ואם לא, לא מסיקים כלום.",
      say="לפי דיראק, אם כל דרגה היא לפחות חצי ממספר הצמתים, יש מעגל כזה. ואם לא, לא מסיקים כלום.",
      do=show("t-r0", "t-r1")),
    P("כדי להפריך מחפשים מכשול: צומת בדרגה אחת, או גרף דו-צדדי עם מספר אי-זוגי של צמתים.", do=show("t-r2")),
    P("כי בגרף דו-צדדי המעגל מתחלף בין הצדדים, ולכן אורכו זוגי. נתראה ברמה הבאה.", do=show("t-r3"),
      hold=0.6),
], stage=w.table("t", ROWS, ["מה", "מה מסיקים"]),
   panel=st.card("r-1", "rule", "🔑 להוכיח: מציגים מעגל. להפריך: מכשול כללי"))

VIDEO = Video("G09", "graphs", "גרפי המילטון", [title, idea, ex1, ex2, exam, recap], bank={"23B-B-Q4a": None})

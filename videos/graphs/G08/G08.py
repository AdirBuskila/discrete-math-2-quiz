# -*- coding: utf-8 -*-
"""G08 · גרפי אוילר — video script (build: tools/video/vid.py G08).

Source: courses/graphs/C08.js (lesson + goal). Exam anchor: 25B-B-Q4a (prove or refute: a bipartite Euler graph has
an even number of edges; true, |E| = sum of the degrees on one side), an open question (bank key None) that no guided
quiz uses and that no quiz item copies.
Avoided on purpose: every quiz case of C08 (K_6/K_7/K_8/K_{3,4}, K_{2,3}, the Euler circuit length of K_9, two
disjoint triangles, complements of C_n and of P_6), the complement of P_n (boss 25S-A-Q3c) and K_11 (25S-A-Q4a).
Worked examples: K_5 (an Euler circuit drawn edge by edge), K_4 (odd degrees), the "house" (exactly two odd vertices:
an open Euler trail). Every walk is checked to use each edge exactly once; the claim is brute-forced on all graphs
up to 7 vertices.
"""
import networkx as nx
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_graphs as w


def euler_walk(g, walk, closed):
    es = [frozenset(e) for e in zip(walk, walk[1:])]
    assert all(g.has_edge(*e) for e in es) and len(set(es)) == len(es) == g.number_of_edges()
    assert (walk[0] == walk[-1]) == closed
    return True


# ---------------------------------------------------------------- graphs (verified)
K5P = w.circle_pos([1, 2, 3, 4, 5], 250, 240, 220)
K5 = w.Graph("k5", K5P, [(u, v) for u in range(1, 6) for v in range(u + 1, 6)])
assert {d for _, d in K5.nx.degree()} == {4} and nx.is_connected(K5.nx)
W5 = [1, 2, 3, 4, 5, 1, 3, 5, 2, 4, 1]
assert euler_walk(K5.nx, W5, True) and nx.is_eulerian(K5.nx)
NUM5 = [K5.elab(a, b, "n", str(i + 1)) for i, (a, b) in enumerate(zip(W5, W5[1:]))]

K4 = nx.complete_graph(4)
assert {d for _, d in K4.degree()} == {3} and not nx.is_eulerian(K4)

HP = {"e": (300, 0), "a": (130, 180), "b": (470, 180), "c": (470, 450), "d": (130, 450)}
HE = [("e", "a"), ("e", "b"), ("a", "b"), ("b", "c"), ("c", "d"), ("d", "a")]
H = w.Graph("hs", HP, HE)
assert sorted(v for v in HP if H.nx.degree(v) % 2) == ["a", "b"] and not nx.is_eulerian(H.nx)
WH = ["a", "e", "b", "a", "d", "c", "b"]
assert euler_walk(H.nx, WH, False) and nx.has_eulerian_path(H.nx)
NUMH = [H.elab(a, b, "n", str(i + 1)) for i, (a, b) in enumerate(zip(WH, WH[1:]))]
HD = H.deg_labels("d", at={"c": (0, 62), "d": (0, 62), "a": (-58, -20), "b": (58, -20)})

# ---------------------------------------------------------------- exam 25B-B-Q4a
Q = BANK["25B-B-Q4a"]
assert Q.get("correctId") is None and "זוגי" in Q["solution"]
for g in nx.graph_atlas_g()[1:]:
    if g.number_of_edges() and nx.is_bipartite(g):
        if all(d % 2 == 0 for _, d in g.degree()):                 # even degrees suffice, connected or not
            assert g.number_of_edges() % 2 == 0
# the example: C_6 with its two sides
V6 = [f"v_{i}" for i in range(1, 7)]
C6 = w.Graph("c6", w.circle_pos(V6, 210, 200, 180), [(V6[i], V6[(i + 1) % 6]) for i in range(6)], r=28, scale=0.7)
assert nx.is_eulerian(C6.nx) and nx.is_bipartite(C6.nx) and C6.nx.number_of_edges() == 6
# bipartiteness is needed: the triangle is an Euler graph with 3 edges
assert nx.is_eulerian(nx.cycle_graph(3)) and nx.cycle_graph(3).number_of_edges() == 3

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד מתי אפשר לעבור על כל הצלעות של גרף, כל צלע פעם אחת בדיוק."),
    P("נכיר את משפט אוילר, ונראה שהתשובה תלויה רק בדרגות ובקשירות."),
    P("ובסוף נוכיח טענה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">G08 · גרפים: עצים, משלים, אוילר והמילטון</div><h1>גרפי אוילר</h1>'
         '<p>להחליט אם בגרף יש מעגל אוילר או מסלול אוילר לפי הדרגות והקשירות.</p>', layout="title")

idea = Scene("idea", "מעגל אוילר", [
    P("**מעגל אוילר** הוא טיול סגור שעובר בכל צלע של הגרף בדיוק פעם אחת.", do=show("i-c1")),
    P("מותר לחזור לאותו צומת כמה פעמים. אסור לחזור על צלע."),
    P("גרף שיש בו מעגל כזה נקרא **גרף אוילר**."),
    P("למה הדרגות חשובות? בכל פעם שהטיול נכנס לצומת, הוא גם יוצא ממנו בצלע אחרת.", do=show("i-c2")),
    P("כך הצלעות של כל צומת מתחלקות לזוגות: כניסה ויציאה. לכן כל דרגה חייבת להיות זוגית."),
    P("וגם צריך שהגרף יהיה קשיר. אחרת אי אפשר להגיע לצלעות שבחלק אחר."),
    P("משפט אוילר אומר שזה גם מספיק: גרף קשיר עם צלעות, שכל הדרגות בו זוגיות, הוא גרף אוילר.",
      do=show("i-r"), hold=0.5),
], stage=st.card("i-c1", "rule", "מעגל אוילר: טיול סגור שעובר בכל <b>צלע</b> בדיוק פעם אחת")
         + st.card("i-c2", "ex", "כל מעבר דרך צומת משתמש בשתי צלעות שלו: נכנסים ויוצאים"),
   panel=st.card("i-r", "rule", "🔑 משפט אוילר: יש מעגל אוילר ⟺ הגרף קשיר וכל הדרגות זוגיות"))

ex1 = Scene("ex1", "הגרף השלם על חמישה", [
    P("דוגמה: הגרף השלם על חמישה צמתים. כל צומת מחובר לארבעה אחרים.", do=show("x-c1")),
    P("כל הדרגות ארבע, זוגיות, והגרף קשיר. לכן לפי המשפט יש בו מעגל אוילר."),
    P("נמצא אחד. יוצאים מ-$1$ ומקיפים את המחומש: $2$, $3$, $4$, $5$, וחזרה ל-$1$.",
      say="נמצא אחד. יוצאים מאחת ומקיפים את המחומש: שתיים, שלוש, ארבע, חמש, וחזרה לאחת.",
      do=show(*[K5.e(a, b) for a, b in zip(W5[:6], W5[1:6])], *NUM5[:5])),
    P("ממשיכים על הכוכב שבפנים: $3$, $5$, $2$, $4$, וחזרה ל-$1$.",
      say="ממשיכים על הכוכב שבפנים: שלוש, חמש, שתיים, ארבע, וחזרה לאחת.",
      do=show(*[K5.e(a, b) for a, b in zip(W5[5:], W5[6:])], *NUM5[5:])),
    P("עשר צלעות, כל אחת פעם אחת, וחזרנו לנקודת ההתחלה.", do=show("x-c2")),
    P("ובגרף השלם על ארבעה צמתים? שם כל דרגה שלוש, אי-זוגית. לכן אין בו מעגל אוילר.", do=show("x-t"), hold=0.5),
], stage=K5.html(),
   panel=st.card("x-c1", "ex", "$K_5$: כל הדרגות 4")
         + st.card("x-c2", "ex", "$1,2,3,4,5,1,3,5,2,4,1$: עשר צלעות")
         + st.card("x-t", "trap", "⚠️ $K_4$: כל הדרגות 3, אין מעגל אוילר"))

ex2 = Scene("ex2", "מסלול אוילר", [
    P("ומה אם לא חייבים לחזור להתחלה? טיול כזה נקרא **מסלול אוילר**.", do=show("h-c1")),
    P("בבית הזה הדרגות של $a$ ושל $b$ הן שלוש. כל השאר שתיים.", say="בבית הזה הדרגות של אֵיי ושל בִּי הן שלוש. כל השאר שתיים.",
      do=show(*HD.values())),
    P("צומת באמצע הטיול צריך דרגה זוגית. רק נקודת ההתחלה ונקודת הסיום יכולות להיות אי-זוגיות."),
    P("לכן מתחילים ב-$a$ ומסיימים ב-$b$: עולים לגג, יורדים ל-$b$, חוזרים ל-$a$.",
      say="לכן מתחילים באֵיי ומסיימים בבִּי: עולים לגג, יורדים לבִּי, חוזרים לאֵיי.",
      do=show(*[H.e(a, b) for a, b in zip(WH[:4], WH[1:4])], *NUMH[:3])),
    P("ומשם למטה, לאורך הרצפה, ובחזרה למעלה אל $b$. שש צלעות, כל אחת פעם אחת.",
      say="ומשם למטה, לאורך הרצפה, ובחזרה למעלה אל בִּי. שש צלעות, כל אחת פעם אחת.",
      do=show(*[H.e(a, b) for a, b in zip(WH[3:], WH[4:])], *NUMH[3:])),
    P("הכלל: מסלול אוילר פתוח קיים בדיוק כשהגרף קשיר, ויש בו **שני** צמתים בדרגה אי-זוגית.", do=show("h-r"),
      hold=0.5),
], stage=H.html(),
   panel=st.card("h-c1", "plain", "מסלול אוילר: עובר בכל צלע פעם אחת, לא בהכרח נסגר")
         + st.card("h-r", "rule", "🔑 מסלול פתוח ⟺ קשיר ובדיוק 2 צמתים אי-זוגיים. הוא מתחיל באחד ונגמר בשני"))

STEPS = ["$G$ גרף אוילר ⟸ $\\deg(v)$ זוגי לכל $v$",
         "כל צלע מחברת צומת של $A$ לצומת של $B$",
         "לכן $|E|=\\sum_{a\\in A}\\deg(a)$",
         "סכום של מספרים זוגיים ⟸ $|E|$ זוגי. הטענה נכונה"]
exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו סעיף ממבחן. $G$ גרף דו-צדדי. הוכיחו או הפריכו: אם $G$ גרף אוילר, מספר הצלעות שלו זוגי.",
      say="ועכשיו סעיף ממבחן. גִ'י גרף דו-צדדי. הוכיחו או הפריכו: אם גִ'י גרף אוילר, מספר הצלעות שלו זוגי."),
    P("נבדוק קודם דוגמה: מעגל על שישה צמתים. הוא דו-צדדי, וכל הדרגות שתיים, אז הוא גרף אוילר.",
      do=show(*[C6.A(v) for v in V6[0::2]], *[C6.B(v) for v in V6[1::2]])),
    P("ויש בו שש צלעות, מספר זוגי. אבל דוגמה היא לא הוכחה. נוכיח באופן כללי.", hold=0.3),
    P("הגרף הוא גרף אוילר, ולכן כל הדרגות בו זוגיות.", do=show("e-s0")),
    P("הגרף דו-צדדי: כל צלע מחברת צומת אחד מהצד הירוק לצומת אחד מהצד הכתום.", do=show("e-s1")),
    P("לכן אם נחבר רק את הדרגות של הצד הירוק, כל צלע תיספר פעם אחת בדיוק.", do=show("e-s2")),
    P("כלומר מספר הצלעות שווה לסכום הדרגות בצד אחד. וזה סכום של מספרים זוגיים, ולכן זוגי.", do=show("e-s3")),
    P("הטענה נכונה.", hold=0.4),
    P("המלכודת: להשתמש במשפט הדרגות על כל הגרף. סכום כל הדרגות הוא פעמיים מספר הצלעות, תמיד זוגי.",
      do=show("e-t")),
    P("זה לא אומר כלום על מספר הצלעות עצמו. רק הספירה בצד אחד נותנת אותו."),
    P("ודו-צדדיות באמת נחוצה: משולש הוא גרף אוילר עם שלוש צלעות, מספר אי-זוגי.", do=show("e-t2"), hold=0.6),
], stage=f'<div class="gr-stack">{C6.html()}{w.steps("e", STEPS, cls="gr-sm")}</div>',
   panel=w.stem(Q["id"], "יהי $G=(A,B,E)$ גרף בלתי מכוון ודו-צדדי. הוכיחו או הפריכו: אם $G$ הוא גרף Euler, אזי $|E|$ "
                "הוא מספר זוגי.")
         + st.card("e-t", "trap", "⚠️ $\\sum_{v\\in V}\\deg(v)=2|E|$ תמיד זוגי: לא עוזר")
         + st.card("e-t2", "ex", "משולש: אוילר, $|E|=3$. אבל לא דו-צדדי"))

ROWS = [("מעגל אוילר", "קשיר, כל הדרגות זוגיות"),
        ("מסלול אוילר פתוח", "קשיר, בדיוק 2 אי-זוגיים"),
        ("דו-צדדי", "$|E|=\\sum_{a\\in A}\\deg(a)$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: מעגל אוילר עובר בכל צלע פעם אחת, וחוזר להתחלה.", do=show("t-r0")),
    P("הוא קיים בדיוק כשהגרף קשיר וכל הדרגות זוגיות.", do=show("r-1")),
    P("ואם יש בדיוק שני צמתים בדרגה אי-זוגית, יש מסלול אוילר שמתחיל באחד ונגמר בשני.", do=show("t-r1")),
    P("ובגרף דו-צדדי, סכום הדרגות בצד אחד שווה למספר הצלעות. נתראה ברמה הבאה.", do=show("t-r2"), hold=0.6),
], stage=w.table("t", ROWS, ["מה", "מתי"]),
   panel=st.card("r-1", "trap", "⚠️ דרגות זוגיות לבד לא מספיקות: צריך גם קשירות"))

VIDEO = Video("G08", "graphs", "גרפי אוילר", [title, idea, ex1, ex2, exam, recap], bank={"25B-B-Q4a": None})

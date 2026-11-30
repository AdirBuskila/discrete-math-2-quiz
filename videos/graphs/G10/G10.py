# -*- coding: utf-8 -*-
"""G10 · מבחן: גרפים — boss walkthrough (build: tools/video/vid.py G10).

Source: courses/graphs/C10.js (boss level, goal). Three real exam parts, all open questions (bank key None), none a
boss-quiz id and none a content twin of a quiz item:
  20B-A-Q5a  is 1,1,2,3,3,3,6,7,8 a degree sequence? No (a vertex of degree 8 forces two isolated vertices after it
             is removed, and the vertex of degree 7 then has at most 5 neighbours). Not a twin of the boss item
             25B-A-Q4a (6,4,4,2,2,2,2) or of the C03 sequences.
  22B-A-Q1c  a tree with an even number of edges has a cut vertex of even degree.
  25S-A-Q4c  part ג2: a connected graph with one vertex of degree 2 and all others of degree 3 is not bipartite.
             Replaces the plan's 25S-A-Q4a (longest trail in K_11 = 55), which is the same computation as C08-Q3
             (the Euler circuit length of K_9) with another n. Part ג1 (n odd) is not solved: it repeats G06.
Avoided on purpose: the six boss quiz items (25B-A-Q4a, 21B-B-Q3c, 24B-A-Q3c, 25B-A-Q4b, 25B-B-Q1c, 25S-A-Q3c).
Every claim is checked: Havel-Hakimi / networkx for the sequence, all trees up to 11 vertices, all graphs up to
7 vertices for the third part.
"""
import networkx as nx
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_graphs as w

# ---------------------------------------------------------------- 20B-A-Q5a
Q1 = BANK["20B-A-Q5a"]
assert Q1.get("correctId") is None and "0,0,1,2,2,2,5,6" in Q1["solution"].replace(" ", "")
S = [1, 1, 2, 3, 3, 3, 6, 7, 8]
assert sum(S) == 34 and sum(S) % 2 == 0 and max(S) == len(S) - 1          # parity and max both pass
_, _, ok = w.havel_hakimi(S)
assert not ok and not nx.is_graphical(S)
REST = sorted(d - 1 for d in S[:-1])                                       # v_9 is adjacent to everybody
assert REST == [0, 0, 1, 2, 2, 2, 5, 6]
assert 6 > (len(REST) - 1) - REST.count(0)                                 # v_8 needs 6 of only 7-2 = 5 candidates

# ---------------------------------------------------------------- 22B-A-Q1c
Q2 = BANK["22B-A-Q1c"]
assert Q2.get("correctId") is None and "צומת הפרדה" in Q2["solution"]
for n in range(2, 12):
    for t in nx.nonisomorphic_trees(n):
        if (n - 1) % 2 == 0:
            ev = [v for v in t if t.degree(v) % 2 == 0]
            assert n % 2 == 1 and ev and all(t.degree(v) >= 2 for v in ev)
            assert all(v in set(nx.articulation_points(t)) for v in ev)
TP = {1: (300, 220), 2: (140, 100), 3: (0, 20), 4: (460, 100), 5: (600, 20), 6: (180, 400), 7: (420, 400)}
TE = [(1, 2), (2, 3), (1, 4), (4, 5), (1, 6), (1, 7)]
T = w.Graph("bt", TP, TE, kinds=("hl", "bad"), scale=0.65)
assert nx.is_tree(T.nx) and T.nx.number_of_edges() == 6 and T.nx.degree(2) == 2
assert not nx.is_connected(T.nx.subgraph([v for v in TP if v != 2]))
TD = T.deg_labels("d", at={3: (0, -52), 5: (0, -52), 6: (0, 60), 7: (0, 60), 1: (0, -54)})

# ---------------------------------------------------------------- 25S-A-Q4c (ג2)
Q3 = BANK["25S-A-Q4c"]
assert Q3.get("correctId") is None and "3(|A|-|B|)=1" in Q3["solution"].replace(" ", "")
for g in nx.graph_atlas_g()[1:]:
    ds = sorted(d for _, d in g.degree())
    if ds and ds.count(2) == 1 and set(ds) <= {2, 3} and nx.is_connected(g):
        assert not nx.is_bipartite(g)
for a in range(1, 30):                                                     # 2 + 3(|A|-1) = 3|B| has no solution
    for b in range(1, 30):
        assert 2 + 3 * (a - 1) != 3 * b
GP = {"w": (300, 0), "a": (120, 170), "b": (480, 170), "c": (120, 420), "d": (480, 420)}
GE = [("w", "a"), ("w", "b"), ("a", "c"), ("a", "d"), ("b", "c"), ("b", "d"), ("c", "d")]
G = w.Graph("bg", GP, GE, kinds=("hl",), scale=0.65)
assert sorted(d for _, d in G.nx.degree()) == [2, 3, 3, 3, 3] and nx.is_connected(G.nx) and not nx.is_bipartite(G.nx)
assert G.nx.has_edge("a", "c") and G.nx.has_edge("c", "d") and G.nx.has_edge("a", "d")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה סרטון המבחן של קורס הגרפים. נפתור שלושה סעיפים אמיתיים ממבחנים, אחד אחרי השני."),
    P("סדרת דרגות שנראית תקינה, עץ עם מספר זוגי של צלעות, וגרף שאינו דו-צדדי."),
    P("בכל אחד נראה את הכלי, את ההוכחה המלאה, ואת המלכודת.", hold=0.4),
], stage='<div class="kicker">G10 · גרפים: עצים, משלים, אוילר והמילטון</div><h1>מבחן: גרפים</h1>'
         '<p>לפתור שאלות אמיתיות ממבחנים: סדרות דרגות, משלים, עצים, אוילר והמילטון.</p>', layout="title")

ST1 = ["הסכום $34$ זוגי, והמקסימום $8=n-1$: שני התנאים מתקיימים",
       "$\\deg(v_9)=8$: $v_9$ שכן של כל שאר הצמתים",
       "ב-$G-v_9$ הדרגות: $0,0,1,2,2,2,5,6$",
       "$v_8$ צריך 6 שכנים, אבל רק $7-2=5$ אינם מבודדים",
       "סתירה: אין גרף כזה"]
q1 = Scene("q1", "סעיף 1: סדרת דרגות", [
    P("סעיף ראשון: האם יש גרף עם הדרגות אחת, אחת, שתיים, שלוש, שלוש, שלוש, שש, שבע, שמונה?"),
    P("תשעה צמתים. הסכום שלושים וארבע, זוגי. והדרגה הגבוהה, שמונה, היא בדיוק תשעה פחות אחת.", do=show("a-s0")),
    P("שתי הבדיקות הראשונות עוברות. כאן המלכודת: לענות ״כן״ בגלל זה.", do=show("a-t")),
    P("נסמן את הצמתים לפי הסדר. הצומת האחרון בדרגה שמונה, ולכן הוא שכן של **כל** שאר הצמתים.", do=show("a-s1")),
    P("נמחק אותו. כל אחד מהשמונה האחרים מאבד שכן אחד, ונשארות הדרגות: אפס, אפס, אחת, שתיים, שתיים, שתיים, חמש, שש.",
      do=show("a-s2")),
    P("בגרף שנשאר יש שמונה צמתים, ושניים מהם מבודדים."),
    P("הצומת בדרגה שש צריך שישה שכנים. אבל מלבדו יש רק חמישה צמתים שאינם מבודדים.", do=show("a-s3")),
    P("סתירה. לכן אין גרף עם הסדרה הזאת.", do=show("a-s4"), hold=0.4),
    P("אפשר להגיע לאותה מסקנה גם בהרצה של Havel-Hakimi: בצעד השני יוצא מספר שלילי.",
      say="אפשר להגיע לאותה מסקנה גם בהרצה של האבל חקימי: בצעד השני יוצא מספר שלילי.", hold=0.5),
], stage=w.steps("a", ST1),
   panel=w.stem(Q1["id"], "האם קיים גרף לא מכוון שסדרת הדרגות שלו היא $(1,1,2,3,3,3,6,7,8)$?")
         + st.card("a-t", "trap", "⚠️ סכום זוגי ומקסימום $\\le n-1$ הם הכרחיים, לא מספיקים"))

ST2 = ["$T$ עץ ⟸ $|E|=n-1$. $|E|$ זוגי ⟸ $n$ אי-זוגי",
       "מספר הצמתים בדרגה אי-זוגית זוגי, ו-$n$ אי-זוגי ⟸ יש $v$ בדרגה זוגית",
       "$T$ קשיר ו-$n>1$ ⟸ $\\deg(v)\\ge1$, ולכן $\\deg(v)\\ge2$",
       "$x,y$ שכנים של $v$: המסלול היחיד ביניהם הוא $x,v,y$",
       "ב-$T-v$ אין מסלול מ-$x$ ל-$y$: $v$ צומת הפרדה"]
q2 = Scene("q2", "סעיף 2: עץ", [
    P("סעיף שני: $T$ עץ עם יותר מצומת אחד, ומספר הצלעות בו זוגי.", say="סעיף שני: טִי עץ עם יותר מצומת אחד, ומספר הצלעות בו זוגי."),
    P("צריך להראות שיש בו צומת הפרדה בדרגה זוגית. צומת הפרדה: צומת שאם מוחקים אותו, הגרף מפסיק להיות קשיר."),
    P("בעץ מספר הצלעות הוא $n$ פחות אחת. הוא זוגי, ולכן $n$ אי-זוגי.",
      say="בעץ מספר הצלעות הוא אֶן פחות אחת. הוא זוגי, ולכן אֶן אי-זוגי.", do=show("b-s0")),
    P("מספר הצמתים בדרגה אי-זוגית תמיד זוגי. אם כולם היו אי-זוגיים, היו $n$ כאלה, מספר אי-זוגי.",
      say="מספר הצמתים בדרגה אי-זוגית תמיד זוגי. אם כולם היו אי-זוגיים, היו אֶן כאלה, מספר אי-זוגי."),
    P("לכן יש צומת $v$ בדרגה זוגית.", say="לכן יש צומת וִי בדרגה זוגית.", do=show("b-s1", "bt-w", *TD.values())),
    P("הדרגה שלו לא אפס, כי העץ קשיר ויש בו יותר מצומת אחד. לכן היא לפחות שתיים.", do=show("b-s2")),
    P("בעץ הזה, למשל, הצומת $2$ בדרגה שתיים. יש לו שני שכנים: $1$ ו-$3$.",
      say="בעץ הזה, למשל, הצומת שתיים בדרגה שתיים. יש לו שני שכנים: אחת ושלוש.", do=show(T.m(2), T.m(1), T.m(3))),
    P("בעץ יש מסלול יחיד בין כל שני צמתים. בין שני השכנים, זה המסלול שעובר דרך הצומת עצמו.",
      do=show(T.e(1, 2), T.e(2, 3), "b-s3")),
    P("לכן אחרי שמוחקים אותו, אין מסלול בין שני השכנים. הוא צומת הפרדה, ובדרגה זוגית.", do=show("b-s4"), hold=0.4),
    P("המלכודת: לבחור צומת בדרגה זוגית בלי לוודא שהוא לא בדרגה אפס. עלה או צומת מבודד אינם צומת הפרדה.",
      do=show("b-t"), hold=0.5),
], stage=f'<div class="gr-stack"><div id="bt-w" class="h">{T.html()}</div>{w.steps("b", ST2, cls="gr-sm")}</div>',
   panel=w.stem(Q2["id"], "יהי $T=(V,E)$ עץ כך ש-$n=|V|>1$ ו-$|E|$ זוגי. הראו שב-$T$ קיים צומת הפרדה (אחד לפחות) "
                "שדרגתו זוגית.")
         + st.card("b-t", "trap", "⚠️ צריך דרגה זוגית <b>ושונה מ-0</b>: אז יש שני שכנים"))

ST3 = ["נניח בשלילה ש-$G=(A,B,E)$ דו-צדדי, והצומת בדרגה 2 ב-$A$",
       "כל צלע בין $A$ ל-$B$: $\\sum_{A}\\deg=\\sum_{B}\\deg=|E|$",
       "$2+3(|A|-1)=3|B|$",
       "$3(|B|-|A|)=-1$: אגף שמאל מתחלק ב-3, אגף ימין לא. סתירה"]
q3 = Scene("q3", "סעיף 3: לא דו-צדדי", [
    P("סעיף שלישי: גרף קשיר, ובו צומת **אחד** בדרגה שתיים, וכל שאר הצמתים בדרגה שלוש."),
    P("צריך להוכיח שהגרף אינו דו-צדדי.", hold=0.2),
    P("הנה דוגמה לגרף כזה. יש בו משולש, ולכן הוא לא דו-צדדי. אבל צריך להוכיח לכל גרף כזה.",
      do=show("bg-w", G.e("a", "c"), G.e("c", "d"), G.e("a", "d"))),
    P("נניח בשלילה שהגרף דו-צדדי, ונקרא לצד שבו נמצא צומת הדרגה שתיים $A$.",
      say="נניח בשלילה שהגרף דו-צדדי, ונקרא לצד שבו נמצא צומת הדרגה שתיים אֵיי.", do=show("c-s0")),
    P("בגרף דו-צדדי כל צלע נוגעת בצומת אחד מכל צד. לכן סכום הדרגות בכל צד שווה למספר הצלעות.", do=show("c-s1")),
    P("בצד $A$: שתיים, ועוד שלוש לכל אחד מהצמתים האחרים בו. בצד השני: שלוש לכל צומת.",
      say="בצד אֵיי: שתיים, ועוד שלוש לכל אחד מהצמתים האחרים בו. בצד השני: שלוש לכל צומת.", do=show("c-s2")),
    P("נעביר אגפים: שלוש כפול ההפרש בין גודלי הצדדים שווה למינוס אחת.", do=show("c-s3")),
    P("אבל שלוש כפול מספר שלם מתחלק בשלוש, ומינוס אחת לא. סתירה, והגרף אינו דו-צדדי.", hold=0.4),
    P("המלכודת: לשכוח לספור את צומת הדרגה שתיים בנפרד, ולכתוב שלוש כפול גודל הצד.", do=show("c-t")),
    P("אז שני הסכומים נראים שווים, ולא מקבלים שום סתירה.", hold=0.5),
], stage=f'<div class="gr-stack"><div id="bg-w" class="h">{G.html()}</div>{w.steps("c", ST3, cls="gr-sm")}</div>',
   panel=w.stem(Q3["id"], "$G=(V,E)$ גרף לא מכוון וקשיר, שבו צומת אחד בלבד בדרגה 2 ושאר הצמתים בדרגה 3. "
                "<b>ג2.</b> הוכיחו: $G$ אינו דו-צדדי.")
         + st.card("c-t", "trap", "⚠️ הצומת בדרגה 2 נספר לבד: $2+3(|A|-1)$"))

ROWS = [("סדרת דרגות", "סכום זוגי לא מספיק: מוחקים צומת מחובר לכולם"),
        ("עץ עם $|E|$ זוגי", "$n$ אי-זוגי ⟸ דרגה זוגית"),
        ("דו-צדדי", "$\\sum_A\\deg=\\sum_B\\deg=|E|$")]
recap = Scene("recap", "סיכום", [
    P("לסיכום: בסדרת דרגות, סכום זוגי לא מספיק. צומת שמחובר לכולם מאפשר למחוק אותו ולבדוק מה נשאר.",
      do=show("t-r0")),
    P("בעץ, מספר הצלעות קובע את זוגיות מספר הצמתים, ומשם יוצאת דרגה זוגית.", do=show("t-r1")),
    P("ובגרף דו-צדדי, סכום הדרגות בכל צד שווה למספר הצלעות. זה כלי חזק להוכחות שלילה.", do=show("t-r2")),
    P("בהצלחה במבחן!", hold=0.8),
], stage=w.table("t", ROWS, ["סוג השאלה", "הכלי"]),
   panel=st.card("r-1", "rule", "🔑 בהוכחה מציינים כל משפט שמשתמשים בו").replace(" h\"", "\""))

VIDEO = Video("G10", "graphs", "מבחן: גרפים", [title, q1, q2, q3, recap],
              bank={"20B-A-Q5a": None, "22B-A-Q1c": None, "25S-A-Q4c": None})

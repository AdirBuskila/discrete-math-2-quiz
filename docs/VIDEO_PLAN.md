# Video plan — בדידה 2 (discrete-math-2-quiz)

One narrated video per guided level (presenter Shosh, Hebrew TTS), 4–6 minutes: title → idea → 1–2 worked examples →
one exam question (or part) with its trap → ~20 s recap. Boss levels are 2–3-question exam walkthroughs.
Rules: `course-factory/docs/video-agent-brief.md`. Engine: `tools/video/`. Config: `videos/app_config.py`.

Video id = course letter + level number: **P** = perm_ie, **F** = func_count, **R** = recurrence, **G** = graphs
(order of course.config.json `needHelp`). Scripts: `videos/<course>/<ID>/<ID>.py`.

Exam anchors are *candidates*: every one below is a bank id NOT in `app_config.quiz_ids()`. The script agent must
still confirm it is not a content twin of any quiz item of its course (many quiz items are copies of bank questions
under another sitting, see "twins to avoid"), and switch to an original "בסגנון מבחן" question if it is. All bank
questions of this app are open questions: `bank={"<id>": None}`. Questions with a figure ("שבציור") need the original
image via `stage.raster`; the plan avoids them.

## perm_ie — תמורות, אי-סדר מלא והכלה והדחה (8 levels, boss P08)

Twins to avoid (quiz items that copy bank questions): 20B-A-Q2a א1 (1,2,3 adjacent in 7 = P03 quiz), 20B-A-Q2b ב1
(abcd then xyz = P02 quiz), 22B-B-Q1a / 24B-A-Q1a / 21B-A-Q1a ("ab", "123", "abc" not appearing = P04 quiz),
23B-B-Q1a (sequences that are not permutations = P04 quiz), 24B-B-Q1a (= P07 quiz), 21B-B-Q1a (non-derangements of 5
= "at least one fixed point" in P07 quiz).

| Video | Level | Title | Goal | Boss | Worked examples (planned) | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| P01 | C01 | עקרון הכפל, עצרת וחליפות | תמורות, חליפות וסדרות עם חזרות | no | meal 3·4; 5 books = 5!; 4-digit code over 1..9: P(9,4) vs 9^4 | **25B-A-Q5c** (a·3^5·d = 243) — written |
| P02 | C02 | תנאי מיקום: ראשון, אחרון ואיבר חובה | מקום מוגבל / איבר חובה | no | perms of {1..6} with an even first and odd last; arrangements of size 3 of {1..7} containing 7 (k·P(n−1,k−1)) | 21B-A-Q4a (7 distinct letters of A∪B, first from A, last from B) |
| P03 | C03 | סמיכות: הדבקה לבלוק | בלוק צמוד; איבר לפני אחר | no | block of 2 in {1..5}; "3 before 4" by symmetry in {1..5} | original בסגנון מבחן (e.g. {1..8}: 1,2 adjacent and 3 before 4) |
| P04 | C04 | משלים: "לא מופיע" ו"לא תמורה" | לספור את המשלים | no | length-3 sequences over {1..4} with a repeat (4^3−P(4,3)); perms of {1..5} where "45" does not appear as a block | original בסגנון מבחן (all bank candidates are quiz twins) |
| P05 | C05 | הכלה והדחה | איחוד של 2–3 תנאים | no | 1..60 divisible by 2 or 5; subsets of size 3 of {1..6} containing 1 or 2 | 20B-A-Q3a (1..100 not divisible by 3, 5 or 7) |
| P06 | C06 | תמורות אי-סדר מלא | D_n בנוסחה ובנסיגה | no | D_3 listed by hand; D_5 by the formula and checked by the recursion | 25S-A-Q5a (D_8 = 14833) |
| P07 | C07 | נקודות שבת וקידומת קבועה | k נקודות שבת; קבוצה קבועה בהתחלה | no | exactly 1 fixed point in {1..4}: C(4,1)·D_3; derangements of {1..5} with {1,2} in the first two places | original בסגנון מבחן |
| P08 | C08 | בוס: שאלות מבחן אמיתיות | סמיכות + הכלה והדחה + אי-סדר מלא | **yes** | — | 20B-A-Q1a (perms of {1..5} starting with 1 or 2), 25S-A-Q2a (100..300 not divisible by 11, 6, 5), + one original derangement-with-prefix part |

## func_count — ספירת פונקציות (8 levels, boss F08)

Twins to avoid: 21B-A-Q2b (= 22B-A-Q3b, a quiz id: 5→3 not onto), 23B-B-Q3b-like "not injective" counts with the
quiz's numbers.

| Video | Level | Title | Goal | Boss | Worked examples (planned) | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| F01 | C01 | כמה פונקציות יש? כל הפונקציות, חח"ע והפיכות | n^m, P(n,m), n! ומשלים | no | {1,2}→{1,2,3}: 9 drawn as arrows; injective 3→5 = 60 (lesson's own); not injective 3→4 | original בסגנון מבחן (every bank item here is a quiz id) |
| F02 | C02 | פונקציות עולות ממש ויורדות ממש | עולה ממש ↔ תת-קבוצה, C(n,m) | no | strictly increasing {1,2}→{1..5} listed = C(5,2); strictly decreasing 3→6 | original בסגנון מבחן (20B-A-Q4b is a quiz id) |
| F03 | C03 | פונקציות עולות (לא בהכרח ממש) והמשלים שלהן | C(n+m−1,m) ומשלים | no | weakly increasing {1,2}→{1,2,3} listed (6); stars and bars picture | original בסגנון מבחן (21B-B-Q3b is a quiz id) |
| F04 | C04 | פונקציות על והכלה-והדחה | Σ(−1)^k C(n,k)(n−k)^m | no | onto 3→2 by complement; onto 4→3 = 36 by the formula | 23B-A-Q3b (10→2 not onto = 2) |
| F05 | C05 | תנאים על תמונה של תת-קבוצה | פיצול לפי f(S) / f^{-1}(T) | no | f:{1..4}→{1..5} with f({1,2}) ⊆ {1,2}; f^{-1}({5}) = {4} | original בסגנון מבחן (22B-A-Q1a, 22B-B-Q3b are quiz ids) |
| F06 | C06 | ערכים קבועים, "או" ופרמטר n | f(i)=c, "או", n כללי | no | bijections of {1..5} with f(2)=2 or f(3)=3; injective 3→n with f(1)=1 as a formula | original בסגנון מבחן (25B-B-Q2c, 21B-B-Q4b are quiz ids) |
| F07 | C07 | מכפלה קרטזית ובחירה של זוגות | תתי-קבוצות של A×B; סדרות עם התחלה קבועה | no | subsets of size 2 of {1,2}×{a,b,c}; 4-letter distinct sequences starting with a | 21B-B-Q4a (subsets of A×B with a+b odd: 2^15) |
| F08 | C08 | בוס: שאלות מבחן אמיתיות | ספירת פונקציות ברמת המבחן | **yes** | — | 20B-A-Q2b ב2 (each letter once, starts with a or b — check against the P02/F07 quiz items), + 2 original exam-style parts (onto with a preimage condition; strictly increasing with a fixed value) |

## recurrence — נוסחאות נסיגה (8 levels, boss R08)

Twins to avoid: 23B-A-Q2b (= 21B-A-Q3b / 22B-A-Q2b, quiz ids), 24B-C-Q3b (same recurrence and right side as 25B-B-Q3a,
a quiz id), 21B-B-Q2b (same recurrence as an R03 quiz item, a_n=2a_{n−1}−a_{n−2}).

| Video | Level | Title | Goal | Boss | Worked examples (planned) | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| R01 | C01 | לחשב איברים ולבדוק נוסחה | איברים מתנאי התחלה; בדיקת נוסחה | no | a_n=a_{n−1}+2a_{n−2}+… terms; checking a wrong closed form by n=2 | original בסגנון מבחן |
| R02 | C02 | משוואה אופיינית ושני שורשים | שני שורשים שונים | no | a_n=5a_{n−1}−6a_{n−2}, a_0=1, a_1=4 | original בסגנון מבחן |
| R03 | C03 | שורש כפול | (C_1+C_2 n) r^n | no | a_n=8a_{n−1}−16a_{n−2} | original בסגנון מבחן |
| R04 | C04 | אגף ימין קבוע | פתרון פרטי A או A·n | no | a_n=5a_{n−1}−4a_{n−2}+6 (1 is a root → A·n) | original בסגנון מבחן (23B-B-Q2b is a quiz id) |
| R05 | C05 | אגף ימין מעריכי | A·s^n, s לא שורש | no | a_n=3a_{n−1}−2a_{n−2}+4·3^n | original בסגנון מבחן |
| R06 | C06 | רזוננס: כשהבסיס הוא שורש | A·n·s^n / A·n²·s^n | no | a_n=5a_{n−1}−6a_{n−2}+2^n | 25S-A-Q2b (3a_{n−1}−2a_{n−2}+2^n, 2 is a root) |
| R07 | C07 | סדר גודל: להראות O(cⁿ) | האיבר הדומיננטי, הוכחה/הפרכה | no | 4·3^n−n·2^n = O(3^n); n·3^n ≠ O(3^n) | 21B-A-Q3a (5^n+Σ C(n,k)9^k = 5^n+10^n = O(10^n)) |
| R08 | C08 | אתגר: שאלות מבחן אמיתיות | נסיגות בסגנון המבחן עם חסם | **yes** | — | 20B-A-Q3b (a_n+a_{n−2}=15·2^n), 21B-B-Q2a (Σ C(n,k)(7^k+3·5^k) = O(9^n)), + one original |

## graphs — גרפים: עצים, משלים, אוילר והמילטון (10 levels, boss G10)

Twins to avoid: 20B-A-Q1c (edges of the complement of K_{m,n}; the G02 quiz asks K_{3,4}), 21B-B-Q1c (complement of
C_n Euler: G08 quiz), 20B-A-Q3c / 25S-A-Q3c-like (complement of P_n Euler: G08 quiz), 21B-A-Q2c / 24B-B-Q1c (tree whose
complement is a tree: G07 quiz asks P_4 / K_{1,3}).

| Video | Level | Title | Goal | Boss | Worked examples (planned) | Exam anchor (candidate) |
|---|---|---|---|---|---|---|
| G01 | C01 | דרגות ומשפט הדרגות | Σdeg = 2|E|; זוגיות | no | 6 vertices all of degree 3 → 9 edges; 5 vertices all of degree 3 impossible | 23B-B-Q1c (|V|≡0 mod 4, |E| odd: a parity proof) |
| G02 | C02 | הגרף המשלים | דרגות וצלעות במשלים | no | complement of C_6; |E(Ḡ)| = C(n,2) − |E| | 23B-A-Q3c (same-parity graph on {0..20}: K_11 ∪ K_10, complement K_{11,10}) |
| G03 | C03 | סדרות דרגות ואלגוריתם Havel-Hakimi | גרפיות של סדרה | no | Havel-Hakimi on 3,3,3,3,2,2 (yes) and 4,4,4,1,1 (no) | 25S-A-Q4b (3,3,4,4,4,6,6: construct) |
| G04 | C04 | גרפים דו-צדדיים | זיהוי, ספירת צלעות, המשלים | no | C_6 is bipartite, C_5 is not; edges of K_{2,4} | 25S-A-Q1c (is the complement of C_6 bipartite?) |
| G05 | C05 | עצים ויערות | |E| = n − k | no | forest with 12 vertices and 9 edges → 3 components | 22B-B-Q1c (a graph with n vertices and k components: when is it a forest) |
| G06 | C06 | כמה עלים יש בעץ? | Σdeg = 2(n−1) | no | tree with degrees 1 or 4 on 10 vertices → leaves | 25B-A-Q6a (one vertex of degree 2, others 1 or 3: n even) |
| G07 | C07 | עצים והמשלים שלהם | המשלים של עץ גדול | no | complement of P_5 has a triangle; edges of the complement of a tree on 7 vertices | 24B-C-Q4c (Σdeg = 10 → 6 vertices, complement not bipartite) |
| G08 | C08 | גרפי אוילר | מעגל/מסלול אוילר לפי דרגות | no | K_5 (Euler), K_4 (no), a path-shaped graph with two odd vertices | 25B-B-Q4a (bipartite Euler graph → |E| even) |
| G09 | C09 | גרפי המילטון | Dirac ותנאים הכרחיים | no | K_{3,3} Hamiltonian; K_{2,3} not (unequal sides) | 23B-B-Q4a (no Hamiltonian bipartite graph with |A|+|B| odd) |
| G10 | C10 | מבחן: גרפים | שאלות אמיתיות ממבחנים | **yes** | — | 20B-A-Q5a (degree sequence 1,1,2,3,3,3,6,7,8), 22B-A-Q1c (tree with an even number of edges has a vertex of even degree), 25S-A-Q4a (longest path in K_11) |

Totals: 34 videos (P 8, F 8, R 8, G 10), 4 boss walkthroughs (P08, F08, R08, G10).

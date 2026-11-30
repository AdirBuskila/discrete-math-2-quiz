# -*- coding: utf-8 -*-
"""Stage widgets for the בדידה 2 videos of course `graphs` (G01..G10). Every CSS class is prefixed gr- so the other
courses' widgets are untouched (all widgets/*.css load into every video of the app). SVG never contains TeX: vertex
names like "v_3" are drawn with a <tspan> subscript.

  Graph(pfx, pos, edges, extra=(), r=30, scale=1.0, names=None, kinds=("hl",))
      an undirected simple graph; pos = {v: (x, y)} (viewBox px). `edges` are drawn (visible), `extra` are drawn
      hidden and dashed (edges that appear later: the complement, an added edge). `.nx` is the networkx graph of
      `edges`, `.nx_all` the one of edges + extra: the scripts assert on them.
      ids  {pfx}-b-{a}-{b}      a base edge (visible; hide() it to turn G into its complement)
           {pfx}-x-{a}-{b}      an extra edge (hidden, dashed)
           {pfx}-{k}-{a}-{b}    edge overlay of kind k in kinds: hl (amber), ok (teal), bad (red)  (hidden)
           {pfx}-A-{v} / {pfx}-B-{v}   the node filled teal / amber (a side of a bipartite graph)   (hidden)
           {pfx}-m-{v}          an amber ring around the node (hidden)
           {pfx}-l-{v}-{key}    a label registered with lab(v, key, text)  (hidden)
           {pfx}-q-{a}-{b}-{key} a label at an edge's middle, registered with elab(u, v, key, text)  (hidden)
      Use the methods (b, x, e, A, B, m, lab, elab) to get ids; they assert that the edge/vertex exists.
  havel_hakimi(seq)    the run: [(sorted sequence, d)], final sequence, graphic?  (checked against networkx)
  hh(pfx, seq)         the run as rows: ids {pfx}-r{i} row i (hidden), {pfx}-v the verdict (hidden)
  steps(pfx, lines)    numbered proof lines, ids {pfx}-s{i} (hidden)
  table(pfx, rows, head)  a small table, ids {pfx}-r{i} per row (hidden)
  seq(vals)            a degree sequence as TeX: "$4,3,3,2$"
"""
import html as _html
import math
import re

import networkx as nx


def esc(s):
    return _html.escape(str(s), quote=True)


def _name(s):
    """'v_3' -> v with subscript 3; anything else as is"""
    m = re.fullmatch(r"([A-Za-z])_\{?(\w+)\}?", str(s))
    if m:
        return f'{esc(m.group(1))}<tspan dy="8" font-size="0.68em">{esc(m.group(2))}</tspan>'
    return esc(s)


def ek(u, v):
    a, b = sorted((u, v), key=lambda t: (str(type(t)), t))
    return a, b


class Graph:
    def __init__(self, pfx, pos, edges, extra=(), r=30, scale=1.0, names=None, kinds=("hl",), pad=None, w=None,
                 h=None):
        self.pfx, self.pos, self.r, self.scale = pfx, dict(pos), r, scale
        self.names = dict(names or {})
        self.edges = [ek(u, v) for u, v in edges]
        self.extra = [ek(u, v) for u, v in extra]
        self.kinds = tuple(kinds)
        allk = self.edges + self.extra
        assert len(set(allk)) == len(allk), "duplicate edge"
        for u, v in allk:
            assert u in self.pos and v in self.pos and u != v, (u, v)
        pad = pad if pad is not None else r + 40
        xs = [p[0] for p in self.pos.values()]
        ys = [p[1] for p in self.pos.values()]
        self.x0, self.y0 = min(xs) - pad, min(ys) - pad
        self.w = w or (max(xs) - self.x0 + pad)
        self.h = h or (max(ys) - self.y0 + pad)
        self.labels = []
        self.elabels = []
        self.nx = nx.Graph()
        self.nx.add_nodes_from(self.pos)
        self.nx.add_edges_from(self.edges)
        self.nx_all = nx.Graph(self.nx)
        self.nx_all.add_edges_from(self.extra)

    # ---- ids
    def _ek(self, u, v, pool):
        k = ek(u, v)
        assert k in pool, (self.pfx, u, v)
        return f"{k[0]}-{k[1]}"

    def b(self, u, v):
        return f"{self.pfx}-b-{self._ek(u, v, self.edges)}"

    def x(self, u, v):
        return f"{self.pfx}-x-{self._ek(u, v, self.extra)}"

    def e(self, u, v, kind="hl"):
        assert kind in self.kinds, kind
        return f"{self.pfx}-{kind}-{self._ek(u, v, self.edges + self.extra)}"

    def A(self, v):
        assert v in self.pos
        return f"{self.pfx}-A-{v}"

    def B(self, v):
        assert v in self.pos
        return f"{self.pfx}-B-{v}"

    def m(self, v):
        assert v in self.pos
        return f"{self.pfx}-m-{v}"

    def lab(self, v, key, text, dx=0, dy=None, cls=""):
        assert v in self.pos
        self.labels.append((v, key, text, dx, dy, cls))
        return f"{self.pfx}-l-{v}-{key}"

    def elab(self, u, v, key, text, off=(0, 0), cls=""):
        k = ek(u, v)
        assert k in self.edges + self.extra
        self.elabels.append((k, key, text, off, cls))
        return f"{self.pfx}-q-{k[0]}-{k[1]}-{key}"

    def deg_labels(self, key="d", graph=None, cls="", at=None):
        """a hidden degree label next to every vertex (degree in `graph`, default the base graph): {v: id}"""
        g = graph if graph is not None else self.nx
        at = at or {}
        out = {}
        for v in self.pos:
            dx, dy = at.get(v, (0, None))
            out[v] = self.lab(v, key, str(g.degree(v)), dx, dy, cls)
        return out

    def walk(self, vs, kind="hl"):
        """overlay ids of the edges along the vertex sequence vs (asserts consecutive vertices are adjacent)"""
        return [self.e(a, b, kind) for a, b in zip(vs, vs[1:])]

    # ---- drawing
    def _xy(self, v):
        x, y = self.pos[v]
        return x, y

    def html(self, cls="", hidden=False, id_=None):
        p, r = self.pfx, self.r
        W, H = self.w * self.scale, self.h * self.scale
        o = [f'<svg class="gr-graph {cls}{" h" if hidden else ""}" id="{id_ or p}" '
             f'viewBox="{self.x0} {self.y0} {self.w} {self.h}" width="{W:.0f}" height="{H:.0f}" direction="ltr">']
        base, ext, over = [], [], []
        for (u, v) in self.edges + self.extra:
            (x1, y1), (x2, y2) = self._xy(u), self._xy(v)
            seg = f'x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"'
            k = f"{u}-{v}"
            if (u, v) in self.extra:
                ext.append(f'<line id="{p}-x-{k}" {seg} class="gr-ex h"/>')
            else:
                base.append(f'<line id="{p}-b-{k}" {seg} class="gr-e"/>')
            for kind in self.kinds:
                over.append(f'<line id="{p}-{kind}-{k}" {seg} class="gr-o gr-o-{kind} h"/>')
        nodes = []
        for v in self.pos:
            x, y = self._xy(v)
            nodes.append(f'<circle id="{p}-m-{v}" cx="{x}" cy="{y}" r="{r + 11}" class="gr-mk h"/>'
                         f'<circle cx="{x}" cy="{y}" r="{r}" class="gr-n"/>'
                         f'<circle id="{p}-A-{v}" cx="{x}" cy="{y}" r="{r}" class="gr-nA h"/>'
                         f'<circle id="{p}-B-{v}" cx="{x}" cy="{y}" r="{r}" class="gr-nB h"/>'
                         f'<text x="{x}" y="{y + 1}" class="gr-nl">{_name(self.names.get(v, v))}</text>')
        labs = []
        for v, key, text, dx, dy, c in self.labels:
            x, y = self._xy(v)
            if dy is None:
                dy = -(r + 24)
            labs.append(f'<text id="{p}-l-{v}-{key}" x="{x + dx}" y="{y + dy}" class="gr-lab {c} h">{esc(text)}</text>')
        for (u, v), key, text, (ox, oy), c in self.elabels:
            (x1, y1), (x2, y2) = self._xy(u), self._xy(v)
            mx, my = (x1 + x2) / 2 + ox, (y1 + y2) / 2 + oy
            labs.append(f'<g id="{p}-q-{u}-{v}-{key}" class="h"><circle cx="{mx:.1f}" cy="{my:.1f}" r="19" class="gr-qb"/>'
                        f'<text x="{mx:.1f}" y="{my + 1:.1f}" class="gr-q {c}">{esc(text)}</text></g>')
        o += base + ext + over + nodes + labs + ["</svg>"]
        return "".join(o)


def circle_pos(vs, cx, cy, R, start=-90):
    """vertices evenly on a circle, the first at angle `start` (degrees, screen coords), clockwise"""
    out = {}
    for i, v in enumerate(vs):
        a = math.radians(start + 360 * i / len(vs))
        out[v] = (round(cx + R * math.cos(a)), round(cy + R * math.sin(a)))
    return out


# ---------------------------------------------------------------- degree sequences
def havel_hakimi(seq):
    """returns (steps, last, ok): steps = [(sorted sequence, d)], last = the final sequence (all zero, or the one
    with a negative entry / too few entries). Asserted against networkx.is_valid_degree_sequence_havel_hakimi."""
    cur = sorted(seq, reverse=True)
    steps = []
    ok = None
    while True:
        if all(x == 0 for x in cur):
            ok = True
            break
        d = cur[0]
        steps.append((list(cur), d))
        rest = list(cur[1:])
        if d > len(rest):
            ok = False
            cur = rest
            break
        for i in range(d):
            rest[i] -= 1
        if any(x < 0 for x in rest):
            ok = False
            cur = rest
            break
        cur = sorted(rest, reverse=True)
    assert ok == nx.is_valid_degree_sequence_havel_hakimi(list(seq)), (seq, ok)
    return steps, cur, ok


def seq(vals):
    return "$" + ",".join(str(v) for v in vals) + "$"


def hh(pfx, sequence, yes="גרפית ✓", no="לא גרפית ✗"):
    """the Havel-Hakimi run as rows: in row i the first entry (removed) is marked, and the d entries that lose 1"""
    steps, last, ok = havel_hakimi(sequence)
    rows = []
    for i, (s, d) in enumerate(steps):
        cells = []
        for j, v in enumerate(s):
            c = "gr-hd" if j == 0 else ("gr-dec" if 1 <= j <= d else "")
            cells.append(f'<span class="gr-c {c}">{v}</span>')
        rows.append(f'<div class="gr-hrow h" id="{pfx}-r{i}"><span class="gr-hi">{i + 1}</span>{"".join(cells)}</div>')
    cells = "".join(f'<span class="gr-c{" gr-neg" if v < 0 else ""}">{v}</span>' for v in last)
    rows.append(f'<div class="gr-hrow h" id="{pfx}-r{len(steps)}"><span class="gr-hi">{len(steps) + 1}</span>{cells}</div>')
    v = f'<div class="gr-verdict {"ok" if ok else "bad"} h" id="{pfx}-v">{yes if ok else no}</div>'
    return f'<div class="gr-hh" id="{pfx}">{"".join(rows)}{v}</div>', steps, last, ok


def steps(pfx, lines, cls=""):
    rows = "".join(f'<div id="{pfx}-s{i}" class="h"><span class="n">{i + 1}.</span> {t}</div>' for i, t in enumerate(lines))
    return f'<div class="gr-steps {cls}" id="{pfx}">{rows}</div>'


def table(pfx, rows, head, cls=""):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join(f'<tr id="{pfx}-r{i}" class="h">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
                 for i, r in enumerate(rows))
    return f'<table class="gr-tab {cls}" id="{pfx}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def stem(qid, html_):
    return f'<div class="qstem gr-stem"><span class="qid">{qid}</span>{html_}</div>'


def is_tree(g):
    return nx.is_tree(g)


def complement(g):
    return nx.complement(g)

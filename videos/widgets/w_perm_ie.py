# -*- coding: utf-8 -*-
"""Stage widgets for the בדידה 2 videos of course `perm_ie` (P01..P08). Every CSS class is prefixed pm- so the other
courses' widgets are untouched (all widgets/*.css load into every video of the app).

  slots(pfx, vals, labels=None, fixed=(), result=None, caption=None)
      a row of boxes, one per position, filled by the product rule: vals[i] is what box i shows ("5", "$a$").
      ids: {pfx}-v{i} the value in box i (hidden), {pfx}-t{i} the "·" after box i (hidden),
           {pfx}-eq the result line under the row (hidden), {pfx}-cap the caption above the row (visible).
      fixed: indices of boxes that hold a given element (drawn in the accent colour).
  table(pfx, rows, head)  a small two-column table; ids {pfx}-r{i} per row (hidden).
  product(vals)  the exact product of the numeric box values (for the scripts' asserts).
"""
import html as _html
import math


def esc(s):
    return _html.escape(str(s), quote=True)


def slots(pfx, vals, labels=None, fixed=(), result=None, caption=None):
    labels = labels if labels is not None else [str(i + 1) for i in range(len(vals))]
    o = ['<div class="pm-wrap">']
    if caption:
        o.append(f'<div class="pm-cap" id="{pfx}-cap">{caption}</div>')
    o.append(f'<div class="pm-slots" id="{pfx}">')
    for i, (v, lab) in enumerate(zip(vals, labels)):
        cls = "pm-box fix" if i in fixed else "pm-box"
        o.append(f'<div class="pm-slot"><span class="pm-pos">{lab}</span>'
                 f'<div class="{cls}"><span id="{pfx}-v{i}" class="h">{v}</span></div></div>')
        if i < len(vals) - 1:
            o.append(f'<span id="{pfx}-t{i}" class="pm-op h">·</span>')
    o.append("</div>")
    if result:
        o.append(f'<div class="pm-eq h" id="{pfx}-eq">{result}</div>')
    o.append("</div>")
    return "".join(o)


def table(pfx, rows, head):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join(f'<tr id="{pfx}-r{i}" class="h">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
                 for i, r in enumerate(rows))
    return f'<table class="pm-tab" id="{pfx}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def product(vals):
    return math.prod(int(v) for v in vals)


# ---------------------------------------------------------------- added for P02..P08
def perms(pfx, rows, mark=None, tags=None, cols=2, title=None):
    """a grid of permutations (one chip row each). rows: list of tuples/strings of elements.
    mark(i, j, x) -> None | "fix" (a fixed point, warn colour) | "blk" (part of a block / prefix, accent colour).
    tags: {i: html} a short note after row i (id {pfx}-k{i}, hidden). ids: {pfx}-r{i} per row (hidden),
    {pfx}-ttl the optional title above the grid (visible)."""
    mark = mark or (lambda i, j, x: None)
    tags = tags or {}
    o = ['<div class="pm-wrap">']
    if title:
        o.append(f'<div class="pm-cap" id="{pfx}-ttl">{title}</div>')
    o.append(f'<div class="pm-grid" id="{pfx}" style="grid-template-columns:repeat({cols},auto)">')
    for i, r in enumerate(rows):
        cells = "".join(f'<span class="pm-c {mark(i, j, x) or ""}">{esc(x)}</span>' for j, x in enumerate(r))
        tag = f'<span class="pm-tag h" id="{pfx}-k{i}">{tags[i]}</span>' if i in tags else ""
        o.append(f'<div class="pm-perm h" id="{pfx}-r{i}"><span class="pm-row">{cells}</span>{tag}</div>')
    o.append("</div></div>")
    return "".join(o)


def blocks(pfx, groups, result=None, caption=None):
    """a row of objects for the block method: groups is a list of lists; a group with more than one element is drawn
    as one glued block. ids: {pfx}-g{i} per object (hidden), {pfx}-eq result (hidden), {pfx}-cap caption (visible)."""
    o = ['<div class="pm-wrap">']
    if caption:
        o.append(f'<div class="pm-cap" id="{pfx}-cap">{caption}</div>')
    o.append(f'<div class="pm-objs" id="{pfx}">')
    for i, g in enumerate(groups):
        cls = "pm-obj blk" if len(g) > 1 else "pm-obj"
        o.append(f'<div class="{cls} h" id="{pfx}-g{i}">' + "".join(f'<span class="pm-c">{esc(x)}</span>' for x in g)
                 + "</div>")
    o.append("</div>")
    if result:
        o.append(f'<div class="pm-eq h" id="{pfx}-eq">{result}</div>')
    o.append("</div>")
    return "".join(o)


def terms(pfx, items, result=None):
    """a left-to-right line of terms (TeX or text) that appear one by one: ids {pfx}-i{k} (hidden), {pfx}-eq."""
    o = [f'<div class="pm-terms" id="{pfx}">']
    o += [f'<span class="pm-term h" id="{pfx}-i{k}">{t}</span>' for k, t in enumerate(items)]
    o.append("</div>")
    if result:
        o.append(f'<div class="pm-eq h" id="{pfx}-eq">{result}</div>')
    return '<div class="pm-wrap">' + "".join(o) + "</div>"


_VENN2 = dict(size=(720, 440), circles={"A": (270, 230, 175), "B": (450, 230, 175)},
              names={"A": (150, 48), "B": (570, 48)},
              regions={"a": (185, 238), "b": (535, 238), "ab": (360, 238)})
_VENN3 = dict(size=(720, 560), circles={"A": (280, 200, 160), "B": (440, 200, 160), "C": (360, 345, 160)},
              names={"A": (120, 52), "B": (600, 52), "C": (360, 548)},
              regions={"a": (215, 165), "b": (505, 165), "c": (360, 430), "ab": (360, 135), "ac": (285, 300),
                       "bc": (435, 300), "abc": (360, 245)})


def venn(pfx, names, values, three=False, w=None):
    """a Venn diagram (SVG) of 2 or 3 sets. names: {"A": text, "B": text[, "C": text]} drawn next to the circles.
    values: {region: text} with regions a, b, ab (and c, ac, bc, abc). ids: {pfx}-{region} (hidden),
    {pfx}-c{A|B|C} the circles (visible), {pfx}-n{A|B|C} their names (visible)."""
    V = _VENN3 if three else _VENN2
    W, H = V["size"]
    w = w or W
    o = [f'<svg class="pm-venn" id="{pfx}" viewBox="0 0 {W} {H}" width="{w}" height="{round(w * H / W)}">']
    for k, (x, y, r) in V["circles"].items():
        o.append(f'<circle id="{pfx}-c{k}" class="pm-vc v{k}" cx="{x}" cy="{y}" r="{r}"/>')
    for k, (x, y) in V["names"].items():
        if k in names:
            o.append(f'<text id="{pfx}-n{k}" class="pm-vn" x="{x}" y="{y}" text-anchor="middle">{esc(names[k])}</text>')
    for k, (x, y) in V["regions"].items():
        if k in values:
            o.append(f'<text id="{pfx}-{k}" class="pm-vt h" x="{x}" y="{y}" text-anchor="middle" '
                     f'dominant-baseline="middle">{esc(values[k])}</text>')
    o.append("</svg>")
    return "".join(o)

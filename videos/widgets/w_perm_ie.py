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

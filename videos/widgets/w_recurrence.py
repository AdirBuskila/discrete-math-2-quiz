# -*- coding: utf-8 -*-
"""Stage widgets and checks for the בדידה 2 videos of course `recurrence` (R01..R08). Every CSS class is prefixed rc-
so the other courses' widgets are untouched (all widgets/*.css load into every video of the app).

  steps(pfx, lines, size=40)   a column of derivation lines, one per step; ids {pfx}-{i} (hidden).
  terms(pfx, ns, vals, name)   a two-row table: n on top, the sequence below; ids {pfx}-v{i} the value cells (hidden).
  bars(pfx, ns, vals, cap, top, line=None, line_label="")
      an SVG bar chart of vals (e.g. a_n / 3^n) computed here; ids {pfx}-b{i} bar i (hidden), {pfx}-k the dashed
      horizontal line at height `line` (hidden), {pfx}-cap the caption (visible).
  table(pfx, rows, head)       a small table; ids {pfx}-r{i} per row (hidden).

  iterate(p, q, a0, a1, N, g)  the first N terms of a_n = p a_{n-1} + q a_{n-2} + g(n), exact (Fraction/int).
  agree(seq, f)                assert f(n) == seq[n] for every n (f returns an exact number).
"""
from fractions import Fraction


def steps(pfx, lines, size=40):
    rows = "".join(f'<div id="{pfx}-{i}" class="rc-line h">{ln}</div>' for i, ln in enumerate(lines))
    return f'<div class="rc-steps" id="{pfx}" style="font-size:{size}px">{rows}</div>'


def terms(pfx, ns, vals, name="a_n", cap=None):
    top = "".join(f"<td>${n}$</td>" for n in ns)
    bot = "".join(f'<td><span id="{pfx}-v{i}" class="h">${v}$</span></td>' for i, v in enumerate(vals))
    c = f'<div class="rc-cap" id="{pfx}-cap">{cap}</div>' if cap else ""
    return (f'<div class="rc-wrap">{c}<table class="rc-terms" id="{pfx}"><tbody>'
            f'<tr class="rc-n"><th>$n$</th>{top}</tr><tr><th>${name}$</th>{bot}</tr></tbody></table></div>')


def bars(pfx, ns, vals, cap, top, line=None, line_label="", w=900, h=440):
    """vals are plotted on a linear axis from 0 to `top` (values above `top` are clipped and marked with an arrow)"""
    L, R, T, B = 70, 20, 30, 60
    pw, ph = w - L - R, h - T - B
    bw = pw / len(vals)
    o = [f'<div class="rc-wrap"><div class="rc-cap" id="{pfx}-cap">{cap}</div>',
         f'<svg class="rc-bars" id="{pfx}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
         f'<line class="rc-axis" x1="{L}" y1="{T + ph}" x2="{L + pw}" y2="{T + ph}"/>',
         f'<line class="rc-axis" x1="{L}" y1="{T}" x2="{L}" y2="{T + ph}"/>']
    for i, (n, v) in enumerate(zip(ns, vals)):
        x = L + i * bw + bw * 0.18
        vv = min(float(v), top)
        bh = ph * vv / top
        lab = f"{float(v):.1f}".rstrip("0").rstrip(".") if float(v) <= top else "↑"
        o.append(f'<g id="{pfx}-b{i}" class="h"><rect class="rc-bar" x="{x:.1f}" y="{T + ph - bh:.1f}" '
                 f'width="{bw * 0.64:.1f}" height="{bh:.1f}" rx="6"/>'
                 f'<text class="rc-val" x="{x + bw * 0.32:.1f}" y="{T + ph - bh - 10:.1f}">{lab}</text></g>')
        o.append(f'<text class="rc-tick" x="{x + bw * 0.32:.1f}" y="{T + ph + 40}">{n}</text>')
    if line is not None:
        y = T + ph - ph * line / top
        o.append(f'<g id="{pfx}-k" class="h"><line class="rc-k" x1="{L}" y1="{y:.1f}" x2="{L + pw}" y2="{y:.1f}"/>'
                 f'<text class="rc-klab" x="{L - 12}" y="{y + 10:.1f}">{line_label}</text></g>')
    o.append("</svg></div>")
    return "".join(o)


def table(pfx, rows, head):
    th = "".join(f"<th>{x}</th>" for x in head)
    tr = "".join(f'<tr id="{pfx}-r{i}" class="h">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
                 for i, r in enumerate(rows))
    return f'<table class="rc-tab" id="{pfx}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def iterate(p, q, a0, a1, N, g=lambda n: 0):
    a = [Fraction(a0), Fraction(a1)]
    for n in range(2, N):
        a.append(p * a[n - 1] + q * a[n - 2] + Fraction(g(n)))
    return [int(x) if x.denominator == 1 else x for x in a]


def agree(seq, f):
    for n, v in enumerate(seq):
        assert f(n) == v, (n, f(n), v)
    return True

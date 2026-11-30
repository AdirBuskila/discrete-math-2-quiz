# -*- coding: utf-8 -*-
"""Stage widgets for the בדידה 2 videos of course `func_count` (F01..F08). Every CSS class is prefixed fc- so the
other courses' widgets are untouched (all widgets/*.css load into every video of the app).

  arrows(pfx, dom, cod, maps, ...)
      an arrow diagram of functions dom -> cod (two columns of dots inside ovals).
      maps: {name: {x: f(x)}}; arrow ids {pfx}-{name}-{i} (i = index of x in dom, hidden).
      ids also: {pfx}-hd-{i} / {pfx}-hc-{j} highlight ring of a domain / codomain dot (hidden),
                {pfx}-bc-{j} warning ring of a codomain dot (hidden).
      arrow_ids(pfx, name, n) lists the arrow ids of one map.
  chips(pfx, items, cols)
      a grid of small boxes (tuples, sequences …), item i: id {pfx}-{i} (hidden unless shown=True),
      ring {pfx}-k{i} (hidden), strike-through {pfx}-s{i} (hidden).
  pairgrid(pfx, rows, cols, ...)
      the table of A×B: a cell per pair, ring {pfx}-k{r}-{c} and strike {pfx}-s{r}-{c} (hidden).
  formula(id, html)   one centred formula line (hidden).
"""
import html as _html

R = 25


def esc(s):
    return _html.escape(str(s), quote=True)


def _ys(k, top, bot):
    if k == 1:
        return [(top + bot) / 2]
    step = (bot - top) / (k - 1)
    return [top + i * step for i in range(k)]


def arrows(pfx, dom, cod, maps, w=600, h=None, names=("A", "B"), scale=1.0):
    k = max(len(dom), len(cod))
    h = h or 150 + 70 * (k - 1) + 40
    xl, xr = 130, w - 130
    top, bot = 120, h - 50
    yd = _ys(len(dom), top + (k - len(dom)) * 35, bot - (k - len(dom)) * 35)
    yc = _ys(len(cod), top + (k - len(cod)) * 35, bot - (k - len(cod)) * 35)
    o = [f'<svg class="fc-arrows" id="{pfx}" viewBox="0 0 {w} {h}" width="{w * scale:.0f}" height="{h * scale:.0f}" '
         f'direction="ltr"><defs><marker id="{pfx}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
         f'markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2dd4bf"/></marker></defs>']
    for x, ys, nm in ((xl, yd, names[0]), (xr, yc, names[1])):
        cy = (min(ys) + max(ys)) / 2
        ry = (max(ys) - min(ys)) / 2 + 52
        o.append(f'<ellipse cx="{x}" cy="{cy:.1f}" rx="68" ry="{ry:.1f}" class="fc-set"/>')
        o.append(f'<text x="{x}" y="{cy - ry - 16:.1f}" class="fc-sname">{esc(nm)}</text>')
    for name, f in maps.items():
        for i, a in enumerate(dom):
            if a not in f:
                continue
            j = cod.index(f[a])
            x1, y1, x2, y2 = xl + R + 4, yd[i], xr - R - 6, yc[j]
            o.append(f'<path id="{pfx}-{name}-{i}" d="M{x1},{y1:.1f} L{x2},{y2:.1f}" class="fc-arr h" '
                     f'marker-end="url(#{pfx}-ah)"/>')
    for i, a in enumerate(dom):
        o.append(f'<circle id="{pfx}-hd-{i}" cx="{xl}" cy="{yd[i]:.1f}" r="{R + 7}" class="fc-hi h"/>'
                 f'<circle cx="{xl}" cy="{yd[i]:.1f}" r="{R}" class="fc-dot"/>'
                 f'<text x="{xl}" y="{yd[i] + 10:.1f}" class="fc-lab">{esc(a)}</text>')
    for j, b in enumerate(cod):
        o.append(f'<circle id="{pfx}-hc-{j}" cx="{xr}" cy="{yc[j]:.1f}" r="{R + 7}" class="fc-hi h"/>'
                 f'<circle id="{pfx}-bc-{j}" cx="{xr}" cy="{yc[j]:.1f}" r="{R + 7}" class="fc-bad h"/>'
                 f'<circle cx="{xr}" cy="{yc[j]:.1f}" r="{R}" class="fc-dot"/>'
                 f'<text x="{xr}" y="{yc[j] + 10:.1f}" class="fc-lab">{esc(b)}</text>')
    o.append("</svg>")
    return "".join(o)


def arrow_ids(pfx, name, n):
    return [f"{pfx}-{name}-{i}" for i in range(n)]


def chips(pfx, items, cols, shown=False, size=""):
    o = [f'<div class="fc-chips {size}" id="{pfx}" style="grid-template-columns:repeat({cols},auto)">']
    for i, it in enumerate(items):
        o.append(f'<div class="fc-chip{"" if shown else " h"}" id="{pfx}-{i}">{it}'
                 f'<i id="{pfx}-k{i}" class="fc-ring h"></i><i id="{pfx}-s{i}" class="fc-strike h"></i></div>')
    o.append("</div>")
    return "".join(o)


def pairgrid(pfx, rows, cols, cell=None, corner=""):
    cell = cell or (lambda r, c: f"({r},{c})")
    o = [f'<table class="fc-grid" id="{pfx}"><thead><tr><th class="fc-corner">{corner}</th>']
    o += [f"<th>{esc(c)}</th>" for c in cols]
    o.append("</tr></thead><tbody>")
    for i, r in enumerate(rows):
        o.append(f"<tr><th>{esc(r)}</th>")
        for j, c in enumerate(cols):
            o.append(f'<td><span>{esc(cell(r, c))}</span><i id="{pfx}-k{i}-{j}" class="fc-ring h"></i>'
                     f'<i id="{pfx}-s{i}-{j}" class="fc-strike h"></i></td>')
        o.append("</tr>")
    o.append("</tbody></table>")
    return "".join(o)


def formula(id_, html_, cls=""):
    return f'<div class="fc-eq h {cls}" id="{id_}">{html_}</div>'

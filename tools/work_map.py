#!/usr/bin/env python3
"""Generate the "map of my work" SVG and its legend for index.html (the home page).

Each project has a position on two axes, both 0-100:
  x = implementation (how much of it is building working systems / software / hardware)
  y = theory         (how much of it is modelling, maths, new methods)
Each category draws a rounded outline around its projects; a project listed in two
categories sits where the outlines overlap.

To move a project: edit its (x, y) below, run `python3 tools/work_map.py`, reload the page.
The script rewrites the block between <!-- WORK-MAP START --> and <!-- WORK-MAP END -->
in index.html, and the legend between the WORK-LEGEND markers. A "|" in a short label forces a line break. The site itself still needs no build step: the SVG is plain, static HTML.
"""
import math, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent

# How a link to a card/section id is written on the page being generated (set per page in main)
HREF = lambda target: f"#{target}"

# Categories: id, name, colour (validated all-pairs for colour-blind separation), outline dash
CATS = {
    "nmeth": ("Neuroimaging: methods development", "#5a47a8", ""),
    "napp":  ("Neuroimaging: applications",        "#5a47a8", "6 4"),
    "ml":    ("Machine learning",           "#257de0", "8 5"),
    "comp":  ("Computational neuroscience", "#00b894", "2 4"),
    "hw":    ("Hardware engineering",       "#f47230", "12 4 2 4"),
}

# Where each category links to (section ids on topics.html)
LINK = {"nmeth": "neuroimaging", "napp": "neuro-apps", "ml": "ml", "comp": "compneuro", "hw": "hardware"}

# Projects: short label, full title, link target (card id on topics.html), x, y, categories, is_fsl_tool
P = [
    # FSL tools
    ("Bayesian Estimation|of Change (BENCH)", "Bayesian Estimation of Change (BENCH, FSL)", "bench", 70, 90, ["nmeth"], True),
    ("White matter Hierarchical|Model (WHIM)", "White matter Hierarchical Model (WHIM, FSL)", "whim",  80, 78, ["nmeth"], True),
    ("CSF Partial Volume|Correction", "CSF Partial Volume Correction (FSL, in development)", "psf", 72, 68, ["nmeth"], True),
    ("Diffusion models Interactive|Viewer (DIVE)", "Diffusion models Interactive Viewer (DIVE, FSL)",       "dive",  86, 60, ["nmeth"], True),
    ("Tract-Based Spatial Statistics|pipeline (TBSS pipe)", "Tract-Based Spatial Statistics pipeline (TBSS pipe, FSL)",                 "tbss",  92, 46, ["nmeth"], True),
    # other neuroimaging
    ("Predicting task fMRI", "Predicting task fMRI from resting state",       "p-taskfmri",   42, 46, ["napp", "ml"], False),
    ("Brain lateralisation", "Language and social processing in the brain", "p-lateral",  20, 60, ["napp", "comp"], False),
    ("Simultaneous EEG-fMRI",     "Simultaneous EEG-fMRI at rest",                         "p-eegfmri",    40, 18, ["napp"], False),
    ("Resting-state networks",  "Resting-state functional connectivity: seed-based vs ICA", "p-restfmri", 30, 30, ["napp"], False),
    ("EEG spectral analysis", "Time-frequency analysis of EEG",                      "p-eegtf",      14, 30, ["napp"], False),
    ("Visual object recognition",      "MEG analysis with RSA",                                 "p-megrsa",     10, 50, ["napp", "comp"], False),
    # machine learning
    ("LeNet-5 on GPU",  "LeNet-5 on GPU for Farsi digits (B.Sc. thesis)",        "p-lenet",      68, 38, ["ml", "hw"], False),
    ("EEG brain-computer interface",      "EEG classification for brain-computer interfaces",      "p-bci",        54, 50, ["ml"], False),
    ("Collaborative filtering",  "Collaborative filtering with neural networks",          "p-recommender", 54, 72, ["ml"], False),
    ("Graph-based spam filter",  "Spam filtering with social network properties",         "p-spam",       60, 60, ["ml"], False),
    ("Stock market forecasting", "Stock market forecasting",                            "p-stock",      44, 66, ["ml"], False),
    ("Single-neuron decoding", "Pattern recognition for single-cell recordings",     "p-mt",         30, 72, ["ml", "comp"], False),
    # computational neuroscience
    ("Human decision making", "Decision making in volatile environments (M.Sc. thesis)", "p-decision", 8, 94, ["comp"], False),
    ("Spiking decision network", "Spiking neural network model",                       "p-spiking",    18, 82, ["comp"], False),
    # hardware engineering
    ("FPGA hearing-aid filters",  "FPGA adaptive audio filter",                            "p-fpga",       90, 26, ["hw"], False),
    ("External memory driver", "Vehicle localisation device",                          "p-vehicle",    96, 4,  ["hw"], False),
    ("Android app for smart home",   "Smart home control app",                                "p-smarthome",  86, 12, ["hw"], False),
    ("Gaussian filters C++", "Fast anisotropic Gaussian filters",             "p-gaussian",   78, 30, ["hw"], False),
    ("3D camera calibration", "3D reconstruction & camera calibration",          "p-calibration", 64, 20, ["hw"], False),
    ("3D Android game (OpenGL)", "3D game for Android",                                "p-android",    72, 8,  ["hw"], False),
]


W, H = 1000, 760
L, R, T, B = 70, 30, 20, 60           # plot margins (legend is HTML, beside the map)
PAD = 30                              # outline radius around each dot (px)
NECK = 16                             # (unused by ellipses)
K_SD = 1.6                            # ellipse size in standard deviations
MARGIN = 28                           # extra room around the dots (px)
MIN_R = 40                            # minimum half-width of an ellipse (px)
WRAP = 16                             # labels longer than this wrap onto two lines


def px(x, y):
    return L + x / 100 * (W - L - R), T + (100 - y) / 100 * (H - T - B)


def hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def _seg_dist(px_, py_, ax, ay, bx, by):
    vx, vy = bx - ax, by - ay
    L2 = vx * vx + vy * vy
    t = 0 if L2 == 0 else max(0, min(1, ((px_ - ax) * vx + (py_ - ay) * vy) / L2))
    dx, dy = ax + t * vx - px_, ay + t * vy - py_
    return math.hypot(dx, dy)


def _mst(pts):
    """Edges of a minimum spanning tree (Prim) over the member dots."""
    if len(pts) < 2:
        return [(pts[0], pts[0])]
    seen, edges = {0}, []
    while len(seen) < len(pts):
        best = None
        for i in seen:
            for j in range(len(pts)):
                if j in seen:
                    continue
                d = math.dist(pts[i], pts[j])
                if best is None or d < best[0]:
                    best = (d, i, j)
        _, i, j = best
        seen.add(j)
        edges.append((pts[i], pts[j]))
    return edges


def outline(cat):
    """Rounded band around the category's dots: the set of points within PAD of the
    tree joining them, traced with marching squares. Concave, so it bends around
    projects that are not in the category."""
    pts = [px(x, y) for _, _, _, x, y, cats, _ in P if cat in cats]
    edges = _mst(pts)
    step = 4
    nx, ny = W // step + 1, H // step + 1
    K = 10.0                                   # smoothness of the joins
    def field(X, Y):
        terms = [math.hypot(X - a, Y - b) - PAD for a, b in pts]                       # bulb round each dot
        terms += [_seg_dist(X, Y, *a, *b) - NECK for a, b in edges]                   # thinner neck between dots
        m = min(terms)
        return m - K * math.log(sum(math.exp(-(t - m) / K) for t in terms))         # smooth minimum
    f = [[field(i * step, j * step) for i in range(nx)] for j in range(ny)]
    segs = []
    def interp(x1, y1, v1, x2, y2, v2):
        t = v1 / (v1 - v2)
        return (round(x1 + t * (x2 - x1), 1), round(y1 + t * (y2 - y1), 1))
    for j in range(ny - 1):
        for i in range(nx - 1):
            c = [(i * step, j * step, f[j][i]), ((i + 1) * step, j * step, f[j][i + 1]),
                 ((i + 1) * step, (j + 1) * step, f[j + 1][i + 1]), (i * step, (j + 1) * step, f[j + 1][i])]
            cr = []
            for k in range(4):
                a, b = c[k], c[(k + 1) % 4]
                if (a[2] < 0) != (b[2] < 0):
                    cr.append(interp(*a, *b))
            if len(cr) == 2:
                segs.append((cr[0], cr[1]))
            elif len(cr) == 4:
                segs.append((cr[0], cr[1])); segs.append((cr[2], cr[3]))
    # chain segments into closed loops
    from collections import defaultdict
    nbr = defaultdict(list)
    for a, b in segs:
        nbr[a].append(b); nbr[b].append(a)
    used, loops = set(), []
    for start in list(nbr):
        if start in used:
            continue
        loop, cur, prev = [start], start, None
        used.add(start)
        while True:
            nxt = [q for q in nbr[cur] if q != prev and q not in used]
            if not nxt:
                break
            prev, cur = cur, nxt[0]
            used.add(cur); loop.append(cur)
        if len(loop) > 8:
            loops.append(loop[::2])
    d = " ".join("M" + " L".join(f"{a},{b}" for a, b in lp) + " Z" for lp in loops)
    return d, (pts, edges)


def inside(poly, x, y):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c



def ellipse(cat):
    """Gaussian-cluster ellipse for a category: centre = mean of its dots, axes and tilt from their
    covariance (K_SD standard deviations), plus a margin so the dots sit comfortably inside."""
    pts = [px(x, y) for _, _, _, x, y, cats, _ in P if cat in cats]
    n = len(pts)
    mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    sxx = sum((p[0] - mx) ** 2 for p in pts) / n
    syy = sum((p[1] - my) ** 2 for p in pts) / n
    sxy = sum((p[0] - mx) * (p[1] - my) for p in pts) / n
    tr, det = sxx + syy, sxx * syy - sxy * sxy
    l1 = tr / 2 + math.sqrt(max(tr * tr / 4 - det, 0)); l2 = max(tr - l1, 0)
    ang = math.degrees(0.5 * math.atan2(2 * sxy, sxx - syy))
    rx = K_SD * math.sqrt(l1) + MARGIN; ry = K_SD * math.sqrt(l2) + MARGIN
    return round(mx, 1), round(my, 1), round(rx, 1), round(max(ry, MIN_R), 1), round(ang, 1)



CH = 7.6      # approx. width of one character at 14px (px)
CH_TOOL = 8.6                         # bold tool labels are wider
LH = 17       # line height (px)


def _lines(text):
    if "|" in text:
        return text.split("|")
    if len(text) <= WRAP or " " not in text:
        return [text]
    spaces = [i for i, ch in enumerate(text) if ch == " "]
    cut = min(spaces, key=lambda i: abs(i - len(text) / 2))
    return [text[:cut], text[cut + 1:]]


def place_labels():
    """Greedy label placement: for each dot try right, left, above, below (one and two lines)
    and keep the candidate that overlaps the fewest already-placed labels and dots."""
    dots = [px(x, y) for _, _, _, x, y, _, _ in P]
    placed, result = [], {}
    def box(X, Y, lines, where, tool=False):
        w = max(len(l) for l in lines) * (CH_TOOL if tool else CH); h = len(lines) * LH
        if where == "right":  return (X + 10, Y - 12, X + 10 + w, Y - 12 + h), (X + 10, Y + 4, "start")
        if where == "left":   return (X - 10 - w, Y - 12, X - 10, Y - 12 + h), (X - 10, Y + 4, "end")
        if where == "above":  return (X - w / 2, Y - 12 - h, X + w / 2, Y - 12), (X, Y - 12 - h + 14, "middle")
        return (X - w / 2, Y + 10, X + w / 2, Y + 10 + h), (X, Y + 24, "middle")
    def overlap(a, b):
        return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
    x_max = W - 8
    for short, _, target, x, y, _, tool in P:
        X, Y = px(x, y)
        best = None
        options = ((_lines(short),) if "|" in short else ([short], _lines(short)) if len(_lines(short)) > 1 else ([short],))
        for lines in options:
            for where in ("right", "left", "above", "below"):
                b, anchor = box(X, Y, lines, where, tool)
                cost = sum(overlap(b, q) for q in placed)
                cost += sum(400 for (dx_, dy_) in dots if (dx_, dy_) != (X, Y) and b[0] - 6 < dx_ < b[2] + 6 and b[1] - 6 < dy_ < b[3] + 6)
                cost += 5000 if (b[0] < L - 60 or b[2] > x_max or b[1] < 0 or b[3] > H - 10) else 0
                cost += 3 * len(lines) + (0 if where in ("right", "left") else 5)   # prefer one line, beside the dot
                if best is None or cost < best[0]:
                    best = (cost, b, anchor, lines)
        placed.append(best[1])
        result[target] = (best[2], best[3])
    return result

def build():
    out = []
    o = out.append
    o('<figure class="work-map" aria-labelledby="work-map-cap">')
    o(f'<div class="work-map-scroll"><svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMinYMin meet" role="img" aria-labelledby="work-map-title work-map-desc">')
    o('<title id="work-map-title">Map of my work: theory against implementation</title>')
    o('<desc id="work-map-desc">Each dot is a project, placed by how theoretical and how implementation-heavy it is. '
      'Outlines group projects into neuroimaging, machine learning, computational neuroscience and hardware engineering; '
      'projects in two areas sit where outlines overlap. The same projects are listed as cards below.</desc>')
    # axes
    x0, y0 = px(0, 0); x1, y1 = px(100, 100)
    o(f'<line class="axis" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}"/>')
    o(f'<line class="axis" x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}"/>')
    o(f'<text class="axis-label" x="{x1}" y="{y0 + 40}" text-anchor="end">Implementation <tspan class="axis-note">(software, hardware, pipelines)</tspan> →</text>')
    o(f'<text class="axis-label" x="{x0 - 30}" y="{y1}" text-anchor="end" transform="rotate(-90 {x0 - 30} {y1})">Theory <tspan class="axis-note">(models, maths, new methods)</tspan> →</text>')
    # regions
    polys = {}
    for cid, (name, col, dash) in CATS.items():
        cx, cy, rx, ry, ang = ellipse(cid)
        polys[cid] = (cx, cy, rx, ry, ang)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        o(f'<a class="region-link" href="{HREF(LINK[cid])}"><title>{html.escape(name)}: see all projects</title>'
          f'<ellipse class="region" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({ang} {cx} {cy})" '
          f'fill="{col}" fill-opacity="0.08" stroke="{col}" stroke-width="2"{da}/></a>')
    # dots
    labels = place_labels()
    for short, full, target, x, y, cats, tool in P:
        X, Y = px(x, y)
        (tx, ty, anchor), lines = labels[target]
        cls = "dot tool" if tool else "dot"
        areas = " & ".join(CATS[c][0] for c in cats)
        o(f'<a href="{HREF(target)}" class="{cls}"><title>{html.escape(full)} ({areas})</title>'
          f'<circle class="hit" cx="{X}" cy="{Y}" r="14"/>'
          f'<circle class="mark" cx="{X}" cy="{Y}" r="5"/>'
          f'<text x="{tx}" y="{ty}" text-anchor="{anchor}">{html.escape(lines[0])}'
          + ''.join(f'<tspan x="{tx}" dy="{LH}">{html.escape(l)}</tspan>' for l in lines[1:]) + '</text></a>')
    o('</svg></div>')
    o('<figcaption id="work-map-cap">Each dot is a project, placed by how much it is theory and how much implementation. '
      'Click a dot or an area to jump to it.</figcaption>')
    o('</figure>')
    # sanity: report dots that fall outside their own ellipse, or inside another one
    def inside(e, X, Y):
        cx, cy, rx, ry, ang = e
        t = math.radians(-ang); dx, dy = X - cx, Y - cy
        u, v = dx * math.cos(t) - dy * math.sin(t), dx * math.sin(t) + dy * math.cos(t)
        return (u / rx) ** 2 + (v / ry) ** 2 <= 1
    for short, _, _, x, y, cats, _ in P:
        X, Y = px(x, y)
        for cid, e in polys.items():
            if cid in cats and not inside(e, X, Y):
                print(f"note: {short!r} is outside its own {CATS[cid][0]} ellipse")
            if cid not in cats and inside(e, X, Y):
                print(f"note: {short!r} sits inside the {CATS[cid][0]} ellipse")
    return "\n".join(out)


def legend():
    """HTML legend for the sidebar: one link per area, with a small outline swatch."""
    out = ['      <div class="map-legend">', '        <p class="map-legend-title">Areas</p>', '        <ul>']
    for cid, (name, col, dash) in CATS.items():
        da = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'          <li><a href="{HREF(LINK[cid])}"><svg class="swatch" width="34" height="20" viewBox="0 0 34 20" aria-hidden="true">'
                   f'<ellipse cx="17" cy="10" rx="15" ry="8" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-width="2"{da}/></svg>'
                   f'{html.escape(name)}</a></li>')
    out += ['        </ul>', '      </div>']
    return "\n".join(out)


if __name__ == "__main__":
    import re
    # Both pages show the same map at the top. A link goes to the card on the same page when
    # that page has it, otherwise to the card on the home page (index.html).
    for name in ("index.html", "timeline.html"):
        page = ROOT / name
        s = page.read_text()
        ids = set(re.findall(r'id="([^"]+)"', s))
        HREF = (lambda t, ids=ids: f"#{t}" if t in ids else f"index.html#{t}")
        for a, b, make, sep in (("<!-- WORK-MAP START -->", "<!-- WORK-MAP END -->", build, "\n"),
                                ("<!-- WORK-LEGEND START -->", "<!-- WORK-LEGEND END -->", legend, "\n      ")):
            i, j = s.index(a) + len(a), s.index(b)
            s = s[:i] + "\n" + make() + sep + s[j:]
        page.write_text(s)
        print("work map and legend written to", name)

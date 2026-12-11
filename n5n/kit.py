"""Small helpers shared by every National 5 Numeracy question generator.

A generator is a function that returns a question dict in the same shape the N5 site uses:
  text (html), a (answer), steps [{p, a}], sol [html], wrong [{v, m}], opts, dur, tol, parts.
Everything is built from the question's own numbers, so the text, steps, worked solution and answer cannot disagree.
"""
import html
import math

import random
from decimal import Decimal, ROUND_HALF_UP

# ------------------------------------------------------------------ numbers


def rnd(x, dp=2):
    """Round half up (the way pupils and calculators do), not Python's banker's rounding."""
    q = Decimal(1).scaleb(-dp)
    return float(Decimal(str(round(x, 10))).quantize(q, rounding=ROUND_HALF_UP))


def fnum(x, dp=2):
    """12 -> '12', 12.5 -> '12.5', 12.345 -> '12.35' (no trailing zeros, no 1e+07)."""
    x = rnd(x, dp)
    if float(x).is_integer():
        return f"{int(x):,}" if abs(x) >= 10000 else str(int(x))
    s = f"{x:,.{dp}f}" if abs(x) >= 10000 else f"{x:.{dp}f}"
    return s.rstrip("0").rstrip(".")


def money(x):
    x = rnd(x, 2)
    if float(x).is_integer():
        return f"£{int(x):,}"
    return f"£{x:,.2f}"


def money2(x):
    """Always two decimal places: £8.50."""
    return f"£{rnd(x, 2):,.2f}"


def plain(x):
    if isinstance(x, float):
        return int(x) if x.is_integer() else round(x, 6)
    return x


def clock(mins):
    mins %= 1440
    return f"{mins // 60:02d}:{mins % 60:02d}"


def hm(mins):
    """150 -> '2 hours 30 minutes' (the form the site's duration box expects)."""
    h, m = divmod(int(mins), 60)
    parts = []
    if h:
        parts.append(f"{h} hour{'s' if h != 1 else ''}")
    if m or not h:
        parts.append(f"{m} minute{'s' if m != 1 else ''}")
    return " ".join(parts)


NAMES = ["Amy", "Ben", "Chloe", "Dan", "Eilidh", "Fraser", "Gemma", "Hamish", "Iona", "Jack", "Kirsty", "Liam",
         "Maya", "Neil", "Orla", "Paul", "Ruth", "Sam", "Tara", "Zac", "Aisha", "Callum", "Rosie", "Imran"]


def name():
    return random.choice(NAMES)


def sf(x, n):
    """Round half up to n significant figures: sf(4643.13, 2) -> 4600."""
    if x == 0:
        return 0
    d = Decimal(repr(round(x, 9)))
    q = Decimal(1).scaleb(d.adjusted() - n + 1)
    return plain(float(d.quantize(q, rounding=ROUND_HALF_UP)))


def thou(x):
    """12345 -> '12 345' (the SQA way of writing big numbers)."""
    return f"{int(x):,}".replace(",", " ") if float(x).is_integer() and abs(x) >= 10000 else fnum(x)


def Qx(text, a, steps=(), sol=(), wrong=(), **kw):
    """A question whose answer must be exactly right (rounded to significant figures, nearest penny ...)."""
    kw.setdefault("tol", 0)
    return Q(text, a, steps, sol, wrong, **kw)


def YN(text, yes, steps=(), sol=(), wrong=()):
    """A Yes/No justify part: the pupil picks, the working shows why."""
    return Q(text, "Yes" if yes else "No", steps, sol, wrong, opts=["Yes", "No"])


def M(generic, illustrative, tags="1.2", needs=(0,), form=None):
    """One mark in the SQA marking scheme. tags: assessment standards this mark counts towards, e.g. "1.2" or ("1.2", "1.1£").
    1.1£ / 1.1T / 1.1M = notation for money / time / measurement. 1.4C / 1.4M = interpreting a calculation / a measurement.
    needs: the answer parts that must be right for the app to tick this mark itself (the pupil can always tick or untick).
    form: the graphical form, for 2.1 marks (table, stem, bar, pie)."""
    tags = [tags] if isinstance(tags, str) else list(tags)
    d = {"g": generic, "i": illustrative, "t": tags, "o": 2 if any(t.startswith("2.") for t in tags) else 1, "needs": list(needs)}
    if form:
        d["f"] = form
    return d


def pick(seq):
    return random.choice(seq)


def ri(a, b, step=1):
    return random.randrange(a, b + 1, step)


def sample(seq, n):
    return random.sample(list(seq), n)


# ------------------------------------------------------------------ html


def esc(s):
    return html.escape(str(s), quote=False)


def P(s):
    return f"<p>{s}</p>"


def b(s):
    return f"<strong>{s}</strong>"


def table(rows, head=True, cls=""):
    """rows: list of lists of cell html."""
    out = '<div class="scroll"><table><tbody>' if not head else '<div class="scroll"><table><thead><tr>' + "".join(
        f"<th>{c}</th>" for c in rows[0]) + "</tr></thead><tbody>"
    for r_ in (rows[1:] if head else rows):
        out += "<tr>" + "".join(f"<td>{c}</td>" for c in r_) + "</tr>"
    return out + "</tbody></table></div>"


def bullets(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# ------------------------------------------------------------------ question builders


def _wrap(s):
    s = str(s)
    return s if s.startswith(("<p", "<div", "<ul", "<ol", "<table")) else P(s)


def Q(text, a, steps=(), sol=(), wrong=(), opts=None, dur=False, tol=None):
    """One question (or one part of a multi-part question).
    steps: [(prompt, answer)], sol: [line], wrong: [(value, mistake)]."""
    d = {"text": _wrap(text), "a": plain(a)}
    if opts:
        d["opts"] = [str(o) for o in opts]
    if dur:
        d["dur"] = True
    if tol is not None:
        d["tol"] = tol
    if steps:
        d["steps"] = [{"p": _wrap(p), "a": plain(x), **({"dur": True} if isinstance(x, str) and "hour" in x else {})}
                      for p, x in steps]
    d["sol"] = [_wrap(s) for s in sol]
    seen = []
    ws = []
    for v, m in wrong:
        v = plain(v)
        if isinstance(v, (int, float)) and isinstance(d["a"], (int, float)) and abs(v - d["a"]) < 0.011:
            continue
        if isinstance(v, str) and str(d["a"]) == v:
            continue
        if v in seen or (isinstance(v, (int, float)) and v < 0 and d["a"] >= 0 and False):
            continue
        seen.append(v)
        ws.append({"v": v, "m": m})
    if ws:
        d["wrong"] = ws
    return d


def Multi(context, parts):
    """parts: [(label, Q(...))]. The context is shown above every part."""
    out = {"text": _wrap(context), "parts": []}
    for label, q in parts:
        q = dict(q)
        q["label"] = label
        out["parts"].append(q)
    return out


NC = False   # set by the exporter while it builds the "(non-calculator)" version of a skill: easy numbers only


class Skip(Exception):
    """Raised by a generator when its random numbers did not work out; the exporter just tries again."""


# ------------------------------------------------------------------ pictures (inline SVG; colours follow the page theme)

LINE = "currentColor"
ACC = "var(--accent, #2563eb)"


def svg(w, h, body, label):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" style="max-width:100%;height:auto;display:block;margin:6px 0" role="img" '
            f'aria-label="{esc(label)}" font-family="inherit" font-size="13" fill="{LINE}" stroke="none">{body}</svg>')


def text(x, y, s, anchor="middle", size=13, extra=""):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" font-size="{size}" {extra}>{esc(s)}</text>'


def line(x1, y1, x2, y2, w=1.5, extra=""):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{LINE}" stroke-width="{w}" {extra}/>'


def nice_max(v):
    for step in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000):
        top = math.ceil(v / step) * step
        if top / step <= 10:
            return top, step
    return math.ceil(v / 1000) * 1000, 1000


def bar_chart_svg(labels, values, ytitle="", xtitle="", label="Bar chart"):
    W, H, L, Bm, T = 460, 280, 52, 52, 14
    top, step = nice_max(max(values))
    ph, pw = H - Bm - T, W - L - 12
    body = ""
    for k in range(0, int(top / step) + 1):
        v = k * step
        y = T + ph - ph * v / top
        body += line(L, y, W - 12, y, 0.6, 'opacity="0.25"') + text(L - 6, y + 4, fnum(v), "end", 12)
    body += line(L, T, L, T + ph) + line(L, T + ph, W - 12, T + ph)
    n = len(values)
    bw = pw / n
    for i, (lab, v) in enumerate(zip(labels, values)):
        x = L + i * bw + bw * 0.18
        h = ph * v / top
        body += f'<rect x="{x:g}" y="{T + ph - h:g}" width="{bw * 0.64:g}" height="{h:g}" fill="{ACC}" opacity="0.85"/>'
        body += text(L + i * bw + bw / 2, T + ph + 17, lab, size=12)
    if xtitle:
        body += text(L + pw / 2, H - 6, xtitle, size=13)
    if ytitle:
        body += f'<text transform="translate(13 {T + ph / 2:g}) rotate(-90)" text-anchor="middle" font-size="13">{esc(ytitle)}</text>'
    return svg(W, H, body, label)


def scatter_svg(points, xmax, ymax, xstep, ystep, xtitle, ytitle, best=None, label="Scatter graph", guide=None):
    """points: [(x, y)]; best: ((x1, y1), (x2, y2)) line of best fit; guide: x value to draw a dashed reading line at."""
    W, H, L, Bm, T, R = 480, 330, 56, 50, 14, 14
    pw, ph = W - L - R, H - Bm - T
    X = lambda x: L + pw * x / xmax
    Y = lambda y: T + ph - ph * y / ymax
    body = ""
    for v in range(0, int(xmax) + 1, xstep):
        body += line(X(v), T, X(v), T + ph, 0.6, 'opacity="0.22"') + text(X(v), T + ph + 16, fnum(v), size=12)
    for v in range(0, int(ymax) + 1, ystep):
        body += line(L, Y(v), L + pw, Y(v), 0.6, 'opacity="0.22"') + text(L - 6, Y(v) + 4, fnum(v), "end", 12)
    body += line(L, T, L, T + ph) + line(L, T + ph, L + pw, T + ph)
    for x, y in points:
        body += f'<circle cx="{X(x):g}" cy="{Y(y):g}" r="4.2" fill="{ACC}"/>'
    if best:
        (x1, y1), (x2, y2) = best
        body += line(X(x1), Y(y1), X(x2), Y(y2), 2, f'stroke="{ACC}" ')
    if guide is not None and best:
        (x1, y1), (x2, y2) = best
        gy = y1 + (y2 - y1) * (guide - x1) / (x2 - x1)
        body += line(X(guide), T + ph, X(guide), Y(gy), 1.5, 'stroke-dasharray="5 4" opacity="0.8"')
    body += text(L + pw / 2, H - 8, xtitle) + (
        f'<text transform="translate(14 {T + ph / 2:g}) rotate(-90)" text-anchor="middle" font-size="13">{esc(ytitle)}</text>')
    return svg(W, H, body, label)


def right_triangle_svg(a, b_, c, show=("a", "b", "c"), unit="cm", hidden="c"):
    """Right angle at bottom-left. a = base, b_ = height, c = longest side. hidden is shown as '?'."""
    W, H = 330, 220
    sx = min(210 / a, 150 / b_)
    bw, bh = a * sx, b_ * sx
    x0, y0 = 70, 190
    pts = f"{x0},{y0} {x0 + bw:g},{y0} {x0},{y0 - bh:g}"
    lab = lambda k, v: "?" if k == hidden else f"{fnum(v)} {unit}"
    body = f'<polygon points="{pts}" fill="none" stroke="{LINE}" stroke-width="2"/>'
    body += f'<polyline points="{x0},{y0 - 14} {x0 + 14},{y0 - 14} {x0 + 14},{y0}" fill="none" stroke="{LINE}" stroke-width="1.3"/>'
    body += text(x0 + bw / 2, y0 + 18, lab("a", a)) + text(x0 - 8, y0 - bh / 2, lab("b", b_), "end")
    body += text(x0 + bw / 2 + 14, y0 - bh / 2 - 8, lab("c", c), "start")
    return svg(W, H, body, "Right-angled triangle")


def rect_svg(w, h, unit="m", labels=True, extra=""):
    W, H = 260, 160
    s = min(180 / w, 100 / h)
    rw, rh = w * s, h * s
    x0, y0 = (W - rw) / 2, 20
    body = f'<rect x="{x0:g}" y="{y0}" width="{rw:g}" height="{rh:g}" fill="none" stroke="{LINE}" stroke-width="2"/>'
    if labels:
        body += text(W / 2, y0 + rh + 18, f"{fnum(w)} {unit}") + text(x0 - 6, y0 + rh / 2 + 4, f"{fnum(h)} {unit}", "end")
    return svg(W, H, body + extra, "Rectangle")


def l_shape_svg(W_, H_, w, h, unit="m"):
    """L-shape: outer W_ x H_ with a w x h rectangle removed from the top-right corner."""
    S = min(200 / W_, 140 / H_)
    x0, y0 = 50, 14
    X = lambda v: x0 + v * S
    Y = lambda v: y0 + v * S
    pts = [(0, 0), (W_ - w, 0), (W_ - w, h), (W_, h), (W_, H_), (0, H_)]
    body = '<polygon points="' + " ".join(f"{X(px):g},{Y(py):g}" for px, py in pts) + f'" fill="none" stroke="{LINE}" stroke-width="2"/>'
    body += text(X(W_ / 2), Y(H_) + 17, f"{fnum(W_)} {unit}") + text(X(0) - 6, Y(H_ / 2) + 4, f"{fnum(H_)} {unit}", "end")
    body += text(X(W_ - w / 2), Y(h) - 5, f"{fnum(w)} {unit}") + text(X(W_) + 6, Y(h / 2) + 4, f"{fnum(h)} {unit}", "start")
    return svg(X(W_) + 70, Y(H_) + 28, body, "L-shaped room")


def cuboid_svg(l, w, h, unit="cm"):
    W, H = 340, 190
    x0, y0, dx, dy = 50, 60, 62, -34
    S = min(150 / l, 80 / h)
    pl, ph = l * S, h * S
    pts = lambda *p: " ".join(f"{x:g},{y:g}" for x, y in p)
    front = [(x0, y0 + 30), (x0 + pl, y0 + 30), (x0 + pl, y0 + 30 + ph), (x0, y0 + 30 + ph)]
    body = f'<polygon points="{pts(*front)}" fill="none" stroke="{LINE}" stroke-width="2"/>'
    top = [front[0], front[1], (front[1][0] + dx, front[1][1] + dy), (front[0][0] + dx, front[0][1] + dy)]
    body += f'<polygon points="{pts(*top)}" fill="none" stroke="{LINE}" stroke-width="2"/>'
    side = [front[1], (front[1][0] + dx, front[1][1] + dy), (front[2][0] + dx, front[2][1] + dy), front[2]]
    body += f'<polygon points="{pts(*side)}" fill="none" stroke="{LINE}" stroke-width="2"/>'
    body += text(x0 + pl / 2, y0 + 30 + ph + 17, f"{fnum(l)} {unit}") + text(x0 - 6, y0 + 30 + ph / 2 + 4, f"{fnum(h)} {unit}", "end")
    body += text(x0 + pl + dx / 2 + 14, y0 + 20, f"{fnum(w)} {unit}", "start")
    return svg(W, H, body, "Cuboid")


def ruler_svg(lo, hi, major, minor, value, unit="", label="Scale"):
    """A horizontal scale with an arrow at `value`."""
    W, H = 520, 110
    L, R = 30, 490
    X = lambda v: L + (R - L) * (v - lo) / (hi - lo)
    body = line(L, 60, R, 60, 2)
    n = round((hi - lo) / minor)
    for i in range(n + 1):
        v = lo + i * minor
        big = abs((v - lo) / major - round((v - lo) / major)) < 1e-9
        body += line(X(v), 60, X(v), 60 + (20 if big else 11), 1.6 if big else 1)
        if big:
            body += text(X(v), 98, fnum(v), size=13)
    body += f'<polygon points="{X(value) - 7:g},30 {X(value) + 7:g},30 {X(value):g},56" fill="{ACC}"/>'
    if unit:
        body += text(W - 8, 20, unit, "end")
    return svg(W, H, body, label)


def jar_svg(total, level, step):
    """A measuring jar: marks every `step`, liquid up to `level`."""
    W, H = 150, 260
    top, bot = 20, 240
    Y = lambda v: bot - (bot - top) * v / total
    body = f'<rect x="60" y="{Y(level):g}" width="40" height="{bot - Y(level):g}" fill="{ACC}" opacity="0.55"/>'
    body += line(60, top, 60, bot, 2) + line(100, top, 100, bot, 2) + line(60, bot, 100, bot, 2)
    v = 0
    while v <= total + 1e-9:
        body += line(60, Y(v), 76, Y(v), 1.4) + text(54, Y(v) + 4, fnum(v), "end", 12)
        v += step
    return svg(W, H, body, "Measuring jar")


def pie_svg(angles, labels, label="Pie chart", show_angle=None):
    cx, cy, r_ = 200, 112, 88
    W, H = 400, 230
    body, a0 = "", -90.0
    shades = [0.9, 0.55, 0.3, 0.72, 0.42, 0.18]
    for i, (ang, lab) in enumerate(zip(angles, labels)):
        a1 = a0 + ang
        x0, y0 = cx + r_ * math.cos(math.radians(a0)), cy + r_ * math.sin(math.radians(a0))
        x1, y1 = cx + r_ * math.cos(math.radians(a1)), cy + r_ * math.sin(math.radians(a1))
        big = 1 if ang > 180 else 0
        body += (f'<path d="M{cx},{cy} L{x0:g},{y0:g} A{r_},{r_} 0 {big} 1 {x1:g},{y1:g} Z" fill="{ACC}" '
                 f'fill-opacity="{shades[i % len(shades)]}" stroke="{LINE}" stroke-width="1.4"/>')
        mid = math.radians((a0 + a1) / 2)
        shown = lab + (f" {fnum(ang)}°" if show_angle is not None and i in show_angle else "")
        lx, ly = cx + (r_ + 10) * math.cos(mid), cy + (r_ + 10) * math.sin(mid)
        anchor = "start" if math.cos(mid) >= 0 else "end"
        body += text(lx + (6 if anchor == "start" else -6), ly + 4, shown, anchor, 12)
        a0 = a1
    return svg(W, H, body, label)


def grid_table(rows, head=True):
    return table(rows, head)


def ladder_svg(base, height, hyp, hidden="hyp", unit="m"):
    W, H = 280, 220
    s = min(150 / base, 150 / height)
    x0, y0 = 50, 195
    x1, y1 = x0 + base * s, y0 - height * s
    body = line(x0, y0, x0 + base * s + 30, y0, 2) + line(x0, 30, x0, y0, 2)
    body += f'<line x1="{x1:g}" y1="{y0}" x2="{x0}" y2="{y1:g}" stroke="{ACC}" stroke-width="3.5"/>'
    lab = lambda k, v: "?" if hidden == k else f"{fnum(v)} {unit}"
    body += text((x0 + x1) / 2, y0 + 18, lab("base", base)) + text(x0 - 6, (y0 + y1) / 2, lab("height", height), "end")
    body += text((x0 + x1) / 2 + 26, (y0 + y1) / 2 - 8, lab("hyp", hyp), "start")
    return svg(W, H, body, "Ladder against a wall")


# ------------------------------------------------------------------ National 5 Numeracy pictures

MONO = 'font-family="ui-monospace,Menlo,Consolas,monospace"'
SHADES = [0.9, 0.55, 0.3, 0.75, 0.15]


def stem_leaf_svg(data, key, title="", unit_note="", n=None):
    """A stem-and-leaf diagram for one set of two-digit numbers. data: list of ints."""
    stems = sorted({v // 10 for v in data})
    stems = list(range(stems[0], stems[-1] + 1))
    rows = [(s, sorted(v % 10 for v in data if v // 10 == s)) for s in stems]
    W, rh = 260, 22
    H = 70 + rh * len(rows)
    body = text(W / 2, 20, title, size=14, extra='font-weight="700"') if title else ""
    body += text(60, 46, "Stem", "end", 13, 'font-weight="700"') + text(76, 46, "Leaf", "start", 13, 'font-weight="700"')
    body += line(66, 52, 66, 56 + rh * len(rows), 1.6)
    for i, (s, ls) in enumerate(rows):
        y = 70 + i * rh
        body += f'<text x="60" y="{y}" text-anchor="end" font-size="15" {MONO}>{s}</text>'
        body += f'<text x="76" y="{y}" text-anchor="start" font-size="15" letter-spacing="3" {MONO}>{"".join(map(str, ls))}</text>'
    body += text(W / 2, H - 4, f"Key: {key}" + (f"   n = {n}" if n else ""), size=12)
    return svg(W, H, body, "Stem and leaf diagram")


def back_to_back_svg(left, right, key, ltitle, rtitle, n=None):
    """Back-to-back stem and leaf. left/right: lists of two-digit ints. Left leaves run outwards (largest on the far left)."""
    allv = left + right
    lo, hi = min(allv) // 10, max(allv) // 10
    stems = list(range(lo, hi + 1))
    W, rh = 470, 22
    H = 84 + rh * len(stems)
    cx = 235
    body = text(cx - 95, 18, ltitle, size=13, extra='font-weight="700"') + text(cx + 100, 18, rtitle, size=13, extra='font-weight="700"')
    body += text(cx - 40, 44, "Leaf", "end", 12) + text(cx, 44, "Stem", size=12, extra='font-weight="700"') + text(cx + 40, 44, "Leaf", "start", 12)
    body += line(cx - 14, 50, cx - 14, 56 + rh * len(stems), 1.6) + line(cx + 14, 50, cx + 14, 56 + rh * len(stems), 1.6)
    for i, s in enumerate(stems):
        y = 70 + i * rh
        l = "".join(map(str, sorted((v % 10 for v in left if v // 10 == s), reverse=True)))
        r = "".join(map(str, sorted(v % 10 for v in right if v // 10 == s)))
        body += f'<text x="{cx}" y="{y}" text-anchor="middle" font-size="15" {MONO}>{s}</text>'
        body += f'<text x="{cx - 22}" y="{y}" text-anchor="end" font-size="15" letter-spacing="3" {MONO}>{l}</text>'
        body += f'<text x="{cx + 22}" y="{y}" text-anchor="start" font-size="15" letter-spacing="3" {MONO}>{r}</text>'
    body += text(cx, H - 4, f"Key: {key}" + (f"   n = {n} for each" if n else ""), size=12)
    return svg(W, H, body, "Back-to-back stem and leaf diagram")


def _legend(names, x, y, step=20):
    out = ""
    for i, nm in enumerate(names):
        out += f'<rect x="{x}" y="{y + i * step}" width="13" height="13" fill="{ACC}" fill-opacity="{SHADES[i % 5]}" stroke="{LINE}" stroke-width="1"/>'
        out += text(x + 19, y + i * step + 11, nm, "start", 12)
    return out


def grouped_bar_svg(cats, series, ytitle="", xtitle="", label="Bar chart", top=None, step=None):
    """Side-by-side bars. series: [(name, [value per category])]."""
    mx = max(max(v) for _, v in series)
    top_, step_ = nice_max(mx)
    top, step = top or top_, step or step_
    W, H, L, Bm, T, R = 560, 300, 52, 50, 14, 110
    pw, ph = W - L - R, H - Bm - T
    body = ""
    for k in range(int(top / step) + 1):
        v = k * step
        y = T + ph - ph * v / top
        body += line(L, y, L + pw, y, 0.6, 'opacity="0.25"') + text(L - 6, y + 4, fnum(v), "end", 12)
    body += line(L, T, L, T + ph) + line(L, T + ph, L + pw, T + ph)
    n, m = len(cats), len(series)
    gw = pw / n
    bw = gw * 0.8 / m
    for i, c in enumerate(cats):
        for j, (_, vals) in enumerate(series):
            x = L + i * gw + gw * 0.1 + j * bw
            h = ph * vals[i] / top
            body += f'<rect x="{x:g}" y="{T + ph - h:g}" width="{bw:g}" height="{h:g}" fill="{ACC}" fill-opacity="{SHADES[j]}" stroke="{LINE}" stroke-width="1"/>'
        body += text(L + i * gw + gw / 2, T + ph + 17, c, size=12)
    body += _legend([nm for nm, _ in series], L + pw + 14, T + 6)
    if xtitle:
        body += text(L + pw / 2, H - 6, xtitle)
    if ytitle:
        body += f'<text transform="translate(13 {T + ph / 2:g}) rotate(-90)" text-anchor="middle" font-size="13">{esc(ytitle)}</text>'
    return svg(W, H, body, label)


def component_bar_svg(cats, segs, ytitle="Percentage of population (%)", xtitle="", label="Component bar chart"):
    """Stacked bars that each add to 100. segs: [(segment name, [value per category])], bottom segment first."""
    W, H, L, Bm, T, R = 560, 320, 52, 50, 14, 150
    pw, ph = W - L - R, H - Bm - T
    body = ""
    for v in range(0, 101, 10):
        y = T + ph - ph * v / 100
        body += line(L, y, L + pw, y, 0.6, 'opacity="0.25"') + text(L - 6, y + 4, str(v), "end", 12)
    body += line(L, T, L, T + ph) + line(L, T + ph, L + pw, T + ph)
    n = len(cats)
    gw = pw / n
    for i, c in enumerate(cats):
        acc = 0
        for j, (_, vals) in enumerate(segs):
            h = ph * vals[i] / 100
            y = T + ph - ph * (acc + vals[i]) / 100
            body += (f'<rect x="{L + i * gw + gw * 0.2:g}" y="{y:g}" width="{gw * 0.6:g}" height="{h:g}" fill="{ACC}" '
                     f'fill-opacity="{SHADES[j % 5]}" stroke="{LINE}" stroke-width="1.2"/>')
            acc += vals[i]
        body += text(L + i * gw + gw / 2, T + ph + 17, c, size=13)
    body += _legend([nm for nm, _ in reversed(segs)] if False else [nm for nm, _ in segs], L + pw + 14, T + 6, 22)
    if xtitle:
        body += text(L + pw / 2, H - 6, xtitle)
    body += f'<text transform="translate(13 {T + ph / 2:g}) rotate(-90)" text-anchor="middle" font-size="13">{esc(ytitle)}</text>'
    return svg(W, H, body, label)


def dial_svg(lo, hi, major, minor, value, unit="", title="", label="Dial"):
    """A half-circle gauge with a needle. The scale runs left to right over the top."""
    W, H, cx, cy, r = 320, 218, 160, 150, 122
    ang = lambda v: math.pi * (1 - (v - lo) / (hi - lo))
    pt = lambda v, rad: (cx + rad * math.cos(ang(v)), cy - rad * math.sin(ang(v)))
    body = f'<path d="M{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy}" fill="none" stroke="{LINE}" stroke-width="2"/>' + line(cx - r, cy, cx + r, cy, 1.5)
    n = round((hi - lo) / minor)
    for i in range(n + 1):
        v = lo + i * minor
        big = abs((v - lo) / major - round((v - lo) / major)) < 1e-9
        x1, y1 = pt(v, r)
        x2, y2 = pt(v, r - (16 if big else 8))
        body += line(x1, y1, x2, y2, 1.8 if big else 1)
        if big:
            if v in (lo, hi):
                body += text(pt(v, r - 8)[0], cy + 16, fnum(v), size=12)
            else:
                tx, ty = pt(v, r - 30)
                body += text(tx, ty + 4, fnum(v), size=12)
    nx, ny = pt(value, r - 14)
    body += f'<line x1="{cx}" y1="{cy}" x2="{nx:g}" y2="{ny:g}" stroke="{ACC}" stroke-width="3.5" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="7" fill="{ACC}"/>'
    if unit:
        body += text(cx, cy + 34, unit, size=12)
    if title:
        body += text(cx, H - 4, title, size=14, extra='font-weight="700"')
    return svg(W, H, body, label)


def thermometer_svg(lo, hi, major, minor, value, label="Thermometer"):
    W, H = 170, 300
    top, bot, x = 20, 250, 70
    Y = lambda v: bot - (bot - top) * (v - lo) / (hi - lo)
    body = (f'<rect x="{x - 9}" y="{top - 8}" width="18" height="{bot - top + 16}" rx="9" fill="none" stroke="{LINE}" stroke-width="2"/>'
            f'<circle cx="{x}" cy="{bot + 22}" r="17" fill="{ACC}" stroke="{LINE}" stroke-width="2"/>'
            f'<rect x="{x - 4}" y="{Y(value):g}" width="8" height="{bot + 20 - Y(value):g}" fill="{ACC}"/>')
    n = round((hi - lo) / minor)
    for i in range(n + 1):
        v = lo + i * minor
        big = abs((v - lo) / major - round((v - lo) / major)) < 1e-9
        body += line(x + 11, Y(v), x + (26 if big else 19), Y(v), 1.6 if big else 1)
        if big:
            body += text(x + 31, Y(v) + 4, fnum(v).replace("-", "−"), "start", 12)
    body += text(W - 12, 14, "°C", "end", 13)
    return svg(W, H, body, label)

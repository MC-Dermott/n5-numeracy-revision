"""Unit 2: probability, stem and leaf diagrams, bar charts and pie charts."""
import math
import random

from . import kit as K
from .kit import *


# =============================================================== Probability

EVENTS = [("A supermarket orders eggs in boxes of six. The probability that a box has at least one broken egg is {p}.", "boxes of eggs", "have at least one broken egg", "had at least one broken egg"),
          ("A manufacturer tests its light bulbs. The probability that a bulb fails in the first month is {p}.", "light bulbs", "fail in the first month", "failed in the first month"),
          ("A garden centre sells packets of seeds. The probability that a packet does not grow is {p}.", "packets of seeds", "fail to grow", "failed to grow"),
          ("A phone company checks its screens. The probability that a screen is cracked when it arrives is {p}.", "phone screens", "be cracked on arrival", "were cracked on arrival"),
          ("A bus company records its journeys. The probability that a bus is late is {p}.", "bus journeys", "be late", "were late")]
PS = [0.015, 0.02, 0.025, 0.035, 0.045, 0.06, 0.08, 0.12, 0.15, 0.25]
NS = [200, 400, 500, 600, 800, 1000, 1200, 1500, 2000, 2500, 3000, 4000]


def _prob():
    for _ in range(100):
        p, n = pick(PS), pick(NS)
        e = n * p
        if abs(e - round(e)) < 1e-9 and e >= 5:
            return p, n, int(round(e)), pick(EVENTS)
    raise Skip


def expected():
    p, n, e, (intro, what, inf, past) = _prob()
    return Qx(intro.format(p=p) + f" Out of {thou(n)} {what}, how many would you expect to {inf}?", e,
              [("Expected number = number of trials × probability", e)], [f"Expected number = {thou(n)} × {p} = <strong>{e}</strong>"],
              [(rnd(n / p, 0), "multiply the number by the probability. Do not divide.")])


def more_or_less():
    p, n, e, (intro, what, inf, past) = _prob()
    actual = e + random.choice([-1, 1]) * random.randint(max(1, e // 8), max(2, e // 2))
    if actual <= 0 or actual == e:
        raise Skip
    more = actual > e
    ctx = intro.format(p=p) + f" Out of {thou(n)} {what}, {actual} {past}."
    return Multi(ctx, [("(a)", Qx(f"Calculate how many of the {thou(n)} {what} you would expect to {inf}.", e, [], [f"Expected number = {thou(n)} × {p} = {e}"], [(rnd(n / p, 0), "multiply the number by the probability.")])),
                       ("(b)", Q("Is the actual number more or less than expected?", "More" if more else "Less", [],
                                 [f"Expected = {e}. Actual = {actual}.", f"{actual} is {'more' if more else 'less'} than {e}, so it is <strong>{'more' if more else 'less'} than expected</strong>."], [], opts=["More", "Less"]))]) | {
        "marks": [M("Start to calculate the expected number (1.2)", f"{thou(n)} × {p}", "1.2", (0,)),
                  M("Valid statement (2.3)", f"{'More' if more else 'Less'}, you would expect {e} {what}", "2.3", (1,))]}


def prob_results():
    n = pick([200, 250, 400, 500, 800])
    f = random.randint(max(3, n // 40), n // 8)
    batch = n * random.choice([5, 8, 10, 12, 20])
    if batch * f % n:
        raise Skip
    ans = batch * f // n
    thing = pick([("phones", "faulty"), ("tins of soup", "dented"), ("plant pots", "cracked"), ("pens", "leaking")])
    return Qx(f"A factory checks {n} {thing[0]} and finds that {f} are {thing[1]}. The factory then makes a batch of {thou(batch)} {thing[0]}. How many of the batch would you expect to be {thing[1]}?", ans,
              [(f"Probability = {f} ÷ {n}", rnd(f / n, 4)), (f"Expected number = {batch} × {fnum(f / n, 4)}", ans)],
              [f"Probability of a {thing[1]} one = {f}/{n} = {fnum(f / n, 4)}", f"Expected = {thou(batch)} × {fnum(f / n, 4)} = <strong>{ans}</strong>"],
              [(f * batch, f"you must use the probability {f}/{n}, not just {f}.")])


# =============================================================== Stem and leaf

SL = [("resting heart rate (in beats per minute)", "beats per minute", False, (52, 96), "fitness programme", "people"),
      ("number of words typed in one minute", "words per minute", True, (22, 70), "typing course", "pupils"),
      ("number of press-ups done in one minute", "press-ups", True, (14, 62), "training programme", "athletes"),
      ("time taken to complete a puzzle (in minutes)", "minutes", False, (24, 72), "puzzle workshop", "pupils")]


def _vals(n, lo, hi, whole_mean=True):
    for _ in range(50):
        v = [random.randint(lo, hi) for _ in range(n - 1)]
        if whole_mean:
            cands = [x for x in range(lo, hi + 1) if (sum(v) + x) % n == 0]
            if not cands:
                continue
            v.append(pick(cands))
        else:
            v.append(random.randint(lo, hi))
        if max(v) // 10 - min(v) // 10 >= 3 and len(set(v)) >= n - 5:
            random.shuffle(v)
            return v
    raise Skip


def sl_read():
    what, unit, hb, (lo, hi), prog, who = pick(SL)
    n = pick([15, 17, 19, 21])
    v = _vals(n, lo, hi, False)
    s = sorted(v)
    kind = pick(["max", "min", "range", "count", "median"])
    key = f"{s[0] // 10} | {s[0] % 10} = {s[0]} {unit}"
    pic = stem_leaf_svg(v, key, "", "", n)
    intro = f"The {what} was recorded for {n} {who}. The results are shown in the stem and leaf diagram.{pic}"
    if kind == "max":
        return Qx(intro + "<p>What was the highest value recorded?</p>", s[-1], [], [f"The last leaf in the bottom row is {s[-1] % 10}, in the row for {s[-1] // 10}.", f"Highest = <strong>{s[-1]} {unit}</strong>"], [])
    if kind == "min":
        return Qx(intro + "<p>What was the lowest value recorded?</p>", s[0], [], [f"The first leaf in the top row is {s[0] % 10}, in the row for {s[0] // 10}.", f"Lowest = <strong>{s[0]} {unit}</strong>"], [])
    if kind == "range":
        return Qx(intro + "<p>Work out the range of the results.</p>", s[-1] - s[0], [("Highest", s[-1]), ("Lowest", s[0])], [f"Range = highest − lowest = {s[-1]} − {s[0]} = <strong>{s[-1] - s[0]}</strong>"], [])
    if kind == "count":
        t = random.randrange(s[0] + 3, s[-1] - 2)
        c = sum(1 for x in v if x > t)
        if c == 0 or c == n:
            raise Skip
        return Qx(intro + f"<p>How many of the results were more than {t}?</p>", c, [], [f"Count the leaves above {t}: <strong>{c}</strong>"], [(sum(1 for x in v if x >= t), f"'more than {t}' does not include {t}.")] if t in v else [])
    return Qx(intro + "<p>Find the median of the results.</p>", s[n // 2], [(f"The middle of {n} values is number {n // 2 + 1}", s[n // 2])],
              [f"The leaves are already in order.", f"Middle value = number {n // 2 + 1} = <strong>{s[n // 2]}</strong>"], [])


def sl_mean():
    what, unit, hb, (lo, hi), prog, who = pick(SL)
    n = pick([15, 20, 21])
    v = _vals(n, lo, hi, True)
    s = sorted(v)
    total = sum(v)
    key = f"{s[0] // 10} | {s[0] % 10} = {s[0]} {unit}"
    return Qx(f"The {what} was recorded for {n} {who}.{stem_leaf_svg(v, key, '', '', n)}<p>Calculate the mean of the results.</p>", total // n,
              [("Add up all the values", total), (f"Divide by {n}", total // n)],
              [f"Write out the values: {', '.join(map(str, s))}", f"Total = {total}", f"Mean = {total} ÷ {n} = <strong>{total // n}</strong>"],
              [(total, f"that is the total. Divide by {n}."), (s[n // 2], "that is the median. The mean is total ÷ how many.")])


def sl_compare():
    what, unit, hb, (lo, hi), prog, who = pick(SL)
    n = pick([15, 20, 21])
    better = random.random() < 0.8
    shift = (random.randint(6, 14) if better else random.randint(-3, 1)) * (1 if hb else -1)
    before = _vals(n, lo, hi, True)
    for _ in range(30):
        after = [min(99, max(10, x + shift + random.randint(-6, 6))) for x in before]
        random.shuffle(after)
        if max(after) // 10 - min(after) // 10 >= 3:
            break
    mb, ma = sum(before) // n, rnd(sum(after) / n, 1)
    improved = (ma > mb) if hb else (ma < mb)
    if abs(ma - mb) < 1.5:
        raise Skip
    sb, sa = sorted(before), sorted(after)
    key = f"{sb[0] // 10} | {sb[0] % 10} = {sb[0]} {unit}"
    pic = back_to_back_svg(before, after, key, "Before", "After", n)
    ctx = f"The {what} was recorded for a group of {n} {who} before they started a {prog}. It was recorded again at the end of the {prog}. The results are shown.{pic}"
    which = pick(["before", "after"])
    hi_v = max(before) if which == "before" else max(after)
    return Multi(ctx, [("(a)", Qx(f"What was the highest value recorded {which} the {prog}?", hi_v, [], [f"Look at the last row on the {'left' if which == 'before' else 'right'}: <strong>{hi_v} {unit}</strong>."], [])),
                       ("(b)", Qx(f"Calculate the mean value before the {prog} started.", mb, [("Add up the values", sum(before)), (f"Divide by {n}", mb)],
                                  [f"Total = {sum(before)}", f"Mean = {sum(before)} ÷ {n} = <strong>{mb}</strong>"], [(sum(before), f"divide the total by {n}.")])),
                       ("(c)", YN(f"The mean value after the {prog} was {fnum(ma, 1)} {unit}. Did the {prog} improve the results? ({'a higher' if hb else 'a lower'} value is better)", improved, [],
                                  [f"Mean before = {mb}. Mean after = {fnum(ma, 1)}.", f"{fnum(ma, 1)} is {'higher' if ma > mb else 'lower'} than {mb}, and {'higher' if hb else 'lower'} is better.",
                                   f"<strong>{'Yes' if improved else 'No'}</strong>: the {prog} {'improved' if improved else 'did not improve'} the results."], []))]) | {
        "marks": [M("Extract from the diagram (2.1)", f"{hi_v}", "2.1", (0,), "stem"), M("Calculate the mean (1.2)", f"{mb}", "1.2", (1,)),
                  M("Make and justify a decision (2.2)", f"The mean went {'up' if ma > mb else 'down'} from {mb} to {fnum(ma, 1)}, so the {prog} {'has' if improved else 'has not'} improved the results", "2.2", (2,))]}


# =============================================================== Bar charts

BARS = [("Visitors to a museum (hundreds)", "Hundreds of visitors", ["Jan", "Feb", "Mar", "Apr", "May"], ["2022", "2023"]),
        ("Cinema tickets sold each day", "Tickets sold", ["Mon", "Tue", "Wed", "Thu", "Fri"], ["Week 1", "Week 2"]),
        ("Books borrowed from a library", "Number of books", ["Jun", "Jul", "Aug", "Sep"], ["Adults", "Children"]),
        ("Cups of tea and coffee sold in a cafe", "Cups sold", ["Mon", "Tue", "Wed", "Thu", "Fri"], ["Tea", "Coffee"]),
        ("Sales at a shop (in £100s)", "Sales (£100s)", ["Q1", "Q2", "Q3", "Q4"], ["Last year", "This year"])]


def _grouped(estimate=False):
    title, yt, cats, sers = pick(BARS)
    n = len(cats)
    for _ in range(100):
        step_ = 5 if estimate else 5
        a_ = [random.randrange(20, 90, 5) for _ in range(n)]
        b_ = [random.randrange(20, 90, 5) for _ in range(n)]
        if len(set(a_)) > 2 and all(x != y for x, y in zip(a_, b_)):
            break
    top, step = nice_max(max(max(a_), max(b_)))
    pic = f"<p><strong>{title}</strong></p>" + grouped_bar_svg(cats, [(sers[0], a_), (sers[1], b_)], yt, "", title, top, step)
    return title, yt, cats, sers, a_, b_, pic, step


def bar_grouped():
    title, yt, cats, sers, a_, b_, pic, step = _grouped()
    kind = pick(["read", "diff", "biggest", "total"])
    i = random.randrange(len(cats))
    if kind == "read":
        s = random.randrange(2)
        v = (a_, b_)[s][i]
        return Qx(pic + f"<p>What was the value of the {sers[s]} bar for {cats[i]}?</p>", v, [], [f"Find {cats[i]}, then the {sers[s]} bar. It reaches <strong>{v}</strong>."], [(a_[i] if s else b_[i], f"you read the wrong bar. Check the key for {sers[s]}.")], tol=0)
    if kind == "diff":
        d = abs(a_[i] - b_[i])
        hi_s = 0 if a_[i] > b_[i] else 1
        return Qx(pic + f"<p>For {cats[i]}, how much more was the {sers[hi_s]} bar than the {sers[1 - hi_s]} bar?</p>", d, [(sers[0], a_[i]), (sers[1], b_[i])],
                  [f"{sers[0]} = {a_[i]}, {sers[1]} = {b_[i]}", f"Difference = {max(a_[i], b_[i])} − {min(a_[i], b_[i])} = <strong>{d}</strong>"], [(a_[i] + b_[i], "'how much more' means subtract.")])
    if kind == "biggest":
        diffs = [y - x for x, y in zip(a_, b_)]
        k = diffs.index(max(diffs))
        if diffs.count(max(diffs)) > 1 or max(diffs) <= 0:
            raise Skip
        return Qx(pic + f"<p>Which one had the biggest rise from {sers[0]} to {sers[1]}?</p>", cats[k], [(f"Change in {c}", d) for c, d in zip(cats, diffs)],
                  [f"{c}: {y} − {x} = {y - x}" for c, x, y in zip(cats, a_, b_)] + [f"The biggest rise is in <strong>{cats[k]}</strong>."], [], opts=cats)
    s = random.randrange(2)
    t = sum((a_, b_)[s])
    return Qx(pic + f"<p>Work out the total for {sers[s]} over all {len(cats)} bars.</p>", t, [], [" + ".join(map(str, (a_, b_)[s])) + f" = <strong>{t}</strong>"], [])


def bar_estimate():
    title, yt, cats, sers, a_, b_, pic, step = _grouped(True)
    i = random.randrange(len(cats))
    kind = pick(["est", "diff"])
    tolr = 2.6 if step >= 10 else 1.2
    if kind == "est":
        s = random.randrange(2)
        v = (a_, b_)[s][i]
        return Qx(pic + f"<p>Estimate the value of the {sers[s]} bar for {cats[i]}.</p>", v, [("What is each gridline worth?", step)],
                  [f"The gridlines go up in {step}s.", f"The top of the bar is about <strong>{v}</strong>."], [], tol=tolr)
    d = abs(a_[i] - b_[i])
    return Qx(pic + f"<p>For {cats[i]}, estimate how much bigger the taller bar is than the shorter bar.</p>", d, [("Estimate both bars", f"{a_[i]} and {b_[i]}")],
              [f"Read both bars: {a_[i]} and {b_[i]}", f"Difference = <strong>{d}</strong> (an estimate)"], [], tol=tolr * 2)


REGIONS = ["Region A", "Region B", "Region C"]
BRACKETS = ["Less than £10 000", "£10 000 to £19 999", "£20 000 to £29 999", "£30 000 or more"]


def _component():
    for _ in range(300):
        rows = []
        for _r in range(3):
            cuts = sorted(random.sample(range(1, 20), 3))
            parts = [cuts[0], cuts[1] - cuts[0], cuts[2] - cuts[1], 20 - cuts[2]]
            rows.append([5 * p for p in parts])
        low = [r[0] + r[1] for r in rows]
        if sorted(low)[2] == sorted(low)[1] or sorted(low)[0] == sorted(low)[1]:
            continue
        if all(min(r) >= 5 for r in rows):
            return rows
    raise Skip


def _comp_pic(rows):
    segs = [(BRACKETS[j], [rows[i][j] for i in range(3)]) for j in range(4)]
    return "<p>The component bar chart shows the percentage of the population in each wage bracket for three regions.</p>" + component_bar_svg(["A", "B", "C"], segs, "Percentage (%)", "Region")


def comp_read():
    rows = _component()
    pic = _comp_pic(rows)
    j = random.randrange(4)
    col = [rows[i][j] for i in range(3)]
    if col.count(max(col)) > 1:
        raise Skip
    k = col.index(max(col))
    least = random.random() < 0.6
    score = [r[0] + r[1] for r in rows] if least else [r[2] + r[3] for r in rows]
    w = score.index(max(score))
    what, lab = ("least well off", "below £20 000") if least else ("best off", "£20 000 or more")
    for jj in range(4):                     # which two regions share a value
        c = [rows[i][jj] for i in range(3)]
        for v in set(c):
            if c.count(v) == 2:
                two = [REGIONS[i][-1] for i in range(3) if c[i] == v]
                nm = lambda b: b.lower() if b[0] == "L" else b
                d = Multi(pic, [("(a)", Q(f"Which region had the highest percentage earning {nm(BRACKETS[j])}?", f"Region {'ABC'[k]}",
                                          [], [f"Read the size of that part of each bar: {', '.join(f'{REGIONS[i]} {col[i]}%' for i in range(3))}.", f"<strong>Region {'ABC'[k]}</strong>"], [], opts=REGIONS)),
                                ("(b)", Q(f"Which two regions had {v}% of their population earning {nm(BRACKETS[jj])}?", f"Region {two[0]} and Region {two[1]}",
                                          [], [f"The part of each bar for this bracket: {', '.join(f'{REGIONS[i]} {c[i]}%' for i in range(3))}.", f"<strong>Region {two[0]} and Region {two[1]}</strong>"], [],
                                          opts=["Region A and Region B", "Region A and Region C", "Region B and Region C"])),
                                ("(c)", Q(f"In which region is the population {what}? Use the chart to justify your answer.", f"Region {'ABC'[w]}", [],
                                          [f"Add the percentages earning {lab}:"] + [f"{REGIONS[i]}: {score[i]}%" for i in range(3)] + [f"The biggest is {REGIONS[w]}, so the population in <strong>{REGIONS[w]}</strong> is {what}."], [], opts=REGIONS))])
                d["marks"] = [M("Extract data (2.1)", f"Region {'ABC'[k]}", "2.1", (0,), "bar"), M("Extract data (2.1)", f"Region {two[0]} and Region {two[1]}", "2.1", (1,), "bar"),
                              M("Extract data and compare the regions (2.2)", "Evidence of comparing the regions", "2.2", (2,)),
                              M("Communication (2.2 and 1.1 £)", f"{REGIONS[w]}, as {score[w]}% of the population earn {lab}: this is a higher percentage than in the other regions", ("2.2", "1.1£"), (2,))]
                return d
    raise Skip


def comp_justify():
    rows = _component()
    pic = _comp_pic(rows)
    least = pick([True, False])
    if least:
        score = [r[0] + r[1] for r in rows]
        k = score.index(max(score))
        what, lab = "least well off", "under £20 000"
    else:
        score = [r[2] + r[3] for r in rows]
        k = score.index(max(score))
        what, lab = "best off", "£20 000 or more"
    return Q(pic + f"<p>In which region is the population {what}? Use the chart to justify your answer.</p>", f"Region {'ABC'[k]}",
             [(f"Percentage earning {lab} in each region", ", ".join(map(str, score)))],
             [f"Add the percentages earning {lab}:"] + [f"{REGIONS[i]}: {rows[i][0] + rows[i][1] if least else rows[i][2] + rows[i][3]}%" for i in range(3)] +
             [f"The biggest is {REGIONS[k]}, so the population in <strong>{REGIONS[k]}</strong> is {what}."], [], opts=REGIONS)


# =============================================================== Pie charts

PIES = [("a small producer's eggs for one week", ["Small", "Medium", "Large", "Extra large"], "eggs"), ("how pupils travel to school", ["Bus", "Walk", "Car", "Cycle"], "pupils"),
        ("the cakes sold in a bakery", ["Scones", "Muffins", "Tray bakes", "Cookies"], "cakes"), ("a class vote for a school trip", ["Zoo", "Museum", "Beach", "Castle"], "pupils")]


def pie_other():
    ctx, cats, unit = pick(PIES)
    for _ in range(100):
        pcts = [random.randrange(10, 50, 5) for _ in range(3)]
        pcts.append(100 - sum(pcts))
        if pcts[-1] >= 10 and pcts[-1] % 5 == 0:
            break
    else:
        raise Skip
    k, j = random.sample(range(4), 2)
    m = random.randint(2, 9)
    given = pcts[k] * m
    ans = pcts[j] * m
    use_pct = random.random() < 0.5
    angs = [p * 3.6 for p in pcts]
    if use_pct:
        labs = [f"{c} {p}%" for c, p in zip(cats, pcts)]
        pic = pie_svg(angs, labs, "Pie chart")
        fr = f"{pcts[j]}% ÷ {pcts[k]}%"
        steps = [(f"{cats[k]} is {pcts[k]}%. Work out 1% ({given} ÷ {pcts[k]})", rnd(given / pcts[k], 3)), (f"{cats[j]} is {pcts[j]}%", ans)]
        sol = [f"{pcts[k]}% = {given}", f"1% = {given} ÷ {pcts[k]} = {fnum(given / pcts[k], 3)}", f"{cats[j]} = {pcts[j]} × {fnum(given / pcts[k], 3)} = <strong>{ans}</strong>"]
    else:
        labs = list(cats)
        pic = pie_svg(angs, labs, "Pie chart", show_angle=[k, j])
        a_k, a_j = int(round(angs[k])), int(round(angs[j]))
        steps = [(f"{cats[k]} is {a_k}°. Work out 1° ({given} ÷ {a_k})", rnd(given / a_k, 4)), (f"{cats[j]} is {a_j}°", ans)]
        sol = [f"{a_k}° = {given} {unit}", f"1° = {given} ÷ {a_k} = {fnum(given / a_k, 4)}", f"{cats[j]} = {a_j} × {fnum(given / a_k, 4)} = <strong>{ans}</strong>"]
    q = Qx(f"The pie chart shows {ctx}. There are {given} in the {cats[k]} segment. Calculate the number in the {cats[j]} segment.{pic}", ans, steps, sol,
              [(rnd(given * pcts[j] / 100, 2), f"the {cats[k]} are not the whole group. Compare the two segments.")])
    uk, uj = (f"{pcts[k]}%", f"{pcts[j]}%") if use_pct else (f"{int(round(angs[k]))}°", f"{int(round(angs[j]))}°")
    q["marks"] = [M("Extract data from the pie chart (2.1)", f"Evidence of {uk} and {uj}", "2.1", (0,), "pie"), M("Start to use proportion (1.2)", f"{given} ÷ {uk[:-1]}", "1.2", (0,)),
                  M("Complete the calculation (1.2)", str(ans), "1.2", (0,))]
    return q


def pie_total():
    ctx, cats, unit = pick(PIES)
    n = 4
    for _ in range(100):
        angs = [random.choice(range(30, 150, 10)) for _ in range(n - 1)]
        last = 360 - sum(angs)
        if last >= 30:
            break
    else:
        raise Skip
    angs.append(last)
    k = random.randrange(n)
    for _ in range(300):
        total = random.choice(range(60, 800, 10))
        if total * angs[k] % 360 == 0:
            break
    else:
        raise Skip
    ans = total * angs[k] // 360
    q = Qx(f"The pie chart shows {ctx}. A total of {total} {unit} were counted. How many were in the {cats[k]} segment?" + pie_svg(angs, cats, "Pie chart", show_angle=[k]), ans,
              [("What fraction of the circle? Angle ÷ 360", f"{angs[k]}/360"), (f"{angs[k]}/360 of {total}", ans)],
              [f"Fraction = {angs[k]}/360", f"{angs[k]} ÷ 360 × {total} = <strong>{ans}</strong>"],
              [(rnd(total * angs[k] / 100, 2), "the whole circle is 360°, so divide by 360."), (angs[k], "that is the angle. Work out its fraction of the total.")])
    q["marks"] = [M("Extract data from the pie chart (2.1)", f"Evidence of {angs[k]}°", "2.1", (0,), "pie"), M("Start to use proportion (1.2)", f"{angs[k]}/360 × {total}", "1.2", (0,)),
                  M("Complete the calculation (1.2)", str(ans), "1.2", (0,))]
    return q


def pie_percent():
    ctx, cats, unit = pick(PIES)
    for _ in range(100):
        angs = [18 * random.randint(2, 7) for _ in range(3)]
        last = 360 - sum(angs)
        if last >= 36 and last % 18 == 0:
            break
    else:
        raise Skip
    angs.append(last)
    k = random.randrange(4)
    ans = angs[k] / 3.6
    return Qx(f"The pie chart shows {ctx}. What percentage of the group is in the {cats[k]} segment?" + pie_svg(angs, cats, "Pie chart", show_angle=[k]), ans,
              [("Fraction of the circle", f"{angs[k]}/360"), ("Multiply by 100", ans)],
              [f"{angs[k]} ÷ 360 = {fnum(angs[k] / 360, 4)}", f"× 100 = <strong>{fnum(ans)}%</strong>"], [(angs[k], "that is the angle. Divide by 360, then × 100.")])

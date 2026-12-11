"""Core Skills for the Skill Gym (no calculator, exact answers): significant figures, unit conversions, 24-hour time, multipliers."""
import random

from .kit import *


def sig_figs():
    kind = pick(["big", "dec", "small"])
    k = random.choice([1, 2, 2, 3])
    if kind == "big":
        n = random.randint(1000, 999999)
        shown = f"{n:,}".replace(",", " ") if n >= 10000 else str(n)
    elif kind == "dec":
        n = round(random.uniform(1, 99), random.choice([3, 4]))
        shown = fnum(n, 4)
    else:
        n = round(random.uniform(0.001, 0.09), random.choice([4, 5]))
        shown = fnum(n, 5)
    ans = sf(n, k)
    if abs(ans - n) < 1e-12:
        raise Skip
    word = "figure" if k == 1 else "figures"
    nxt = ("".join(c for c in f"{n:.10f}".replace(".", "").lstrip("0")))[k:k + 1] or "0"
    return Q(f"Round {shown} to {k} significant {word}.", ans, [], [f"The first significant figure is the first digit that is not a zero. Count {k} digit{'s' if k > 1 else ''} from there.",
                                                                 f"The next digit is {nxt}, so round {'up' if int(nxt) >= 5 else 'down'}.", f"<strong>{thou(ans) if ans >= 10000 else fnum(ans, 6)}</strong>"], [])


def convert_units():
    f, t, fac = pick([("tonnes", "kilograms", 1000), ("kilograms", "grams", 1000), ("litres", "millilitres", 1000), ("grams", "kilograms", -1000), ("kilograms", "tonnes", -1000),
                      ("millilitres", "litres", -1000), ("metres", "centimetres", 100), ("kilometres", "metres", 1000)])
    if fac > 0:
        x = pick([0.5, 1.2, 3.4, 2.5, 0.75, 6, 12.5, 0.08])
        ans = rnd(x * fac, 4)
        return Q(f"Change {fnum(x)} {f} to {t}.", ans, [], [f"1 {f[:-1] if f.endswith('s') else f} = {fac} {t}. Multiply by {fac}.", f"{fnum(x)} × {fac} = <strong>{fnum(ans)} {t}</strong>"],
                 [(rnd(x / fac, 6), f"going from {f} to {t} makes the number bigger. Multiply.")])
    fac = -fac
    x = pick([2500, 750, 4200, 60, 12000, 350, 8000, 1500])
    ans = rnd(x / fac, 4)
    return Q(f"Change {thou(x)} {f} to {t}.", ans, [], [f"{fac} {f} = 1 {t[:-1] if t.endswith('s') else t}. Divide by {fac}.", f"{thou(x)} ÷ {fac} = <strong>{fnum(ans)} {t}</strong>"],
             [(x * fac, f"going from {f} to {t} makes the number smaller. Divide.")])


def time_units():
    kind = pick(["h-m", "m-h", "dec"])
    if kind == "h-m":
        h, m = random.randint(1, 6), pick([10, 15, 20, 25, 30, 40, 45, 50])
        return Q(f"Change {h} hours {m} minutes to minutes.", h * 60 + m, [], [f"{h} × 60 = {h * 60}", f"{h * 60} + {m} = <strong>{h * 60 + m} minutes</strong>"], [(h * 100 + m, "there are 60 minutes in an hour, not 100.")])
    if kind == "m-h":
        t = random.randrange(70, 400, 5)
        return Q(f"Change {t} minutes to hours and minutes.", hm(t), [], [f"{t} ÷ 60 = {t // 60} remainder {t % 60}", f"<strong>{hm(t)}</strong>"], [], dur=True)
    d = pick([0.25, 0.5, 0.75, 1.5, 2.25, 2.5, 3.75])
    return Q(f"Change {fnum(d)} hours to minutes.", int(d * 60), [], [f"{fnum(d)} × 60 = <strong>{int(d * 60)} minutes</strong>"], [(int(d * 100), "multiply by 60, not 100.")])


def clock24():
    kind = pick(["to24", "add", "between"])
    if kind == "to24":
        h, m = random.randint(1, 11), random.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
        ap = pick(["am", "pm"])
        hh = h + 12 if ap == "pm" else h
        return Q(f"Write {h}:{m:02d} {ap} using the 24-hour clock.", f"{hh:02d}:{m:02d}", [], [f"{'Add 12 to the hour for pm: ' + str(h) + ' + 12 = ' + str(hh) if ap == 'pm' else 'am times keep the same hour.'}", f"<strong>{hh:02d}:{m:02d}</strong>"], [])
    if kind == "add":
        s = random.randrange(8 * 60, 22 * 60, 5)
        d = random.randrange(25, 200, 5)
        return Q(f"What time is {hm(d)} after {clock(s)}?", clock(s + d), [], [f"{clock(s)} + {hm(d)} = <strong>{clock(s + d)}</strong>"], [])
    s = random.randrange(7 * 60, 20 * 60, 5)
    d = random.randrange(35, 240, 5)
    return Q(f"How long is it from {clock(s)} to {clock(s + d)}?", hm(d), [], [f"Count on from {clock(s)} to {clock(s + d)}: <strong>{hm(d)}</strong>"], [], dur=True)


def multipliers():
    kind = pick(["up", "down", "dec"])
    p = pick([3, 4, 5, 6, 7, 8, 12, 15, 2.5, 3.5, 4.5, 6.5])
    if kind == "dec":
        return Q(f"Write {fnum(p)}% as a decimal.", rnd(p / 100, 4), [], [f"{fnum(p)} ÷ 100 = <strong>{fnum(p / 100, 4)}</strong>"], [(rnd(p / 10, 3), "divide by 100, not 10.")])
    if kind == "up":
        ans = rnd(1 + p / 100, 4)
        return Q(f"A price goes up by {fnum(p)}%. What do you multiply the price by?", ans, [], [f"{fnum(p)}% = {fnum(p / 100, 4)}", f"1 + {fnum(p / 100, 4)} = <strong>{fnum(ans, 4)}</strong>"],
                 [(rnd(p / 100, 4), "add it to 1: the original price is still there.")])
    ans = rnd(1 - p / 100, 4)
    return Q(f"A value goes down by {fnum(p)}%. What do you multiply the value by?", ans, [], [f"{fnum(p)}% = {fnum(p / 100, 4)}", f"1 − {fnum(p / 100, 4)} = <strong>{fnum(ans, 4)}</strong>"],
             [(rnd(1 + p / 100, 4), "it goes down, so take it away from 1."), (rnd(p / 100, 4), "take it away from 1: the rest of the value is still there.")])

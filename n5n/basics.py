"""Small no-calculator skills for the Skill Gym: basic operations, fractions (leading up to the exam-style Fractions topic) and percentages.

Each generator is one small chunk, so a pupil can practise just that step. Answers are exact (the Skill Gym is non-calculator).
Fractions are strings like "3/4"; mixed numbers are "2 1/4".
"""
import math
import random
from fractions import Fraction

from .kit import *


def _fr(f):
    return f"{f.numerator}/{f.denominator}"


def _mixed(f):
    w, r = divmod(f.numerator, f.denominator)
    if r == 0:
        return str(w)
    return f"{w} {r}/{f.denominator}" if w else _fr(f)


def _lcm(a, b):
    return a * b // math.gcd(a, b)


# =============================================================== Basic operations


def add_whole():
    a, b = random.choice([(ri(120, 980), ri(120, 980)), (ri(1200, 9800), ri(120, 980)), (ri(1200, 9800), ri(1200, 9800))])
    ans = a + b
    return Q(f"Work out {thou(a)} + {thou(b)}.", ans, [("Add the units, then tens, then hundreds. Carry when you reach 10 or more", ans)],
             [f"Line up the digits: units under units, tens under tens.", f"{thou(a)} + {thou(b)} = <strong>{thou(ans)}</strong>"],
             [(ans - 10, "you forgot to carry a ten."), (ans + 100, "check the carrying in the hundreds column.")])


def sub_whole():
    a = random.choice([ri(400, 990), ri(1200, 9900)])
    b = ri(111, a - 100)
    if a % 10 >= b % 10 and random.random() < 0.7:
        raise Skip          # most questions need to borrow
    ans = a - b
    return Q(f"Work out {thou(a)} − {thou(b)}.", ans, [("Subtract the units first. Borrow from the next column if the top digit is smaller", ans)],
             ["Line up the digits. Start with the units. If the top digit is smaller, borrow 10 from the next column.", f"{thou(a)} − {thou(b)} = <strong>{thou(ans)}</strong>"],
             [(b - a if b > a else ans + 10, "you did not borrow. The top digit is smaller, so borrow from the next column.")])


def mult_whole():
    kind = pick(["2x1", "3x1", "2x2"])
    if kind == "2x1":
        a, b = ri(12, 99), ri(3, 9)
    elif kind == "3x1":
        a, b = ri(102, 999), ri(3, 9)
    else:
        a, b = ri(12, 49), ri(11, 29)
    ans = a * b
    if kind == "2x2":
        t, u = divmod(b, 10)
        sol = [f"Multiply by the tens: {a} × {t * 10} = {a * t * 10}", f"Multiply by the units: {a} × {u} = {a * u}", f"Add: {a * t * 10} + {a * u} = <strong>{thou(ans)}</strong>"]
    else:
        sol = [f"{a} × {b}: multiply each digit by {b}, starting with the units. Carry when you need to.", f"{a} × {b} = <strong>{thou(ans)}</strong>"]
    return Q(f"Work out {a} × {b}.", ans, [], sol, [(a + b, "× means multiply, not add.")])


def div_whole():
    b = ri(3, 12)
    ans = ri(12, 99)
    a = b * ans
    return Q(f"Work out {thou(a)} ÷ {b}.", ans, [], [f"Divide one digit at a time. Carry the remainder to the next digit.", f"{thou(a)} ÷ {b} = <strong>{ans}</strong>",
                                                      f"Check: {ans} × {b} = {a}"], [(b, f"you have worked out {b}. Divide {thou(a)} by {b}.")])


def mult_div_10():
    kind = pick(["x10", "x100", "x1000", "d10", "d100", "d1000"])
    k = {"x": "×", "d": "÷"}[kind[0]]
    f = int(kind[1:])
    if kind[0] == "x":
        n = pick([3.4, 0.72, 5.6, 12.5, 0.045, 8, 0.9, 23.45, 1.2])
        ans = rnd(n * f, 6)
        word = f"move every digit {len(str(f)) - 1} place{'s' if f > 10 else ''} to the left (the number gets bigger)"
        wrong = [(rnd(n / f, 6), "multiplying makes the number bigger.")]
    else:
        n = pick([34, 250, 7.5, 4200, 560, 18, 3.6, 90, 1250])
        ans = rnd(n / f, 6)
        word = f"move every digit {len(str(f)) - 1} place{'s' if f > 10 else ''} to the right (the number gets smaller)"
        wrong = [(rnd(n * f, 6), "dividing makes the number smaller.")]
    if abs(ans) < 1e-9 or ans == n:
        raise Skip
    return Q(f"Work out {fnum(n, 6)} {k} {f}.", ans, [], [f"To {'multiply' if k == '×' else 'divide'} by {f}, {word}.", f"{fnum(n, 6)} {k} {f} = <strong>{fnum(ans, 6)}</strong>"], wrong)


def add_sub_dec():
    op = pick(["+", "−"])
    dp = pick([1, 2, 2])
    a = rnd(random.uniform(1, 60), dp)
    b = rnd(random.uniform(1, 40), dp)
    if op == "−" and a <= b:
        a, b = b + ri(1, 9), a
    if a == int(a) and b == int(b):
        raise Skip
    ans = rnd(a + b if op == "+" else a - b, dp)
    fa, fb = f"{a:.{dp}f}", f"{b:.{dp}f}"
    return Q(f"Work out {fa} {op} {fb}.", ans, [], ["Line up the decimal points. Put the same number of decimal places on each number if you need to.", f"{fa} {op} {fb} = <strong>{fnum(ans, dp)}</strong>"],
             [(rnd(ans + (0.9 if dp == 1 else 0.09) * pick([1, -1]), dp), "the decimal points must be lined up.")])


def order_ops():
    kind = pick(["a+bxc", "a-bxc", "(a+b)xc", "a+b÷c", "axb-cxd"])
    if kind == "a+bxc":
        a, b, c = ri(2, 20), ri(2, 9), ri(2, 9)
        txt, ans, first = f"{a} + {b} × {c}", a + b * c, f"{b} × {c} = {b * c}"
        wrong = [((a + b) * c, "multiply BEFORE you add.")]
        sol = [f"Multiply first: {first}", f"Then add: {a} + {b * c} = <strong>{ans}</strong>"]
    elif kind == "a-bxc":
        b, c = ri(2, 9), ri(2, 9)
        a = b * c + ri(1, 30)
        txt, ans = f"{a} − {b} × {c}", a - b * c
        wrong = [((a - b) * c, "multiply BEFORE you subtract.")]
        sol = [f"Multiply first: {b} × {c} = {b * c}", f"Then subtract: {a} − {b * c} = <strong>{ans}</strong>"]
    elif kind == "(a+b)xc":
        a, b, c = ri(2, 15), ri(2, 15), ri(2, 9)
        txt, ans = f"({a} + {b}) × {c}", (a + b) * c
        wrong = [(a + b * c, "do the brackets first.")]
        sol = [f"Brackets first: {a} + {b} = {a + b}", f"Then multiply: {a + b} × {c} = <strong>{ans}</strong>"]
    elif kind == "a+b÷c":
        c = ri(2, 9)
        b = c * ri(2, 9)
        a = ri(2, 30)
        txt, ans = f"{a} + {b} ÷ {c}", a + b // c
        wrong = [((a + b) / c if (a + b) % c == 0 else a + b + c, "divide BEFORE you add.")]
        sol = [f"Divide first: {b} ÷ {c} = {b // c}", f"Then add: {a} + {b // c} = <strong>{ans}</strong>"]
    else:
        a, b, c, d = ri(2, 9), ri(2, 9), ri(2, 9), ri(2, 9)
        if a * b <= c * d:
            raise Skip
        txt, ans = f"{a} × {b} − {c} × {d}", a * b - c * d
        wrong = [(((a * b) - c) * d, "do both multiplications first.")]
        sol = [f"Multiply first: {a} × {b} = {a * b} and {c} × {d} = {c * d}", f"Then subtract: {a * b} − {c * d} = <strong>{ans}</strong>"]
    return Q(f"Work out {txt}.", ans, [], sol, wrong)


# =============================================================== Fraction skills


def equivalent():
    d = pick([2, 3, 4, 5, 6, 8, 10])
    n = ri(1, d - 1)
    if math.gcd(n, d) != 1:
        raise Skip
    k = ri(2, 10)
    return Q(f"Fill in the missing number: {n}/{d} = ?/{d * k}", n * k, [], [f"The bottom number has been multiplied by {k} ({d} × {k} = {d * k}).", f"Do the same to the top: {n} × {k} = <strong>{n * k}</strong>"],
             [(n + k, f"multiply the top by {k}. Do not add.")])


def simplify():
    for _ in range(50):
        d = ri(4, 30)
        n = ri(1, d - 1)
        g = math.gcd(n, d)
        if g > 1:
            break
    else:
        raise Skip
    f = Fraction(n, d)
    return Q(f"Write {n}/{d} in its simplest form.", _fr(f), [], [f"Find the biggest number that goes into {n} and {d}. It is {g}.", f"{n} ÷ {g} = {f.numerator} and {d} ÷ {g} = {f.denominator}", f"{n}/{d} = <strong>{_fr(f)}</strong>"],
             [(f"{n // 2}/{d // 2}" if n % 2 == 0 and d % 2 == 0 and g > 2 else f"{n}/{d}", "you can still divide the top and bottom by a bigger number.")])


def frac_same():
    d = ri(5, 16)
    a, b = ri(1, d - 2), ri(1, d - 2)
    op = pick(["+", "−"])
    if op == "+" and a + b >= d:
        raise Skip
    if op == "−":
        if a <= b:
            a, b = b + 1 if a == b else b, a
        if a <= b or a >= d:
            raise Skip
    s = Fraction(a + b if op == "+" else a - b, d)
    return Q(f"Work out {a}/{d} {op} {b}/{d}. Give your answer in its simplest form.", _fr(s), [],
             [f"The bottom numbers are the same, so {'add' if op == '+' else 'subtract'} the tops and keep the bottom.", f"{a} {op} {b} = {a + b if op == '+' else a - b}, so {a + b if op == '+' else a - b}/{d}" + (f" = <strong>{_fr(s)}</strong>" if s.denominator != d else "")],
             [(f"{a + b if op == '+' else a - b}/{d + d}", "keep the bottom number the same. Do not add the bottoms.")])


def _unlike(op):
    for _ in range(200):
        d1, d2 = pick([2, 3, 4, 5, 6, 8, 10]), pick([3, 4, 5, 6, 8, 10, 12])
        if d1 == d2 or (max(d1, d2) % min(d1, d2) == 0 and random.random() < 0.5):
            continue
        a, b = Fraction(ri(1, d1 - 1), d1), Fraction(ri(1, d2 - 1), d2)
        if a.denominator != d1 or b.denominator != d2:
            continue
        if op == "+" and a + b < 1:
            return a, b
        if op == "−" and a > b:
            return a, b
    raise Skip


def _unlike_q(op):
    a, b = _unlike(op)
    l = _lcm(a.denominator, b.denominator)
    r = a + b if op == "+" else a - b
    a2, b2 = a.numerator * (l // a.denominator), b.numerator * (l // b.denominator)
    t = a2 + b2 if op == "+" else a2 - b2
    return Q(f"Work out {_fr(a)} {op} {_fr(b)}. Give your answer in its simplest form.", _fr(r),
             [(f"Common denominator", l), (f"Change both fractions, then {'add' if op == '+' else 'subtract'} the tops", _fr(r))],
             [f"Both bottoms go into {l}. {_fr(a)} = {a2}/{l} and {_fr(b)} = {b2}/{l}", f"{a2}/{l} {op} {b2}/{l} = {t}/{l}" + (f" = <strong>{_fr(r)}</strong>" if r.denominator != l else "")],
             [(f"{a.numerator + b.numerator if op == '+' else a.numerator - b.numerator}/{a.denominator + b.denominator if op == '+' else abs(a.denominator - b.denominator)}", "do not add or subtract the bottoms. Use a common denominator.")])


def frac_unlike_add():
    return _unlike_q("+")


def frac_unlike_sub():
    return _unlike_q("−")


def mixed_convert():
    d = ri(2, 9)
    w, r = ri(1, 6), ri(1, d - 1)
    if random.random() < 0.5:
        n = w * d + r
        return Q(f"Write {n}/{d} as a mixed number.", f"{w} {r}/{d}", [], [f"{n} ÷ {d} = {w} remainder {r}.", f"The whole number is {w} and the fraction is {r}/{d}. <strong>{w} {r}/{d}</strong>"],
                 [(f"{r} {w}/{d}", "the remainder goes on top of the fraction.")])
    n = w * d + r
    return Q(f"Write {w} {r}/{d} as an improper fraction.", f"{n}/{d}", [], [f"Multiply the whole number by the bottom: {w} × {d} = {w * d}", f"Add the top: {w * d} + {r} = {n}", f"<strong>{n}/{d}</strong>"],
             [(f"{w + r}/{d}", f"multiply the whole number by {d}, then add {r}.")])


def mixed_add_sub():
    for _ in range(200):
        d1, d2 = pick([2, 3, 4, 5, 6, 8]), pick([2, 3, 4, 5, 6, 8])
        a = Fraction(ri(1, 4) * d1 + ri(1, d1 - 1), d1)
        b = Fraction(ri(1, 3) * d2 + ri(1, d2 - 1), d2)
        op = pick(["+", "−"])
        if a.denominator != d1 or b.denominator != d2 or (d1 == d2 and random.random() < 0.7):
            continue
        if op == "−" and a <= b:
            a, b = b, a
            if a == b:
                continue
        r = a + b if op == "+" else a - b
        if r.denominator == 1 or r < 1:
            continue
        l = _lcm(a.denominator, b.denominator)
        ia, ib = a.numerator * (l // a.denominator), b.numerator * (l // b.denominator)
        it = ia + ib if op == "+" else ia - ib
        return Q(f"Work out {_mixed(a)} {op} {_mixed(b)}. Give your answer as a mixed number in its simplest form.", _mixed(r), [],
                 ["Change both mixed numbers to improper fractions.", f"{_mixed(a)} = {a.numerator * (l // a.denominator)}/{l} and {_mixed(b)} = {b.numerator * (l // b.denominator)}/{l} (using a common denominator of {l})",
                  f"{ia}/{l} {op} {ib}/{l} = {it}/{l}", f"Change back to a mixed number: <strong>{_mixed(r)}</strong>"],
                 [])
    raise Skip


def frac_of_amount():
    d = pick([2, 3, 4, 5, 6, 8, 10, 12])
    n = ri(1, d - 1)
    if math.gcd(n, d) != 1:
        raise Skip
    amt = d * pick([2, 3, 4, 5, 6, 8, 10, 12, 15, 20])
    ans = amt // d * n
    return Q(f"Work out {n}/{d} of {amt}.", ans, [(f"Divide {amt} by {d}", amt // d), (f"Multiply by {n}", ans)],
             [f"Divide by the bottom number: {amt} ÷ {d} = {amt // d}", f"Multiply by the top number: {amt // d} × {n} = <strong>{ans}</strong>"],
             [(amt // d, f"that is 1/{d}. Multiply by {n} as well."), (amt * n // d if False else amt // d + n, "divide, then multiply. Do not add.")])


def frac_towards_exam():
    """Two steps with no story: add two fractions, then take the total from 1 (the exam-style 'the rest')."""
    a, c = _unlike("+")
    s = a + c
    rest = 1 - s
    if rest < Fraction(1, 12):
        raise Skip
    l = _lcm(a.denominator, c.denominator)
    return Q(f"A bag has red, blue and green counters. {_fr(a)} of the counters are red and {_fr(c)} are blue. The rest are green. What fraction of the counters are green? Give your answer in its simplest form.", _fr(rest),
             [("Add the red and blue fractions", _fr(s)), ("Take the total away from 1", _fr(rest))],
             [f"{_fr(a)} = {a.numerator * (l // a.denominator)}/{l} and {_fr(c)} = {c.numerator * (l // c.denominator)}/{l}", f"Red and blue: {_fr(s)}", f"Green: 1 − {_fr(s)} = <strong>{_fr(rest)}</strong>"],
             [(_fr(s), "that is the red and blue. The question asks for the rest. Take it away from 1.")])


def frac_to_dec():
    d = pick([2, 4, 5, 8, 10, 20, 25, 40])
    n = ri(1, d - 1)
    if math.gcd(n, d) != 1:
        raise Skip
    ans = n / d
    return Q(f"Write {n}/{d} as a decimal.", rnd(ans, 6), [], [f"A fraction is the top number divided by the bottom number: {n} ÷ {d}.", f"{n} ÷ {d} = <strong>{fnum(ans, 6)}</strong>"],
             [(rnd(d / n, 6), f"divide the top by the bottom: {n} ÷ {d}, not {d} ÷ {n}.")])


def dec_to_frac():
    n = pick([0.5, 0.25, 0.75, 0.2, 0.4, 0.6, 0.8, 0.35, 0.45, 0.12, 0.05, 0.15, 0.65, 0.04, 0.125, 0.3, 0.7])
    s = fnum(n, 3)
    dp = len(s.split(".")[1])
    top, bot = round(n * 10 ** dp), 10 ** dp
    f = Fraction(top, bot)
    return Q(f"Write {s} as a fraction in its simplest form.", _fr(f), [], [f"{s} has {dp} decimal place{'s' if dp > 1 else ''}, so the bottom number is {bot}. {s} = {top}/{bot}", f"Simplify: <strong>{_fr(f)}</strong>"],
             [(f"{top}/{bot}", "that is right but it is not in its simplest form. Simplify it.")] if math.gcd(top, bot) > 1 else [])


# =============================================================== Percentage skills


def pct_to_dec():
    p = pick([35, 7, 12, 60, 4, 18, 45, 80, 2.5, 12.5, 105, 9, 27, 3.5])
    ans = rnd(p / 100, 5)
    return Q(f"Write {fnum(p)}% as a decimal.", ans, [], ["Percent means 'out of 100'. Divide by 100: move every digit 2 places to the right of where it is, so the number gets smaller.", f"{fnum(p)} ÷ 100 = <strong>{fnum(ans, 5)}</strong>"],
             [(rnd(p / 10, 5), "divide by 100, not 10."), (rnd(p * 100, 5), "dividing makes the number smaller.")])


def dec_to_pct():
    d = pick([0.35, 0.07, 0.6, 0.04, 0.18, 0.5, 0.125, 0.9, 0.015, 1.2, 0.45, 0.8])
    ans = rnd(d * 100, 4)
    return Q(f"Write {fnum(d, 4)} as a percentage.", ans, [], ["Multiply by 100: move every digit 2 places to the left.", f"{fnum(d, 4)} × 100 = <strong>{fnum(ans, 4)}%</strong>"],
             [(rnd(d * 10, 4), "multiply by 100, not 10.")])


def pct_to_frac():
    p = pick([50, 25, 75, 20, 40, 60, 80, 10, 30, 70, 45, 35, 15, 5, 12, 4, 65, 90])
    f = Fraction(p, 100)
    return Q(f"Write {p}% as a fraction in its simplest form.", _fr(f), [], [f"{p}% means {p} out of 100: {p}/100", f"Simplify: <strong>{_fr(f)}</strong>"],
             [(f"{p}/100", "that is right but it is not in its simplest form. Simplify it.")] if math.gcd(p, 100) > 1 else [])


def frac_to_pct():
    d = pick([2, 4, 5, 10, 20, 25, 50, 8, 40])
    n = ri(1, d - 1)
    if math.gcd(n, d) != 1:
        raise Skip
    ans = rnd(n / d * 100, 4)
    if 100 % d == 0:
        k = 100 // d
        sol = [f"Make the bottom number 100: {d} × {k} = 100, so multiply the top by {k} too.", f"{n} × {k} = {n * k}, so {n}/{d} = {n * k}/100 = <strong>{fnum(ans, 4)}%</strong>"]
    else:
        sol = [f"Change to a decimal: {n} ÷ {d} = {fnum(n / d, 5)}", f"Multiply by 100: <strong>{fnum(ans, 4)}%</strong>"]
    return Q(f"Write {n}/{d} as a percentage.", ans, [], sol, [(rnd(n / d, 4), "that is the decimal. Multiply by 100 to get the percentage.")])


def pct_nc():
    p, base = pick([(10, None), (50, None), (25, None), (1, None), (5, None), (20, None), (15, None), (30, None), (75, None), (60, None), (35, None), (90, None)])
    amt = pick([40, 60, 80, 120, 200, 240, 300, 360, 450, 500, 600, 800])
    ans = amt * p / 100
    ten = amt // 10
    if p == 10:
        sol = [f"10% is the same as 1/10, so divide by 10.", f"{amt} ÷ 10 = <strong>{ten}</strong>"]
    elif p == 50:
        sol = [f"50% is half. {amt} ÷ 2 = <strong>{fnum(ans)}</strong>"]
    elif p == 25:
        sol = [f"25% is a quarter. {amt} ÷ 4 = <strong>{fnum(ans)}</strong>"]
    elif p == 75:
        sol = [f"75% is three quarters. {amt} ÷ 4 = {amt // 4}", f"{amt // 4} × 3 = <strong>{fnum(ans)}</strong>"]
    elif p == 1:
        sol = [f"1% is 1/100, so divide by 100.", f"{amt} ÷ 100 = <strong>{fnum(ans)}</strong>"]
    elif p == 5:
        sol = [f"10% of {amt} = {ten}", f"5% is half of 10%: {ten} ÷ 2 = <strong>{fnum(ans)}</strong>"]
    elif p == 15:
        sol = [f"10% of {amt} = {ten}", f"5% is half of that = {fnum(ten / 2)}", f"15% = {ten} + {fnum(ten / 2)} = <strong>{fnum(ans)}</strong>"]
    elif p == 35:
        sol = [f"10% of {amt} = {ten}, so 30% = {ten * 3}", f"5% = {fnum(ten / 2)}", f"35% = {ten * 3} + {fnum(ten / 2)} = <strong>{fnum(ans)}</strong>"]
    else:
        k = p // 10
        sol = [f"10% of {amt} = {ten}", f"{p}% = {k} × 10%: {ten} × {k} = <strong>{fnum(ans)}</strong>"]
    return Q(f"Without a calculator, work out {p}% of £{amt}.", ans, [], sol, [(ten, "that is 10%. Check how many tens of per cent you need.")] if p not in (10,) else [])


def pct_amount_back():
    """What percentage is one amount of another (easy numbers)."""
    tot = pick([20, 25, 40, 50, 80, 100, 200])
    k = ri(1, tot - 1)
    if (k * 100) % tot:
        raise Skip
    ans = k * 100 // tot
    return Q(f"Write {k} out of {tot} as a percentage.", ans, [], [f"Write it as a fraction: {k}/{tot}", f"Divide, then multiply by 100: {k} ÷ {tot} = {fnum(k / tot, 5)}, and {fnum(k / tot, 5)} × 100 = <strong>{ans}%</strong>"],
             [(rnd(k / tot, 4), "that is the decimal. Multiply by 100.")])


# =============================================================== Rounding


def round_tens():
    k = pick([10, 100, 1000])
    n = ri(1200, 99999) if k != 1000 else ri(10500, 99999)
    if n % k == 0:
        raise Skip
    ans = (n + k // 2) // k * k
    dig = (n // (k // 10)) % 10
    return Q(f"Round {thou(n)} to the nearest {k}.", ans, [], [f"Look at the digit in the {'units' if k == 10 else 'tens' if k == 100 else 'hundreds'} column: it is {dig}.",
                                                             f"{dig} is {'5 or more, so round up' if dig >= 5 else 'less than 5, so round down'}.", f"{thou(n)} to the nearest {k} = <strong>{thou(ans)}</strong>"],
             [(n // k * k if dig >= 5 else n // k * k + k, f"the next digit is {dig}, so round {'up' if dig >= 5 else 'down'}.")])


def round_dp():
    dp = pick([0, 1, 2])
    n = rnd(random.uniform(1, 90), 3)
    ans = rnd(n, dp)
    if abs(ans - n) < 1e-9:
        raise Skip
    nxt = int(f"{n:.3f}".replace(".", "")[len(str(int(n))) + dp])
    place = {0: "the nearest whole number", 1: "1 decimal place", 2: "2 decimal places"}[dp]
    wrong = (rnd(int(n * 10 ** dp) / 10 ** dp + (0 if nxt >= 5 else 10 ** -dp), dp), f"the next digit is {nxt}, so round {'up' if nxt >= 5 else 'down'}.")
    return Q(f"Round {n:.3f} to {place}.", ans, [], [f"Count {dp} digit{'s' if dp != 1 else ''} after the decimal point. Then look at the next digit: it is {nxt}.",
                                                    f"{nxt} is {'5 or more, so round up' if nxt >= 5 else 'less than 5, so round down'}.", f"<strong>{fnum(ans, dp)}</strong>"], [wrong])


def round_money():
    kind = pick(["penny", "pound", "10p"])
    if kind == "penny":
        n = rnd(random.uniform(2, 90), 3)
        ans = rnd(n, 2)
        if abs(ans - n) < 1e-9:
            raise Skip
        return Q(f"A calculator shows £{n:.3f}. Write this to the nearest penny.", ans, [], ["The nearest penny is 2 decimal places.", f"The third decimal place is {int(f'{n:.3f}'[-1])}, so round {'up' if int(f'{n:.3f}'[-1]) >= 5 else 'down'}.", f"<strong>£{ans:.2f}</strong>"], [])
    if kind == "pound":
        n = rnd(random.uniform(5, 200), 2)
        ans = int(rnd(n, 0))
        if abs(ans - n) < 1e-9:
            raise Skip
        return Q(f"A bill is £{n:.2f}. Round it to the nearest pound.", ans, [], [f"Look at the pence: {int(round((n % 1) * 100))}p.", f"{'50p or more: round up' if n % 1 >= 0.5 else 'less than 50p: round down'}.", f"<strong>£{ans}</strong>"],
                 [(int(n) + (0 if n % 1 >= 0.5 else 1), "50p or more rounds UP to the next pound.")])
    n = rnd(random.uniform(2, 60), 2)
    ans = rnd(round(n * 10 + 1e-9) / 10, 2)
    if abs(ans - n) < 1e-9:
        raise Skip
    return Q(f"A price is £{n:.2f}. Round it to the nearest 10p.", ans, [], ["Look at the pence digit in the last place.", f"{int(round(n * 100)) % 10} is {'5 or more, so round up' if int(round(n * 100)) % 10 >= 5 else 'less than 5, so round down'}.", f"<strong>£{ans:.2f}</strong>"], [])

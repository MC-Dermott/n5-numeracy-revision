"""Unit 1 (part 2): costs from tables, reading scales, health charts, fractions and ratio."""
import math
import random
from fractions import Fraction

from . import kit as K
from .kit import *
from .money import _trip_times, _zone_text, PLACES

SURNAMES = ["Jones", "Ahmed", "Murray", "Campbell", "Reid", "Kerr", "Baxter", "Patel", "Wilson", "Brown", "Khan", "Stewart"]


# =============================================================== Costs from tables

def _fare_prices():
    base = random.choice([90, 110, 120, 140, 150, 155])
    ps = sorted({base + random.choice([0, 12.5, 25, 30, 40, 50, 60, 75]) + k * random.choice([8, 12, 15, 20]) for k in range(5)})
    while len(ps) < 5:
        ps.append(ps[-1] + 25)
    return [float(x) for x in ps[:5]]


def _fares_parts(train=None, dest=None):
    """Returns (context html, [(label, Q)] for the money parts)."""
    if train is None:
        train = random.random() < 0.5
    names = (["Standard non-flexible", "Standard semi-flexible", "Premier non-flexible", "Premier semi-flexible", "Business fully flexible"] if train else
             ["Economy light", "Economy standard", "Premium standard", "Premium flex", "Business fully flexible"])
    prices = _fare_prices()
    k = random.randint(0, 3)
    adults, kids = random.choice([(2, 1), (2, 2), (2, 2), (3, 1), (1, 2), (2, 3), (3, 2)])
    limit = random.choice([11, 12, 15])
    ages = sorted(random.randint(4, limit - 1) for _ in range(kids))
    pc = random.choice([70, 75, 80, 60])
    ins = random.choice([20, 25, 30, 35, 40])
    fee = random.choice([3, 4, 5, 6])
    fare = prices[k]
    tickets = rnd(adults * fare + kids * fare * pc / 100, 2)
    insur = rnd(adults * ins + kids * ins / 2, 2)
    total = rnd(tickets + insur + fee, 2)
    delta = random.choice([-40, -30, -20, -10, 10, 20, 30, 40])
    budget = int(round((total + delta) / 10.0) * 10)
    if budget == total or abs(budget - total) < 1:
        raise Skip
    enough = budget >= total
    sn = pick(SURNAMES)
    party = {1: "Mr " + sn, 2: f"Mr and Mrs {sn}", 3: f"Mr and Mrs {sn} and one adult friend"}[adults] if adults <= 3 else ""
    if adults == 1:
        party = f"Ms {sn}"
    kidtxt = ("their child aged " + str(ages[0])) if kids == 1 else (f"their {WORDS[kids]} children aged " + ", ".join(map(str, ages[:-1])) + " and " + str(ages[-1]))
    vehicle = "train" if train else "plane"
    dest = dest or (pick(["Paris", "Brussels"]) if train else pick(["Dublin", "Amsterdam", "Belfast"]))
    grid = table([["Fares for 1 adult"] + names, ["Price"] + [money2(p) for p in prices]])
    ctx = (f"{party} and {kidtxt} want to travel by {vehicle} to {dest}. The fares for 1 adult are shown in the table.{grid}"
           f"<p>Children up to age {limit} pay {pc}% of the adult fare.<br>Travel insurance costs {money(ins)} per person. Children up to age {limit} pay 50% of the insurance.<br>"
           f"A {money(fee)} fee is added to all credit card transactions.</p>"
           f"<ul><li>They buy {b(names[k])} tickets.</li><li>They also buy travel insurance for everyone.</li><li>They pay by credit card.</li><li>They have budgeted {money(budget)} for travel costs.</li></ul>")
    kid_fare = rnd(fare * pc / 100, 2)
    parts = [
        ("", Qx("Calculate the total cost of the tickets.", tickets, [],
                [f"Child fare = {pc}% of {money2(fare)} = {money2(kid_fare)}", f"{adults} adult{'s' if adults > 1 else ''}: {adults} × {money2(fare)} = {money2(adults * fare)}",
                 f"{kids} child{'ren' if kids > 1 else ''}: {kids} × {money2(kid_fare)} = {money2(kids * kid_fare)}", f"Tickets = <strong>{money2(tickets)}</strong>"],
                [(rnd((adults + kids) * fare, 2), f"children pay {pc}% of the adult fare."), (rnd(kids * kid_fare, 2), "that is only the children's tickets.")], tol=0.005)),
        ("", Qx("Calculate the total cost of the travel insurance.", insur, [],
                [f"Child insurance = 50% of {money2(ins)} = {money2(ins / 2)}", f"{adults} × {money2(ins)} + {kids} × {money2(ins / 2)} = <strong>{money2(insur)}</strong>"],
                [(rnd((adults + kids) * ins, 2), "children pay only 50% of the insurance.")], tol=0.005)),
        ("", Qx("Work out the total cost of travel, including the credit card fee.", total, [],
                [f"{money2(tickets)} + {money2(insur)} + {money2(fee)} = <strong>{money2(total)}</strong>"],
                [(rnd(tickets + insur, 2), "do not forget the credit card fee.")], tol=0.005)),
        ("", YN("Have they budgeted enough for their travel costs?", enough, [],
                [f"Total cost = {money2(total)}. Budget = {money(budget)}.", f"<strong>{'Yes' if enough else 'No'}</strong>: {money(budget)} is {'more' if enough else 'less'} than {money2(total)}, "
                 f"so they are {money2(abs(budget - total))} {'over budget' if not enough else 'under budget'}.".replace("over budget", "short").replace("under budget", "to spare")], []))]
    info = dict(fare=fare, adults=adults, kids=kids, pc=pc, ins=ins, fee=fee, tickets=tickets, insur=insur, total=total, budget=budget, enough=enough)
    return ctx, parts, info


def _fare_marks(i, t):
    """The four marks of the SQA fares question. t = index of the 'cost of the tickets' part."""
    return [M("Chose the correct price per adult (2.1 and 1.1 £)", f"Evidence of {money2(i['fare'])}", ("2.1", "1.1£"), (t,), "table"),
            M("Find the total ticket price (1.2)", f"{i['adults']} × {money2(i['fare'])} + {i['kids']} × {i['pc']}% of {money2(i['fare'])} = {money2(i['tickets'])}", "1.2", (t,)),
            M("Find the total price of the insurance and the credit card fee (1.2)", f"{money2(i['insur'])} + {money2(i['fee'])} = {money2(i['insur'] + i['fee'])}", "1.2", (t + 1,)),
            M("Total cost and explanation about whether they can afford it (1.4 C)",
              f"{'Yes' if i['enough'] else 'No'}: {money2(i['total'])} {'<' if i['enough'] else '>'} {money(i['budget'])}", "1.4C", (t + 2, t + 3))]


WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}


def family_fares():
    ctx, parts, info = _fares_parts()
    d = Multi(ctx, [(f"({'abcd'[i]})", q) for i, (_, q) in enumerate(parts)])
    d["marks"] = _fare_marks(info, 0)
    return d


def journey_and_fares():
    city = pick(["Paris", "Brussels"])
    ctx, parts, info = _fares_parts(True, city)
    z = 1
    dur = random.randrange(130, 200, 5)
    dep = random.randrange(21 * 60, 23 * 60 + 30, 5)
    arr = (dep + dur + 60) % 1440
    arr_home = (arr - 60) % 1440
    ctx = (f"<p>A train leaves London at {clock(dep)} local time and arrives in {city} at {clock(arr)} local time. {_zone_text(city, 1)}</p>" + ctx)
    a = Qx("How long does the train journey take?", hm(dur),
           [(f"Time in {city} changed to British time: {clock(arr)} − 1 hour", clock(arr_home))],
           [f"{city} time {clock(arr)} is {clock(arr_home)} British time.", f"{clock(dep)} to {clock(arr_home)} = <strong>{hm(dur)}</strong>"],
           [(hm((arr - dep) % 1440), "the clocks are one hour apart. Change one time first.")], dur=True)
    d = Multi(ctx, [("(a)", a)] + [(f"({'bcde'[i]})", q) for i, (_, q) in enumerate(parts)])
    d["marks"] = [M("Start to work out the journey time and take the time difference into account (1.2, 1.1 time)", f"{city} time {clock(arr)} is {clock(arr_home)} in Britain", ("1.2", "1.1T"), (0,)),
                  M("Complete the calculation (1.2, 1.1 time)", hm(dur), ("1.2", "1.1T"), (0,))] + _fare_marks(info, 1)
    return d


def _hotels():
    names = ["Hotel A", "Hotel B", "Hotel C"]
    ad = [random.choice(range(420, 760, 10)) for _ in range(3)]
    ch = [rnd(x * pick([0.5, 0.6, 0.7]), 0) for x in ad]
    tr = [pick([12, 15, 18, 20, 25]) for _ in range(3)]
    tr[random.randrange(3)] = 0
    adults, kids = random.choice([(2, 2), (2, 1), (2, 3), (1, 2), (3, 2)])
    tot = [a_ * adults + c_ * kids + t_ * (adults + kids) for a_, c_, t_ in zip(ad, ch, tr)]
    return names, ad, ch, tr, adults, kids, tot


def _hotel_ctx(names, ad, ch, tr, adults, kids, extra=""):
    grid = table([["", "Adult", "Child", "Airport transfer (each person)"]] + [[n, money(a_), money(c_), money(t_) if t_ else "Free"] for n, a_, c_, t_ in zip(names, ad, ch, tr)])
    return (f"{name()} is booking a week's holiday for {adults} adult{'s' if adults > 1 else ''} and {kids} child{'ren' if kids > 1 else ''}. The prices for 7 nights are shown in the table. "
            f"The airport transfer is paid for every person.{grid}{extra}")


def hotel_total():
    names, ad, ch, tr, adults, kids, tot = _hotels()
    i = random.randrange(3)
    n = adults + kids
    return Qx(_hotel_ctx(names, ad, ch, tr, adults, kids) + f"<p>They choose {names[i]}. Calculate the total cost of the holiday, including the airport transfers.</p>", tot[i],
              [(f"Adults: {adults} × {ad[i]}", adults * ad[i]), (f"Children: {kids} × {ch[i]}", kids * ch[i]), (f"Transfers: {n} × {tr[i]}", n * tr[i])],
              [f"Adults = {adults} × {money(ad[i])} = {money(adults * ad[i])}", f"Children = {kids} × {money(ch[i])} = {money(kids * ch[i])}",
               f"Transfers = {n} × {money(tr[i])} = {money(n * tr[i])}", f"Total = <strong>{money(tot[i])}</strong>"],
              [(tot[i] - n * tr[i], "do not forget the airport transfers for every person.")], tol=0.005)


def hotel_cheapest():
    names, ad, ch, tr, adults, kids, tot = _hotels()
    if len(set(tot)) < 3:
        raise Skip
    best = min(range(3), key=lambda i: tot[i])
    n = adults + kids
    return Qx(_hotel_ctx(names, ad, ch, tr, adults, kids) + "<p>Which hotel gives the cheapest total cost, including the airport transfers?</p>", names[best],
              [(f"{names[i]}: {adults} × {ad[i]} + {kids} × {ch[i]} + {n} × {tr[i]}", tot[i]) for i in range(3)],
              [f"{names[i]} = {money(tot[i])}" for i in range(3)] + [f"The cheapest is <strong>{names[best]}</strong>."],
              [(names[min(range(3), key=lambda i: ad[i] * adults + ch[i] * kids)], "you left out the airport transfers. They are paid for every person.")] if min(range(3), key=lambda i: ad[i] * adults + ch[i] * kids) != best else [],
              opts=names)


def budget_decision():
    names, ad, ch, tr, adults, kids, tot = _hotels()
    i = random.randrange(3)
    delta = random.choice([-60, -40, -20, 20, 40, 60])
    budget = int(round((tot[i] + delta) / 10) * 10)
    if budget == tot[i]:
        raise Skip
    ok = budget >= tot[i]
    n = adults + kids
    ctx = _hotel_ctx(names, ad, ch, tr, adults, kids) + f"<p>They choose {names[i]} and have a budget of {money(budget)}.</p>"
    return Multi(ctx, [("(a)", Qx("Calculate the total cost of the holiday, including the airport transfers.", tot[i], [],
                                  [f"{adults} × {money(ad[i])} + {kids} × {money(ch[i])} + {n} × {money(tr[i])} = <strong>{money(tot[i])}</strong>"],
                                  [(tot[i] - n * tr[i], "do not forget the airport transfers.")], tol=0.005)),
                       ("(b)", YN("Is their budget enough?", ok, [], [f"Cost = {money(tot[i])}, budget = {money(budget)}.", f"<strong>{'Yes' if ok else 'No'}</strong>: the budget is {money(abs(budget - tot[i]))} {'more' if ok else 'less'} than the cost."], []))])


# =============================================================== Reading scales

def read_ruler():
    lo = pick([0, 0, 10, 20, 100])
    span = pick([10, 20, 50, 100, 5])
    minor = {10: 1, 20: 2, 50: 5, 100: 10, 5: 0.5}[span]
    major = {10: 5, 20: 10, 50: 10, 100: 50, 5: 1}[span]
    hi = lo + span
    k = random.randint(1, int(round(span / minor)) - 1)
    val = lo + k * minor
    unit = pick(["cm", "kg", "litres", "mm"])
    what = {"cm": "length of a pencil", "kg": "weight on a set of scales", "litres": "amount of water in a tank", "mm": "width of a screw"}[unit]
    return Qx(f"The arrow shows the {what}. Write down the reading, in {unit}." + ruler_svg(lo, hi, major, minor, val, unit), val,
              [("What is the gap between the long marks?", major), ("What is each small step worth?", minor)],
              [f"The long marks go up in {fnum(major)}s.", f"Each small mark is {fnum(minor)}.", f"The arrow points to <strong>{fnum(val)} {unit}</strong>."], tol=minor * 0.45)


def thermometer():
    lo, hi = pick([(-10, 30), (-20, 40), (0, 50), (-10, 40)])
    major, minor = (10, 2) if (hi - lo) <= 50 else (10, 5)
    k = random.randint(1, (hi - lo) // minor - 1)
    val = lo + k * minor
    kind = pick(["read", "read", "rise"])
    pic = thermometer_svg(lo, hi, major, minor, val)
    what = pick(["The thermometer shows the temperature outside.", "The thermometer shows the temperature of a freezer.", "The thermometer shows the temperature of a classroom."])
    m = lambda x: str(x).replace("-", "−")
    steps = [("What is each small step worth?", minor), ("Read the top of the liquid", val)]
    if kind == "read" or val >= hi - 4:
        return Qx(f"{what} What temperature does it show? Give your answer in °C.{pic}", val, steps,
                  [f"The long marks go up in {major}s. Each small mark is {minor}.", f"The liquid is at <strong>{m(val)}°C</strong>."], tol=minor * 0.45)
    t = min(hi - 1, val + random.randrange(6, 20, 2))
    if t - val < 4:
        raise Skip
    return Qx(f"{what} By how many degrees must the temperature rise to reach {m(t)}°C?{pic}", t - val, steps + [("Rise = target − reading", t - val)],
              [f"The thermometer shows {m(val)}°C.", f"{m(t)} − ({m(val)}) = <strong>{t - val} degrees</strong>."], [(abs(t + val), "take the reading away from the target. Be careful with negatives.")] if val < 0 else [], tol=minor * 0.45)


DIALS = [("tyre pressure", "psi", 0, 60, 10, 2), ("speed", "mph", 0, 120, 20, 5), ("pressure in a gas pipe", "bar", 0, 10, 2, 0.5), ("fuel left in a tank", "litres", 0, 60, 10, 2),
         ("water temperature", "°C", 0, 100, 20, 5)]


def read_dial():
    what, unit, lo, hi, major, minor = pick(DIALS)
    k = random.randint(1, int((hi - lo) / minor) - 1)
    val = lo + k * minor
    return Qx(f"The dial shows the {what}. Write down the reading, in {unit}." + dial_svg(lo, hi, major, minor, val, unit), val,
              [("What is each small step worth?", minor)], [f"The long marks go up in {fnum(major)}s. Each small mark is {fnum(minor)}.", f"The needle points to <strong>{fnum(val)} {unit}</strong>."],
              tol=minor * 0.45)


def read_jar():
    total = pick([1, 2, 2, 3, 5])
    step = {1: 0.25, 2: 0.25, 3: 0.5, 5: 0.5}[total]
    k = random.randint(1, int(total / step) - 1)
    level = k * step
    return Qx(f"Some water has been poured into this measuring jar. The jar holds {total} litre{'s' if total > 1 else ''} when full. How many litres more are needed to fill it?"
              + jar_svg(total, level, step), total - level, [("Read the water level (litres)", level)],
              [f"The water is at {fnum(level)} litre{'' if level == 1 else 's'}.", f"{total} − {fnum(level)} = <strong>{fnum(total - level)} litre{'' if total - level == 1 else 's'}</strong>"], tol=0.01)


# =============================================================== Health charts

def blood_pressure():
    cat = pick(["Low", "Healthy", "High", "High", "Healthy"])
    for _ in range(100):
        sys_, dia = random.randrange(70, 190, 5), random.randrange(45, 115, 5)
        low, high = sys_ < 90 or dia < 60, sys_ >= 140 or dia >= 90
        got = "Healthy" if not (low or high) else "Low" if low and not high else "High" if high and not low else None
        if got == cat and (sys_ - dia) >= 25:
            break
    else:
        raise Skip
    grid = table([["Category", "Systolic (top number)", "Diastolic (bottom number)"], ["Low", "below 90", "below 60"], ["Healthy", "90 up to 139", "60 up to 89"], ["High", "140 or more", "90 or more"]])
    who = name()
    ctx = (f"The table shows the ranges of low, healthy and high blood pressure for adults, in mmHg. Blood pressure is low if either reading is in the low range, and high if either reading is in the high range.{grid}"
           f"<p>{who} has their blood pressure taken. The results are shown on the two dials.</p>"
           + dial_svg(0, 200, 20, 5, sys_, "mmHg", "Systolic", "Systolic dial") + dial_svg(0, 120, 20, 5, dia, "mmHg", "Diastolic", "Diastolic dial"))
    why = {"High": f"The {'systolic reading' if sys_ >= 140 else 'diastolic reading'} ({sys_ if sys_ >= 140 else dia}) is in the high range.",
           "Low": f"The {'systolic reading' if sys_ < 90 else 'diastolic reading'} ({sys_ if sys_ < 90 else dia}) is in the low range.",
           "Healthy": "Both readings are in the healthy range."}[cat]
    return Multi(ctx, [("(a)", Qx("Write down the systolic reading, in mmHg.", sys_, [], [f"The needle points to {sys_}."], tol=2.2)),
                       ("(b)", Qx("Write down the diastolic reading, in mmHg.", dia, [], [f"The needle points to {dia}."], tol=2.2)),
                       ("(c)", Q(f"What does this tell {who} about their blood pressure?", cat, [], [f"Systolic {sys_}, diastolic {dia}.", why, f"<strong>{cat} blood pressure</strong>."], [], opts=["Low", "Healthy", "High"]))]) | {
        "marks": [M("Read from the scale (1.3)", f"Systolic pressure = {sys_} mmHg", "1.3", (0,)), M("Read from the scale (1.3)", f"Diastolic pressure = {dia} mmHg", "1.3", (1,)),
                  M("Explain the blood pressure (1.4 M)", f"{cat} blood pressure. {why}", "1.4M", (2,))]}


def bmi():
    h = random.choice(range(150, 196, 1)) / 100
    w = random.randint(48, 118)
    val = rnd(w / (h * h), 1)
    cat = "Underweight" if val < 18.5 else "Healthy" if val < 25 else "Overweight" if val < 30 else "Obese"
    grid = table([["BMI", "Category"], ["below 18.5", "Underweight"], ["18.5 to 24.9", "Healthy"], ["25 to 29.9", "Overweight"], ["30 or more", "Obese"]])
    ctx = f"{name()} is {fnum(h)} metres tall and weighs {w} kilograms. Body Mass Index (BMI) = weight (kg) ÷ height (m)<sup>2</sup>.{grid}"
    return Multi(ctx, [("(a)", Qx("Calculate their BMI. Give your answer to 1 decimal place.", val, [(f"Height squared: {fnum(h)} × {fnum(h)}", rnd(h * h, 4))],
                                  [f"Height² = {fnum(h)} × {fnum(h)} = {fnum(h * h, 4)}", f"BMI = {w} ÷ {fnum(h * h, 4)} = {fnum(w / (h * h), 3)}", f"= <strong>{fnum(val, 1)}</strong> (1 d.p.)"],
                                  [(rnd(w / h, 1), "you must square the height first: height × height.")], tol=0.05)),
                       ("(b)", Q("Which category is their BMI in?", cat, [], [f"{fnum(val, 1)} is in the {cat} range.", f"<strong>{cat}</strong>"], [], opts=["Underweight", "Healthy", "Overweight", "Obese"]))])


def _bands(kind):
    if kind == "hr":
        ages = ["18 to 25", "26 to 35", "36 to 45", "46 to 55", "56 and over"]
        rows = [(55, 61, 65), (55, 61, 65), (56, 62, 66), (57, 63, 67), (57, 62, 67)]
        base = [random.choice([-2, 0, 0, 2]) for _ in ages]
        rows = [(e + d, g + d, a_ + d) for (e, g, a_), d in zip(rows, base)]
        labels = ["Excellent", "Good", "Average", "Below average"]
        unit = "beats per minute"
        return ages, rows, labels, unit
    ages = ["20 to 29", "30 to 39", "40 to 49", "50 to 59", "60 and over"]
    rows = [(13 * 60, 14 * 60, 15 * 60 + 30), (13 * 60 + 30, 14 * 60 + 30, 16 * 60), (14 * 60, 15 * 60, 16 * 60 + 30), (14 * 60 + 30, 15 * 60 + 30, 17 * 60), (15 * 60, 16 * 60, 17 * 60 + 30)]
    labels = ["Excellent", "Good", "Average", "Below average"]
    return ages, rows, labels, "minutes and seconds"


def _ms(s):
    return f"{s // 60}:{s % 60:02d}"


def fitness_table(kind):
    ages, rows, labels, unit = _bands(kind)
    i = random.randrange(len(ages))
    e, g, a_ = rows[i]
    if kind == "hr":
        grid = table([["Age"] + labels] + [[ages[j], f"{r[0]} or less", f"{r[0] + 1} to {r[1]}", f"{r[1] + 1} to {r[2]}", f"{r[2] + 1} or more"] for j, r in enumerate(rows)])
        v = random.randint(e - 4, a_ + 6)
        cat = labels[0 if v <= e else 1 if v <= g else 2 if v <= a_ else 3]
        who = name()
        return Q(f"The table shows how fit a person is, from their resting heart rate in beats per minute.{grid}<p>{who} is in the age group {ages[i]}. Their resting heart rate is {v} beats per minute. How fit are they?</p>", cat,
                 [("Find their age group in the table", ages[i]), ("Which column is " + str(v) + " in?", cat)],
                 [f"Look at the row for {ages[i]}.", f"{v} beats per minute is in the <strong>{cat}</strong> column."], [], opts=labels)
    grid = table([["Age"] + labels] + [[ages[j], f"under {_ms(r[0])}", f"{_ms(r[0])} to {_ms(r[1] - 1)}", f"{_ms(r[1])} to {_ms(r[2] - 1)}", f"{_ms(r[2])} or more"] for j, r in enumerate(rows)])
    t = random.randrange(e - 90, a_ + 150, 5)
    cat = labels[0 if t < e else 1 if t < g else 2 if t < a_ else 3]
    who = name()
    return Q(f"The table shows how fit a person is, from the time (minutes:seconds) they take to walk one mile.{grid}<p>{who} is in the age group {ages[i]}. They walk a mile in {t // 60} minutes {t % 60} seconds. How fit are they?</p>", cat,
             [("Find their age group in the table", ages[i]), (f"Write the time as {_ms(t)}. Which column is it in?", cat)],
             [f"Look at the row for {ages[i]}.", f"{t // 60} minutes {t % 60} seconds = {_ms(t)}, which is in the <strong>{cat}</strong> column."], [], opts=labels)


def heart_rate():
    return fitness_table("hr")


def mile_walk():
    return fitness_table("mile")


# =============================================================== Fractions

def _fr(f):
    return f"{f.numerator}/{f.denominator}"


def _frac_pair():
    for _ in range(200):
        d1, d2 = random.choice([2, 3, 4, 5, 6, 8, 10]), random.choice([3, 4, 5, 6, 7, 8, 10, 12])
        if d1 == d2:
            continue
        a_, c_ = Fraction(random.randint(1, d1 - 1), d1), Fraction(random.randint(1, d2 - 1), d2)
        if a_.denominator == d1 and c_.denominator == d2 and a_ + c_ < 1 and (a_ + c_).denominator not in (1,) and 1 - a_ - c_ >= Fraction(1, 12):
            return a_, c_
    raise Skip


FOOD = [("Libberville Primary School", "pupils", ["fish fingers", "burgers", "chicken nuggets"]), ("a youth club", "members", ["football", "art", "chess"]),
        ("a cinema", "people", ["comedy", "action", "cartoon"]), ("a village hall", "people", ["tea", "coffee", "juice"]), ("a school survey", "pupils", ["bus", "walking", "car"])]


def frac_rest():
    a_, c_ = _frac_pair()
    where, who, opts = pick(FOOD)
    rest = 1 - a_ - c_
    lcd = a_.denominator * c_.denominator // math.gcd(a_.denominator, c_.denominator)
    a2, c2 = a_ * lcd, c_ * lcd
    s = a_ + c_
    text = (f"In {where}, {_fr(a_)} of the {who} chose {opts[0]} and {_fr(c_)} of the {who} chose {opts[1]}. The rest chose {opts[2]}. "
            f"What fraction of the {who} chose {opts[2]}? Give your answer in its simplest form.")
    return Q(text, _fr(rest),
             [(f"Use a common denominator of {lcd}. Add the two fractions", f"{int(a2 + c2)}/{lcd}" if s.denominator == lcd else _fr(s)), ("Take the total away from 1", _fr(rest))],
             [f"{_fr(a_)} = {int(a2)}/{lcd} and {_fr(c_)} = {int(c2)}/{lcd}", f"{int(a2)}/{lcd} + {int(c2)}/{lcd} = {int(a2 + c2)}/{lcd}" + (f" = {_fr(s)}" if s.denominator != lcd else ""),
              f"1 − {_fr(s)} = <strong>{_fr(rest)}</strong>"],
             [(_fr(s), f"that is the fraction who chose {opts[0]} or {opts[1]}. Take it away from 1."),
              (f"{a_.numerator + c_.numerator}/{a_.denominator + c_.denominator}", "do not add the tops and bottoms. Use a common denominator.")]) | {
        "marks": [M("Calculate the sum of the fractions (1.2)", f"{_fr(a_)} + {_fr(c_)} = {_fr(s)}"), M("Subtract from 1 correctly (1.2)", f"1 − {_fr(s)} = {_fr(rest)}")]}


def frac_add():
    a_, c_ = _frac_pair()
    where, who, opts = pick(FOOD)
    s = a_ + c_
    lcd = a_.denominator * c_.denominator // math.gcd(a_.denominator, c_.denominator)
    return Q(f"In {where}, {_fr(a_)} of the {who} chose {opts[0]} and {_fr(c_)} chose {opts[1]}. What fraction of the {who} chose {opts[0]} or {opts[1]}? Give your answer in its simplest form.", _fr(s),
             [(f"Change both to {lcd}ths and add the tops", _fr(s))],
             [f"{_fr(a_)} = {int(a_ * lcd)}/{lcd} and {_fr(c_)} = {int(c_ * lcd)}/{lcd}", f"{int(a_ * lcd)}/{lcd} + {int(c_ * lcd)}/{lcd} = {int(s * lcd)}/{lcd}" + (f" = <strong>{_fr(s)}</strong>" if s.denominator != lcd else "")],
             [(f"{a_.numerator + c_.numerator}/{a_.denominator + c_.denominator}", "do not add the tops and bottoms. Use a common denominator.")])


def frac_how_many():
    a_, c_ = _frac_pair()
    where, who, opts = pick(FOOD)
    rest = 1 - a_ - c_
    lcd = a_.denominator * c_.denominator // math.gcd(a_.denominator, c_.denominator)
    n = lcd * random.choice([5, 10, 12, 15, 20, 25])
    ans = int(rest * n)
    return Q(f"There are {n} {who} in {where}. {_fr(a_)} of the {who} chose {opts[0]} and {_fr(c_)} chose {opts[1]}. The rest chose {opts[2]}. How many {who} chose {opts[2]}?", ans,
             [("Fraction who chose " + opts[2] + " (1 − the two fractions)", _fr(rest)), (f"{_fr(rest)} of {n}", ans)],
             [f"Fraction for {opts[2]} = 1 − {_fr(a_)} − {_fr(c_)} = {_fr(rest)}", f"{n} ÷ {rest.denominator} × {rest.numerator} = <strong>{ans}</strong>"],
             [(int(a_ * n + c_ * n), f"that is the number who chose {opts[0]} or {opts[1]}. Take it away from {n}.")]) | {
        "marks": [M("Find the fraction who are left (1.2)", f"1 − {_fr(a_)} − {_fr(c_)} = {_fr(rest)}"), M("Find the number of pupils (1.2)", f"{_fr(rest)} of {n} = {ans}")]}


# =============================================================== Ratio

SEATS = [("a concert at the arena", "seats", ["A", "B", "C"]), ("a football match", "tickets", ["A", "B", "C"]), ("a theatre show", "seats", ["A", "B", "C"])]


def _price_ratio():
    for _ in range(100):
        r = sorted(random.sample(range(1, 7), 3), reverse=True)
        if math.gcd(math.gcd(r[0], r[1]), r[2]) == 1:
            return r


def _seats(full):
    pr = _price_ratio()
    pp = pick([2, 3, 4, 5, 6, 7, 8])
    prices = [x * pp for x in pr]
    sr = random.choice([(2, 3, 5), (1, 3, 4), (1, 2, 7), (3, 4, 8), (1, 4, 5), (2, 5, 8), (1, 5, 6)])
    tot_parts = sum(sr)
    n = tot_parts * random.choice([100, 150, 200, 250, 300, 400])
    seats = [n // tot_parts * x for x in sr]
    takings = sum(s_ * p_ for s_, p_ in zip(seats, prices))
    where, kind, _ = pick(SEATS)
    cheapest = prices[2]
    ratio_txt = ":".join(map(str, pr))
    ctx = (f"There were three grades of {kind} at {where}. Grade A were the most expensive, grade B were the middle price and grade C were the cheapest. "
           f"The cheapest {kind} were {money(cheapest)}. The ratio of the prices was A : B : C = {ratio_txt}.")
    return pr, prices, sr, n, seats, takings, cheapest, kind, ctx


def ratio_prices():
    pr, prices, sr, n, seats, takings, cheapest, kind, ctx = _seats(False)
    pp = cheapest // pr[2]
    sol = [f"Grade C = {pr[2]} part{'s' if pr[2] > 1 else ''} = {money(cheapest)}", f"1 part = {money(cheapest)} ÷ {pr[2]} = {money(pp)}"]
    return Multi(ctx, [("(a)", Qx("What is the price of a grade A seat?", prices[0], [("1 part", pp)], sol + [f"Grade A = {pr[0]} × {money(pp)} = <strong>{money(prices[0])}</strong>"], [(pr[0] * cheapest, "find the value of 1 part first.")])),
                       ("(b)", Qx("What is the price of a grade B seat?", prices[1], [], sol + [f"Grade B = {pr[1]} × {money(pp)} = <strong>{money(prices[1])}</strong>"], []))])


def ratio_takings():
    pr, prices, sr, n, seats, takings, cheapest, kind, ctx = _seats(True)
    where = ctx.split(" at ", 1)[1].split(". ")[0]
    ctx = (f"There were three grades of {kind} at {where}. They cost {money(prices[0])} (grade A), {money(prices[1])} (grade B) and {money(prices[2])} (grade C). "
           f"The ratio of the number of each grade sold was A : B : C = {':'.join(map(str, sr))}. A sell-out crowd bought all {thou(n)} {kind}.")
    one = n // sum(sr)
    return Qx(ctx + " Calculate the total amount taken in ticket sales.", takings,
              [(f"Total parts: {' + '.join(map(str, sr))}", sum(sr)), (f"1 part: {n} ÷ {sum(sr)}", one), ("Number of each grade", f"{seats[0]}, {seats[1]}, {seats[2]}")],
              [f"Parts = {' + '.join(map(str, sr))} = {sum(sr)}", f"1 part = {thou(n)} ÷ {sum(sr)} = {thou(one)}", f"Grade A: {sr[0]} × {thou(one)} = {thou(seats[0])}, grade B: {sr[1]} × {thou(one)} = {thou(seats[1])}, grade C: {sr[2]} × {thou(one)} = {thou(seats[2])}",
               f"{thou(seats[0])} × {money(prices[0])} + {thou(seats[1])} × {money(prices[1])} + {thou(seats[2])} × {money(prices[2])} = <strong>{money(takings)}</strong>"],
              [(n * prices[1], "the number of each grade is different. Share the crowd in the ratio first.")], tol=0.5)


def seats_exam():
    pr, prices, sr, n, seats, takings, cheapest, kind, ctx = _seats(True)
    pp = cheapest // pr[2]
    one = n // sum(sr)
    ctx2 = ctx + f" The ratio of the number of each grade sold was A : B : C = {':'.join(map(str, sr))}. A sell-out crowd bought all {thou(n)} {kind}."
    sol = [f"Grade C = {pr[2]} part{'s' if pr[2] > 1 else ''} = {money(cheapest)}", f"1 part = {money(cheapest)} ÷ {pr[2]} = {money(pp)}"]
    d = Multi(ctx2, [("(a)", Qx("What is the price of a grade A seat?", prices[0], [], sol + [f"Grade A = {pr[0]} × {money(pp)} = <strong>{money(prices[0])}</strong>"], [])),
                        ("(b)", Qx("What is the price of a grade B seat?", prices[1], [], sol + [f"Grade B = {pr[1]} × {money(pp)} = <strong>{money(prices[1])}</strong>"], [])),
                        ("(c)", Qx("Calculate the total amount taken in ticket sales.", takings, [],
                                   [f"Parts = {sum(sr)}, 1 part = {thou(n)} ÷ {sum(sr)} = {thou(one)}", f"A: {thou(seats[0])}, B: {thou(seats[1])}, C: {thou(seats[2])}",
                                    f"{thou(seats[0])} × {money(prices[0])} + {thou(seats[1])} × {money(prices[1])} + {thou(seats[2])} × {money(prices[2])} = <strong>{money(takings)}</strong>"], [], tol=0.5))])
    d["marks"] = [M("Starts to use the ratio to find the ticket prices (1.2)", f"Evidence of {pr[0]} × {money(pp)} or {pr[1]} × {money(pp)}", "1.2", (0,)),
                  M("Finds the ticket prices correctly (1.2 and 1.1 £)", f"{money(prices[2])}, {money(prices[1])}, {money(prices[0])}", ("1.2", "1.1£"), (0, 1)),
                  M("Calculate how many of each type of seat (1.2)", f"{thou(seats[0])} type A, {thou(seats[1])} type B, {thou(seats[2])} type C", "1.2", (2,)),
                  M("Calculate the total amount taken in ticket sales (1.2 and 1.1 £)", f"{thou(seats[0])} × {money(prices[0])} + {thou(seats[1])} × {money(prices[1])} + {thou(seats[2])} × {money(prices[2])} = {money(takings)}", ("1.2", "1.1£"), (2,))]
    return d


def ratio_share3():
    r = random.choice([(2, 3, 5), (1, 2, 3), (3, 4, 5), (2, 5, 8), (4, 5, 6), (1, 4, 7), (3, 3, 4)])
    pp = random.choice([4, 5, 8, 10, 12, 15, 20, 25])
    tot = sum(r) * pp
    names = random.sample(NAMES, 3)
    kind = pick(["largest", "smallest", "diff"])
    shares = [x * pp for x in r]
    ctx = f"{names[0]}, {names[1]} and {names[2]} win {money(tot)} in a raffle. They share it in the ratio {':'.join(map(str, r))}."
    steps = [(f"Total parts: {' + '.join(map(str, r))}", sum(r)), (f"1 part: {tot} ÷ {sum(r)}", pp)]
    base = [f"Parts = {' + '.join(map(str, r))} = {sum(r)}", f"1 part = {money(tot)} ÷ {sum(r)} = {money(pp)}"]
    if kind == "largest":
        return Qx(ctx + " How much does the person with the largest share get?", max(shares), steps + [("Largest share", max(shares))], base + [f"{max(r)} × {money(pp)} = <strong>{money(max(shares))}</strong>"],
                  [(pp, "that is one part. Multiply by the number of parts in the biggest share.")], tol=0.005)
    if kind == "smallest":
        return Qx(ctx + " How much does the person with the smallest share get?", min(shares), steps + [("Smallest share", min(shares))], base + [f"{min(r)} × {money(pp)} = <strong>{money(min(shares))}</strong>"],
                  [(pp, "that is one part. Multiply by the number of parts in the smallest share.")], tol=0.005)
    d = max(shares) - min(shares)
    return Qx(ctx + " How much more does the largest share get than the smallest share?", d, steps + [("Largest − smallest", d)], base + [f"Largest = {money(max(shares))}, smallest = {money(min(shares))}", f"Difference = <strong>{money(d)}</strong>"],
              [(max(shares), "take the smallest share away from the largest.")], tol=0.005)


# =============================================================== Two readings and a decision (the same marks as the blood pressure question)

def _flex(*pics):
    return '<div style="display:flex;flex-wrap:wrap;gap:24px;align-items:flex-end">' + "".join(pics) + "</div>"


def _two(ctx, ask_a, ask_b, a_val, b_val, tol_a, tol_b, unit_a, unit_b, ask_c, ans, opts, why, label_a, label_b):
    d = Multi(ctx, [("(a)", Qx(ask_a, a_val, [], [f"{label_a} = {fnum(a_val)} {unit_a}."], [], tol=tol_a)),
                    ("(b)", Qx(ask_b, b_val, [], [f"{label_b} = {fnum(b_val)} {unit_b}."], [], tol=tol_b)),
                    ("(c)", Q(ask_c, ans, [], [f"{label_a} = {fnum(a_val)} {unit_a}. {label_b} = {fnum(b_val)} {unit_b}.", why, f"<strong>{ans}</strong>"], [], opts=opts))])
    d["marks"] = [M("Read from the scale (1.3)", f"{label_a} = {fnum(a_val)} {unit_a}", "1.3", (0,)), M("Read from the scale (1.3)", f"{label_b} = {fnum(b_val)} {unit_b}", "1.3", (1,)),
                  M("Explain what the readings tell you (1.4 M)", f"{ans}. {why}", "1.4M", (2,))]
    return d


def tyre_pressures():
    for _ in range(100):
        f_, r_ = random.randrange(16, 50, 2), random.randrange(16, 50, 2)
        low, high = min(f_, r_) < 28, max(f_, r_) > 36
        if not (low and high):
            break
    else:
        raise Skip
    who = name()
    def which(bad):
        t = [(n_, v) for n_, v in (("front tyre", f_), ("rear tyre", r_)) if bad(v)]
        return " and ".join(f"The {n_} ({v} psi)" for n_, v in t), len(t)
    if low:
        w, k = which(lambda v: v < 28)
        ans, why = "At least one tyre needs more air", f"{w} {'is' if k == 1 else 'are'} below 28 psi."
    elif high:
        w, k = which(lambda v: v > 36)
        ans, why = "At least one tyre has too much air", f"{w} {'is' if k == 1 else 'are'} above 36 psi."
    else:
        ans, why = "Both tyres are correct", "Both readings are from 28 to 36 psi."
    grid = table([["Tyre pressure", "Meaning"], ["below 28 psi", "needs more air"], ["28 to 36 psi", "correct"], ["above 36 psi", "too much air"]])
    ctx = (f"{who} checks the pressure in the front and rear tyres of a car. The gauges are shown. The table shows what the pressures mean.{grid}"
           + _flex(dial_svg(0, 60, 10, 2, f_, "psi", "Front tyre", "Front tyre gauge"), dial_svg(0, 60, 10, 2, r_, "psi", "Rear tyre", "Rear tyre gauge")))
    return _two(ctx, "Write down the pressure in the front tyre, in psi.", "Write down the pressure in the rear tyre, in psi.", f_, r_, 0.9, 0.9, "psi", "psi",
                f"What do the readings tell {who} about the tyres?", ans, ["Both tyres are correct", "At least one tyre needs more air", "At least one tyre has too much air"], why, "Front tyre", "Rear tyre")


def fridge_freezer():
    fr, fz = random.randint(1, 9), random.randrange(-26, -9, 2)
    warm_fr, warm_fz = fr > 5, fz > -18
    ans = "Both are too warm" if warm_fr and warm_fz else "The fridge is too warm" if warm_fr else "The freezer is too warm" if warm_fz else "Both are safe"
    why = {"Both are too warm": f"The fridge ({fr}°C) is above 5°C and the freezer ({str(fz).replace('-', '−')}°C) is above −18°C.", "The fridge is too warm": f"The fridge ({fr}°C) is above 5°C.",
           "The freezer is too warm": f"The freezer ({str(fz).replace('-', '−')}°C) is above −18°C.", "Both are safe": "The fridge is from 0°C to 5°C and the freezer is −18°C or colder."}[ans]
    grid = table([["", "Safe temperature"], ["Fridge", "0°C to 5°C"], ["Freezer", "−18°C or colder"]])
    ctx = (f"{name()} checks the thermometers in a fridge and a freezer. The table shows the safe temperatures.{grid}"
           + _flex(thermometer_svg(-10, 20, 5, 1, fr, "Fridge thermometer"), thermometer_svg(-30, 10, 10, 2, fz, "Freezer thermometer")))
    return _two(ctx, "Write down the temperature of the fridge, in °C.", "Write down the temperature of the freezer, in °C.", fr, fz, 0.45, 0.9, "°C", "°C",
                "What do the readings tell you about the fridge and the freezer?", ans, ["Both are safe", "The fridge is too warm", "The freezer is too warm", "Both are too warm"], why, "Fridge", "Freezer")


def health_check():
    t = rnd(random.randrange(366, 405, 2) / 10, 1)
    pulse = random.randrange(60, 175, 5)
    doc = t >= 38 or pulse > 120
    who = name()
    why = (f"The temperature ({fnum(t, 1)}°C) is 38°C or more." if t >= 38 else "") + (f" The pulse ({pulse}) is more than 120." if pulse > 120 else "")
    why = why.strip() or f"The temperature ({fnum(t, 1)}°C) is below 38°C and the pulse ({pulse}) is not more than 120."
    ctx = (f"A nurse checks {who}'s temperature and pulse. A person should see a doctor if their temperature is 38°C or more, or if their pulse is more than 120 beats per minute. "
           f"The readings are shown on the thermometer and the dial." + _flex(thermometer_svg(35, 41, 1, 0.2, t, "Thermometer"), dial_svg(0, 200, 20, 5, pulse, "beats per minute", "Pulse", "Pulse dial")))
    return _two(ctx, "Write down the temperature, in °C.", "Write down the pulse, in beats per minute.", t, pulse, 0.09, 2.2, "°C", "beats per minute",
                f"What do the readings tell the nurse about {who}?", "See a doctor" if doc else "No need to see a doctor", ["See a doctor", "No need to see a doctor"], why, "Temperature", "Pulse")

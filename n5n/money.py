"""Unit 1 (part 1): appreciation and depreciation, weights and loads, currency, time and time zones.
Question wording follows the SQA National 5 Numeracy unit assessment: a short context, then "Calculate ..." or "Work out ...".
"""
import math
import random

from . import kit as K
from .kit import *

WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


# =============================================================== Appreciation and depreciation

APPRECIATES = [("vintage Landrover", "Landrover", 7800), ("antique writing desk", "desk", 6500), ("painting", "painting", 4200),
               ("classic motorbike", "motorbike", 5400), ("flat", "flat", 96000), ("house", "house", 148000), ("antique clock", "clock", 3600),
               ("vintage guitar", "guitar", 2800), ("collection of stamps", "collection", 1900)]
DEPRECIATES = [("new car", "car", 14500), ("van", "van", 18400), ("laptop", "laptop", 1250), ("motorbike", "motorbike", 7200),
               ("kitchen", "kitchen", 8600), ("tractor", "tractor", 31000), ("caravan", "caravan", 12800), ("boat", "boat", 9400)]
RATES = [1.2, 1.8, 2.4, 2.6, 2.8, 3.4, 3.5, 4.2, 4.5, 5.5, 6.5, 7.5, 8, 12, 15, 20]


def multiplier():
    dep = random.random() < 0.5
    p = pick(RATES)
    m = rnd(1 + (-p if dep else p) / 100, 4)
    full, short, v = pick(DEPRECIATES if dep else APPRECIATES)
    a = "A" if not full[0] in "aeiou" else "An"
    text = (f"The value of {'a' if a == 'A' else 'an'} {full} {'depreciates' if dep else 'appreciates'} by {fnum(p)}% each year. "
            f"What decimal do you multiply its value by to find its value one year later?")
    return Qx(text, m,
              [(f"Write {fnum(p)}% as a decimal (divide by 100)", rnd(p / 100, 4)),
               (f"{'Take it away from' if dep else 'Add it to'} 1", m)],
              [f"{fnum(p)}% = {fnum(p)} ÷ 100 = {fnum(p / 100, 4)}", f"Multiplier = 1 {'−' if dep else '+'} {fnum(p / 100, 4)} = <strong>{fnum(m, 4)}</strong>"],
              [(rnd(p / 100, 4), f"that is only the percentage as a decimal. {'Take it away from' if dep else 'Add it to'} 1."),
               (rnd(1 + (p if dep else -p) / 100, 4), f"{'depreciation' if dep else 'appreciation'} means the value {'falls' if dep else 'rises'}: "
                                                      f"you {'take the decimal away from' if dep else 'add the decimal to'} 1.")])


def _compound(dep, how):
    """how: 'sf2', 'sf3', 'penny', 'pound'."""
    full, short, v = pick(DEPRECIATES if dep else APPRECIATES)
    p = pick(RATES)
    yrs = random.choice([2, 3, 3, 4, 5])
    m = rnd(1 + (-p if dep else p) / 100, 4)
    val = v * m ** yrs
    if how == "sf2":
        ans, tail = sf(val, 2), "to 2 significant figures"
    elif how == "sf3":
        ans, tail = sf(val, 3), "to 3 significant figures"
    elif how == "penny":
        ans, tail = rnd(val, 2), "to the nearest penny"
    else:
        ans, tail = rnd(val, 0), "to the nearest pound"
    if abs(ans - val) < 1e-9:
        raise Skip
    art = "an" if full[0] in "aeiou" else "a"
    who = name()
    if dep:
        text = (f"{who} bought {art} {full} for {money(v)}. It depreciates in value by {fnum(p)}% each year. "
                f"How much is the {short} worth after {yrs} years? Give your answer {tail}.")
    else:
        text = (f"{who} bought {art} {full} for {money(v)}. It appreciated in value by {fnum(p)}% for each of the next {WORDS[yrs]} years. "
                f"How much is the {short} worth now? Give your answer {tail}.")
    steps = [(f"Multiplier: 1 {'−' if dep else '+'} {fnum(p / 100, 4)}", m), (f"Value = {v} × {fnum(m, 4)} to the power {yrs}", rnd(val, 2)), (f"Round {tail}", ans)]
    sol = [f"Multiplier = 1 {'−' if dep else '+'} {fnum(p)} ÷ 100 = {fnum(m, 4)}",
           f"Value after {yrs} years = {money(v)} × {fnum(m, 4)}<sup>{yrs}</sup>",
           f"= {money2(val)} (to the penny)", f"Rounded {tail}: <strong>{money(ans) if how != 'penny' else money2(ans)}</strong>"]
    simple = v * (1 + (-1 if dep else 1) * yrs * p / 100)
    wrong = [(rnd(v * m, 2) if how == "penny" else sf(v * m, 2 if how == "sf2" else 3), f"that is the value after 1 year. Use the multiplier {yrs} times (the power {yrs})."),
             (rnd(simple, 2) if how == "penny" else sf(simple, 2 if how == "sf2" else 3),
              f"each year the {fnum(p)}% is taken from the new value, not the starting value. Use {fnum(m, 4)} to the power {yrs}.")]
    if how in ("sf2", "sf3"):
        wrong.append((rnd(val, 2), f"the question asks for {tail}."))
    fin = money2(ans) if how == "penny" else money(ans)
    q = Qx(text, ans, steps, sol, wrong, tol=0.005 if how == "penny" else 0)
    q["marks"] = [M("Multiplying factor (1.2)", f"... × {fnum(m, 4)}"), M(f"Power of {yrs} (1.2)", f"... × {fnum(m, 4)}<sup>{yrs}</sup>"),
                  M("Calculate (1.2)", f"{money(v)} × {fnum(m, 4)}<sup>{yrs}</sup> = {money2(val)}..."), M(f"Round {tail} (1.2 and 1.1 £)", fin, ("1.2", "1.1£"))]
    q["mnote"] = "Repeated percentage calculations are also acceptable for marks 1 to 3."
    return q


def appreciation():
    return _compound(False, random.choice(["penny", "pound"]))


def depreciation():
    return _compound(True, random.choice(["penny", "pound"]))


def compound_sf():
    return _compound(random.random() < 0.5, random.choice(["sf2", "sf2", "sf3"]))


def compound_sf_dep():
    return _compound(True, random.choice(["sf2", "sf3"]))


# =============================================================== Weights, volumes and loads

LIQUIDS = [("soft drink", "bottles"), ("lemonade", "bottles"), ("orange juice", "cartons"), ("milk", "cartons"), ("water", "bottles"), ("cola", "cans"),
           ("apple juice", "bottles")]
VOLS = [250, 300, 350, 400, 500, 600, 750]
EMPTIES = [30, 40, 50, 60, 70]
PERTRAY = [24, 36, 48, 72, 96, 120, 144]


def full_bottle():
    liq, cont = pick(LIQUIDS)
    ml, e = pick(VOLS), pick(EMPTIES)
    unit_one = cont[:-1]
    kg = random.random() < 0.3
    tot = ml + e
    text = (f"{liq.capitalize()} is sold in {ml} millilitre {cont}. Each empty {unit_one} weighs {e} grams. 1 litre of {liq} weighs 1 kilogram. "
            f"Calculate the weight of one full {unit_one}, in {'kilograms' if kg else 'grams'}.")
    ans = tot / 1000 if kg else tot
    return Qx(text, ans, [(f"1 litre weighs 1 kg, so 1 ml weighs 1 g. The {liq} weighs (grams)", ml), ("Add the empty " + unit_one, tot)],
              [f"1 litre weighs 1 kg, so {ml} ml weighs {ml} g.", f"Full {unit_one} = {ml} + {e} = {tot} g"] + ([f"{tot} g = {tot} ÷ 1000 = <strong>{fnum(tot / 1000, 3)} kg</strong>"] if kg else [f"<strong>{tot} g</strong>"]),
              [(ml / 1000 if kg else ml, f"that is the {liq} only. A full {unit_one} also includes the empty {unit_one}."),
               ((ml + e) if kg else tot / 1000, "check the units: 1 kg = 1000 g.")])


def _order(ask_van):
    liq, cont = pick(LIQUIDS)
    ml, e, n = pick(VOLS), pick(EMPTIES), pick(PERTRAY)
    one = ml + e
    tray_g = n * one
    lim = random.choice([1, 1.2, 1.5, 2, 2.5, 3])
    if ask_van:
        trays = 5 * round(lim * 1000 * (1 + random.choice([-1, 1]) * random.uniform(0.03, 0.14)) / (tray_g / 1000) / 5)
    else:
        trays = random.choice(list(range(10, 61, 5)))
    if trays < 4:
        raise Skip
    tot_kg = tray_g * trays / 1000
    unit_one = cont[:-1]
    intro = (f"A drinks company sells {liq} in {ml} millilitre {cont}. Each empty {unit_one} weighs {e} grams. "
             f"To transport the full {cont}, they are packed in trays of {n}. A supermarket orders {trays} trays. 1 litre of {liq} weighs 1 kilogram.")
    steps = [(f"Weight of 1 full {unit_one} (g): {ml} + {e}", one), (f"Weight of 1 tray (g): {n} × {one}", tray_g), (f"Weight of the order (kg)", tot_kg)]
    sol = [f"1 full {unit_one} = {ml} + {e} = {one} g", f"1 tray = {n} × {one} = {thou(tray_g)} g = {fnum(tray_g / 1000, 3)} kg",
           f"{trays} trays = {trays} × {fnum(tray_g / 1000, 3)} = <strong>{fnum(tot_kg, 3)} kg</strong>"]
    wrong = [(tot_kg - n * e * trays / 1000, f"you left out the weight of the empty {cont}."), (tray_g * trays, "that is in grams. Change it to kilograms (÷ 1000).")]
    if not ask_van:
        return Qx(intro + " Calculate the total weight of the order, in kilograms.", tot_kg, steps, sol, wrong, tol=0.005)
    if not 0.02 < abs(tot_kg / (lim * 1000) - 1) < 0.2:
        raise Skip
    ok = tot_kg <= lim * 1000
    ctx = intro + f" The company's delivery van can take a maximum load of {fnum(lim)} tonne{'s' if lim != 1 else ''}."
    diff = abs(tot_kg - lim * 1000)
    q = Multi(ctx, [
        ("(a)", Qx("Calculate the total weight of the order, in kilograms.", tot_kg, steps, sol, wrong, tol=0.005)),
        ("(b)", YN("Can the whole order be delivered in one van load?", ok, [],
                   [f"{fnum(lim)} tonne{'s' if lim != 1 else ''} = {fnum(lim)} × 1000 = {thou(lim * 1000)} kg",
                    f"The order weighs {fnum(tot_kg, 3)} kg, which is {'less' if ok else 'more'} than {thou(lim * 1000)} kg.",
                    f"<strong>{'Yes' if ok else 'No'}</strong>: the order is {fnum(diff, 3)} kg {'under' if ok else 'over'} the limit."],
                   [])),
    ])
    q["marks"] = [M("Starts to find the total weight of 1 tray of drinks (1.2)", f"{n} × ({ml} + {e})"),
                  M("Finds the weight of 1 tray of drinks in kg (1.2, 1.1 kg)", f"... = {thou(tray_g)} g = {fnum(tray_g / 1000, 3)} kg", ("1.2", "1.1M")),
                  M("Finds the weight of the order and makes a valid conclusion (1.5 and 1.1 kg)",
                    f"{trays} × {fnum(tray_g / 1000, 3)} = {fnum(tot_kg, 3)} kg {'<' if ok else '>'} {thou(lim * 1000)} kg, so {'it can' if ok else 'it cannot'} be delivered in one van load",
                    ("1.5", "1.1M"), (0, 1))]
    return q


def tray_order():
    return _order(False)


def van_load():
    return _order(True)


def machines():
    if random.random() < 0.5:
        per = random.choice([240, 350, 450, 600, 720, 800, 1200])
        need = random.choice(range(2000, 12001, 500))
        if need % per == 0:
            raise Skip
        thing = pick([("bottles", "fills", "fill"), ("cans", "fills", "fill"), ("loaves", "bakes", "bake"), ("biscuits", "makes", "make")])
        ans = math.ceil(need / per)
        return Qx(f"A machine {thing[1]} {per} {thing[0]} in one hour. A factory needs to {thing[2]} {thou(need)} {thing[0]} in one hour. How many machines are needed?", ans,
                  [(f"{need} ÷ {per}", rnd(need / per, 2)), ("Round UP to a whole machine", ans)],
                  [f"{thou(need)} ÷ {per} = {fnum(need / per, 2)}", f"You cannot have part of a machine, so round up: <strong>{ans} machines</strong>."],
                  [(math.floor(need / per), "round UP. That many machines cannot make enough.")])
    cap = random.choice([400, 500, 600, 750, 800, 1000, 1200])
    n = random.randint(20, 90)
    w = random.choice([12, 15, 18, 20, 24, 25, 30, 35])
    tot = n * w
    if tot % cap == 0:
        raise Skip
    ans = math.ceil(tot / cap)
    return Qx(f"A lift can carry a maximum load of {cap} kilograms. {name()} has {n} boxes to move. Each box weighs {w} kilograms. What is the smallest number of trips the lift must make to move all the boxes?", ans,
              [(f"Total weight: {n} × {w}", tot), (f"{tot} ÷ {cap}", rnd(tot / cap, 2)), ("Round UP to a whole trip", ans)],
              [f"Total weight = {n} × {w} = {thou(tot)} kg", f"{thou(tot)} ÷ {cap} = {fnum(tot / cap, 2)}", f"Round up: <strong>{ans} trips</strong>."],
              [(math.floor(tot / cap), "round UP. A last trip is needed for what is left."), (rnd(tot / cap, 0), "do not round to the nearest. Round UP.")])


def units():
    kind = pick(["t", "kg", "l", "ml"])
    if kind == "t":
        if random.random() < 0.5:
            t = pick([0.8, 1.2, 2.5, 3.4, 4.75, 0.35, 6])
            thing = pick(["gravel", "sand", "coal", "salt"])
            return Qx(f"A lorry delivers {fnum(t)} tonnes of {thing}. How many kilograms is that?", rnd(t * 1000, 0), [("1 tonne = 1000 kg. Multiply by 1000", rnd(t * 1000, 0))],
                      [f"{fnum(t)} × 1000 = <strong>{thou(t * 1000)} kg</strong>"], [(t / 1000, "1 tonne = 1000 kg, so multiply by 1000.")])
        kg = pick([1500, 2400, 850, 3200, 4600, 12500, 700])
        return Qx(f"A skip can hold {thou(kg)} kilograms of rubble. How many tonnes is that?", kg / 1000, [("1 tonne = 1000 kg. Divide by 1000", kg / 1000)],
                  [f"{thou(kg)} ÷ 1000 = <strong>{fnum(kg / 1000, 3)} tonnes</strong>"], [(kg * 1000, "to go from kg to tonnes, divide by 1000.")])
    if kind == "kg":
        if random.random() < 0.5:
            g = pick([2500, 750, 1250, 3600, 480, 6200])
            return Qx(f"A parcel weighs {thou(g)} grams. How many kilograms is that?", g / 1000, [("1 kg = 1000 g. Divide by 1000", g / 1000)],
                      [f"{thou(g)} ÷ 1000 = <strong>{fnum(g / 1000, 3)} kg</strong>"], [(g * 1000, "to go from g to kg, divide by 1000.")])
        kg = pick([0.35, 1.2, 2.75, 0.06, 4.5, 0.8])
        return Qx(f"A bag of flour weighs {fnum(kg)} kilograms. How many grams is that?", rnd(kg * 1000, 0), [("1 kg = 1000 g. Multiply by 1000", rnd(kg * 1000, 0))],
                  [f"{fnum(kg)} × 1000 = <strong>{thou(kg * 1000)} g</strong>"], [(kg / 1000, "to go from kg to g, multiply by 1000.")])
    if kind == "l":
        l = pick([0.25, 1.5, 2.75, 0.6, 3.2, 12.5])
        return Qx(f"A fish tank holds {fnum(l)} litres of water. How many millilitres is that?", rnd(l * 1000, 0), [("1 litre = 1000 ml. Multiply by 1000", rnd(l * 1000, 0))],
                  [f"{fnum(l)} × 1000 = <strong>{thou(l * 1000)} ml</strong>"], [(l / 1000, "to go from litres to ml, multiply by 1000.")])
    ml = pick([750, 1500, 2400, 330, 4500, 600])
    return Qx(f"A jug holds {thou(ml)} millilitres of juice. How many litres is that?", ml / 1000, [("1 litre = 1000 ml. Divide by 1000", ml / 1000)],
              [f"{thou(ml)} ÷ 1000 = <strong>{fnum(ml / 1000, 3)} litres</strong>"], [(ml * 1000, "to go from ml to litres, divide by 1000.")])


# =============================================================== Currency

CUR = [("Turkey", "Turkish lira", 3.71), ("Poland", "zloty", 5.12), ("Morocco", "dirhams", 12.26), ("the Czech Republic", "koruna", 29.4),
       ("Sweden", "kronor", 13.4), ("Thailand", "baht", 44.5), ("Mexico", "pesos", 21.6), ("the USA", "dollars", 1.27), ("Hungary", "forints", 460),
       ("Egypt", "Egyptian pounds", 38.5)]


def fx_out():
    c, cur, rate = pick(CUR)
    p = pick([80, 120, 150, 200, 250, 300, 400, 450, 500])
    ans = rnd(p * rate, 0)
    return Qx(f"{name()} is going to {c}. £1 = {fnum(rate)} {cur}. How many {cur} will they get for £{p}? Give your answer to the nearest whole number.", ans,
              [(f"Pounds to {cur}: multiply by {fnum(rate)}", rnd(p * rate, 2))],
              [f"{p} × {fnum(rate)} = {fnum(p * rate, 2)}", f"<strong>{thou(ans)} {cur}</strong> (to the nearest whole number)"],
              [(rnd(p / rate, 2), f"you are changing pounds into {cur}: multiply by the rate.")])


def fx_back():
    c, cur, rate = pick(CUR)
    amt = random.choice(range(60, 700, 10)) + random.choice([0, 0, 5, 7, 3])
    ans = rnd(amt / rate, 2)
    return Qx(f"{name()} comes back from {c} with {amt} {cur}. £1 = {fnum(rate)} {cur}. How much is that in pounds? Give your answer to the nearest penny.", ans,
              [(f"{cur} to pounds: divide by {fnum(rate)}", amt / rate)],
              [f"{amt} ÷ {fnum(rate)} = {fnum(amt / rate, 4)}", f"<strong>{money2(ans)}</strong> (to the nearest penny)"],
              [(rnd(amt * rate, 2), f"you are changing {cur} into pounds: divide by the rate.")], tol=0.005)


def _trip():
    c, cur, rate = pick(CUR)
    big = rate > 100
    start = random.choice([750, 800, 1000, 1200, 1500] if rate < 100 else [20000, 30000, 40000])
    if rate < 100:
        days = random.randint(4, 10)
        each = random.randint(50, max(60, int(start * 0.75 / days)))
    else:
        days = random.randint(4, 8)
        each = random.randint(1500, int(start * 0.7 / days))
    spent = days * each
    left = start - spent
    if left < 40:
        raise Skip
    return c, cur, rate, start, days, each, spent, left


def money_left():
    c, cur, rate, start, days, each, spent, left = _trip()
    who = name()
    return Qx(f"{who} took {thou(start)} {cur} to {c}. They spent an average of {thou(each)} {cur} on each of the {days} days of the holiday. How many {cur} did they have left?", left,
              [(f"Money spent: {days} × {each}", spent), (f"{start} − {spent}", left)],
              [f"Spent = {days} × {thou(each)} = {thou(spent)} {cur}", f"Left = {thou(start)} − {thou(spent)} = <strong>{thou(left)} {cur}</strong>"],
              [(spent, "that is the money spent. Take it away from the money they started with."), (start - each, "they spent that much on every day, not just one.")])


def multiples10():
    c, cur, rate, start, days, each, spent, left = _trip()
    step = pick([10, 10, 10, 50])
    ch = left // step * step
    if ch == left or ch <= 0:
        raise Skip
    return Qx(f"{name()} has {thou(left)} {cur} left at the end of a holiday in {c}. The bank will only change money in multiples of {step} {cur}. How many {cur} can they change?", ch,
              [(f"What is the biggest multiple of {step} that is not more than {left}?", ch)],
              [f"Multiples of {step} near {thou(left)}: {thou(ch)} and {thou(ch + step)}", f"{thou(ch + step)} is more than {thou(left)}, so they can change <strong>{thou(ch)} {cur}</strong>."],
              [(ch + step, f"you cannot change more than you have. Round DOWN to a multiple of {step}."), (left, f"the bank only changes multiples of {step}.")])


def exchange_back():
    c, cur, rate, start, days, each, spent, left = _trip()
    ch = left // 10 * 10
    if ch == left or ch <= 0:
        raise Skip
    ans = rnd(ch / rate, 2)
    who = name()
    q = Qx(f"{who} went on holiday to {c}. They took {thou(start)} {cur} to spend and spent an average of {thou(each)} {cur} on each of the {days} days of the holiday. "
              f"On coming home, they changed the {cur} they had left back into pounds sterling. The bank would only change money in multiples of 10 {cur}. "
              f"£1 = {fnum(rate)} {cur}. How much, in pounds sterling, will they get? Give your answer to the nearest penny.", ans,
              [(f"Spent: {days} × {each}", spent), (f"Left: {start} − {spent}", left), ("Changed (multiple of 10)", ch), (f"Pounds: {ch} ÷ {fnum(rate)}", ans)],
              [f"Spent = {days} × {thou(each)} = {thou(spent)} {cur}", f"Left = {thou(start)} − {thou(spent)} = {thou(left)} {cur}",
               f"Change {thou(ch)} {cur} (a multiple of 10)", f"{thou(ch)} ÷ {fnum(rate)} = {fnum(ch / rate, 4)}", f"<strong>{money2(ans)}</strong> (to the nearest penny)"],
              [(rnd(left / rate, 2), f"the bank only changes multiples of 10 {cur}. Round the {thou(left)} DOWN to {thou(ch)} first."),
               (rnd((ch + 10) / rate, 2), "you rounded UP to a multiple of 10. You cannot change more than you have."), (rnd(ch * rate, 2), "you are going back to pounds: divide by the rate.")], tol=0.005)
    q["marks"] = [M("Calculate the amount spent (1.2)", f"{thou(spent)} {cur}"), M("Calculate the amount left and rounding (1.2)", f"{thou(left)} and {thou(ch)} {cur}"),
                  M("Start to convert (1.2)", f"{thou(ch)} ÷ {fnum(rate)}"), M("Complete and rounding (1.1 £, 1.5)", f"£{fnum(ch / rate, 4)}... and {money2(ans)}", ("1.5", "1.1£"))]
    return q


# =============================================================== Time and time zones

PLACES = [("Paris", 1, (130, 190), "train"), ("Brussels", 1, (120, 170), "train"), ("Athens", 2, (200, 250), "plane"), ("Dubai", 4, (400, 440), "plane"),
          ("New York", -5, (450, 530), "plane"), ("Toronto", -5, (430, 510), "plane"), ("Orlando", -5, (560, 640), "plane"), ("Los Angeles", -8, (630, 700), "plane"),
          ("Singapore", 7, (700, 770), "plane")]


def _zone_text(city, z, home="Britain"):
    n = abs(z)
    return f"The time in {city} is {n} hour{'s' if n != 1 else ''} {'ahead of' if z > 0 else 'behind'} the time in {home}."


def _trip_times():
    city, z, (lo, hi), mode = pick(PLACES)
    dur = random.randrange(lo, hi + 1, 5)
    dep = random.randrange(6 * 60, 23 * 60, 5)
    arr_local = (dep + dur + z * 60) % 1440
    return city, z, dur, dep, arr_local, mode


def tz_length():
    city, z, dur, dep, arr, mode = _trip_times()
    home = "London"
    vehicle = "train" if mode == "train" else "plane"
    verb = "leaves" if mode == "train" else "takes off from"
    land = "arrives in" if mode == "train" else "lands in"
    arr_home = (arr - z * 60) % 1440
    naive = (arr - dep) % 1440
    text = (f"A {vehicle} {verb} {home} at {clock(dep)} local time and {land} {city} at {clock(arr)} local time. {_zone_text(city, z)} "
            f"How long does the journey take?")
    return Qx(text, hm(dur), [(f"Change the arrival time to British time: {clock(arr)} {'−' if z > 0 else '+'} {abs(z)} hour{'s' if abs(z) != 1 else ''}", clock(arr_home)),
                              (f"Time from {clock(dep)} to {clock(arr_home)}", hm(dur))],
              [f"{city} time {clock(arr)} is {clock(arr_home)} in Britain.", f"From {clock(dep)} to {clock(arr_home)}: <strong>{hm(dur)}</strong>"],
              [(hm(naive), f"the clocks are not the same. Change one time to match the other first."),
               (hm((arr + z * 60 - dep) % 1440), f"{'ahead' if z > 0 else 'behind'} means you {'take away' if z > 0 else 'add'} the hours to get British time.")], dur=True)


def tz_arrival():
    city, z, dur, dep, arr, mode = _trip_times()
    vehicle = "flight" if mode == "plane" else "train journey"
    text = (f"A {vehicle} from {pick(['Glasgow', 'Edinburgh', 'London', 'Manchester'])} to {city} leaves at {clock(dep)} (British time) and takes {hm(dur)}. "
            f"{_zone_text(city, z)} At what local time does it arrive in {city}?")
    bt = (dep + dur) % 1440
    return Qx(text, clock(arr), [(f"Arrival in British time: {clock(dep)} + {hm(dur)}", clock(bt)), (f"Add {z} hour(s) for {city} time" if z > 0 else f"Take away {abs(z)} hours for {city} time", clock(arr))],
              [f"{clock(dep)} + {hm(dur)} = {clock(bt)} British time", f"{city} is {abs(z)} hour{'s' if abs(z) != 1 else ''} {'ahead' if z > 0 else 'behind'}: {clock(bt)} {'+' if z > 0 else '−'} {abs(z)} h = <strong>{clock(arr)}</strong>"],
              [(clock(bt), "that is the arrival time in British time. Change it to local time."), (clock(bt - z * 60), f"{city} is {'ahead' if z > 0 else 'behind'}, so {'add' if z > 0 else 'take away'} the hours.")])


def journey_24():
    kind = pick(["len", "arrive", "leave"])
    dep = random.randrange(15 * 60, 23 * 60 + 40, 5)
    dur = random.randrange(150, 520, 5)
    arr = (dep + dur) % 1440
    a, b_, v = pick([("Glasgow", "Inverness", "bus"), ("Edinburgh", "Penzance", "train"), ("Aberdeen", "London", "night train"), ("Stranraer", "Birmingham", "coach")])
    if kind == "len":
        if arr >= dep:
            raise Skip
        return Qx(f"A {v} leaves {a} at {clock(dep)} and arrives in {b_} at {clock(arr)} the next day. How long does the journey take?", hm(dur),
                  [(f"Time from {clock(dep)} to midnight", hm(1440 - dep)), (f"Add the time from midnight to {clock(arr)}", hm(dur))],
                  [f"{clock(dep)} to 24:00 = {hm(1440 - dep)}", f"00:00 to {clock(arr)} = {hm(arr)}", f"Total = <strong>{hm(dur)}</strong>"],
                  [(hm((arr - dep) % 1440 + 60), "there are 60 minutes in an hour, not 100.")], dur=True)
    if kind == "arrive":
        return Qx(f"A {v} leaves {a} at {clock(dep)}. The journey takes {hm(dur)}. At what time does it arrive in {b_}? Give your answer in 24-hour time.", clock(arr),
                  [(f"Add: {clock(dep)} + {hm(dur)}", clock(arr))], [f"{clock(dep)} + {hm(dur)} = <strong>{clock(arr)}</strong>"] + (["(That is the next day.)"] if arr < dep else []))
    return Qx(f"A {v} arrives in {b_} at {clock(arr)}. The journey from {a} takes {hm(dur)}. At what time did it leave {a}?", clock(dep),
              [(f"Take away: {clock(arr)} − {hm(dur)}", clock(dep))], [f"{clock(arr)} − {hm(dur)} = <strong>{clock(dep)}</strong>"])


def film_times():
    kind = pick(["end", "len", "two"])
    start = random.randrange(13 * 60, 20 * 60 + 1, 5)
    if kind == "end":
        ads, film = random.choice([10, 15, 20, 25]), random.randrange(95, 181, 1)
        ends = start + ads + film
        return Qx(f"A cinema starts showing adverts and trailers at {clock(start)}. They last {ads} minutes. Then a film starts. The film is {hm(film)} long. At what time does the film end? Give your answer in 24-hour time.", clock(ends),
                  [(f"The film starts at {clock(start)} + {ads} minutes", clock(start + ads)), (f"Add the film: {hm(film)}", clock(ends))],
                  [f"Film starts at {clock(start)} + {ads} min = {clock(start + ads)}", f"{clock(start + ads)} + {hm(film)} = <strong>{clock(ends)}</strong>"],
                  [(clock(start + film), "do not forget the adverts at the start.")])
    if kind == "len":
        film = random.randrange(85, 185, 5)
        return Qx(f"A film starts at {clock(start)} and ends at {clock(start + film)}. How long is the film?", hm(film),
                  [(f"Time from {clock(start)} to {clock(start + film)}", hm(film))], [f"Count on from {clock(start)} to {clock(start + film)}: <strong>{hm(film)}</strong>"], [], dur=True)
    f1, f2, gap = random.randrange(90, 150, 5), random.randrange(90, 150, 5), random.choice([15, 20, 25, 30])
    ends = start + f1 + gap + f2
    return Qx(f"{name()} goes to the cinema to see two films. The first starts at {clock(start)} and is {hm(f1)} long. There is a {gap} minute break. The second film is {hm(f2)} long. "
              f"At what time does the second film end?", clock(ends),
              [(f"First film ends: {clock(start)} + {hm(f1)}", clock(start + f1)), (f"Second film starts after the {gap} minute break", clock(start + f1 + gap)), (f"Second film ends: add {hm(f2)}", clock(ends))],
              [f"First film ends at {clock(start + f1)}", f"The break ends at {clock(start + f1 + gap)}", f"{clock(start + f1 + gap)} + {hm(f2)} = <strong>{clock(ends)}</strong>"],
              [(clock(start + f1 + f2), "do not forget the break between the films.")])

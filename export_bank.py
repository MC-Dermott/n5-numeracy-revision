#!/usr/bin/env python3
"""Build site/data/bank.js for the National 5 Numeracy revision site.

    python3 export_bank.py

Questions come from the generators in n5n/ (numbers are random but seeded, so a rebuild gives the same bank).
Lessons come from n5n/lessons.py. Needs only the Python standard library.
"""
import hashlib
import html
import json
import random
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from n5n import kit
from n5n.kit import Skip
from n5n.lessons import LESSONS
from n5n.registry import TOPICS, CORE, NC_SKILLS, KIND, GROUP, CORE_OF, calc_mode
from n5n import assessments as AS

PER_LEVEL = 14
TRIES = 400
SEED = 5050


def slug(*bits):
    return re.sub(r"[^a-z0-9]+", "-", " ".join(bits).lower()).strip("-")


def inline(t):
    t = html.escape(str(t), quote=False)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)


def md(text):
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        s = lines[i].strip()
        if re.match(r"\d+\.\s", s):
            items = []
            while i < len(lines) and re.match(r"\d+\.\s", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s", "", lines[i].strip())); i += 1
            out.append("<ol>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ol>")
        elif s.startswith("- "):
            items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                items.append(lines[i].strip()[2:]); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>")
        elif s:
            out.append(f"<p>{inline(s)}</p>"); i += 1
        else:
            i += 1
    return "".join(out)


def key_of(q):
    return json.dumps([q["text"], q.get("a"), [(p["text"], p.get("a")) for p in q.get("parts", [])]], default=str)


def plain_text(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<svg[\s\S]*?</svg>", " ", h)))


def tools_for(q, topic):
    """Scaffold buttons for a NON-calculator question: the working the question needs."""
    ps = q.get("parts") or [q]
    asked = plain_text(" ".join([q["text"]] + [p.get("text", "") for p in ps]))
    working = plain_text(" ".join(x for p in ps for x in p.get("sol", []) + [s["p"] for s in p.get("steps", [])]))
    every = asked + " " + working
    ops = []
    if "×" in every:
        ops.append("multiply")
    if "÷" in every:
        ops.append("divide")
    if re.search(r"\d{2,}\s*\+\s*[£\d]|\+\s*[£]?\d{2,}", every):
        ops.append("add")
    if re.search(r"\d{2,}\s*[−-]\s*[£\d]", working) or re.search(r"[−-]\s*[£]?\d{2,}", working):
        ops.append("subtract")
    if topic == "Significant Figures" or re.search(r"significant figure|nearest|round", every, re.I):
        ops.append("round")
    if re.search(r"simplest form|simplify", asked, re.I):
        ops.append("hcf")
    if re.search(r"24-hour|\b\d{1,2}(:\d\d)? ?(am|pm)\b", asked, re.I):
        ops.append("time")
    return ops[:4]


def easy(q):
    """A question a pupil can do without a calculator: every number in it and in its answer has at most 3 significant digits."""
    ps = q.get("parts") or [q]
    def sig(tok):
        t = tok.replace(",", "").replace(" ", "")
        t = t.replace(".", "").lstrip("0").rstrip("0")
        return len(t)
    texts = " ".join([q["text"]] + [p.get("text", "") for p in ps])
    texts = re.sub(r"\b\d{1,2}:\d\d\b", " ", plain_text(texts))
    if any(sig(m) > 3 for m in re.findall(r"\d[\d,]*(?:\.\d+)?", texts)):
        return False
    for p in ps:
        a = p.get("a")
        if isinstance(a, (int, float)) and sig(f"{a:.6f}".rstrip("0").rstrip(".")) > 3:
            return False
    return True


def make_level(unit, topic, skill, fn, nc=False, seed="", count=PER_LEVEL, scaffold=False):
    random.seed(f"{SEED}-{seed}{topic}-{skill}-{'nc' if nc else ''}")
    kit.NC = nc
    seen, qs = set(), []
    try:
        for _ in range(TRIES):
            if len(qs) >= count:
                break
            try:
                q = fn()
            except Skip:
                continue
            if q is None:
                continue
            if nc and not easy(q):
                continue
            k = key_of(q)
            if k in seen:
                continue
            seen.add(k)
            q["id"] = slug(unit, topic, skill, "nc" if nc else "", seed) + "-" + hashlib.sha1(k.encode()).hexdigest()[:8]
            if scaffold or nc:
                tools = tools_for(q, topic)
                if tools:
                    q["tools"] = tools
            qs.append(q)
    finally:
        kit.NC = False
    if len(qs) < min(8, count):
        raise RuntimeError(f"{topic} / {skill}: only {len(qs)} questions")
    return qs


N5_SITE = HERE.parent / "n5-revision-site" / "site"
TOOL_HIDE = "<style>.backBtn, .appContainer h1, .appContainer .sub, .appContainer .foot{display:none!important}</style>"


def write_tools():
    """site/scaffolds.html (the scaffold page) and one small page per scaffold for the buttons under a question.
    The scaffolds are the N5 site's own (Luke's maths_scaffolds); multiply and divide are copied as the N5 site built them."""
    (HERE / "site/widgets").mkdir(parents=True, exist_ok=True)
    page = (N5_SITE / "scaffolds.html").read_text()
    page = re.sub(r"@import url\(['\"]?https?://[^)]*\);?", "", page)
    (HERE / "site/scaffolds.html").write_text(page)
    for op in ("multiply", "divide"):
        (HERE / f"site/widgets/tool-{op}.html").write_text((N5_SITE / f"widgets/tool-{op}.html").read_text())
    head, _, tail = page.rpartition("</body>")
    for op, app in (("add", "ca-app"), ("subtract", "cs-app"), ("round", "rn-app"), ("hcf", "hcf-app"), ("time", "tc-app")):
        script = f"{TOOL_HIDE}<script>window.addEventListener('load',function(){{showApp('{app}');var p=document.querySelector('#{app} .pill[data-mode=\"custom\"]');if(p)p.click();}});</script></body>"
        (HERE / f"site/widgets/tool-{op}.html").write_text(head + script + tail)


NO_NC = []
MERGES = [("Fractions", ["Fraction Skills", "Fractions"]), ("Rounding", ["Rounding", "Significant Figures"])]


def main():
    topics, total = [], 0
    for unit, name, levels in TOPICS:
        entry = {"id": slug(unit, name), "unit": unit, "name": name, "gym": unit == CORE, "exact": unit == CORE, "levels": []}
        for skill, fn in levels:
            mode = calc_mode(unit, name, skill)
            qs = make_level(unit, name, skill, fn, scaffold=mode == "nocalc")
            lv = {"name": skill, "questions": qs, "exam": False, "calc": mode}
            if KIND.get((name, skill)):
                lv["kind"] = KIND[(name, skill)]
            if GROUP.get((name, skill)):
                lv["group"] = GROUP[(name, skill)]
            entry["levels"].append(lv)
            total += len(qs)
            if mode == "either":
                try:
                    nq = make_level(unit, name, skill, fn, nc=True, count=10)
                except RuntimeError:
                    lv["calc"] = "calc"
                    NO_NC.append(f"{name} / {skill}")
                    continue
                entry["levels"].append({"name": f"{skill} (non-calculator)", "base": skill, "noncalc": True, "calc": "nocalc", "questions": nq, "exam": False,
                                        **({"kind": lv["kind"]} if "kind" in lv else {}), **({"group": lv["group"]} if "group" in lv else {})})
                total += len(nq)
        topics.append(entry)
    by_name = {t["name"]: t for t in topics}
    for tname, srcs in CORE_OF.items():
        by_name[tname]["coreFrom"] = [by_name[x]["id"] for x in srcs]
    lessons = []
    for t in topics:
        secs = LESSONS.get(t["name"])
        if not secs:
            raise RuntimeError(f"no lesson for {t['name']}")
        known = {l["name"] for l in t["levels"] if not l.get("noncalc")}
        built = []
        for title, notes, examples, warns, skills in secs:
            refs = []
            for s in skills:
                if "::" in s:          # a skill from another topic, e.g. "Currency::Multiples of 10"
                    other, sk = s.split("::")
                    ot = next(x for x in topics if x["name"] == other)
                    if sk not in {l["name"] for l in ot["levels"]}:
                        raise RuntimeError(f"{t['name']}: lesson names a missing skill {s!r}")
                    refs.append([ot["id"], sk])
                    continue
                if s not in known:
                    raise RuntimeError(f"{t['name']}: lesson names a missing skill {s!r}")
                refs.append([t["id"], s])
            built.append({"title": title, "teach": md(notes),
                          "examples": [{"intro": f"<p>{inline(q)}</p>", "lines": [f"<p>{inline(x)}</p>" for x in steps]} for q, steps in examples],
                          "warnings": [f"<p>{inline(w)}</p>" for w in warns], "refs": refs})
        covered = {s for sec in secs for s in sec[4] if "::" not in s}
        if covered != known:
            raise RuntimeError(f"{t['name']}: skills not in any lesson section: {known - covered}")
        lessons.append({"id": t["id"], "title": t["name"], "unit": "Numeracy" if t["gym"] else t["unit"], "worksheet": False, "sections": built})
    # One lesson for related topics: (title, topic names in order). The first topic's id is the lesson's id.
    for title, names in MERGES:
        ids = [by_name[n]["id"] for n in names]
        parts = [x for i in ids for x in lessons if x["id"] == i]
        lessons = [x for x in lessons if x["id"] not in ids]
        lessons.insert(next((k for k, x in enumerate(lessons) if x["unit"] == "Numeracy"), len(lessons)),
                       {"id": ids[0], "title": title, "unit": "Numeracy", "worksheet": False, "sections": [s for x in parts for s in x["sections"]]})
    fn_of = {(n, sk): f for _, n, ls in TOPICS for sk, f in ls}
    unit_of = {n: u for u, n, _ in TOPICS}
    papers, held = [], []
    for pid, title, ver, unit, items, mins, calc, note in AS.PAPERS:
        ids = []
        for k, (topic, skill) in enumerate(items):
            q = make_level(unit_of[topic], topic, skill, fn_of[(topic, skill)], seed=f"{pid}{ver}{k}", count=1)[0]
            q["id"] = f"assess-{pid}-{ver}-{k + 1}".lower()
            held.append({"name": f"{title} {ver} Q{k + 1}", "base": skill, "of": slug(unit_of[topic], topic), "noncalc": True, "questions": [q], "exam": False})
            ids.append(q["id"])
        papers.append({"id": f"{pid}-{ver}".lower(), "title": title, "version": ver, "unit": unit, "mins": mins, "calc": calc, "note": note, "ids": ids})
    topics.append({"id": "unit-assessments", "unit": "National 5 Numeracy", "name": "Unit assessments", "gym": False, "assess": True, "exact": False, "levels": held})
    total += len(held)
    write_tools()
    bank = {"course": "National 5 Numeracy", "sqa": AS.SQA, "topics": topics, "lessons": lessons, "pastPapers": {}, "assessments": papers}
    out = HERE / "site/data/bank.js"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("window.BANK = " + json.dumps(bank, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("no easy-number version possible, set to calculator only:", NO_NC)
    print(f"{len(topics)} topics, {sum(len(t['levels']) for t in topics)} skills, {total} questions, {len(lessons)} lessons -> {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()

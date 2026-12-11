# National 5 Numeracy revision site

A static website, the National 5 Numeracy sibling of `../n4-revision-site` and `../n5-revision-site`. No server, no logins. Pupils' progress is saved in their own browser.
Open `site/index.html` (or `cd site && python3 -m http.server`), or upload the contents of `site/` to any static web host.

## What is on it
Learn (plain-English lessons with worked examples and a "check you've got it" question), Practice (by topic and skill), Gap Buster
(common mistakes), Test (timed, no help, marked with what to revise), Unit assessments (three practice papers), Skill Gym (no-calculator number skills),
Scaffolds and Results. The page code (`app.js`, `check.js`, `style.css`) is the N4 site's, so it behaves the same way.

Built from the SQA National 5 Numeracy unit assessment (H225 75, Package 1A) and Luke's N5 Numeracy practice papers:
- **Money, Time and Measurement** (Outcome 1): appreciation and depreciation (multipliers, several years, significant figures), weights, volumes and loads
  (full bottle, trays, "can the van take it?", machines and trips, tonnes/kg/g), currency (money left, multiples of 10, changing back), time and time zones,
  costs from tables (family fares, holiday tables, budgets), reading scales (ruler, thermometer, dial, jar), health charts (blood pressure, BMI,
  resting heart rate, mile walk), fractions (the rest), ratio (prices, takings, three-part shares).
- **Graphs and Probability** (Outcome 2): expected number and more or less than expected, stem and leaf (reading, mean, back-to-back comparison), bar charts
  (side by side, estimating, component bar charts), pie charts (one segment from another, from the total, percentages).
- **Core Skills** (Skill Gym, no calculator): significant figures, unit conversions, 24-hour time, percentage multipliers.

18 topics, 89 skills, about 820 questions. "Justify" questions end in a Yes/No or More/Less choice so the app can mark them; the working is in the worked solution.

## Changing it
Everything is in `n5n/` (standard library Python only):
- `registry.py`: the list of topics and skills. Add a skill by writing a generator and listing it here.
- `money.py`, `tables.py`, `data.py`, `core.py`: the question generators. A generator builds text, answer, steps and worked solution from the same random numbers,
  so they cannot disagree. Raise `Skip` if the numbers do not work out. Answers that must be exact (significant figures, nearest penny) use `Qx` / `tol`.
- `kit.py`: helpers and the SVG pictures (ruler, thermometer, dial, jar, bar, grouped and component bar charts, pie chart, stem and leaf, back-to-back stem and leaf).
- `lessons.py`: the lessons. Every skill must be in a lesson section (the export stops if one is missing). Worked examples are full exam-style questions
  (a short context, then "Calculate..." or "Work out...", with units).
- `assessments.py`: the practice papers. `site/gaps.js`: Gap Buster areas.

    python3 export_bank.py      # rebuilds site/data/bank.js (seeded, so the same questions every time)
    node tests/test_site.js     # every answer marks itself right, exact answers reject near misses, options hold the answer, lessons match skills
    python3 stress.py           # runs every generator 200 times looking for errors

Question wording rules: SQA-type generic contexts, "they" not "he/she".
Money, time and decimal answers are checked by `check.js` (it accepts £, units and `07:30` / `0730`).

## Unit assessments (made up) and SQA marking
`n5n/assessments.py` lists three papers (A, B, C), each 11 questions in the SQA pattern. B and C change some questions but keep the same mark structure.
The marking follows the SQA H225 75 marking instructions (`UASN5NumeracyPackage1AUnitByUnit.pdf`):
- Every generator used in a paper returns `marks`: one entry per mark, with the generic wording, an illustrative answer built from the question's own numbers,
  the assessment standards it counts towards (`1.1£`, `1.1T`, `1.1M`, `1.2`, `1.3`, `1.4C`, `1.4M`, `1.5`, `2.1`, `2.2`, `2.3`), and `needs` (the answer parts that must be right for the app to tick it).
- Outcome 1 = 29 marks + 3 notation marks (money, time and measurement count once each) = 32, threshold 20. Outcome 2 = 9 marks, threshold 6.
  `tests/test_site.js` checks that every paper adds up to 29 and 9 and has all the standards and three graph types.
- After "Finish and mark" the app ticks the marks whose answers are right. The pupil or teacher ticks any others from the written working (method and follow-through marks).
  The result page shows both outcomes against the thresholds, each assessment standard against its requirement (1.2 at least half, 2.1 at least 3 of 5 from three graph types, 2.2 two-thirds ...),
  and marks per question. An outcome is met by the threshold or by meeting all its standards.
About 60 minutes, calculator allowed.

## Scaffolds
The **Scaffolds** page is the N5 site's own (`scaffolds.html`, copied by `export_bank.py` from `../n5-revision-site`). Skill Gym questions get scaffold buttons
(multiply = lattice, divide = bus stop, rounding number line) chosen by `tools_for()` in `export_bank.py`.

## Not on this site
Simulations and labs, "never miss" exam-frequency lists, past paper links and the live class tools (`site/stubs.js` gives the shared page code empty defaults).

## Publishing
Not published anywhere yet. To put it on GitHub Pages, make a repo, set `origin`, then `./deploy.sh`.

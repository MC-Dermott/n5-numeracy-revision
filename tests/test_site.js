/* Checks every question in site/data/bank.js: answers mark themselves right, wrong-answer notes never match the right answer,
   multiple-choice lists hold the answer, no stray 'undefined' / 'NaN' / 'e+' in the text, every lesson skill exists.
   Run: node tests/test_site.js */
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..", "site");
global.window = {};
eval(fs.readFileSync(path.join(root, "data/bank.js"), "utf8").replace("window.BANK", "global.BANK"));
const CHECK = require(path.join(root, "check.js"));
const bad = [];
let n = 0, parts = 0;
const parts_of = q => q.parts || [q];
const strip = h => h.replace(/<svg[\s\S]*?<\/svg>/g, " ").replace(/<[^>]+>/g, " ");
for (const t of BANK.topics) for (const l of t.levels) {
  const ids = new Set();
  for (const q of l.questions) {
    n++;
    const where = `${t.name} / ${l.name} / ${q.id}`;
    if (ids.has(q.id)) bad.push(`${where}: duplicate id`);
    ids.add(q.id);
    const text = strip([q.text, ...parts_of(q).map(p => p.text || ""), ...parts_of(q).flatMap(p => (p.sol || []).concat((p.steps || []).map(s => s.p)))].join(" "));
    if (/undefined|NaN|None|\be\+\d|\{|\}|\[object/.test(text)) bad.push(`${where}: stray text: ${(text.match(/.{20}(undefined|NaN|None|e\+\d|\{|\}|\[object).{20}/) || [""])[0]}`);
    for (const p of parts_of(q)) {
      parts++;
      if (p.a === undefined || p.a === "") { bad.push(`${where}: no answer`); continue; }
      const opts = { exact: t.exact };
      if (!CHECK.mark(String(p.a), p, opts).ok) bad.push(`${where}: its own answer "${p.a}" is marked wrong`);
      if (typeof p.a === "number" && typeof p.tol === "number" && p.tol === 0 && Math.abs(p.a) >= 1 && CHECK.mark(String(p.a + (Math.abs(p.a) < 100 ? 0.5 : p.a * 0.004 + 1)), p, opts).ok) bad.push(`${where}: a close answer is accepted for an exact question`);
      if (p.opts) {
        if (!p.opts.includes(String(p.a))) bad.push(`${where}: options lack the answer`);
        if (new Set(p.opts).size !== p.opts.length) bad.push(`${where}: repeated option`);
      }
      if (!(p.sol || []).length) bad.push(`${where}: no worked solution`);
      const mo = typeof p.tol === "number" ? Object.assign({}, opts, {tol: p.tol}) : opts;
      for (const w of p.wrong || []) if (CHECK.isCorrect(String(w.v), p.a, mo) && typeof p.a === "number") bad.push(`${where}: wrong answer ${w.v} counts as right`);
      for (const s of p.steps || []) if (s.a === undefined || s.a === "") bad.push(`${where}: step without answer`);
      if (typeof p.a === "number" && !Number.isFinite(p.a)) bad.push(`${where}: answer not finite`);
      if (typeof p.a === "number" && p.a < 0 && !/temperature|°C/i.test(text)) bad.push(`${where}: negative answer ${p.a}`);
    }
  }
}
for (const lesson of BANK.lessons) for (const s of lesson.sections) for (const [tid, skill] of s.refs) {
  const t = BANK.topics.find(x => x.id === tid);
  if (!t || !t.levels.find(l => l.name === skill)) bad.push(`lesson ${lesson.title}: missing skill ${tid}/${skill}`);
}
for (const p of BANK.assessments) {
  const ids = new Set(BANK.topics.flatMap(t => t.levels.flatMap(l => l.questions.map(q => q.id))));
  for (const id of p.ids) if (!ids.has(id)) bad.push(`paper ${p.id}: missing question ${id}`);
  const kinds = p.ids.map(id => { const l = BANK.topics.flatMap(t => t.levels).find(l => l.questions.some(q => q.id === id)); return l.of + "|" + l.base; });
  if (new Set(kinds).size !== kinds.length) bad.push(`paper ${p.id}: repeats a question type`);
  if (p.ids.length !== 11) bad.push(`paper ${p.id}: ${p.ids.length} questions, expected 11`);
  const all = BANK.topics.flatMap(t => t.levels.flatMap(l => l.questions));
  const ms = [];
  for (const id of p.ids) {
    const q = all.find(x => x.id === id), n = (q.parts || [q]).length;
    if (!q.marks || !q.marks.length) { bad.push(`paper ${p.id}: ${id} has no marking scheme`); continue; }
    for (const m of q.marks) {
      ms.push(m);
      if (!m.needs.length || m.needs.some(j => j < 0 || j >= n)) bad.push(`paper ${p.id}: ${id} has a mark that needs a missing part`);
      if (!m.g || !m.i || !m.t.length) bad.push(`paper ${p.id}: ${id} has an incomplete mark`);
    }
  }
  const o1 = ms.filter(m => m.o === 1).length, o2 = ms.filter(m => m.o === 2).length;
  const notes = new Set(ms.flatMap(m => m.t).filter(t => /^1\.1/.test(t)));
  if (o1 !== 29 || o2 !== 9) bad.push(`paper ${p.id}: ${o1} marks in Outcome 1 and ${o2} in Outcome 2 (SQA: 29 and 9)`);
  if (notes.size !== 3) bad.push(`paper ${p.id}: needs notation marks for money, time and measurement`);
  for (const t of ["1.2", "1.3", "1.4C", "1.4M", "1.5", "2.1", "2.2", "2.3"]) if (!ms.some(m => m.t.includes(t))) bad.push(`paper ${p.id}: no ${t} mark`);
  if (new Set(ms.filter(m => m.f).map(m => m.f)).size < 3) bad.push(`paper ${p.id}: 2.1 needs three graphical forms`);
}
const gymq = BANK.topics.filter(t => t.gym).flatMap(t => t.levels.flatMap(l => l.questions));
console.log(`${gymq.filter(q => q.tools).length} Skill Gym questions carry scaffold buttons, ${BANK.assessments.length} practice papers`);
for (const t of BANK.topics) if (t.levels.length === 0) bad.push(`topic ${t.name} has no skills`);
console.log(`${BANK.topics.length} topics, ${n} questions, ${parts} answers checked`);
if (bad.length) { console.log(bad.slice(0, 40).join("\n")); console.log(`${bad.length} problems`); process.exit(1); }
console.log("all good");

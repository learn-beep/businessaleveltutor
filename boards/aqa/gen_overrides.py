"""One-off generator for the AQA override pages: takes the Edexcel page in src/, applies the generic replacements, then the AQA edits below.
Run again only if the Edexcel versions change a lot; the files in overrides/src/ are what the build uses and can be edited by hand."""
import json, pathlib, re
B = pathlib.Path(__file__).parent; R = B.parents[1]
rep = json.loads((B / 'replace.json').read_text())['all']
def base(rel):
    s = (R / 'src' / rel).read_text()
    for a, b in rep: s = s.replace(a, b)
    return s
def out(rel, s):
    p = B / 'overrides' / 'src' / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s); print('wrote', rel)
def sub(s, pairs):
    for a, b in pairs:
        if a not in s: print('  MISSING:', a[:110]); continue
        s = s.replace(a, b)
    return s
SECTIONS = "[['3.1', 'What is business?'], ['3.2', 'Managers, leadership and decision making'], ['3.3', 'Decision making to improve marketing performance'], ['3.4', 'Decision making to improve operational performance'], ['3.5', 'Decision making to improve financial performance'], ['3.6', 'Decision making to improve human resource performance'], ['3.7', 'Analysing the strategic position of a business (A level only)'], ['3.8', 'Choosing strategic direction (A level only)'], ['3.9', 'Strategic methods: how to pursue strategies (A level only)'], ['3.10', 'Managing strategic change (A level only)']]"
BADGE = "((c) => { const n = Number(c.split('.')[1]); return n <= 2 ? 1 : n <= 6 ? 2 : n === 7 ? 3 : 4; })"

# ---- player.js
s = base('scripts/player.js')
s = sub(s, [("const LEVELS = { 20: [[1, 3], [2, 7], [3, 12], [4, 18]], 12: [[1, 2], [2, 4], [3, 7], [4, 11]], 10: [[1, 2], [2, 4], [3, 6], [4, 9]], 8: [[1, 2], [2, 4], [3, 7]] };",
             "const LEVELS = { 25: [[1, 3], [2, 8], [3, 13], [4, 18], [5, 23]], 24: [[1, 3], [2, 8], [3, 13], [4, 18], [5, 22]], 20: [[1, 2], [2, 6], [3, 10], [4, 14], [5, 18]], 16: [[1, 2], [2, 6], [3, 10], [4, 14]], 12: [[1, 2], [2, 6], [3, 10]], 9: [[1, 2], [2, 5], [3, 8]] };")])
s = re.sub(r"// AQA Business levels \(.*?\n", "// AQA Business levels of response: 9 marks three levels (1-3, 4-6, 7-9); 12 marks three (1-4, 5-8, 9-12); 16 marks four (1-4 ... 13-16); 20 marks five (1-4 ... 17-20); 24 and 25 marks five (1-5 ... 21-25). The mark recorded is about the middle of the level.\n", s)
s = s.replace("Extracts for question", "Case material for question")
out('scripts/player.js', s)

# ---- home
s = base('pages/index.astro')
s = sub(s, [("AQA A-level Business: past-paper questions by topic, mark schemes and tutors", "AQA A-level Business (7132): past-paper questions by topic, mark schemes and tutors"),
 ("from {allPapers.length} AQA Business papers from June 2016 to {latest}, sorted by topic, with the extracts, the mark scheme and the examiner's comment one tap away.", "from {allPapers.length} AQA Business papers from June 2017 to {latest} (and the specimens), sorted by topic, with the case material, the mark scheme and the examiners' comment one tap away."),
 ("AQA A-level 7132 and AS 7131. Themes 1 and 2 are the AS content; Themes 3 and 4 are A-level only. Paper 1 is Themes 1 and 4, Paper 2 is Themes 2 and 3, Paper 3 covers all four. The June 2026 papers will be added when AQA publishes them.",
  "AQA A-level 7132 and AS 7131. Sections 3.1 to 3.6 of the specification were also the AS content; 3.7 to 3.10 are A level only. Any topic can come up on any of the three A-level papers. <strong>June 2027 is the last series of this specification</strong>: students starting Year 12 in September 2026 are on AQA's new specification, which this section does not cover yet. The June 2026 papers will be added when AQA publishes them, expected in summer 2027."),
 ("""<p class="board-note">Studying AQA (7132)? <a href={'/a' + 'qa/'}>Go to the AQA section</a>: every AQA paper since 2017, sorted by AQA's own topics, with mark schemes and examiners' comments.</p>""", """<p class="board-note">Studying Pearson Edexcel (9BS0)? <a href="/" data-board-home>Go to the Edexcel section</a>.</p>"""),
 ('<a href="/essays/"><Icon name="pen" />20-markers</a>', '<a href="/essays/"><Icon name="pen" />Essays</a>'),
 ('placeholder="e.g. break-even, motivation, Ansoff"', 'placeholder="e.g. cash flow, motivation, Ansoff"'),
 ("<span class={`badge badge-${t.paper.replace('Theme ', '')}`}>{t.paper.replace('Theme ', 'T')}</span>", "<span class={`badge badge-${badge(t.code)}`}>{t.code}</span>"),
 ("All {allTopics.length} topics by theme", "All {allTopics.length} topics by specification section"),
 ("<h2>Everything on the site</h2>", "<h2>Everything in the AQA section</h2>"),
 ("<span>Every 7132 and 7131 paper since 2017 with a question-by-question table, including the series AQA no longer hosts</span>", "<span>Every 7132 and 7131 paper since 2017, and the specimens, with a question-by-question table</span>"),
 ("<span>Real questions one at a time, self-marked against the mark scheme by marks or by level</span>", "<span>Real questions one at a time; instant marking on multiple choice, self-marking by marks or level on the rest</span>"),
 ('<strong>20-mark questions</strong><span>Every 20-mark "evaluate" question ever set, by topic, and a timed tool</span>', "<strong>Essays</strong><span>Every 25-mark Paper 1 essay ever set, by topic, and a timed essay tool</span>"),
 ("<span>Break-even charts, decision trees, critical path networks and supply and demand: every question that asks for one</span>", "<span>Break-even charts, decision trees and network analysis: what the mark schemes look for</span>"),
 ("<span>Every calculation question, sorted by the nine skills in the specification</span>", "<span>Every calculation question, sorted by AQA's nine quantitative skills</span>"),
 ("<span>A paper-shaped timed mock from real questions: whole questions with their extracts</span>", "<span>A timed mock in the shape of Paper 1, 2 or 3 from real questions</span>"),
 ("<span>All 80 statements of the specification, tickable, linked to their questions</span>", "<span>All 42 subsections of the AQA specification, tickable, linked to their questions</span>"),
 ("Marks by theme since 2017", "Marks by specification section since 2017")])
s = s.replace("const top = [...allTopics]", f"const badge = {BADGE};\nconst top = [...allTopics]")
out('pages/index.astro', s)

# ---- questions index
s = base('pages/questions/index.astro')
a = s.index("const groups = ["); b = s.index("---", a)
s = s[:a] + f"const groups = {SECTIONS}.map(([c, t]) => [`${{c}} ${{t}}`, c]);\nconst badge = {BADGE};\n" + s[b:]
s = sub(s, [("sorted into 60 topics across the four themes, each with mark schemes, examiner comments and every 20-mark question set.", "sorted into the 42 subsections of the specification, each with mark schemes, examiners' comments and every 25-mark essay set."),
 ("sorted into the topics of the four themes. Each topic page shows every question with its extracts, mark scheme and the examiner's comment, every 20-mark question set, and filters by paper, year and question type. Paper 3 questions, which are set on a pre-released context, appear under whichever theme they assess.",
  "and the specimen papers, sorted into the 42 subsections of AQA's specification. Each topic page shows every question with its case material, mark scheme and the examiners' comment, every 25-mark essay set, and filters by paper, year and question type. Sections 3.1 to 3.6 were also the AS content; 3.7 to 3.10 are A level only."),
 ("<span class={`badge badge-${t.paper.replace('Theme ', '')}`}>{t.paper.replace('Theme ', 'T')}</span>", "<span class={`badge badge-${badge(t.code)}`}>{t.code}</span>"),
 ('<a href="/questions/type/definitions/">definitions</a>, <a href="/questions/type/calculations/">calculations</a>, <a href="/questions/type/diagrams/">diagrams</a>, <a href="/questions/type/short-answer/">short explain questions</a>, <a href="/questions/type/extended-response/">8-, 10- and 12-mark "assess" questions</a>, <a href="/questions/type/essays/">20-mark "evaluate" questions</a>.',
  '<a href="/questions/type/multiple-choice/">multiple choice</a>, <a href="/questions/type/calculations/">calculations</a>, <a href="/questions/type/short-answer/">short answers</a>, <a href="/questions/type/extended-response/">9- to 24-mark levels-marked questions</a>, <a href="/questions/type/essays/">25-mark essays</a>.')])
out('pages/questions/index.astro', s)

# ---- type pages
s = base('pages/questions/type/[type].astro')
a = s.index("  const T = ["); b = s.index("  return T.map(")
s = s[:a] + '''  const T = [
    ['multiple-choice', 'Multiple choice', 'Multiple-choice questions', 'Every multiple-choice item from Section A of Paper 1 (fifteen a paper) and AS Paper 1 (ten a paper), with the answer behind the button. Where the examiners\\' report names an item as easy or demanding, the difficulty is shown.'],
    ['calculations', 'Calculation', 'Calculation questions', 'Every calculation: break-even and contribution, margins and ratios, elasticities, variances, labour turnover, capacity utilisation, decision trees, investment appraisal. Show the formula and the working: a correct method with an arithmetic slip still earns most of the marks.'],
    ['short-answer', 'Short answer', 'Short-answer questions (2 to 6 marks)', 'The "explain" and short "analyse" questions in Section B of Paper 1 and at the start of the AS and Paper 2 questions. A point, its development and a link to the business in the question.'],
    ['extended-response', 'Extended response', 'Levels-marked questions (9 to 24 marks)', 'The 9-mark "analyse" questions and the 12-, 16-, 20- and 24-mark evaluative questions from Papers 2 and 3 and the AS papers, each with the levels grid in its mark scheme. Analysis in context gets you into the middle levels; a supported judgement that answers the question set gets you to the top.'],
    ['essays', 'Essay', '25-mark essays', 'Every essay from Sections C and D of Paper 1. Each section offers two titles and students answer one from each, so both of each pair are here.'],
  ];
''' + s[b:]
s = s.replace("with mark schemes and examiner comments.", "with mark schemes and examiners' comments.")
out('pages/questions/type/[type].astro', s)

# ---- practice
s = base('pages/practice/index.astro')
a = s.index("const groups = ["); b = s.index("---", a)
s = s[:a] + f"const groups = {SECTIONS}.map(([c]) => [c, c]);\n" + s[b:]
s = sub(s, [("practice: definitions, calculations and levels-marked questions with self-marking", "practice: multiple-choice drill, calculations and levels-marked questions with self-marking"),
 ("self-marked against the mark scheme: marks for the short questions, a level for the 8- to 20-mark ones.", "with instant marking for multiple choice and self-marking against the mark scheme for the rest."),
 ("Answer on paper", "Multiple-choice items are marked instantly; for everything else, answer on paper"),
 ('<div class="chips"><button class="chip" type="button" data-all="Theme 1">All Theme 1</button><button class="chip" type="button" data-all="Theme 2">All Theme 2</button><button class="chip" type="button" data-all="Theme 3">All Theme 3</button><button class="chip" type="button" data-all="Theme 4">All Theme 4</button><button class="chip" type="button" data-all="">Clear</button></div>',
  '<div class="chips"><button class="chip" type="button" data-all="">Clear</button></div>'),
 ('<button class="chip" type="button" data-v="Definition">Definitions</button>', '<button class="chip" type="button" data-v="Multiple choice">Multiple choice (instant marking)</button>'),
 ('<button class="chip" type="button" data-v="Diagram">Charts and diagrams</button>', ''),
 ("Explain questions (4 marks)", "Short answers (2–6 marks)"), ("8–12 mark assess questions", "9–24 mark levels-marked questions"), ("20-mark evaluate questions", "25-mark essays"),
 ("Open the mark scheme and tap the marks or level you earned", "Tap an answer, or open the mark scheme and tap the marks or level you earned")])
out('pages/practice/index.astro', s)

# ---- specification
s = base('pages/specification/index.astro')
a = s.index("const papers = ["); b = s.index("---", a)
s = s[:a] + f"const papers = {SECTIONS}.map(([c, t]) => [c, `${{c}} ${{t}}`]);\n" + s[b:]
s = sub(s, [("all 80 statements", "all 42 subsections"), ("All 80 content statements of the AQA A-level Business specification (7132) as a tickable checklist, with the AS content (Themes 1 and 2) marked", "All 42 subsections of the AQA A-level Business specification (7132) as a tickable checklist, with the content that was also in the AS (3.1 to 3.6) marked"),
 ("Every content statement in the AQA Business specification (7132, Issue 1), with the sub-points as AQA lists them.", "Every subsection of the AQA Business specification (7132, version 2.0), with the content rows as AQA lists them."),
 ("Themes 1 and 2 are the whole of the AS (7131) and are examined again at A level: Paper 1 is Themes 1 and 4, Paper 2 is Themes 2 and 3, and Paper 3 can draw on any of the four.", "Sections 3.1 to 3.6 were the whole of the AS (7131, last sat June 2025); 3.7 to 3.10 are A level only. All three A-level papers can draw on any section. June 2027 is the last series of this specification."),
 ("sections.filter((s) => s.theme === n)", "sections.filter((s) => s.code === n)")])
s = s.replace('<h3>{s.code} {s.title} <span class="muted small-text">{s.area}</span>', '<h3 class="small-text"><span class="muted">{s.area}</span>')
out('pages/specification/index.astro', s)

# ---- past papers index
s = base('pages/past-papers/index.astro')
s = sub(s, [("p.paperNo === n);", "p.paperNo === String(n));\nconst aSeries = seriesList.filter((s) => [1, 2, 3].some((n) => cell(s, '7132', n)));\nconst asSeries = seriesList.filter((s) => [1, 2].some((n) => cell(s, '7131', n)));"),
 ("Every 7132 series since June 2017 and every 7131 series since June 2017, all from AQA's own downloads.", "Every 7132 and 7131 series AQA has released since June 2017, and the specimen papers."),
 ("lists every question with its topic, marks, assessment objectives and type, shows the questions with their mark schemes and examiner's comments.", "lists every question with its topic, marks and type, and shows the questions with their case material, mark schemes and examiners' comments."),
 ("<th>Paper 1</th><th>Paper 2</th><th>Paper 3</th></tr></thead>\n    <tbody>{seriesList.map(", "<th>Paper 1 (multiple choice, short answers, essays)</th><th>Paper 2 (three data-response questions)</th><th>Paper 3 (one case study)</th></tr></thead>\n    <tbody>{aSeries.map("),
 ("<th>Paper 1</th><th>Paper 2</th></tr></thead>\n    <tbody>{seriesList.map(", "<th>Paper 1</th><th>Paper 2</th></tr></thead>\n    <tbody>{asSeries.map(")])
a = s.index('  <p class="muted">The '); b = s.index("</Base>")
s = s[:a] + '  <p class="muted">The November 2020 and November 2021 papers are the papers printed for the cancelled summer 2020 and 2021 exams (there was no AS series in November 2021). The AS (7131) was last examined in June 2025. June 2027 is the last series of the 7132 A level; the June 2026 papers will be added when AQA releases them, expected in summer 2027.</p>\n' + s[b:]
out('pages/past-papers/index.astro', s)

# ---- exam dates (no AS series now)
s = base('pages/exam-dates/index.astro')
s = sub(s, [("  <h2>AS (7131)</h2>\n", "  <h2>AS</h2>\n"), ("with countdown`}", "and the last 7132 series, with countdown`}")])
s = s.replace("<h1>Exam dates: {exams.series}</h1>", "<h1>Exam dates: {exams.series}</h1>\n  <p><strong>June 2027 is the final sitting of AQA A-level Business 7132.</strong> AQA's new specification is first examined at A level in 2028.</p>")
out('pages/exam-dates/index.astro', s)

# ---- grade boundaries: out of 300, no weighting, no AS table
s = base('pages/grade-boundaries/index.astro')
a = s.index("  <p>Each paper is marked out of 100"); b = s.index("  <h2>Grade calculator</h2>")
s = s[:a] + "  <p>Each of the three papers is marked out of 100 and the marks are simply added, so the overall boundaries are out of 300. Boundaries move every year with the difficulty of the papers, so use the last few series as a range, not a target.</p>\n" + s[b:]
a = s.index("  <h2>A level (7132), out of 335 (weighted)</h2>"); b = s.index("  <script define:vars")
s = s[:a] + """  <h2>A level (7132), out of 300</h2>
  <div class="table-wrap"><table><thead><tr><th>Series</th>{grades.map((g) => <th>{g}</th>)}</tr></thead>
    <tbody>{b.alevel.map((r) => <tr><td>{r.series}</td>{grades.map((g) => <td>{r[g]}</td>)}</tr>)}</tbody></table></div>
  <p class="muted">{b.source}</p>
""" + s[b:]
s = sub(s, [("grade boundaries 2022–2026 and grade calculator", "grade boundaries 2022–2026 and grade calculator"),
 ("with a calculator that turns your three paper marks into AQA's weighted total, a grade and the marks you need for the next one.", "with a calculator that turns your three paper marks into a total, a grade and the marks you need for the next one."),
 ("const raw = marks.reduce((a, c) => a + c, 0); const total = Math.round(marks[0] * 1.1725 + marks[1] * 1.1725 + marks[2] * 1.005);", "const raw = marks.reduce((a, c) => a + c, 0); const total = raw;"),
 ("out.textContent = `${raw}/300 raw, ${total}/335 weighted — grade A* on ${row.series} boundaries`;", "out.textContent = `${total}/300 — grade A* on ${row.series} boundaries`;"),
 ("out.textContent = `${raw}/300 raw, ${total}/335 weighted — grade ${grade} on ${row.series} boundaries`;", "out.textContent = `${total}/300 — grade ${grade} on ${row.series} boundaries`;"),
 ("next.textContent = `${need} more weighted mark${need === 1 ? '' : 's'} (about ${Math.ceil(need / 1.1725)} raw marks on Paper 1 or 2) for a ${nextGrade}.`;", "next.textContent = `${need} more mark${need === 1 ? '' : 's'} for a ${nextGrade}.`;")])
out('pages/grade-boundaries/index.astro', s)

# ---- essays: the 25-mark Paper 1 essays
s = base('pages/essays/index.astro')
s = sub(s, [("const nA = essays.filter((q) => q.level !== 'AS').length, nAS = essays.length - nA;", "const nA = essays.length;"),
 ('<Base title="Every AQA A-level Business 20-mark question ever set, by topic, with a timed tool" description="All 20-mark evaluate questions set on AQA A-level and AS Business since 2017, grouped by topic, with when each was last set and a timed tool that reveals the extracts, mark scheme and levels grid." context="essays" leadLine="Want a teacher\'s eye on your 20-mark answers? Message us.">',
  '<Base title="Every AQA A-level Business 25-mark essay ever set, by topic, with a timed essay tool" description="All 25-mark essay titles set in Sections C and D of AQA A-level Business Paper 1 since 2017, grouped by topic, with when each was last set and a timed-essay tool that reveals the mark scheme and levels grid." context="essays" leadLine="Want a teacher\'s eye on your essays? Message us.">'),
 ("<h1>Every 20-mark question, and a timed practice tool</h1>", "<h1>Every essay title, and a timed practice tool</h1>"),
 ("<p>{nA} A-level and {nAS} AS twenty-mark questions, grouped by topic with the series each appeared in. Pick one to write under timed conditions (24 minutes, the A-level pace of 1.2 minutes a mark), then open the mark scheme with its levels grid and indicative content and award yourself a level.</p>",
  "<p>{nA} twenty-five-mark essays from Paper 1, grouped by topic with the series each appeared in. Pick one to write under timed conditions (30 minutes, the exam's pace of 1.2 minutes a mark), then open the mark scheme with its levels grid and indicative content and award yourself a level.</p>"),
 ('<p class="muted">Every question is compulsory: the 20-marker is the last part of each A-level question (two per paper) and Question 3 of each AS paper. Most ask you to evaluate two options, or a decision, and reach a justified recommendation; all are answered from the extracts, which fold out above the question.</p>',
  '<p class="muted">Sections C and D of Paper 1 each offer two essay titles and you answer one from each section, so every paper has four titles and both of each pair are listed. Essays have no case material: you bring the business examples. For the 16-, 20- and 24-mark questions set on case material in Papers 2 and 3, see <a href="/questions/type/extended-response/">levels-marked questions</a>.</p>'),
 ("<h2>Timed 20-marker</h2>", "<h2>Timed essay</h2>"),
 ('<div class="chips" data-group="marks"><button class="chip" type="button" data-v="" aria-pressed="true">Either</button><button class="chip" type="button" data-v="A level">A level</button><button class="chip" type="button" data-v="AS">AS</button></div>', ''),
 ("Give me a question", "Give me a title"),
 ('{[1, 2, 3, 4].map((l) =>', '{[1, 2, 3, 4, 5].map((l) =>'),
 ("AQA marks 20-mark answers on one four-level grid: Level 1 is 1–4 marks, Level 2 is 5–8, Level 3 is 9–14 and Level 4 is 15–20. Level 3 needs accurate knowledge, use of the business context throughout and developed chains of reasoning; Level 4 adds a full awareness of competing arguments and an effective conclusion that proposes a solution or recommendation.",
  "AQA marks the essays on a five-level grid: Level 1 is 1–5 marks, Level 2 is 6–10, Level 3 is 11–15, Level 4 is 16–20 and Level 5 is 21–25. The top level needs precise, well-selected knowledge, well-developed analysis that is balanced and applied to business contexts, and a judgement built on that analysis which stays focused on the question as a whole."),
 ("<h2>All 20-mark questions by topic</h2>", "<h2>All essay titles by topic</h2>"), ("<th>Question</th>", "<th>Title</th>"),
 ("secs = 24 * 60;", "secs = 30 * 60;"), ("const table = [0, 3, 7, 12, 18];", "const table = [0, 3, 8, 13, 18, 23];"),
 ('<span class="timer" id="timer">24:00</span>', '<span class="timer" id="timer">30:00</span>'), ("secs = 1440,", "secs = 1800,")])
out('pages/essays/index.astro', s)

# ---- charts and diagrams
s = base('pages/diagrams/index.astro')
a = s.index("const families = ["); b = s.index("];\n---", a)
s = s[:a] + '''const families = [
  ['Break-even chart', 'financial-performance', 'Output on the horizontal axis, costs and revenue on the vertical. Fixed costs are a horizontal line, total costs start at fixed costs, total revenue starts at the origin. Break-even is where total revenue crosses total costs; the margin of safety is the gap between that and actual output. Be ready to show the effect of a change in price, output or cost.'],
  ['Decision tree', 'management-decision-making', 'A square for each decision, a circle for each chance node, probabilities on the branches (adding to 1 at each node) and pay-offs at the ends. Expected value = the sum of each pay-off × its probability; net gain = expected value − the cost of the option. Show the working at each node.'],
  ['Network (critical path) analysis', 'strategic-implementation', 'Nodes numbered left to right with the earliest start time (forward pass, take the largest) and latest finish time (backward pass, take the smallest). The critical path is the route where the two are equal; total float = LFT − duration − EST.'],
  ['Product life cycle and Boston Matrix', 'marketing-mix', 'Sales against time through development, introduction, growth, maturity and decline, with extension strategies; market share against market growth for stars, cash cows, question marks and dogs. Usually used in analysis, not drawn for marks.'],
  ['Inventory control chart', 'inventory-and-supply-chains', 'Inventory level against time: maximum level, re-order level, lead time, buffer inventory and re-order quantity. Be ready to read each off the chart.'],
  ['Market mapping', 'segmentation-targeting-positioning', 'Two axes that matter to customers (for example price and quality), with each competitor plotted, to show how a business is positioned or where a gap lies.'],
  ["Ansoff's matrix and Porter's strategies", 'strategic-direction', 'Existing and new products against existing and new markets (market penetration, product development, market development, diversification), with risk rising as you move away from what the business knows.'],
]''' + s[b+1:]
s = sub(s, [("{qs.length} past-paper questions that ask you to construct, draw or complete a chart or diagram, by topic, each with the mark scheme's version behind the button. They are 4-mark questions marked point by point: correct plotting, labels and the answer read from the diagram each earn a mark, so a slip in one place does not lose everything if the working is shown.",
  "AQA rarely asks you to draw: only {qs.length} past-paper questions have asked for a chart to be drawn or completed. But the papers constantly give you a break-even chart, a decision tree or a network to read, complete or calculate from, so you need to know how each is built.")])
s = s.replace("decision trees, critical path networks, supply and demand, stock control.", "decision trees, network analysis, inventory control charts.").replace("break-even, decision trees, critical path, supply and demand", "break-even, decision trees, network analysis")
out('pages/diagrams/index.astro', s)

# ---- quantitative skills
s = base('pages/quantitative-skills/index.astro')
s = sub(s, [("At least 10% of the A-level marks test the nine quantitative skills in the specification.", "At least 10% of the marks test the nine quantitative skills listed in the specification."),
 ("Explanations written by the site from the specification's Appendix 3 and the mark schemes", "Explanations written by the site from the specification's list of quantitative skills and the mark schemes"),
 ("still earns most of the 4 marks", "still earns most of the marks"),
 ("mostly the 10-, 12- and 20-mark questions; find them on the <a href=\"/questions/type/extended-response/\">assess questions</a> and <a href=\"/essays/\">20-mark questions</a> pages", "mostly the 9- to 24-mark questions on case material; find them on the <a href=\"/questions/type/extended-response/\">levels-marked questions</a> page"),
 ("Constructing and reading charts: break-even charts, decision trees, critical path networks, supply and demand diagrams, moving-average plots.", "Constructing and reading charts: break-even charts, decision trees, network diagrams, inventory control charts and the graphs in the case material."),
 ("gross and operating profit margins, the current ratio and acid test, gearing, return on capital employed, labour productivity, labour turnover and absenteeism.", "gross, operating and profit for the year margins, the current ratio, gearing, return on capital employed, payables and receivables days, inventory turnover, labour productivity, labour turnover and unit costs."),
 ("Investment appraisal: payback (years and months), average rate of return (average annual profit ÷ initial cost × 100) and net present value using the discount factors given.", "Investment appraisal: payback (years and months), average rate of return (average annual return ÷ initial cost × 100) and net present value using the discount factors given.")])
out('pages/quantitative-skills/index.astro', s)

# ---- mock builder (A level only: the AS was last sat in June 2025)
s = base('pages/mock/index.astro')
a = s.index('<Base'); b = s.index("    function renderPicked(picked)")
s = s[:a] + '''<Base title="AQA A-level Business mini-mock builder: timed papers from real questions" description="Build a timed mini-mock from real AQA A-level Business (7132) past-paper questions in the shape of Paper 1, 2 or 3: multiple choice, short answers and essays, a whole data-response question, or a whole case study. Play it on screen or print it with the mark schemes." context="mock" leadLine="Want a mock marked properly and gone through? Message us.">
  <h1>Mini-mock builder</h1>
  <p>Assembles a paper from real AQA questions in the shape of the exam. Paper 1 is fifteen multiple-choice questions (Section A), short-answer questions worth 35 marks (Section B) and two 25-mark essays, one from each of two pairs (Sections C and D). Paper 2 is three data-response questions of about 33 marks each. Paper 3 is one case study with six questions. Data-response questions and case studies are kept whole, so the case material matches the questions. Timed at 1.2 minutes a mark, like the real papers.</p>
  <div class="panel" id="setup">
    <h3>Paper</h3>
    <div class="chips" data-group="paper"><button class="chip" type="button" data-v="Paper 1" aria-pressed="true">Paper 1 (multiple choice, short answers, essays)</button><button class="chip" type="button" data-v="Paper 2">Paper 2 (data response)</button><button class="chip" type="button" data-v="Paper 3">Paper 3 (case study)</button></div>
    <h3>Length</h3>
    <div class="chips" data-group="part"><button class="chip" type="button" data-v="short" aria-pressed="true">Short</button><button class="chip" type="button" data-v="mid">Medium</button><button class="chip" type="button" data-v="full">Full paper</button></div>
    <p class="muted" id="shape"></p>
    <div><button class="btn btn-accent" type="button" id="build">Build my mock</button></div>
  </div>
  <div id="paper" hidden>
    <div class="playbar"><span id="title"></span><span class="timer" id="timer"></span><span><button class="btn" type="button" id="starttimer"><Icon name="timer" />Start timer</button> <button class="btn" type="button" id="print"><Icon name="printer" />Print</button> <button class="btn" type="button" id="share"><Icon name="link" />Copy link</button></span></div>
    <div id="cards"></div>
    <div class="btn-row"><button class="btn btn-accent" type="button" id="rebuild">Build another</button></div>
  </div>
  <script>
    import { loadBank, card, shuffle, fmtTime } from '../../scripts/player.js';
    const $ = (s) => document.querySelector(s);
    const sel = { paper: 'Paper 1', level: 'A level', part: 'short' };
    let bank = null, timer = null, secs = 0;
    function shape() {
      const t = sel.paper === 'Paper 1' ? { short: 'Section A: fifteen multiple-choice questions, marked as you go (15 marks, 18 minutes).', mid: 'Section B: the short-answer questions from one past paper (35 marks, 42 minutes).', full: 'Fifteen multiple-choice questions, Section B from one paper, and two 25-mark essays (100 marks, 2 hours).' }
        : sel.paper === 'Paper 2' ? { short: 'One whole data-response question with its case material (about 33 marks, 40 minutes).', mid: 'Two data-response questions from different past papers (about 67 marks, 1 hour 20).', full: 'Three data-response questions from different past papers (about 100 marks, 2 hours).' }
        : { short: 'The first three questions of one case study (about 40 marks, 48 minutes).', mid: 'The last three questions of one case study, the 16-, 20- and 24-markers (about 60 marks, 1 hour 12).', full: 'One whole case study, all six questions (100 marks, 2 hours).' };
      $('#shape').textContent = t[sel.part];
    }
    document.querySelectorAll('[data-group]').forEach((g) => g.querySelectorAll('.chip').forEach((b) => b.addEventListener('click', () => { g.querySelectorAll('.chip').forEach((x) => x.setAttribute('aria-pressed', 'false')); b.setAttribute('aria-pressed', 'true'); sel[g.dataset.group] = b.dataset.v; shape(); })));
    shape();
    loadBank().then((b) => { bank = b; });
    const byNum = (a, b) => a.q.localeCompare(b.q, undefined, { numeric: true });
    const paperId = (q) => q.g.split('#')[0];
    const groupBy = (qs, key) => { const m = new Map(); for (const q of qs) { const k = key(q); if (!m.has(k)) m.set(k, []); m.get(k).push(q); } return [...m.values()]; };
    $('#build').addEventListener('click', () => {
      if (!bank) return;
      const pool = bank.q.filter((q) => !q.old && q.c && q.l === 'A level' && q.p === sel.paper);
      let picked = [];
      if (sel.paper === 'Paper 1') {
        const mcq = shuffle(pool.filter((q) => q.f === 'Multiple choice' && q.ans)).slice(0, 15);
        const sectionB = shuffle(groupBy(pool.filter((q) => q.f !== 'Multiple choice' && q.f !== 'Essay'), paperId))[0] || [];
        const essays = shuffle(pool.filter((q) => q.f === 'Essay'));
        const second = essays.find((q) => paperId(q) !== paperId(essays[0])) || essays[1];
        if (sel.part === 'short') picked = mcq;
        else if (sel.part === 'mid') picked = sectionB.sort(byNum);
        else picked = [...mcq, ...sectionB.sort(byNum), essays[0], second].filter(Boolean);
      } else if (sel.paper === 'Paper 2') {
        const groups = shuffle(groupBy(pool.filter((q) => q.sg), (q) => q.sg));
        const out = []; for (const g of groups) { if (!out.some((o) => paperId(o[0]) === paperId(g[0]))) out.push(g); if (out.length === 3) break; }
        const n = sel.part === 'short' ? 1 : sel.part === 'mid' ? 2 : 3;
        picked = out.slice(0, n).flatMap((g) => g.sort(byNum));
      } else {
        const g = (shuffle(groupBy(pool, paperId))[0] || []).sort(byNum);
        picked = sel.part === 'short' ? g.slice(0, 3) : sel.part === 'mid' ? g.slice(-3) : g;
      }
      if (!picked.length) { $('#shape').textContent = 'Nothing matched; try another combination.'; return; }
      const total = picked.reduce((a, q) => a + q.m, 0);
      $('#setup').hidden = true; $('#paper').hidden = false;
      $('#title').textContent = `A level ${sel.paper}: ${picked.length} questions, ${total} marks`;
      secs = Math.round(total * 72); $('#timer').textContent = fmtTime(secs); if (timer) clearInterval(timer);
      renderPicked(picked);
      location.hash = 'set=' + picked.map((q) => q.id).join(',');
      window.scrollTo({ top: 0 });
    });
''' + s[b:]
s = s.replace("function renderPicked(picked) { const holder = $('#cards'); holder.innerHTML = ''; let lastG = null; picked.forEach((q, n) => { const c = card(q);", "function renderPicked(picked) { const holder = $('#cards'); holder.innerHTML = ''; let lastG = null; picked.forEach((q, n) => { const c = card(q, { mcq: true }); q = { ...q, g: q.sg || q.g };")
s = s.replace("secs = Math.round(total * pace());", "secs = Math.round(total * 72);")
out('pages/mock/index.astro', s)

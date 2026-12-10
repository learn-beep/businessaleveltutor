"""Writes boards/aqa/replace.json: the string replacements the AQA build applies to a copy of src/ (specific first, then generic).
If an Edexcel sentence that is a key here is edited in src/, update this file too and re-run it: the build does not warn."""
import json, pathlib
AQA_URL = 'https://www.aqa.org.uk/subjects/business/a-level/business-7132/assessment-resources'
pairs = [
    # links and copyright
    ['https://qualifications.pearson.com/en/qualifications/edexcel-a-levels/business-2015.coursematerials.html', AQA_URL],
    ['Past-paper questions, mark schemes and examiner reports are © Pearson Edexcel and are shown free for study.', "Past-paper questions, mark schemes and examiners' reports are © AQA and are shown free for study."],
    ['Questions and mark schemes © Pearson Edexcel', 'Questions and mark schemes © AQA'],
    ['Open this paper on Pearson\'s site', 'Open this paper on AQA\'s site'],
    ['Paper, mark scheme and report on Pearson\'s site', 'Paper, mark scheme and report on AQA\'s site'],
    # lead block, WhatsApp, titles
    ['Stuck in Level 2 on the 12- and 20-mark questions, or dropping marks on the calculations? Book a trial session with an experienced A-level business tutor.',
     'Stuck in the middle levels on the 16- and 25-mark questions, or dropping marks on the calculations and multiple choice? Book a trial session with an experienced A-level business tutor.'],
    ['Work with an Edexcel business tutor', 'Work with an A-level business tutor'],
    ["Hi, I'm looking for an Edexcel Business Tutor.", "Hi, I'm looking for an AQA Business Tutor."],
    ['with Pearson Edexcel specialist tutors.', 'with specialist A-level business tutors.'],
    ["alternateName: [new URL(site.domain).hostname.replace(/^www\\./, ''), 'Edexcel A-level Business Tutor']", "alternateName: [new URL(site.domain).hostname.replace(/^www\\./, ''), 'AQA A-level Business Tutor']"],
    # topic page: the ten sections of the AQA specification instead of four themes
    ["const theme = Number(topic.paper.replace('Theme ', ''));", "const sectionNo = Number(topic.code.split('.')[1]);\nconst theme = sectionNo <= 2 ? 1 : sectionNo <= 6 ? 2 : sectionNo === 7 ? 3 : 4;"],
    ["const motifKind = sec === '1.2' ? 'market' : sec === '1.4' || sec === '1.5' ? 'people' : theme === 1 ? 'stats' : ['2.1', '2.2', '2.3', '3.5'].includes(sec) ? 'coins' : sec === '3.3' ? 'firm' : theme === 4 ? 'globe' : theme === 3 ? 'scales' : 'macro';",
     "const motifKind = sec === '3.3' ? 'market' : sec === '3.6' || sec === '3.2' ? 'people' : sec === '3.5' ? 'coins' : sec === '3.4' ? 'firm' : sec === '3.7' ? 'stats' : sec === '3.9' ? 'globe' : sec === '3.1' ? 'book' : 'scales';"],
    ["const whichPaper = theme === 1 || theme === 4 ? 'Paper 1 (and Paper 3)' : 'Paper 2 (and Paper 3)';", "const whichPaper = 'Papers 1, 2 and 3 (any topic can come up on any paper)';"],
    ["const asPaper = theme <= 2 ? `AS Paper ${theme}` : null;", "const asPaper = sectionNo <= 6 ? 'the AS papers (last sat in June 2025)' : null;"],
    ["<span class={`badge badge-${theme}`}>{topic.paper}</span>", "<span class={`badge badge-${theme}`}>{topic.code}</span>"],
    ["{essays.length} twenty-mark questions, {extended.length} other levels-marked responses", "{essays.length} Paper 1 essays, {extended.length} other levels-marked responses, {topic.mcq} multiple-choice items"],
    ['<h2>Every 20-mark question set on this topic</h2>', '<h2>Every 25-mark essay set on this topic</h2>'],
    ['with the extracts, mark schemes, examiner comments and every 20-mark question set.', "with the case material, mark schemes, examiners' comments and every 25-mark essay set."],
    ['data-filter="format:Definition">Definitions</button>', 'data-filter="format:Multiple choice">Multiple choice</button>'],
    ['data-filter="format:Diagram">Charts and diagrams</button>', 'data-filter="format:Short answer">Short answers</button>'],
    ['data-filter="format:Extended response">8–12 marks</button>', 'data-filter="format:Extended response">9–24 marks</button>'],
    ['data-filter="format:Essay">20 marks</button>', 'data-filter="format:Essay">25-mark essays</button>'],
    ['Since 2016</dt>', 'Since 2017</dt>'],
    ['The extracts fold out above each question', 'The case material folds out above each question'],
    # analysis / timeline / hardest / what came up
    ["const series = [...new Set(allPapers.filter((p) => p.spec === '9BS0' && p.kind === 'exam').map((p) => p.series))].reverse();",
     "const series = [...new Set(allPapers.filter((p) => p.spec === '7132' && p.kind === 'exam').map((p) => p.series))].reverse();"],
    ["const marks = (s, area) => allPapers.filter((p) => p.spec === '9BS0' && p.series === s)", "const marks = (s, area) => allPapers.filter((p) => p.spec === '7132' && p.series === s)"],
    ['Every question is compulsory, so each series totals 300.', 'Both essays of each Paper 1 pair are counted (students answer one of each pair), so a series totals 350, more than the 300 marks a student sits.'],
    ['June 2025 is the most recent series Pearson has published. Pearson keeps each summer\'s papers secure for about a year (the June 2026 papers are expected after the summer 2027 exams), so the data here runs to the latest public series. October 2020 and November 2021 were the series sat in place of the cancelled summer exams.',
     'June 2025 is the most recent series AQA has published; AQA releases each summer\'s papers the following summer, so June 2026 is expected in summer 2027. November 2020 and November 2021 were the series sat in place of the cancelled summer exams.'],
    ['Each A-level paper is two questions on two sets of extracts; the large block at the end of each is its 20-mark question.',
     'Paper 1 is fifteen one-mark blocks, the short questions and then all four essays (students answer two, one from each pair), so its strip is longer than the paper a student sits. Paper 2 is three data-response questions; Paper 3 is one case study.'],
    ["Pearson Edexcel's examiner reports do not publish marks question by question, but they say plainly when a question was answered poorly. These are the {hard.length} parts the reports single out, with the examiner's comment on where answers fell short.",
     "AQA's examiners' reports say when a question was answered poorly and name the multiple-choice items students found hardest. These are the {hard.length} parts the reports single out, with the examiners' comment on where answers fell short."],
    ['(Pearson is expected to release the June 2026 papers after the summer 2027 exams)', '(AQA is expected to release the June 2026 papers in summer 2027)'],
    ['topics, marks and the 20-mark questions', 'topics, marks and the essays'],
    ['Use it to see which topics carried the 20-mark questions and which were examined only through short questions; the <a href="/essays/">20-mark questions page</a> shows how far back each was last set.',
     'Use it to see which topics carried the essays and the big case-study questions and which were examined only through multiple choice; the <a href="/essays/">essays page</a> shows how far back each essay topic was last set.'],
    ['<strong>20-mark questions:</strong>', '<strong>Essays:</strong>'],
    ['The October 2020 papers are the papers printed for the cancelled summer 2020 exams', 'The November 2020 papers are the papers printed for the cancelled summer 2020 exams'],
    ["paper.series.startsWith('October 2020')", "paper.series.startsWith('November 2020')"],
    ['<th>Q</th><th>Topic</th><th>Marks</th><th>AO</th><th>Type</th>', '<th>Q</th><th>Topic</th><th>Marks</th><th>Type</th>'],
    ['<td>{q.marks}</td><td>{q.aoText}</td><td>{q.format}</td>', '<td>{q.marks}</td><td>{q.format}</td>'],
    ["with its topic, marks and AO split, the mark scheme and the examiner's comments.", "with its topic, marks and type, the mark scheme and the examiners' comments."],
    [' · {q.marks} marks · {q.aoText}</div>', ' · {q.marks} marks</div>'],
    ['Cards learned but the 20-markers still stuck in Level 2?', 'Cards learned but the 16- and 25-markers still stuck in the middle levels?'],
    ["2-mark definition questions, rapid round", "definition questions, rapid round"],
    # generic
    ['Pearson Edexcel AS and A-level Business', 'AQA AS and A-level Business'],
    ['Pearson Edexcel Business', 'AQA Business'],
    ['Pearson Edexcel', 'AQA'],
    ["Pearson's", "AQA's"],
    ['Pearson', 'AQA'],
    ['Edexcel', 'AQA'],
    ['9BS0', '7132'],
    ['8BS0', '7131'],
    ['since June 2016', 'since June 2017'],
    ['since 2016', 'since 2017'],
    ['2016–2025', '2017–2025'],
    ["'malt-", "'malt-aqa-"],
    ['`malt-', '`malt-aqa-'],
    ['"malt-', '"malt-aqa-'],
]
json.dump({'all': pairs, 'delete': ['src/data/decks']}, open(pathlib.Path(__file__).with_name('replace.json'), 'w'), indent=1, ensure_ascii=False)
# check that every specific key still exists somewhere in src/
root = pathlib.Path(__file__).resolve().parents[2] / 'src'
text = '\n'.join(f.read_text(encoding='utf-8') for f in root.rglob('*') if f.suffix in ('.astro', '.ts', '.js') )
for a, _ in pairs:
    if a not in text: print('not found in src/:', a[:90])
print(len(pairs))

# businessaleveltutor.com

Static Astro site for A-level Business, deployed on Netlify. Pearson Edexcel 9BS0 / 8BS0 at the root, AQA 7132 / 7131 under `/aqa/`.
Built 10 December 2026 from the Economics site (economicsaleveltutor.com) with the `subject-revision-site` skill.

## Run locally
    npm install
    npm run build      # Edexcel build, AQA build under dist/aqa/, one sitemap, then the noindex step

## Deploy
Push to `main` of the linked GitHub repository; Netlify builds with `npm run build` (Node 22) and publishes `dist/`.
Set `CROPS=off` in Netlify's environment to replace every crop with a link to the board's site.

## Data
- Edexcel: `python3 scripts/export.py --bank "<Dropbox>/Teaching/Business/Edexcel/Question Bank" --topics topics.json --config site.config.json [--images]`
  writes `src/data/*.json` and WebP crops under `public/img/<bundle>/`. 45 papers, 486 parts, 60 topics (`topics.json`, grouped by Theme).
  Question types come from `derive_format()`: Definition ("What is meant by", AS only), Calculation, Diagram (construct or draw), Short answer (4-mark explain),
  Extended response (8, 10, 12 marks), Essay (the 20-mark questions; the site calls them 20-mark questions, not essays).
- AQA: `python3 scripts/export_aqa.py --bank "<Dropbox>/Teaching/Business/AQA/Question Bank" [--images]` writes `boards/aqa/data/*.json` and crops.
  48 papers (June 2017 to June 2025, November 2020 and 2021, specimens), 663 parts, 42 topics (one per specification subsection, `boards/aqa/topics.json`).
  Types: Multiple choice, Calculation, Short answer (2 to 6 marks), Extended response (9 to 24 marks), Essay (25-mark Paper 1 essays; either/or pairs carry `choice`).
- `src/data/exams.json`, `boundaries.json` and their `boards/aqa/` equivalents: June 2027 dates (Pearson final timetable; AQA timetable and key dates page) and overall boundaries 2022 to 2026.
  Edexcel A level is Pearson's weighted 335 (Papers 1 and 2 35% each, Paper 3 30%); AQA is 300 raw. AS boundaries: Edexcel June 2026 only; AQA none (7131 last sat June 2025).

## AQA section
`scripts/build.mjs` builds Edexcel at the root, then a copy of `src/` with `boards/aqa/data`, the string replacements in `boards/aqa/replace.json`
(written by `boards/aqa/make_replace.py`, which also reports any key no longer found in `src/`) and the whole-file overrides in `boards/aqa/overrides/src/`.
The overrides were generated once by `boards/aqa/gen_overrides.py` from the Edexcel pages and can be edited by hand. Shared pages (tutors, about, privacy, terms, report) come from the Edexcel build.
**June 2027 is the last series of AQA 7132.** AQA's new specification (AS 7137 first examined 2027, A level first examined 2028) is not covered; the AQA pages say so.

## Pages specific to Business
- `/essays/` is the 20-mark questions page (Edexcel) and the 25-mark essays page (AQA). `/diagrams/` is charts and diagrams (break-even, decision trees, critical path).
- `/mock/` builds whole Edexcel questions with their extracts (two 50-mark questions per A-level paper; AS two 30-mark questions and a 20-mark Q3); the AQA version builds
  Paper 1 (15 MCQ, Section B from one paper, two essays), Paper 2 (data-response questions kept whole) and Paper 3 (one case study).
- Self-marking levels are in `LEVELS` in `src/scripts/player.js` (Edexcel) and `boards/aqa/overrides/src/scripts/player.js` (AQA), read from the mark schemes.
- Paper 3 (Edexcel) is set on a pre-released context: the site shows the extracts printed in the paper, not the pre-release booklet.

## Content that needs a tutor's check
- Key-term decks: 8 Edexcel (`src/data/decks/`), 5 AQA (`boards/aqa/overrides/src/data/decks/`), all `"checked": false`.
- The charts checklist on `/diagrams/`, the skills notes on `/quantitative-skills/`, the level summaries on `/essays/` and the question-type introductions.
- `src/data/tutors.json` is empty: the tutor page shows a generic version until a tutor is added.

## Not done yet
- No tutor named; no IndexNow key; Business is not yet in `src/data/family.json` on this or the sister sites.

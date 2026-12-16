# CLAUDE.md: notes for working on this repo

Project: **The Safe Campus Certificate**, Team Eduvators (Eduvos), DIRISA Student Datathon Challenge 2026, Sasria challenge. The datathon is over: the final hand-in and presentation were on 10 December 2026. This repo is now the public showcase. The next job is upgrading the demo website.

Team: Thabang Manyama (team lead, GitHub `Don4chnge`), Zwayi Mbokane, Unarine Luvhengo (`unarineluvhengo65-oss`), Katlego Bopape (`Katizzy`).

## The idea in one paragraph

Students protest every year, mostly about money, and most protests stay peaceful. When a protest turns violent, Sasria (the state riot-damage insurer) pays. We found no way to predict which protest turns violent, so we reward prevention. A university or TVET campus earns the certificate with five measures: answer complaints within 14 days, offer mediation before a protest, publish NSFAS and fee payment dates, run fair SRC elections with named march leaders and trained marshals (one per 10 marchers), and talk about the cost of damage at registration. Sasria judges the certified **group** (never one campus, because one campus is mostly luck) against a fair damage target from Model 3. After each three-year review, 25% of the saving goes to a fund the SRC and management run together. Cover benefits (no excess, faster claims, free marshal training) start on certification. Sasria counts damage, never protest. The SRC co-signs, and a twice-yearly student survey checks students still feel free to protest. Sasria's 2026 policy asks for "Additional Risk Mitigation Measures" without defining them for campuses: the five measures define them.

## Live links

- Landing page: https://don4chnge.github.io/safe-campus-certificate/ (`index.html` at repo root)
- Demo: https://don4chnge.github.io/safe-campus-certificate/demo/
- Animated deck: https://don4chnge.github.io/safe-campus-certificate/docs/presentation/animated/
- GitHub Pages serves `main`, folder `/ (root)`. `.nojekyll` is in the root. Every push to main redeploys in 1 to 2 minutes.
- The repo was renamed from `eduvators-tvet-pulse.` (trailing dot). Old links redirect. Use the new name everywhere.

## The demo website (`demo/`)

- `demo/index.html`: one self-contained page (HTML, CSS and JS in one file, about 75 KB). Hash routes: `#idea`, `#campus`, `#rebate`, `#reader`, `#cost` (`VIEWS` array). Has a presenter tour ("Present" button) and per-tab speaker notes.
- `demo/dashboard_data.json`: everything the page shows. Keys: `window`, `thresholds`, `campuses`, `engagement`, `luckByGroup`, `business`, `coverage`, `test`, `model1`. `model1` holds the word weights, so Model 1 scores text live in the browser.
- Rebuild the data with `python scripts/export_dashboard_data.py` (after notebook 03 has run; it reads `models/` and the Sasria data through `scripts/sasria_clean.py`).
- The page fetches the JSON, so test through a server, not file://: `cd demo && python -m http.server 8000`.
- Fonts come from Google Fonts (Inter, Inter Tight). Campus photos are real, licensed photos of universities from Wikimedia Commons, stored in `demo/photos/` with credits in `demo/photos/CREDITS.md`. Every photo needs a licence, a credit and a caption naming the place shown. Do not add AI photos. No TVET photos (team choice), TVET text stays.
- Brand colours: deep green `#00463c`, green `#0f8a64`, lime `#e6f5c8`, white cards.

## Micro-interactions in the demo

Ten small effects live in `demo/index.html` (styles under `/* micro-interactions */`, script under `/* ---------- micro-interactions ---------- */`). All switch off with reduced motion.

1. Toggle squash: the Notes switch knob stretches as it slides.
2. Hold to confirm: "Hold to reset" (about 1 second, mouse, touch, Space or Enter) puts the demo back to Soweto, a 25% rebate and an empty report.
3. Magnetic buttons: the hero buttons and the landing page buttons pull towards the pointer.
4. Tap pill glide: a pill glides under the chosen tab.
5. Skeleton handoff: shimmer placeholders until `dashboard_data.json` and each campus photo load.
6. Button to progress: the Freedom check example buttons fill while Model 1 reads.
7. Origin-aware: the presenter panel and the search list grow from the control used.
8. Search expand: the search icon on Check a campus expands into a campus search (short names like Wits, UJ, UCT work).
9. Velocity tilt: the rebate cards tilt with how fast the slider moves.
10. Liquid heart: the peace meter in Freedom check fills to the peaceful share (71% for the peaceful example).

Keep the tab bar on one row from 1280px up: the tabs and the three buttons only just fit.

## Numbers that must not drift

Every number on the site, slides, report and guides comes from the notebooks. If you change a number, change it everywhere (see "Where text lives").

| What | Value |
|---|---|
| Model 1 (TF-IDF + logistic regression, text only) | 81.3% accuracy on 171 unseen reports, AUC 0.88, baseline 55% |
| Model 1 peaceful example in the demo | about 29% chance of violence |
| Model 2 (5 yes/no fields, 47 protests, 14 damage/arson) | AUC 0.56, permutation p = 0.41 |
| Model 3 (Poisson count x Gamma size, two-part GLM) | MAE R14.0m per campus per year vs R19.2m for "next year = last year"; beat gradient boosting in 98% of bootstrap draws |
| Engagement check | most engaged 82% of expected damage, least engaged 124% |
| Group comparison | top 40 campuses 64% of expected, other 80 at 132%, gap about R790m |
| Rebate at 25% | about R198m back; Sasria net saving about 14% (11% at 40%) |
| Luck | one campus: luck alone fakes an 18% drop 56% of the time; group of 40: 9% |
| Luck band | built for 8 in 10 normal periods; 73% of campuses inside it on test years |
| UJ Soweto (demo example) | expected R129m, actual R31.8m, stamp awarded |
| Real data | 855 ISS reports, 47 student protests (17 started in February), named leaders 18% vs unclear 40% damage |

Two answers people trip on:
- 11.2 claims x R3.28m x 3 years is about R110m, not R129m: Model 3 is scaled each year so all campuses add up to what Sasria actually paid.
- Model 3 also uses the campus's own claim history. Do not write that it uses "only things a campus cannot control".

## Data rules

- The five Sasria datasets are **simulated by the organisers**. Every chart or number from them must say so ("Sasria data, simulated: patterns, not real events").
- Our four real datasets carry a source link on every row. Do not add numbers without a source.
- `data/sasria_raw/data/` holds the large files as `.gz`; the notebooks read them directly.

## Where text lives

- Slide scripts and timings: `scripts/presentation/content.py` writes `content.json`. It is the single source for the PowerPoint notes, the animated deck notes and every speaker guide. The Canva deck (design DAHdOpSNqBI) is a separate copy.
- PowerPoint: `scripts/presentation/build_deck.js` (pptxgenjs), then `fix_pptx_descr.py`.
- Animated deck: `docs/presentation/animated/deck_template.html` + content.json give `index.html`.
- PDFs (reportlab): `build_pdfs.py` (speaker guides), `build_webguide.py`, `build_demo_explained.py`, `build_final_report.py`, `build_notebook_guides.py`.
- Notebooks 02 and 04 were written when the idea was called the "Complaint Clock". We left them as submitted. Do not reintroduce that name in new material.

## Writing style (the team's rules)

- Plain, simple words. Short sentences. Active voice.
- No em dashes, no semicolons.
- Avoid: can, may, just, that, very, it, could, however (where a rewrite works).
- **No AI-use statement anywhere.** Do not add "We used Claude..." lines, and do not leave `claude:search` meta tags or `/home/claude` paths in shipped files.
- Keep the simulated-data notices.

## Git

- Commit as `Thabang Manyama <211079302+Don4chnge@users.noreply.github.com>`.
- No AI attribution or co-author lines in commit messages.
- Open item: teammates should appear as GitHub contributors. Katlego (`Katizzy`) accepted the invite; Unarine's invite was pending; Zwayi was not invited yet. The clean way is for each of them to commit an edit themselves.

## Ideas for the website upgrade (from the team)

- More motion: animated scenes and charts that move like the notebooks' EDA charts.
- Clearer tabs for a first-time visitor: say what each tab answers before showing numbers.
- Better photos for Nelson Mandela, plus first photos for Durban UT, Walter Sisulu and Sefako Makgatho (none with a free licence found yet).
- Keep it one static page that works on GitHub Pages with no server code.
- After changes, test all five tabs in a browser, check the console for errors, and check mobile width.

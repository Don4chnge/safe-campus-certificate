# The Safe Campus Certificate

**Rewarding the campuses where protest stays peaceful.**

Team Eduvators (Eduvos) | DIRISA Student Datathon Challenge 2026 | Sasria challenge: Understanding Student Protest Dynamics in South Africa

**[Live demo](https://don4chnge.github.io/safe-campus-certificate/demo/)** | **[Animated presentation](https://don4chnge.github.io/safe-campus-certificate/docs/presentation/animated/)** | **[Final report](docs/Final_Report_Safe_Campus_Certificate.pdf)**

![The Safe Campus Certificate, title slide of our animated presentation](docs/images/hero.jpg)

## The problem

Students in South Africa protest every year, mostly about money, and most protests stay peaceful. When a protest turns violent, Sasria, the state insurer for riot damage, pays for the damage: 582 university claims worth about R1.34 billion between 2011/12 and 2025/26 (Sasria challenge brief). Every rand spent on repairs leaves education.

- **Nobody answers.** Complaints get repeated, then ignored. When students repeated a complaint five times or more, 30% of protests caused damage, against 14% when nobody had to repeat it.
- **Money arrives late.** 17 of 47 real student protests began in February, at registration, when NSFAS payments and fees bite.
- **Nobody leads.** Protests with unclear leadership reached damage 40% of the time, against 18% with a named leader.
- **The rules have a gap.** Sasria's 2026 policy asks for "Additional Risk Mitigation Measures" but never defines them for universities and colleges.
- **One campus is mostly luck.** Over three years, luck alone makes one campus look 18% better more than half the time, so a fair reward has to judge a group.

## What the Safe Campus Certificate does

The certificate is our definition of those missing measures. A university or TVET campus earns it, and Sasria rewards the group of certified campuses.

1. **Five measures, each from our data.** Answer complaints within 14 days. Offer mediation before a protest. Publish NSFAS and fee payment dates. Run fair SRC elections with named march leaders and trained marshals. Talk about the cost of damage at registration.
2. **A fair damage target.** Model 3 sets expected damage for every campus from student numbers, funding delays, poverty, building value and the campus's claims in earlier years.
3. **Judge the group, not one campus.** Sasria compares the certified group's three-year claims with the target. In the simulated data, the 40 most engaged campuses claimed 64% of expected damage, the other 80 claimed 132%.
4. **Share the saving.** 25% of the saving, about R198 million in the simulated data, goes into funds the SRC and management run together. Sasria still saves about 14%.
5. **Train the marshals.** The Safe Marshal Programme trains one marshal per 10 marchers, as the Regulation of Gatherings Act already expects.
6. **Protect the right to protest.** Sasria counts damage, never protest. The SRC co-signs the certificate, and a twice-yearly student survey checks that students still feel free to protest.

## See the demo

The demo website turns our three models into something you can click. Model 1 runs live in your browser.

**[Open the live demo](https://don4chnge.github.io/safe-campus-certificate/demo/)**

![The landing page, with a photo of the Great Hall at Wits](docs/images/site_landing.jpg)

**Check a campus.** UJ Soweto Campus against its Model 3 forecast. The diamond (actual damage) sits below the green luck band, so the campus earns the stamp.

![Demo: check a campus](docs/images/demo_campus.jpg)

**Group rebate.** Move the slider to set the rebate share. Sasria keeps more than it gives back.

![Demo: group rebate](docs/images/demo_rebate.jpg)

**Freedom check.** Paste a protest report and Model 1 scores it. A peaceful report reads as peaceful, so it never counts against a campus.

![Demo: freedom check](docs/images/demo_reader.jpg)

<details>
<summary>Two more tabs: the idea, and who pays</summary>

![Demo: the idea](docs/images/demo_idea.jpg)

![Demo: who pays](docs/images/demo_cost.jpg)

</details>

**Run the demo on your own computer:**

```bash
cd demo
python -m http.server 8000
# open http://localhost:8000 in a browser
```

The demo page needs a small local server because it loads `dashboard_data.json`. **Speaker notes** shows the script for each tab. `scripts/export_dashboard_data.py` rebuilds the data file from the model results. The campus photos are real and licensed, with credits in `demo/photos/CREDITS.md`.

## The presentation

![Slide 14 of the animated presentation](docs/images/deck_slide14.jpg)

- `docs/presentation/Safe_Campus_Final_Presentation.pptx`: the 18-slide deck we present, with speaker notes.
- `docs/presentation/animated/index.html`: the same deck with charts that draw themselves, in the style of our Jupyter notebooks. Open it in Chrome or Edge. Press N for speaker notes and R to start the clock.
- `docs/presentation/speaker_guides/`: one guide per speaker, plus two guides to the live demo.
- `docs/Final_Report_Safe_Campus_Certificate.pdf`: our final problem statement, and every deliverable brought up to date.
- `docs/notebook_guides/`: one PDF per notebook, with every chart, what it shows and how it links to the certificate.

## The team

| Team member | Role | Presents |
|---|---|---|
| Thabang Manyama | Team lead | Slides 13 to 18: Model 3, the group rebate, marshals, live demo |
| Zwayi Mbokane | Team member | Slides 1 to 5: problem, goals, solution, data |
| Unarine Luvhengo | Team member | Slides 6 to 9: cleaning and the three findings |
| Katlego Bopape | Team member | Slides 10 to 12: Models 1 and 2 |

## Repository layout

```
safe-campus-certificate/
├── data/
│   ├── raw/          # place the original ISS file here (see "Get the raw data")
│   ├── sasria_raw/   # the five Sasria datasets (simulated), large text files kept compressed (.gz)
│   ├── processed/    # cleaned datasets used by the notebooks
│   └── reference/    # town-level map locations and province borders (Natural Earth)
├── notebooks/
│   ├── 01_data_understanding.ipynb          # load, describe and quality-check the data
│   ├── 02_exploration_visualisation.ipynb   # 10 questions, 12 charts incl. map and flow chart (submission 3)
│   ├── 03_models_and_results.ipynb          # three models, tests and results (submission 4)
│   └── 04_sasria_data_exploration.ipynb     # clean and explore the five Sasria datasets (submission 3)
├── scripts/          # scripts that build the processed data
├── figures/          # charts saved by notebooks 02 and 03
├── models/           # the trained report labeller (joblib file)
├── results/          # model scores as JSON
├── demo/             # the demo website (index.html and its data file)
├── docs/             # submission documents, the EDA summary PDF, notebook pages and the demo presenter script
├── requirements.txt
└── README.md
```

## Datasets

| Dataset | File | Rows | Source |
|---|---|---|---|
| 1. ISS protest reports, 2013 to 2014 | `train_iss_ppvm_2013_2014.csv` | 855 (21 duplicate or contradictory rows removed, logged in `removed_rows_log.csv`) | ISS Protest and Public Violence Monitor, via github.com/Malalane/protest_case_study |
| 2. Student protest events, 2015 to 2026 | `student_protest_events_all.csv` | 47 | Coded by our team from news and official statements |
| 3. NSFAS TVET payment notices, 2026 | `nsfas_tvet_payment_events.csv` | 5 | NSFAS, government and media statements |
| 4. Cost and funding figures | `damage_and_insurance_costs.csv`, `national_funding_indicators.csv`, `institution_context.csv` | 45 | DHET, NSFAS, Sasria, universities, Parliament |

`TVET_Pulse_Datathon_Dataset.xlsx` holds every table plus a data dictionary.

| 5. Sasria datasets (SIMULATED) | `data/sasria_raw/data/` (grievances, incidents, claims, survey, operations) | 150,000 / 25,000 / 30,000 claim lines / 100,000 / 21,600 after cleaning | Supplied by Sasria and DIRISA for this challenge |

Datasets 1 to 4 are real, and every row carries a source link. Dataset 5 is simulated by the organisers: we read the Sasria files for patterns only, and every chart from these files carries the simulated-data notice. The grievances file holds about 237 MB, above the GitHub limit, so the repository keeps compressed copies (.gz, about 21 MB in total) of the four large text files. The notebooks read the original files when present, and the compressed copies otherwise. We rejected two public GitHub "protest" datasets because scripts had generated them.

**Verification flag:** `page` means we checked the row on the full source. `excerpt` means we read the row in a news excerpt only. On 7 December 2026 we rechecked every figure and event named in our report: 11 of 47 events and 4 of 5 payment notices now carry `page`.

## How to run

```bash
# 1. Install the libraries
pip install -r requirements.txt

# 2. Open the notebooks and run them in order
jupyter notebook notebooks/
```

Run the notebooks in order: 01, 02, 04, then 03. Notebook 03 takes about one and a half minutes and saves the models to `models/` and the scores to `results/`.

**Tested from a fresh copy:** on 9 December 2026 we cloned this repository into an empty folder and ran all four notebooks from start to finish with no errors and with the same results.

**No Jupyter?** Read the guides in `docs/notebook_guides/`, or open the notebook pages in `docs/notebook_pages/` in any web browser. Each page shows every text cell, every result and every chart.

## Rebuild the processed data (optional)

The processed files are already in `data/processed/`. To rebuild them from scratch:

```bash
# Build the ISS table and the TVET and payment tables from the raw ISS file
python scripts/build_training_data.py data/raw/saprotest.csv
# Build the university event table, then the Excel workbook
python scripts/build_dataset.py
python scripts/apply_verification_updates.py   # re-apply the 7 Dec 2026 source checks
python scripts/clean_duplicates.py              # remove duplicate and contradictory rows, log each one
python scripts/build_workbook.py
python scripts/build_event_locations.py         # town-level map locations for notebook 02
```

### Get the raw data

Download `saprotest.csv` from github.com/Malalane/protest_case_study and save it in `data/raw/`. The original source is the ISS Protest and Public Violence Monitor (ISS Crime Hub). We do not redistribute the raw file.

## All findings, in detail

**The story in one line:** late NSFAS payments start TVET protests, leadership fights turn protests destructive, and one fire costs students thousands of monthly allowances.

1. February is the peak month: 17 of 47 protests (36%), against 8% for an even spread (p < 0.001).
2. NSFAS failures started 53% of TVET protests and 22% of university protests (p = 0.046). Fee and debt rules started 50% of university protests and no TVET protest (p < 0.001).
3. 5 of 15 TVET and 9 of 32 university protests reached damage or arson. 33 of 47 stopped before damage.
4. Leadership fights ended in arson in 3 of 3 cases (p = 0.02, small sample).
5. Self-funded and missing-middle students form the largest affected group at universities (12 of 32).
6. Students protest within days of a missed payment. At South Cape TVET in 2026, both protests came before the official NSFAS notice.
7. Protests led by the elected SRC reached damage in 2 of 9 cases. Protests with disputed leadership: 6 of 7 (Fisher exact test, p = 0.04).

**From the Sasria datasets (simulated, notebook 04):**

8. Complaint never reported before the protest: 14% of protests caused damage. Reported 5 or more times: 30%.
9. No engagement before the protest: 26% damage. Engagement: 18%. Engagement plus mediation: 13%.
10. The longest funding delays show about 5 times more damaged protests per 10,000 students than the shortest. Registration shows about 4 times the damage of recess.
11. Complaint type barely matters: every type sits between 18% and 22%.
12. 27% of students know what Sasria does: 38% after an awareness campaign, 19% without.

## Models (notebook 03)

| | Model 1: Report labeller | Model 2: Escalation model | Model 3: Expected damage per campus |
|---|---|---|---|
| Data | 855 real ISS protest reports, duplicates removed | 47 real student protests | Sasria datasets (simulated): 1,800 campus-years |
| Job in the certificate | Label protest reports per campus | Show which causes the measures target | Set the fair baseline for the Safe Campus Rebate |
| Model | TF-IDF + logistic regression | Regularised logistic regression, 5 features | Two-part GLM (Poisson GLM for how many claims x Gamma GLM for how big), from campus size, funding, poverty, building value and past claims |
| Testing | Locked 20% test set + 5-fold cross-validation, grouped by report text | Leave-one-out + permutation test | Train 2012/13 to 2021/22, locked test 2022/23 to 2025/26, campus bootstrap |
| Result | 81% accuracy, ROC-AUC 0.88 on 171 unseen reports (guessing: 55%) | ROC-AUC 0.56, p = 0.41: no reliable prediction | Lowest average error of five candidates (R14.0m against R19.2m for "next year = last year"); ranking (Spearman) 0.58 against 0.29; claim counts ranked at 0.73 |
| What we learned | Report wording reliably shows violence | NSFAS failures start protests, leadership fights end in arson (3 of 3) | Low-engagement campuses claimed 124% of expected damage, high-engagement campuses 82%. One campus's 3-year damage is mostly luck, so the rebate judges groups |

**Business case (simulated, cautious):** if every campus engaged like the top third, claims would fall by about 18%, and after paying the 25% rebate Sasria would still save about 14% of claims.

## Limitations

- 15 TVET events show a pattern but prove nothing yet.
- News covers violent and urban protests more often.
- The ISS reports date from 2013 to 2014.
- The Sasria datasets are simulated. Their patterns show associations, never proven causes. Model 3 is a prototype: Sasria refits the model on its real claims records.
- 36 of 47 events rest on one news excerpt each.

## Submissions

| No. | Submission | Due | Status |
|---|---|---|---|
| 1 | Ideas | Mon 7 Dec | Done |
| 2 | Proposed Solution and Data Understanding | Mon 7 Dec, 20:00 | Done (`docs/earlier_submissions/`) |
| 3 | Data Exploration and Visualisation | Tue 8 Dec, 20:00 | Notebooks 01, 02 and 04, `docs/earlier_submissions/Submission3_EDA_Summary.pdf` |
| 4 | Models and Results | Wed 9 Dec, 20:00 | Notebook 03 (three models) |
| 5 | Final presentation and hand-in | Thu 10 Dec, 08:30 | `docs/Final_Report_Safe_Campus_Certificate.pdf`, `docs/presentation/` |

Submissions 2 and 3 describe the Complaint Clock, our first solution. The final report brings every deliverable up to date with the Safe Campus Certificate.

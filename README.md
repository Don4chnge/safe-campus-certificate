# The Complaint Clock: every student complaint answered before anything burns

**Team Eduvators** | DIRISA Student Datathon Challenge 2026 | Theme: Understanding Student Protest Dynamics in South Africa

| Team member | Role |
|---|---|
| Thabang Manyama | Team lead |
| Katlego Bopape | Team member |
| Zwayi Mbokane | Team member |
| Unarine Luvhengo | Team member |

## The problem

Student complaints go unanswered, get sent to people who cannot fix them, and pile up until students protest. Destruction follows when money arrives late, when nobody answers and when nobody accountable leads the protest. Sasria pays for the damage: 582 university claims worth about R1.34 billion between 2011/12 and 2025/26 (Sasria challenge brief).

## Our solution

The Complaint Clock is a shared tracker. The SRC logs each complaint, the platform sends the complaint to the body able to fix it (college, university, NSFAS or landlord), and a clock starts. Each repeat and each unanswered week raises the alert from green to amber to red. At red, management meets the SRC with a mediator. Students, the SRC, management, NSFAS and Sasria all see the same status.

Two extras: a **Bridge Fund** releases food support when an NSFAS payment runs 5 days late, co-funded by Sasria as prevention. **Know the Cost** talks at registration show students who pays for a fire.

## Repository layout

```
eduvators-tvet-pulse/
├── data/
│   ├── raw/          # place the original ISS file here (see "Get the raw data")
│   ├── sasria_raw/   # the five Sasria datasets (simulated): copy the organisers' data/ folder here
│   ├── processed/    # cleaned datasets used by the notebooks
│   └── reference/    # town-level map locations and province borders (Natural Earth)
├── notebooks/
│   ├── 01_data_understanding.ipynb          # load, describe and quality-check the data
│   ├── 02_exploration_visualisation.ipynb   # 10 questions, 12 charts incl. map and flow chart (submission 3)
│   ├── 03_models_and_results.ipynb          # two models, tests and results (submission 4)
│   └── 04_sasria_data_exploration.ipynb     # clean and explore the five Sasria datasets (submission 3)
├── scripts/          # scripts that build the processed data
├── figures/          # charts saved by notebooks 02 and 03
├── models/           # the trained report labeller (joblib file)
├── results/          # model scores as JSON
├── docs/             # submission documents, incl. the EDA summary PDF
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

Datasets 1 to 4 are real, and every row carries a source link. Dataset 5 is simulated by the organisers: we read the Sasria files for patterns only, and every chart from these files carries the simulated-data notice. The grievances file holds about 237 MB, above the GitHub limit, so the Sasria data files stay out of this repository. Copy the organisers' `data/` folder into `data/sasria_raw/` before you run notebook 04. We rejected two public GitHub "protest" datasets because scripts had generated them.

**Verification flag:** `page` means we checked the row on the full source. `excerpt` means we read the row in a news excerpt only. On 7 December 2026 we rechecked every figure and event named in our report: 11 of 47 events and 4 of 5 payment notices now carry `page`.

## How to run

```bash
# 1. Install the libraries
pip install -r requirements.txt

# 2. Open the notebooks and run them in order
jupyter notebook notebooks/
```

Run the notebooks in order: 01, 02, then 03. Notebook 03 takes about one minute and saves the model to `models/` and the scores to `results/`.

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

## Key findings so far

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

| | Model 1: Report labeller | Model 2: Escalation risk |
|---|---|---|
| Data | 855 ISS protest reports, duplicates removed | 47 student protests |
| Model | TF-IDF + logistic regression | Regularised logistic regression, 5 features |
| Testing | Locked 20% test set + 5-fold cross-validation, grouped so the same text never sits in training and test | Leave-one-out + permutation test |
| Result | 81% accuracy, ROC-AUC 0.88 on 171 unseen test reports (guessing: 55%) | ROC-AUC 0.56, p = 0.41: no reliable prediction yet |
| What we learned | Report wording reliably shows violence | NSFAS failures start protests but rarely destructive ones (2 of 15). Governance disputes led to arson in 3 of 3 cases. |

Model 1 now measures whether the Complaint Clock works: the share of protests which stay peaceful, per campus and month. Model 2 failed to predict, so we built the solution on causes.

## Limitations

- 15 TVET events show a pattern but prove nothing yet.
- News covers violent and urban protests more often.
- The ISS reports date from 2013 to 2014.
- The Sasria datasets are simulated. Their patterns show associations, never proven causes.
- 36 of 47 events rest on one news excerpt each.

## Submissions

| No. | Submission | Due | Status |
|---|---|---|---|
| 1 | Ideas | Mon 7 Dec | Done |
| 2 | Proposed Solution and Data Understanding | Mon 7 Dec, 20:00 | Done (`docs/`) |
| 3 | Data Exploration and Visualisation | Tue 8 Dec, 20:00 | Notebooks 01, 02 and 04, `docs/Submission3_EDA_Summary.pdf` |
| 4 | Models and Results | Wed 9 Dec, 20:00 | Notebook 03 |

"""Remove duplicate and contradictory rows from the processed data.

What this script removes, and why:

1. ISS protest reports (train_iss_ppvm_2013_2014.csv)
   a. Contradictory labels: the same report (same text, date and province)
      appears twice, once labelled violent and once peaceful. We cannot tell
      which label is right, so we drop every copy.
   b. True duplicates: identical text, date, province, metro flag and protest
      type. We keep the first copy and drop the rest.
   Reports with the same text in a DIFFERENT province or on a different date
   stay: ISS logs one record per place, so a national strike appears once per
   province. Notebook 03 keeps these groups together when it splits data for
   testing, so the same text never sits in both training and test data.

2. University event file (protest_events.csv)
   Row E32 describes the same Durban TVET protest as T15 in the TVET file.
   The combined file already drops E32. We remove E32 here too.

Every removed row goes to data/processed/removed_rows_log.csv with its reason.
The script is safe to run twice: a second run removes nothing.

Run from the repo root, after build_training_data.py and build_dataset.py:
    python scripts/clean_duplicates.py
"""
from pathlib import Path

import pandas as pd

D = Path(__file__).resolve().parent.parent / "data" / "processed"
LOG = D / "removed_rows_log.csv"
log = []

# ---------------------------------------------------------------- 1. ISS reports
iss = pd.read_csv(D / "train_iss_ppvm_2013_2014.csv")
n_before = len(iss)
iss["_text"] = iss["description"].fillna("").str.strip().str.lower()

# a. Same report with contradictory labels: drop every copy
same_report = ["_text", "start_date", "province"]
conflict = iss.groupby(same_report)["violent"].transform("nunique") > 1
for _, r in iss[conflict].iterrows():
    log.append({"file": "train_iss_ppvm_2013_2014.csv", "row_id": r["iss_id"],
                "reason": "same report labelled both violent and peaceful", "description": r["description"][:120]})
iss = iss[~conflict]

# b. True duplicates: keep the first copy
dup = iss.duplicated(["_text", "start_date", "province", "metro", "protest_type"], keep="first")
for _, r in iss[dup].iterrows():
    log.append({"file": "train_iss_ppvm_2013_2014.csv", "row_id": r["iss_id"],
                "reason": "exact duplicate of an earlier report", "description": r["description"][:120]})
iss = iss[~dup].drop(columns="_text")
iss.to_csv(D / "train_iss_ppvm_2013_2014.csv", index=False)
print(f"ISS reports: {n_before} -> {len(iss)} ({n_before - len(iss)} removed)")

# ---------------------------------------------------------------- 2. University events
uni = pd.read_csv(D / "protest_events.csv")
drop = uni["event_id"] == "E32"
for _, r in uni[drop].iterrows():
    log.append({"file": "protest_events.csv", "row_id": r["event_id"],
                "reason": "same protest as T15 in tvet_protest_events.csv", "description": str(r["institution"])})
uni[~drop].to_csv(D / "protest_events.csv", index=False)
print(f"University events: {len(uni)} -> {(~drop).sum()}")

# ---------------------------------------------------------------- log
if log:
    new = pd.DataFrame(log)
    if LOG.exists():
        new = pd.concat([pd.read_csv(LOG), new]).drop_duplicates(["file", "row_id"])
    new.to_csv(LOG, index=False)
print(f"Log: {LOG.name} ({len(pd.read_csv(LOG)) if LOG.exists() else 0} rows)")

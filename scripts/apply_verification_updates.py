"""Apply the team's source rechecks of 7 December 2026 to the processed data.

Why this script exists:
    build_training_data.py rebuilds the event tables from hand-coded values,
    and those values carry the original "excerpt" verification flags.
    Run this script after build_training_data.py so the rechecks are not lost.

What it does:
    Marks the events and payment notices we rechecked against the full source
    as verification = "page", and adds a dated note to each event.

Run from the repo root:
    python scripts/apply_verification_updates.py
"""
from pathlib import Path

import pandas as pd

# Folder with the processed CSV files
D = Path(__file__).resolve().parent.parent / "data" / "processed"

# Events the report names, rechecked on 7 December 2026
RECHECKED_EVENTS = {"T03", "T04", "T09", "T13", "T14", "T15", "E18", "E22", "E30"}
# NSFAS payment notices confirmed against government or media statements
RECHECKED_NOTICES = {"P02", "P03", "P04", "P05"}
NOTE = "rechecked against source on 2026-12-07"

# 1. Event tables: set the flag and add the note once
for name in ["student_protest_events_all.csv", "tvet_protest_events.csv", "protest_events.csv"]:
    df = pd.read_csv(D / name)
    hit = df.event_id.isin(RECHECKED_EVENTS)
    df.loc[hit, "verification"] = "page"
    notes = df.loc[hit, "notes"].fillna("").astype(str)
    df.loc[hit, "notes"] = [n if NOTE in n else (n.rstrip(". ") + "; " + NOTE).lstrip("; ") for n in notes]
    df.to_csv(D / name, index=False)
    print(f"{name}: {hit.sum()} rows marked, {(df.verification == 'page').sum()} of {len(df)} now 'page'")

# 2. Payment notices
pay = pd.read_csv(D / "nsfas_tvet_payment_events.csv")
pay.loc[pay.notice_id.isin(RECHECKED_NOTICES), "verification"] = "page"
pay.to_csv(D / "nsfas_tvet_payment_events.csv", index=False)
print("nsfas_tvet_payment_events.csv:", pay.verification.value_counts().to_dict())

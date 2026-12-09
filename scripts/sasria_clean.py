"""Load and clean the five Sasria datasets supplied for the DIRISA challenge.

Notebook 04 explains every cleaning rule step by step. This module holds the same rules,
so notebook 03 (Model 3) starts from exactly the same clean data.

The Sasria datasets are SIMULATED by the organisers: patterns only, never real events.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import pandas.api.types as pt

# Spelling mistakes the organisers planted in category values, and the correct spelling
TYPOS = {
    "campus_setting": {"Pri-urban": "Peri-urban"},
    "suggested_improvements": {
        "SIMULATED: Explain rporting channels": "SIMULATED: Explain reporting channels",
        "SIMULATED: Shar progress regularly": "SIMULATED: Share progress regularly",
        "SIMULATED: Offr accessible workshops": "SIMULATED: Offer accessible workshops",
        "SIMULATED: Crate joint forums": "SIMULATED: Create joint forums",
        "SIMULATED: Provid multilingual materials": "SIMULATED: Provide multilingual materials",
        "SIMULATED: Publish rpair timelines": "SIMULATED: Publish repair timelines",
        "SIMULATED: Clarify funding procsses": "SIMULATED: Clarify funding processes",
    },
}


def clean(df, id_col):
    """Trim text, fix dates, money, yes/no values, spellings and negatives, then drop duplicates."""
    df = df.copy()
    for col in df.columns:
        if not (pt.is_object_dtype(df[col]) or pt.is_string_dtype(df[col])):
            continue
        s = df[col].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)
        filled = s.dropna()
        if len(filled) and filled.str.fullmatch(r"R ?[\d,]+(\.\d+)?|-?\d+(\.\d+)?").mean() > 0.9:
            df[col] = pd.to_numeric(s.str.replace(r"[R ,]", "", regex=True), errors="coerce")
            continue
        if "date" in col or col == "reporting_month":
            day_first = s.str.contains(r"^\d\d/", na=False)
            year_first = pd.to_datetime(s.where(~day_first).str[:10].str.replace("/", "-"), format="%Y-%m-%d", errors="coerce")
            df[col] = year_first.fillna(pd.to_datetime(s.where(day_first), format="%d/%m/%Y", errors="coerce"))
            continue
        lower = s.str.casefold()
        if len(filled) and set(lower.dropna().unique()) <= {"true", "false"}:
            df[col] = lower.map({"true": True, "false": False})
            continue
        if lower.nunique() < 200:
            df[col] = lower.map(s.groupby(lower).agg(lambda x: x.value_counts().index[0]))
        else:
            df[col] = s
        if col in TYPOS:
            df[col] = df[col].replace(TYPOS[col])
    for col in df.select_dtypes("number").columns:
        df.loc[df[col] < 0, col] = np.nan
    df = df.drop_duplicates()
    return df.drop_duplicates(subset=id_col, keep="first").reset_index(drop=True)


def source(raw_dir, name):
    """Use the organisers' original file when present, else the compressed copy kept on GitHub (.gz)."""
    raw_dir = Path(raw_dir)
    return raw_dir / name if (raw_dir / name).exists() else raw_dir / (name + ".gz")


def load_all(raw_dir):
    """Read and clean all five files. Returns incidents, claims, survey, grievances, operations."""
    incidents = clean(pd.read_csv(source(raw_dir, "protest_incidents.csv"), sep=";", low_memory=False), "event_id")
    claims = clean(pd.read_csv(source(raw_dir, "sasria_claims.csv"), low_memory=False), "claim_line_id")
    survey = clean(pd.read_csv(source(raw_dir, "student_awareness_survey.csv"), sep=";", low_memory=False), "response_id")
    grievances = clean(pd.read_json(source(raw_dir, "student_grievances.jsonl"), lines=True), "grievance_id")
    ops = pd.read_excel(source(raw_dir, "university_operations.xlsx"))
    ops["row_key"] = ops["campus_id"].astype(str) + "|" + ops["reporting_month"].astype(str).str[:10]
    operations = clean(ops, "row_key")
    return incidents, claims, survey, grievances, operations


def financial_year(dates):
    """Sasria's financial year runs April to March: 15 May 2023 falls in 2023/24."""
    start = np.where(dates.dt.month >= 4, dates.dt.year, dates.dt.year - 1)
    start = pd.Series(start, index=dates.index)
    return start.astype(str) + "/" + ((start + 1) % 100).astype(str).str.zfill(2)

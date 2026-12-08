"""First-pass analysis of the Two Fuses seed dataset. Prints the numbers used in the plan."""
import json
from pathlib import Path

import pandas as pd

D = Path(__file__).resolve().parent.parent / "data" / "processed"
ev = pd.read_csv(D / "protest_events.csv")
nat = pd.read_csv(D / "national_funding_indicators.csv")
out = {}

out["n_events"] = len(ev)
out["years"] = sorted(ev.year.unique().tolist())
out["n_2025_2026"] = int((ev.year >= 2025).sum())

# 1. Fuse split, all years and 2025-26
out["fuse_all"] = ev.fuse.value_counts().to_dict()
recent = ev[ev.year >= 2025]
out["fuse_2025_26"] = recent.fuse.value_counts().to_dict()

# 2. Escalation by fuse
tab = pd.crosstab(ev.fuse, ev.escalation_max)
out["escalation_by_fuse"] = {f: {int(k): int(v) for k, v in row.items()} for f, row in tab.iterrows()}
ev["damage"] = ev.escalation_max >= 3
ev["arson"] = ev.escalation_max == 4
g = ev.groupby("fuse").agg(n=("event_id", "size"), damage=("damage", "sum"), arson=("arson", "sum"), mean_esc=("escalation_max", "mean"))
out["damage_by_fuse"] = g.round(2).to_dict(orient="index")

# 3. Who sets the rule: NSFAS vs institution, among A and B
ab = ev[ev.fuse.isin(["A", "B"])]
out["affected_group_A_B"] = pd.crosstab(ab.fuse, ab.affected_group).to_dict(orient="index")

# 4. Season
out["season_by_fuse"] = pd.crosstab(ev.season, ev.fuse).to_dict(orient="index")
out["fuseB_months"] = ev[ev.fuse == "B"].month.value_counts().sort_index().to_dict()
out["fuseA_months"] = ev[ev.fuse == "A"].month.value_counts().sort_index().to_dict()

# 5. Leadership vs escalation
def lead(x):
    x = str(x).lower()
    if x.startswith("src-led") or x.startswith("src and"):
        return "SRC-led"
    if x.startswith("not src") or "unaffiliated" in x or "disputed" in x or "unknown" in x or x.startswith("unclear"):
        return "unclear / disputed / not SRC"
    return "other student group"
ev["lead_group"] = ev.leadership.map(lead)
lg = ev.groupby("lead_group").agg(n=("event_id", "size"), damage=("damage", "sum"), arson=("arson", "sum"), mean_esc=("escalation_max", "mean"))
out["leadership"] = lg.round(2).to_dict(orient="index")
out["leadership_events"] = ev.groupby("lead_group").event_id.apply(list).to_dict()

# 6. Buildings: admin targeted among arson events
arson = ev[ev.arson][["event_id", "institution", "year", "fuse", "buildings_or_assets_hit"]]
out["arson_events"] = arson.to_dict(orient="records")
out["arson_admin_hits"] = int(arson.buildings_or_assets_hit.str.contains("admin", case=False).sum())

# 7. Cost equivalents
fund = 3_800_000_000 / 31_884
out["missing_middle_cost_per_student"] = round(fund)
for name, lo, hi in [("Fort Hare 2025", 250e6, 500e6), ("UJ auditorium 2016", 100e6, 100e6), ("FeesMustFall DHET", 600e6, 600e6)]:
    out[f"equiv_{name}"] = {
        "missing_middle_students_low": round(lo / fund), "missing_middle_students_high": round(hi / fund),
        "nsfas_bed_years_low": round(lo / 45000), "nsfas_bed_years_high": round(hi / 45000),
    }

print(json.dumps(out, indent=1, default=str))
(D.parent / "analysis_output.json").write_text(json.dumps(out, indent=1, default=str))

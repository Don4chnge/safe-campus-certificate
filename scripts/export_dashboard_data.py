"""Export the numbers the Safe Campus demo dashboard shows, from the notebook results and the Sasria data.

Run after notebook 03:  python scripts/export_dashboard_data.py
Writes demo/dashboard_data.json. The Sasria datasets are SIMULATED by the organisers.
"""
import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from sasria_clean import financial_year, load_all  # noqa: E402

WINDOW = ["2023/24", "2024/25", "2025/26"]
incidents, claims, survey, grievances, operations = load_all(ROOT / "data" / "sasria_raw" / "data")

ranges = pd.read_csv(ROOT / "results" / "model3_luck_ranges_2023_2026.csv")
cy = pd.read_csv(ROOT / "results" / "model3_campus_year_expected.csv")
cy = cy[cy["fy"].isin(WINDOW)]
per = cy.groupby("campus_id").agg(how_often=("expected_how_often", "mean"), how_big=("expected_how_big_m", "mean"),
                                  expected_raw=("expected_m", "sum"), students=("students", "mean"),
                                  excl=("excl_rate", "mean"), delay=("delay_days", "mean"),
                                  setting=("setting", "first"), utype=("utype", "first"))

ops = operations.assign(fy=financial_year(operations["reporting_month"]))
ops = ops[ops["fy"].isin(WINDOW)]
province = ops.groupby("campus_id")["province"].first()
mediation = ops.groupby("campus_id")["mediation_services_available"].mean()

inc = incidents.assign(fy=financial_year(incidents["event_start_date"]))
inc = inc[inc["fy"].isin(WINDOW)]
engaged = inc.groupby(["campus_id", "fy"])["prior_engagement_held"].mean().groupby("campus_id").mean()   # mean of yearly shares, as in notebook 03
protests = inc.groupby("campus_id").size()

g = grievances.assign(fy=financial_year(grievances["date_reported"]))
g = g[g["fy"].isin(WINDOW)]
g["days"] = (g["first_engagement_date"] - g["date_reported"]).dt.days
on_time = g.groupby("campus_id")["days"].apply(lambda d: float((d <= 14).mean()))   # no engagement counts as late

s = survey.assign(fy=financial_year(survey["survey_date"]))
s = s[s["fy"].isin(WINDOW)]
sv = s.groupby("campus_id").agg(campaign=("awareness_campaign_attended", "mean"), channel=("grievance_channel_awareness", "mean"),
                                dialogue=("willingness_to_participate_in_dialogue", "mean"), trust_src=("trust_in_src_score", "mean"),
                                trust_mgmt=("trust_in_management_score", "mean"), responses=("response_id", "size"))

d = ranges.set_index("campus_id").join(per).join(province).join(mediation.rename("mediation")).join(engaged.rename("engaged")) \
    .join(protests.rename("protests")).join(on_time.rename("on_time")).join(sv)
cut = d["engaged"].quantile(2 / 3)
d["pool"] = d["engaged"] >= cut          # demo pool: the third of campuses with the most engagement (as in notebook 03, C12)

# Demo thresholds for the measures held in the simulated data, set near each measure's middle value
T_ON_TIME, T_MEDIATION, T_CAMPAIGN = 0.70, 0.75, 0.50
print("on-time share: median", round(d["on_time"].median(), 3), "| mediation share median", round(d["mediation"].median(), 3),
      "| campaign median", round(d["campaign"].median(), 3))

campuses = []
for cid, r in d.sort_values(["university", "campus"]).iterrows():
    campuses.append({
        "id": cid, "uni": r["university"], "name": r["campus"], "prov": r["province"], "setting": r["setting"], "type": r["utype"],
        "exp": round(r["expected"], 2), "lo": round(r["luck low"], 2), "hi": round(r["luck high"], 2), "act": round(r["actual"], 2),
        "raw": round(r["expected_raw"], 2), "often": round(r["how_often"], 2), "big": round(r["how_big"], 3),
        "students": int(round(r["students"])), "excl": round(r["excl"], 4), "delay": round(r["delay"], 1),
        "eng": round(r["engaged"], 3), "protests": int(r["protests"]), "pool": bool(r["pool"]),
        "onTime": round(r["on_time"], 3), "med": round(r["mediation"], 3), "camp": round(r["campaign"], 3),
        "chan": round(r["channel"], 3), "dial": round(r["dialogue"], 3), "tSrc": round(r["trust_src"], 2),
        "tMgmt": round(r["trust_mgmt"], 2), "resp": int(r["responses"])})

res = json.loads((ROOT / "results" / "model_results.json").read_text())
m3 = res["model_3_expected_damage"]

model1 = joblib.load(ROOT / "models" / "model1_report_labeller.joblib")
vec = model1.named_steps["features"].named_transformers_["text"]
lr = model1.named_steps["model"]
words = {w: [round(float(vec.idf_[i]), 4), round(float(lr.coef_[0][i]), 4)] for w, i in vec.vocabulary_.items()}

out = {
    "window": WINDOW, "thresholds": {"onTime": T_ON_TIME, "med": T_MEDIATION, "camp": T_CAMPAIGN},
    "campuses": campuses,
    "engagement": m3["engagement_check_actual_pct_of_expected"],
    "luckByGroup": m3["luck_by_group_size"],
    "business": m3["business_case_if_all_engage_like_top_third"],
    "coverage": m3["luck_range_coverage"],
    "test": m3["test_results"],
    "model1": {"intercept": round(float(lr.intercept_[0]), 4), "words": words,
               "accuracy": res["model_1_report_labeller"]["test_set"]["accuracy"], "auc": res["model_1_report_labeller"]["test_set"]["ROC-AUC"]},
}
(ROOT / "demo").mkdir(exist_ok=True)
(ROOT / "demo" / "dashboard_data.json").write_text(json.dumps(out, separators=(",", ":")))
pool = d[d["pool"]]; other = d[~d["pool"]]
print(f"campuses {len(campuses)} | pool {len(pool)} at {pool['actual'].sum() / pool['expected_raw'].sum():.3f} | "
      f"others at {other['actual'].sum() / other['expected_raw'].sum():.3f}")
print("passing: on time", int((d['on_time'] >= T_ON_TIME).sum()), "| mediation", int((d['mediation'] >= T_MEDIATION).sum()),
      "| campaign", int((d['campaign'] >= T_CAMPAIGN).sum()))
print("bytes", (ROOT / "demo" / "dashboard_data.json").stat().st_size)

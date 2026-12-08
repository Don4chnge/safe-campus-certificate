"""Build the real training and feature tables for the TVET early-warning project.

Inputs (real data only):
  - ISS Protest and Public Violence Monitor sample, 2013-2014 (876 coded events),
    as republished in github.com/Malalane/protest_case_study (saprotest.csv).
    Path passed as argv[1]; the file is read as data, never executed.
  - Hand-coded events and NSFAS payment notices from cited news and government pages (below).
Outputs (data/):
  - train_iss_ppvm_2013_2014.csv
  - tvet_protest_events.csv
  - student_protest_events_all.csv  (universities + TVET, same columns)
  - nsfas_tvet_payment_events.csv
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data" / "processed"
src = Path(sys.argv[1])

# ---------- 1. ISS PPVM sample ----------
PROV = {1: "Eastern Cape", 2: "Free State", 3: "Gauteng", 4: "Northern Cape", 5: "North West",
        6: "KwaZulu-Natal", 7: "Mpumalanga", 8: "Limpopo", 9: "Western Cape"}
iss = pd.read_csv(src, low_memory=False, encoding_errors="replace")
out = pd.DataFrame({
    "iss_id": iss.ISSID,
    "start_date": pd.to_datetime(iss.Start_Date, format="%m/%d/%Y", errors="coerce").dt.date,
    "end_date": pd.to_datetime(iss.End_Date, format="%m/%d/%Y", errors="coerce").dt.date,
    "province": iss.Province.map(PROV),
    "municipality": iss.Municipality_metro,
    "town": iss.TownCity_Name,
    "place": iss.Suburbareaplacename,
    "police_station": iss.Police_Station,
    "latitude": iss.Latitude,
    "longitude": iss.Longitude,
    "metro": iss.Metro,
    "rural": iss.Rural.where(iss.Rural >= 0),
    "protest_type": iss.type,
    "range_code": iss.Rangecode,
    "violent": iss.violent.astype(int),
    "description": iss.Reasonforprotest.fillna("").str.strip(),
})
edu = out.description.str.contains(r"student|universit|college|tvet|\bfet\b|learner|school|nsfas|fees", case=False)
out["education_related"] = ((out.protest_type == "Education related") | edu).astype(int)
out["source"] = "ISS Protest and Public Violence Monitor (sample, 2013-14), via github.com/Malalane/protest_case_study"
out.to_csv(D / "train_iss_ppvm_2013_2014.csv", index=False)
print("ISS rows", len(out), "| violent share", round(out.violent.mean(), 3), "| education-related", int(out.education_related.sum()))

# ---------- 2. TVET protest events (same columns as protest_events.csv) ----------
uni = pd.read_csv(D / "protest_events.csv")
cols = list(uni.columns)
LABEL = {0: "peaceful", 1: "disruption", 2: "confrontation", 3: "property damage", 4: "arson of buildings"}


def season(m):
    return "registration (Jan-Mar)" if m <= 3 else ("mid-year (Apr-Aug)" if m <= 8 else "fee-setting and exams (Sep-Dec)")


T = []


def tv(**k):
    T.append(k)


tv(event_id="T01", start_date="2016-07-01", date_precision="week", institution="Ehlanzeni TVET College", campus="Mbombela CBD offices", province="Mpumalanga",
   fuse="Other", trigger_category="unclear", primary_trigger="Sit-in; grievance not stated in excerpt", affected_group="unclear", escalation_max=4,
   buildings_or_assets_hit="part of the college offices burnt", leadership="unclear",
   source_url="https://www.pressreader.com/south-africa/sowetan/20160705/281509340505878", verification="excerpt", notes="Sowetan 5 Jul 2016: sit-in 'on Friday'.")
tv(event_id="T02", start_date="2018-04-17", date_precision="day", institution="Msunduzi TVET College", campus="Pietermaritzburg", province="KwaZulu-Natal",
   fuse="A", trigger_category="NSFAS accommodation", primary_trigger="Demand that accommodation fees be paid", affected_group="NSFAS-funded", escalation_max=2,
   buildings_or_assets_hit="administrative offices occupied", police_force_used="rubber bullets and teargas", leadership="unclear",
   source_url="https://www.news24.com/SouthAfrica/News/police-fire-rubber-bullets-at-pietermaritzburg-students-20180417", verification="excerpt")
tv(event_id="T03", start_date="2018-05-18", date_precision="day", institution="Maluti TVET College", campus="Bethlehem (central office)", province="Free State",
   fuse="Other", trigger_category="student governance", primary_trigger="Demand that the principal step down over corruption claims; poor buildings; NSFAS funds", affected_group="both", escalation_max=4,
   buildings_or_assets_hit="central office and offices; 5 vehicles (petrol bombs)", damage_rand_low=15000000, damage_rand_high=15000000, damage_note="Estimated R15m (DA statement)",
   campus_closed_or_online="yes - 7 weeks without teaching", leadership="SRC voiced demands", source_url="https://www.da.org.za/2018/05/maluti-tvet-main-campus-burned-down-by-protesting-students",
   source_2_url="https://citizen.co.za/news/south-africa/maluti-tvet-students-up-in-arms-over-graft-claims", verification="excerpt", notes="Classes interrupted since March 2018.")
tv(event_id="T04", start_date="2021-03-23", date_precision="day", institution="Gert Sibande TVET College", campus="Ermelo", province="Mpumalanga",
   fuse="Other", trigger_category="unclear", primary_trigger="Unmet promises after memorandum of 15 Mar 2021", affected_group="unclear", escalation_max=2,
   buildings_or_assets_hit="rubbish set alight", arrests="67", police_force_used="rubber bullets", leadership="students and SASCO",
   source_url="https://citizen.co.za/ridge-times/news-headlines/2021/03/26/police-and-students-from-gert-sibande-tvet-college-in-ermelo-face-off", verification="excerpt",
   notes="Memorandum handed over 8 days before escalation.")
tv(event_id="T05", start_date="2023-02-14", date_precision="day", institution="uMfolozi TVET College", campus="Esikhaleni", province="KwaZulu-Natal",
   fuse="Other", trigger_category="accommodation conditions", primary_trigger="Water shortages since classes started two weeks earlier", affected_group="residence students", escalation_max=3,
   buildings_or_assets_hit="college vehicle and water tank torched", leadership="unclear",
   source_url="https://m.motoring.co.za/dailynews/news/protesting-students-torch-college-vehicle-and-jojo-tank-bf6ec8cb-b3f7-48c4-8df4-3263b9721f12", verification="excerpt")
tv(event_id="T06", start_date="2023-02-28", date_precision="day", institution="Capricorn TVET College", campus="Seshego", province="Limpopo",
   fuse="Other", trigger_category="unclear", primary_trigger="College 'refusing to listen' to grievances", affected_group="unclear", escalation_max=3,
   buildings_or_assets_hit="vehicle set alight; buildings and entrance block damaged", arrests="4", leadership="student organisation (EFF Students Command member quoted)",
   source_url="https://www.citizen.co.za/review-online/news-headlines/local-news/2023/03/02/seshego-tvet-students-released-on-warning-after-protest/", source_2_url="https://citizen.co.za/review-online/?p=489739", verification="excerpt")
tv(event_id="T07", start_date="2023-08-14", date_precision="day", institution="uMfolozi TVET College", campus="eShowe", province="KwaZulu-Natal",
   fuse="Other", trigger_category="accommodation conditions", primary_trigger="Food and water at residence", affected_group="residence students", escalation_max=2,
   buildings_or_assets_hit="", police_force_used="police dispersed crowd", campus_closed_or_online="yes - closed", leadership="unclear",
   source_url="https://citizen.co.za/zululand-observer/?p=286101", verification="excerpt", notes="Campus manager allegedly slapped.")
tv(event_id="T08", start_date="2024-04-18", date_precision="day", institution="Thekwini TVET College", campus="Asherville", province="KwaZulu-Natal",
   fuse="A", trigger_category="NSFAS funding delay", primary_trigger="Range of NSFAS issues", affected_group="NSFAS-funded", escalation_max=2,
   injuries_reported="3 (2 staff, 1 student)", leadership="unclear",
   source_url="https://ewn.co.za/2024/04/18/three-people-injured-during-protest-at-ethekwini-college-campus", verification="excerpt")
tv(event_id="T09", start_date="2025-06-04", date_precision="day", institution="Northern Cape Urban TVET College", campus="Kimberley (Long Street offices)", province="Northern Cape",
   fuse="A", trigger_category="NSFAS allowance delay", primary_trigger="Delays in NSFAS payments", affected_group="NSFAS-funded", escalation_max=4,
   buildings_or_assets_hit="college offices set alight", leadership="unclear",
   source_url="https://dfa.co.za/news/2025-06-04-protesters-torch-northern-cape-tvet-college-offices", source_2_url="https://www.da.org.za/2025/06/da-condemns-burning-of-nc-urban-tvet-offices-over-nsfas-payment-failures", verification="excerpt")
tv(event_id="T10", start_date="2025-07-29", date_precision="day", institution="Ekurhuleni West TVET College", campus="Germiston", province="Gauteng",
   fuse="A", trigger_category="NSFAS allowance delay", primary_trigger="Months of unpaid or short-paid NSFAS tuition and allowances", affected_group="NSFAS-funded", escalation_max=1,
   campus_closed_or_online="class boycott", leadership="unclear (hundreds of students; 48-hour ultimatum)",
   source_url="https://groundup.org.za/article/students-march-in-germiston-over-unpaid-nsfas-fees/", verification="excerpt", notes="Article dated 29 Jul 2025; protest on 'Tuesday'.")
tv(event_id="T11", start_date="2026-02-12", date_precision="week", institution="Multiple TVET colleges (SASCO march)", campus="Pretoria", province="Gauteng",
   fuse="A", trigger_category="NSFAS allowance delay", primary_trigger="Unpaid TVET meal and accommodation allowances", affected_group="NSFAS-funded", escalation_max=0,
   leadership="student organisation (SASCO)", source_url="https://www.enca.com/videos/nsfas-crisis-students-complain-being-sidelined", verification="excerpt")
tv(event_id="T12", start_date="2026-03-20", date_precision="week", institution="Ehlanzeni TVET College", campus="Mapulaneng (Acornhoek)", province="Mpumalanga",
   fuse="Other", trigger_category="accommodation conditions", primary_trigger="Shortage of study materials, unreliable water, rising 2026 registration fees", affected_group="both", escalation_max=1,
   leadership="unclear", source_url="https://iol.co.za/news/2026-03-22-tvet-students-demand-dignity-and-support-on-human-rights-day/", verification="excerpt", notes="Escalation level not described; coded 1.")
tv(event_id="T13", start_date="2026-08-05", date_precision="day", institution="South Cape TVET College", campus="George", province="Western Cape",
   fuse="A", trigger_category="NSFAS allowance delay", primary_trigger="Second-semester allowance not paid", affected_group="NSFAS-funded", escalation_max=0,
   leadership="unclear", source_url="https://www.georgeherald.com/News/Article/Local-News/nsfas-issues-circular-over-2nd-semester-student-allowances-202609090129", verification="excerpt", notes="Students went to George police station to lay a complaint.")
tv(event_id="T14", start_date="2026-09-02", date_precision="day", institution="South Cape TVET College", campus="George", province="Western Cape",
   fuse="A", trigger_category="NSFAS allowance delay", primary_trigger="Second-semester allowance still unpaid; July payment moved to October", affected_group="NSFAS-funded", escalation_max=2,
   buildings_or_assets_hit="road blocked with tyres and rocks", leadership="unclear",
   source_url="https://www.georgeherald.com/News/Article/Local-News/nsfas-issues-circular-over-2nd-semester-student-allowances-202609090129", verification="excerpt", notes="Second protest in four weeks: escalated from 0 to 2.")
tv(event_id="T15", start_date="2026-11-25", date_precision="day", institution="Elangeni, Thekwini and Coastal KZN TVET colleges", campus="Durban CBD", province="KwaZulu-Natal",
   fuse="A", trigger_category="NSFAS allowance delay", primary_trigger="Final 2026 NSFAS TVET payment postponed; TVET budget line depleted", affected_group="NSFAS-funded", escalation_max=0,
   leadership="students of three colleges; SATVETSA demands", source_url="https://allafrica.com/stories/202611260502.html",
   source_2_url="https://www.timeslive.co.za/news/south-africa/2026-11-24-tvet-student-body-demands-final-2026-payments-after-repeated-delays/", verification="excerpt", notes="Replaces university-file row E32 (same event).")

tv_df = pd.DataFrame(T)
tv_df["institution_type"] = "TVET college"
tv_df["rule_set_by"] = tv_df.fuse.map({"A": "NSFAS", "Other": ""})
for c in cols:
    if c not in tv_df:
        tv_df[c] = ""
d = pd.to_datetime(tv_df.start_date)
tv_df["year"], tv_df["month"] = d.dt.year, d.dt.month
tv_df["season"] = tv_df.month.map(season)
tv_df["escalation_label"] = tv_df.escalation_max.map(LABEL)
tv_df = tv_df[cols]
tv_df.to_csv(D / "tvet_protest_events.csv", index=False)

uni2 = uni[uni.event_id != "E32"].copy()  # E32 is the same Durban TVET march as T15
uni2["sector"] = "university"
tv_df2 = tv_df.copy()
tv_df2["sector"] = "TVET"
allv = pd.concat([uni2, tv_df2], ignore_index=True).sort_values("start_date")
allv.to_csv(D / "student_protest_events_all.csv", index=False)
print("TVET events", len(tv_df), "| all student events", len(allv))

# ---------- 3. NSFAS TVET payment notices ----------
pay = pd.DataFrame([
    ["P01", "2026-02-13", "TVET (national)", "allowances unpaid", "Students report unpaid meal and accommodation allowances; SASCO march", "", "", "https://www.enca.com/videos/nsfas-crisis-students-complain-being-sidelined", "excerpt"],
    ["P02", "2026-04-17", "TVET (national)", "payment made", "Allowances disbursed as committed", 203653, 621000000, "https://www.gov.za/news/media-statements/nsfas-allowance-payments-tvet-colleges-23-apr-2026", "excerpt"],
    ["P03", "2026-09-09", "South Cape TVET College", "payment rescheduled", "July 2026 allowance moved to October; second-semester students get 5 months of allowances", "", "", "https://www.georgeherald.com/News/Article/Local-News/nsfas-issues-circular-over-2nd-semester-student-allowances-202609090129", "excerpt"],
    ["P04", "2026-11-17", "TVET (national)", "payment postponed", "Final 2026 TVET payment scheduled for 17 Nov, moved to 19 Nov, then postponed: TVET allowance budget line depleted", "", "", "https://allafrica.com/stories/202611260502.html", "excerpt"],
    ["P05", "2026-11-25", "TVET (national)", "budget reallocated", "NSFAS Board approved reallocation to pay final 2026 TVET allowances (no payment date given)", "", "", "https://www.sanews.gov.za/node/85886", "excerpt"],
], columns=["notice_id", "date", "scope", "status", "detail", "students_paid", "amount_rand", "source_url", "verification"])
pay.to_csv(D / "nsfas_tvet_payment_events.csv", index=False)
print("payment notices", len(pay))

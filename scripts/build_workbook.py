"""Package the CSVs into one Excel workbook with a README and data dictionary."""
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data" / "processed"
XLSX = D / "TVET_Pulse_Datathon_Dataset.xlsx"

readme = [
    ["Two Fuses: South African student protest seed dataset (v1, 6 Dec 2026)"],
    [""],
    ["What it is", "A hand-coded set of 47 student protest events (32 university, 15 TVET, 2015 to 2026) plus funding, debt and damage figures, built for the DIRISA Student Datathon Challenge 2026."],
    ["Core idea", "Fuse A = NSFAS payment/funding problems. Fuse B = the institution's own fee and debt rules, which fall hardest on self-funded and missing-middle students. Other = governance, accommodation conditions, safety/justice, unclear."],
    ["Sheets", "protest_events (32 university events), tvet_protest_events (15), student_events_all (47 events: 32 university + 15 TVET), nsfas_tvet_payments, train_iss_ppvm_2013_14 (855 labelled ISS protest reports after removing 21 duplicate or contradictory rows), institution_context, national_funding_indicators, damage_and_insurance_costs, data_dictionary"],
    ["Training data", "train_iss_ppvm_2013_14: real ISS Protest and Public Violence Monitor sample (Jan 2013-Mar 2014), republished at github.com/Malalane/protest_case_study. Label = violent (1) / peaceful (0). Cite ISS as the original source."],
    ["Escalation scale", "0 peaceful | 1 disruption | 2 confrontation (clashes, rubber bullets, arrests, burning tyres) | 3 property damage | 4 arson of buildings"],
    ["Verification", "'page' = figures read on the fetched source page. 'excerpt' = figures read in a search-result excerpt of the cited page; open the link and confirm before relying on it."],
    ["Known limits", "Not a complete census: events were found through news search, so violent and urban events are over-represented and 2017-2024 is not yet coded. Leadership is often unknown in violent events, which can inflate the 'unclear' group. Damage figures are institutional estimates."],
    ["How to extend", "Add rows with the same columns. Good sources: ACLED (South Africa, actor = students), GDELT, university news pages, DHET and NSFAS statements, PMG parliamentary replies, Sasria annual reports."],
    ["Cleaning", "scripts/clean_duplicates.py removed 19 duplicate and 2 contradictory ISS reports (4 rows) and one duplicate event (E32 = T15). See removed_rows_log.csv."],
    ["Licence / reuse", "Figures belong to their cited sources. Cite the source URL of any row you use."],
]

dictionary = [
    ("event_id", "Unique row id (E01...)"),
    ("start_date", "First day of the protest action (YYYY-MM-DD)"),
    ("date_precision", "day or week (week = exact day not given in the source)"),
    ("year / month / season", "Derived from start_date. Season: registration (Jan-Mar), mid-year (Apr-Aug), fee-setting and exams (Sep-Dec)"),
    ("institution / institution_type / province / campus", "Where it happened"),
    ("fuse", "A = NSFAS payment or funding; B = institution fee/debt rules; Other"),
    ("trigger_category", "Finer trigger label (fee increase, registration and debt rules, NSFAS allowance delay, NSFAS accommodation, student governance, accommodation conditions, safety or justice, unclear)"),
    ("primary_trigger", "The grievance as the source describes it"),
    ("affected_group", "Who the triggering rule or failure hits: NSFAS-funded, self-funded/unfunded (proxy for missing middle), both, unclear"),
    ("rule_set_by", "Who made the decision that triggered it (NSFAS/DHET, university council, management)"),
    ("escalation_max / escalation_label", "Highest level reached, 0-4 (see README)"),
    ("buildings_or_assets_hit", "What was damaged or targeted"),
    ("damage_rand_low / damage_rand_high / damage_note", "Reported damage estimate in rand; blank if not quantified"),
    ("arrests / injuries_reported / police_force_used / court_interdict", "As reported; blank = not mentioned in the source"),
    ("campus_closed_or_online", "Whether teaching was suspended, closed or moved online"),
    ("leadership", "Who led it per the source (SRC-led, student organisation, unaffiliated, disputed, unclear)"),
    ("outcome", "What changed afterwards"),
    ("source_url / source_2_url", "Where the row's facts come from"),
    ("verification", "page or excerpt (see README)"),
    ("notes", "Caveats and conflicts between sources"),
]

sheets = {
    "protest_events": pd.read_csv(D / "protest_events.csv"),
    "institution_context": pd.read_csv(D / "institution_context.csv"),
    "national_funding_indicators": pd.read_csv(D / "national_funding_indicators.csv"),
    "damage_and_insurance_costs": pd.read_csv(D / "damage_and_insurance_costs.csv"),
    "tvet_protest_events": pd.read_csv(D / "tvet_protest_events.csv"),
    "student_events_all": pd.read_csv(D / "student_protest_events_all.csv"),
    "nsfas_tvet_payments": pd.read_csv(D / "nsfas_tvet_payment_events.csv"),
    "train_iss_ppvm_2013_14": pd.read_csv(D / "train_iss_ppvm_2013_2014.csv"),
}

with pd.ExcelWriter(XLSX, engine="openpyxl") as w:
    pd.DataFrame(readme).to_excel(w, sheet_name="README", index=False, header=False)
    for name, df in sheets.items():
        df.to_excel(w, sheet_name=name, index=False)
    pd.DataFrame(dictionary, columns=["column", "meaning"]).to_excel(w, sheet_name="data_dictionary", index=False)

wb = load_workbook(XLSX)
head_fill = PatternFill("solid", fgColor="1F3A5F")
for ws in wb.worksheets:
    if ws.title == "README":
        ws["A1"].font = Font(bold=True, size=14)
        ws.column_dimensions["A"].width = 18
        ws.column_dimensions["B"].width = 120
        for row in ws.iter_rows(min_row=3):
            row[0].font = Font(bold=True)
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        continue
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = head_fill
        c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions
    for i, col in enumerate(ws.columns, start=1):
        longest = max(len(str(c.value)) if c.value is not None else 0 for c in col)
        ws.column_dimensions[get_column_letter(i)].width = min(max(10, longest + 2), 60)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save(XLSX)
print("saved", XLSX)

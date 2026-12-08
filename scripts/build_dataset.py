"""Build the Two Fuses seed dataset (CSV + XLSX).

Every row is coded from the cited source(s). `verification` says whether the
figures were read on the fetched page ("page") or only in a search-result
excerpt of that page ("excerpt"). Re-check "excerpt" rows before relying on them.

Escalation scale (escalation_max):
  0 = peaceful (march, memorandum, sit-in, hunger strike)
  1 = disruption (shutdown, blockade, classes or exams halted)
  2 = confrontation (clashes, stones, rubber bullets, arrests, burning tyres/barricades)
  3 = property damage (vandalism, vehicles burnt, looting)
  4 = arson of buildings

Fuse (the brief's "two fuses" idea):
  A = NSFAS payment or funding (allowances, approvals, accredited accommodation)
  B = the institution's own fee and debt rules (fee increases, fee blocks,
      upfront payments, ending provisional registration, debt protocols) -
      these fall hardest on self-funded / missing-middle students
  Other = governance, accommodation conditions, safety or justice, unclear
"""
import csv
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "processed"

EVENT_FIELDS = [
    "event_id", "start_date", "date_precision", "year", "month", "season",
    "institution", "institution_type", "province", "campus",
    "fuse", "trigger_category", "primary_trigger", "affected_group", "rule_set_by",
    "escalation_max", "escalation_label", "buildings_or_assets_hit",
    "damage_rand_low", "damage_rand_high", "damage_note",
    "arrests", "injuries_reported", "police_force_used", "court_interdict",
    "campus_closed_or_online", "leadership", "outcome",
    "source_url", "source_2_url", "verification", "notes",
]

LABEL = {0: "peaceful", 1: "disruption", 2: "confrontation", 3: "property damage", 4: "arson of buildings"}


def season(month):
    if month in (1, 2, 3):
        return "registration (Jan-Mar)"
    if month in (4, 5, 6, 7, 8):
        return "mid-year (Apr-Aug)"
    return "fee-setting and exams (Sep-Dec)"


E = []


def ev(**k):
    E.append(k)


# ---------------- 2015-2016 ----------------
ev(event_id="E01", start_date="2015-10-14", date_precision="day", institution="University of the Witwatersrand", institution_type="university", province="Gauteng", campus="Braamfontein",
   fuse="B", trigger_category="fee increase", primary_trigger="Proposed 10.5% tuition increase and 6% upfront registration fee increase for 2016", affected_group="all fee-paying (self-funded hardest)", rule_set_by="university council",
   escalation_max=1, buildings_or_assets_hit="entrances blockaded", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="yes - lectures suspended",
   leadership="SRC-led", outcome="Increase suspended on 17 Oct 2015; national 0% increase for 2016 followed",
   source_url="https://mg.co.za/?p=71259", source_2_url="https://nvdatabase.swarthmore.edu/content/south-african-students-demand-zero-percent-fee-increase-feesmustfall-2016", verification="excerpt",
   notes="Start of #FeesMustFall. SAHO timeline says the SRC disputed the increase for about 4 months first.")
ev(event_id="E02", start_date="2015-10-20", date_precision="day", institution="University of Cape Town", institution_type="university", province="Western Cape", campus="Upper campus",
   fuse="B", trigger_category="fee increase", primary_trigger="Proposed 2016 fee increments (national #FeesMustFall wave)", affected_group="all fee-paying (self-funded hardest)", rule_set_by="university council",
   escalation_max=2, buildings_or_assets_hit="occupation of university property", arrests="20+", injuries_reported="", police_force_used="", court_interdict="yes", campus_closed_or_online="",
   leadership="student movement", outcome="",
   source_url="https://citizen.co.za/northcliff-melville-times/?p=210704", source_2_url="", verification="excerpt", notes="Arrests for violating a court order against occupying university property.")
ev(event_id="E03", start_date="2016-02-15", date_precision="day", institution="University of Cape Town", institution_type="university", province="Western Cape", campus="Upper campus (Shackville)",
   fuse="Other", trigger_category="accommodation shortage", primary_trigger="Shortage of residence beds (UCT: 6,680 beds for 27,000 students)", affected_group="unclear", rule_set_by="",
   escalation_max=4, buildings_or_assets_hit="23 artworks burnt; Jammie shuttle and car set alight; VC office petrol-bombed", damage_rand_low=3200000, damage_rand_high=3200000, damage_note="R3.2m damage for Feb 2016 (BusinessTech/MyBroadband compilation)",
   arrests="yes (number not given)", injuries_reported="", police_force_used="yes", court_interdict="", campus_closed_or_online="",
   leadership="student movement (Rhodes Must Fall)", outcome="UCT laid criminal charges",
   source_url="https://www.dailymaverick.co.za/article/2016-02-17-groundup-rhodes-must-fall-protesters-burn-uct-art.md", source_2_url="https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", verification="page",
   notes="Artwork count (23) from the UCT Artworks Task Team report, Feb 2017.")
ev(event_id="E04", start_date="2016-02-24", date_precision="day", institution="North-West University", institution_type="university", province="North West", campus="Mafikeng",
   fuse="Other", trigger_category="student governance", primary_trigger="Inauguration of a new campus SRC after the previous SRC was dissolved", affected_group="not funding-related", rule_set_by="university management",
   escalation_max=4, buildings_or_assets_hit="administration block (main target, records destroyed), science centre, security company car", damage_rand_low=52602435, damage_rand_high=52602435, damage_note="R52,602,435 for 15-25 Feb 2016 (BusinessTech/MyBroadband compilation)",
   arrests="none at first report", injuries_reported="", police_force_used="security used teargas and rubber bullets", court_interdict="yes (suspended leader defied it)", campus_closed_or_online="yes - closed indefinitely",
   leadership="disputed (EFF Student Command and supporters of the dissolved SRC)", outcome="Campus closed indefinitely",
   source_url="https://www.sanews.gov.za/node/30069", source_2_url="https://politicsweb.co.za/politics/buildings-torched-by-student-protesters-on-mafiken", verification="excerpt", notes="")
ev(event_id="E05", start_date="2016-05-16", date_precision="day", institution="University of Johannesburg", institution_type="university", province="Gauteng", campus="Auckland Park Kingsway",
   fuse="Other", trigger_category="unclear", primary_trigger="Unclaimed arson; SRC linked it to a protest over the 'UJ 12', insourcing and private security", affected_group="unclear", rule_set_by="",
   escalation_max=4, buildings_or_assets_hit="Sanlam Auditorium (1,000 seats), computer labs", damage_rand_low=100000000, damage_rand_high=100000000, damage_note="UJ estimate R100m",
   arrests="17 students later suspended", injuries_reported="none", police_force_used="", court_interdict="yes (granted 16 May 2016)", campus_closed_or_online="",
   leadership="unknown (EFF student organisation denied responsibility)", outcome="Interdict; 17 students suspended in Aug 2016",
   source_url="https://news.uj.ac.za/news/uj-arson-attack-vice-chancellor-says-university-will-strive-to-see-perpetrators-brought-to-book-2/", source_2_url="https://mg.co.za/?p=64214", verification="excerpt", notes="UJ said it was not sure the fire was linked to the fees protest.")
ev(event_id="E06", start_date="2016-09-05", date_precision="day", institution="University of KwaZulu-Natal", institution_type="university", province="KwaZulu-Natal", campus="Howard College, Westville, Pietermaritzburg",
   fuse="B", trigger_category="fee increase", primary_trigger="2017 fee increase (national cap of 8%, set by each council); later alleged police brutality", affected_group="all fee-paying (self-funded hardest)", rule_set_by="Minister set 8% cap; university council set the increase",
   escalation_max=4, buildings_or_assets_hit="Howard College law library, Westville Senate building, Pietermaritzburg exam hall, 6 vehicles", damage_rand_low=150000000, damage_rand_high="", damage_note="More than R150m in recent months (East Coast Radio, Sep 2016)",
   arrests="40+ across campuses", injuries_reported="yes", police_force_used="rubber bullets, stun grenades, teargas", court_interdict="yes", campus_closed_or_online="yes - recess brought forward",
   leadership="disputed (SRC condemned the library fire)", outcome="University shut down early",
   source_url="https://www.ecr.co.za/news/news/kzn-student-protests-what-you-need-to-know/", source_2_url="https://mg.co.za/?p=63357", verification="excerpt", notes="")
ev(event_id="E07", start_date="2016-09-26", date_precision="day", institution="University of Johannesburg", institution_type="university", province="Gauteng", campus="Auckland Park Kingsway",
   fuse="B", trigger_category="fee increase", primary_trigger="2017 fee increase (#FeesMustFall 2016)", affected_group="all fee-paying (self-funded hardest)", rule_set_by="Minister set 8% cap; university council set the increase",
   escalation_max=2, buildings_or_assets_hit="", arrests="6", injuries_reported="1 (rubber bullet)", police_force_used="rubber bullets", court_interdict="", campus_closed_or_online="no",
   leadership="student movement", outcome="Academic programme continued",
   source_url="https://citizen.co.za/northcliff-melville-times/?p=239430", source_2_url="", verification="excerpt", notes="About 500 students.")

# ---------------- 2025 ----------------
ev(event_id="E08", start_date="2025-02-10", date_precision="day", institution="Cape Peninsula University of Technology", institution_type="university of technology", province="Western Cape", campus="Cape Town",
   fuse="A", trigger_category="NSFAS accommodation", primary_trigger="Accommodation crisis: 200+ students without housing", affected_group="NSFAS-funded (and some unregistered)", rule_set_by="NSFAS / institution",
   escalation_max=2, buildings_or_assets_hit="", arrests="1", injuries_reported="police injured", police_force_used="Public Order Police", court_interdict="", campus_closed_or_online="",
   leadership="unclear", outcome="",
   source_url="https://iol.co.za/capeargus/news/2025-02-11-watch-violence-erupts-at-cape-peninsula-university-over-accommodation-issues/", source_2_url="https://www.timeslive.co.za/news/south-africa/2025-02-11-cape-peninsula-university-of-technology-disheartened-by-violent-clashes-over-student-accommodation/", verification="excerpt",
   notes="University said some protesters were unregistered, unfunded or had no valid student number.")
ev(event_id="E09", start_date="2025-02-10", date_precision="week", institution="University of the Western Cape", institution_type="university", province="Western Cape", campus="Bellville",
   fuse="A", trigger_category="NSFAS accommodation", primary_trigger="Housing shortage; dysfunctional NSFAS private accommodation platform", affected_group="NSFAS-funded", rule_set_by="NSFAS",
   escalation_max=1, buildings_or_assets_hit="", arrests="", injuries_reported="1", police_force_used="", court_interdict="", campus_closed_or_online="classes disrupted",
   leadership="student organisation (EETS quoted)", outcome="",
   source_url="https://groundup.org.za/article/students-disrupt-classes-over-housing-crisis", source_2_url="", verification="excerpt", notes="Same GroundUp report notes protests in KZN and Free State that day.")
ev(event_id="E10", start_date="2025-02-11", date_precision="day", institution="University of the Free State", institution_type="university", province="Free State", campus="Bloemfontein, Qwaqwa",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="ISRC memorandum on registration and funding conditions", affected_group="both", rule_set_by="university management",
   escalation_max=1, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="academic activities disrupted",
   leadership="SRC-led", outcome="Management responded to memorandum; protest management plan activated",
   source_url="https://www.ufs.ac.za/templates/news-archive/campus-news/2025/february/disruption-of-academic-activities-on-the-ufs-bloemfontein-and-qwaqwa-campuses-on-12-february-2025?NewsItemID=570", source_2_url="", verification="excerpt", notes="")
ev(event_id="E11", start_date="2025-02-12", date_precision="day", institution="Sol Plaatje University", institution_type="university", province="Northern Cape", campus="Kimberley",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="Debt repayment policies, funded accommodation, free education (unpaid fees near R80m)", affected_group="both", rule_set_by="university management",
   escalation_max=2, buildings_or_assets_hit="tyres burnt, access points blocked", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="unclear (about 60 students)", outcome="University said it cannot offer free education",
   source_url="https://dfa.co.za/news/2025-02-14-spu-students-protest-as-unpaid-fees-soar-to-r80-million", source_2_url="", verification="excerpt", notes="Date: 'Wednesday' before 14 Feb 2025.")
ev(event_id="E12", start_date="2025-02-14", date_precision="day", institution="University of the Witwatersrand", institution_type="university", province="Gauteng", campus="Braamfontein",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="Exclusion from registration because of historical debt", affected_group="self-funded (postgraduates with historic debt)", rule_set_by="university council",
   escalation_max=0, buildings_or_assets_hit="", arrests="", injuries_reported="health of hunger strikers", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="disputed (individual activists; Wits said they were not SRC members; SRC pledged solidarity)", outcome="Revised policy: undergraduates owing under R150,000 may register (22 Feb 2025)",
   source_url="https://ewn.co.za/2025/02/22/more-students-can-now-register-following-wits-revising-its-policies", source_2_url="https://witsvuvuzela.com/tag/pya/", verification="excerpt", notes="Hunger strike paused around 25 Feb 2025.")
ev(event_id="E13", start_date="2025-02-17", date_precision="day", institution="University of Cape Town", institution_type="university", province="Western Cape", campus="Upper campus",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="Fee blocks and housing shortage", affected_group="both", rule_set_by="university council",
   escalation_max=1, buildings_or_assets_hit="access to upper campus restricted", arrests="", injuries_reported="", police_force_used="", court_interdict="yes (May 2023 interdict cited)", campus_closed_or_online="some lectures impacted",
   leadership="SRC-led", outcome="Joint SRC-management proposal to Council; students with debt under R10,000 could register (about 4,000 eligible)",
   source_url="https://news.uct.ac.za/article/-2025-02-17-update-on-protest-action-at-uct", source_2_url="https://www.businessday.co.za/bd/national/education/2025-02-17-uct-lectures-halted-by-student-protests-over-fees-and-accommodation/", verification="excerpt", notes="About 80 students living in campus offices.")
ev(event_id="E14", start_date="2025-04-15", date_precision="day", institution="Walter Sisulu University", institution_type="comprehensive university", province="Eastern Cape", campus="Mthatha",
   fuse="Other", trigger_category="unclear", primary_trigger="Protest erupted without notice or memorandum; residence manager allegedly shot students", affected_group="unclear", rule_set_by="",
   escalation_max=2, buildings_or_assets_hit="", arrests="1 (staff member charged)", injuries_reported="1 dead, 3 injured", police_force_used="", court_interdict="", campus_closed_or_online="yes - shutdown",
   leadership="unclear", outcome="Accused charged with murder",
   source_url="https://iol.co.za/capetimes/news/2025-04-16-deadly-student-unrest-caught-us-by-surprise--wsu/", source_2_url="https://www.ewn.co.za/2025/04/22/wsu-students-want-accused-who-shot-sisonke-mbolekwa-to-be-denied-bail", verification="excerpt", notes="Violence came from a staff member, not protesters.")
ev(event_id="E15", start_date="2025-05-20", date_precision="week", institution="Tshwane University of Technology", institution_type="university of technology", province="Gauteng", campus="",
   fuse="A", trigger_category="NSFAS funding delay", primary_trigger="Delayed NSFAS funding", affected_group="NSFAS-funded", rule_set_by="NSFAS / DHET",
   escalation_max=0, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="student organisation", outcome="",
   source_url="https://www.magzter.com/es/stories/newspaper/The-Star/TUT-STUDENTS-DEMAND-NSFAS-ACTION", source_2_url="", verification="excerpt", notes="March held the week before 27 May 2025; exact day not given.")
ev(event_id="E16", start_date="2025-06-04", date_precision="day", institution="Walter Sisulu University", institution_type="comprehensive university", province="Eastern Cape", campus="Mthatha (Nelson Mandela Drive)",
   fuse="Other", trigger_category="safety or justice", primary_trigger="Bail granted to residence manager accused of the April shooting", affected_group="not funding-related", rule_set_by="",
   escalation_max=2, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="students and parents", outcome="Government condemned violence",
   source_url="https://www.gov.za/news/media-statements/government-condemns-violence-wsu-mthatha-campus-04-jun-2025", source_2_url="https://www.dailymaverick.co.za/article/2025-06-04-mthatha-campus-erupts-as-students-rally-against-bail-for-accused-in-deadly-protest-shooting.md", verification="excerpt", notes="")
ev(event_id="E17", start_date="2025-06-25", date_precision="day", institution="Multiple (universities and TVET colleges)", institution_type="multi-institution", province="Gauteng", campus="DHET, Pretoria",
   fuse="A", trigger_category="NSFAS funding delay", primary_trigger="Delayed NSFAS funding; students writing exams without support", affected_group="NSFAS-funded", rule_set_by="NSFAS / DHET",
   escalation_max=0, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="student organisation (South African Students Federation)", outcome="",
   source_url="https://capeargus.co.za/news/2025-06-25-students-rally-against-nsfas-funding-delays-highlighting-financial-hardships", source_2_url="", verification="excerpt", notes="")
ev(event_id="E18", start_date="2025-10-06", date_precision="day", institution="University of Fort Hare", institution_type="comprehensive university", province="Eastern Cape", campus="Alice (Dikeni) and East London",
   fuse="Other", trigger_category="student governance", primary_trigger="Plan to appoint an interim SRC; demand for the VC's resignation", affected_group="not funding-related", rule_set_by="university management",
   escalation_max=4, buildings_or_assets_hit="at least 6 buildings incl. main administration and student affairs offices, education building (East London), library, lecture halls", damage_rand_low=250000000, damage_rand_high=500000000, damage_note="University preliminary estimate R250m-R500m",
   arrests="", injuries_reported="2 students hospitalised", police_force_used="rubber bullets", court_interdict="yes", campus_closed_or_online="yes - closed, learning moved online",
   leadership="disputed (Minister said criminal elements took over)", outcome="Closure; parliamentary committee intervention",
   source_url="https://iol.co.za/news/2025-10-09-r250m-to-r500m-in-damage-court-interdicts-fort-hare-students-amid-violent-protests/", source_2_url="https://ewn.co.za/2025/10/09/all-operations-at-fort-hare-university-suspended-after-violent-student-protest", verification="excerpt", notes="Some buildings are national heritage sites.")
ev(event_id="E19", start_date="2025-10-13", date_precision="day", institution="University of the Free State", institution_type="university", province="Free State", campus="Qwaqwa (all 3 campuses suspended)",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="Ending provisional registration from 2026 (8% of students a year registered provisionally)", affected_group="self-funded / unfunded", rule_set_by="university management",
   escalation_max=4, buildings_or_assets_hit="buildings torched, windows broken, roads blocked", damage_rand_low="", damage_rand_high="", damage_note="Not quantified; university assessing",
   arrests="8 (public violence, national road blocked)", injuries_reported="several security officers; 3 hospitalised", police_force_used="", court_interdict="", campus_closed_or_online="yes - Qwaqwa closed; all academic activity suspended",
   leadership="unclear", outcome="Talks between students and management",
   source_url="https://www.ufs.ac.za/templates/news-archive-item/campus-news/2025/october/university-of-the-free-state-suspends-on-campus-academic-activities-after-student-protests", source_2_url="https://www.dailymaverick.co.za/article/2025-10-15-university-of-free-state-students-arrested-as-backlash-over-registration-policy-brings-classes-to-standstill.md", verification="page", notes="UFS: debt near R1bn over five years.")

# ---------------- 2026 ----------------
ev(event_id="E20", start_date="2026-02-09", date_precision="day", institution="University of KwaZulu-Natal", institution_type="university", province="KwaZulu-Natal", campus="",
   fuse="B", trigger_category="fee increase", primary_trigger="Registration fee rising from about R10,000 to over R20,000; changes to debt handling", affected_group="self-funded / unfunded", rule_set_by="university council",
   escalation_max=2, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="yes (clash with police)", court_interdict="", campus_closed_or_online="",
   leadership="unclear", outcome="",
   source_url="https://allafrica.com/stories/202602100414.html", source_2_url="", verification="excerpt", notes="")
ev(event_id="E21", start_date="2026-02-10", date_precision="day", institution="Nelson Mandela University", institution_type="comprehensive university", province="Eastern Cape", campus="North Campus",
   fuse="A", trigger_category="NSFAS funding and residence", primary_trigger="First-year funding concessions (missed NSFAS applications), residence conditions, transport", affected_group="NSFAS-funded / applicants", rule_set_by="NSFAS / institution",
   escalation_max=2, buildings_or_assets_hit="tyres burnt", arrests="", injuries_reported="several (rubber bullets)", police_force_used="rubber bullets (SAPS and private security)", court_interdict="yes (high court)", campus_closed_or_online="yes - 3-day shutdown",
   leadership="SRC and student organisations (named as respondents)", outcome="Interdict; talks with management and council",
   source_url="https://www.dailymaverick.co.za/article/2026-02-12-students-and-police-clash-at-nelson-mandela-university-as-protest-turns-violent.md", source_2_url="https://allafrica.com/stories/202602120449.html", verification="excerpt", notes="")
ev(event_id="E22", start_date="2026-02-16", date_precision="day", institution="University of Cape Town", institution_type="university", province="Western Cape", campus="Upper campus, M3 access",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="Fee blocks, student debt, accommodation shortage", affected_group="self-funded (about 1,400 still blocked)", rule_set_by="university council",
   escalation_max=1, buildings_or_assets_hit="campus entrances and M3 blocked", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="registration disrupted",
   leadership="SRC and student organisations", outcome="2,883 students helped by debt relief; 1 student provisionally suspended; registration window extended",
   source_url="https://www.news.uct.ac.za/article/-2026-02-17-update-on-student-protest-action-on-campus", source_2_url="https://www.dailymaverick.co.za/article/2026-02-19-uct-fee-crisis-1400-selffunded-students-in-limbo-as-campus-calm-returns.md", verification="excerpt", notes="VC: nearly all remaining holds are self-funded students.")
ev(event_id="E23", start_date="2026-02-17", date_precision="day", institution="Sol Plaatje University", institution_type="university", province="Northern Cape", campus="Kimberley",
   fuse="A", trigger_category="NSFAS funding delay", primary_trigger="Allowance and funding issues", affected_group="NSFAS-funded", rule_set_by="NSFAS / DHET",
   escalation_max=2, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="SAPS brought in", court_interdict="", campus_closed_or_online="",
   leadership="unclear", outcome="",
   source_url="https://www.da.org.za/2026/02/da-demands-higher-ed-dept-addresses-violent-protests-on-university-campuses", source_2_url="", verification="excerpt", notes="Thinly sourced (a party statement); confirm with news before use.")
ev(event_id="E24", start_date="2026-02-18", date_precision="week", institution="Durban University of Technology", institution_type="university of technology", province="KwaZulu-Natal", campus="most Durban campuses",
   fuse="Other", trigger_category="unclear", primary_trigger="Not stated in the university's statement", affected_group="unclear", rule_set_by="",
   escalation_max=2, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="yes - online learning until further notice",
   leadership="unclear (EFF Youth Command rejected online classes)", outcome="Shift to online learning",
   source_url="https://www.dut.ac.za/wp-content/uploads/2026/02/DUT.Statement.Update.CampusOperations.25-February-2026.pdf", source_2_url="https://iol.co.za/mercury/news/2026-02-19-eff-youth-command-rejects-online-classes-as-dut-shifts-learning-after-violent-protests/", verification="excerpt", notes="Statement cites 'violent protest, disruption and intimidation'.")
ev(event_id="E25", start_date="2026-02-20", date_precision="day", institution="University of the Witwatersrand", institution_type="university", province="Gauteng", campus="Braamfontein",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="Financial exclusion: registration blocked by historic debt", affected_group="both", rule_set_by="university council",
   escalation_max=1, buildings_or_assets_hit="Braamfontein blockade", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="student organisations", outcome="Registration extended to 17 Feb 2026 (before march); AOD allowed for funded students with debt under R120,000",
   source_url="https://www.timeslive.co.za/news/south-africa/2026-02-20-in-pics-wed-rather-die-than-go-home-wits-students-protest-against-financial-exclusion/", source_2_url="", verification="excerpt", notes="Demands included registering all students with historic debt regardless of amount.")
ev(event_id="E26", start_date="2026-03-17", date_precision="day", institution="Durban University of Technology", institution_type="university of technology", province="KwaZulu-Natal", campus="Durban and Midlands campuses",
   fuse="A", trigger_category="NSFAS allowance delay", primary_trigger="March 2026 NSFAS living and learning allowances unpaid (about 6,000 students; bank verification problems)", affected_group="NSFAS-funded", rule_set_by="NSFAS",
   escalation_max=3, buildings_or_assets_hit="vandalism, students pulled out of test venues", arrests="9", injuries_reported="", police_force_used="yes", court_interdict="", campus_closed_or_online="yes - online until end of term (from 24 Mar)",
   leadership="not SRC (SRC condemned the violence)", outcome="5,862 students paid on 19 Mar; further batch 24 Mar",
   source_url="https://iol.co.za/news/education/2026-03-19-dut-src-demands-immediate-resolution-on-nsfas-allowances-amid-student-protests/", source_2_url="https://www.dut.ac.za/wp-content/uploads/2026/03/03.24.2026-SRC-STATEMENT1.pdf", verification="excerpt",
   notes="Payment count and arrest total from an education news site (AcademicJobs); confirm with DUT statements.")
ev(event_id="E27", start_date="2026-05-21", date_precision="day", institution="University of the Western Cape", institution_type="university", province="Western Cape", campus="Belhar off-campus residences",
   fuse="Other", trigger_category="accommodation conditions", primary_trigger="Poor maintenance and living conditions at three off-campus residences during exams", affected_group="residence students", rule_set_by="",
   escalation_max=1, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="residence students", outcome="MPs intervened; VC promised fixes",
   source_url="https://www.dailymaverick.co.za/article/2026-05-22-mps-intervene-at-uwc-as-students-continue-protest-over-poor-living-conditions/", source_2_url="", verification="excerpt", notes="")
ev(event_id="E28", start_date="2026-08-10", date_precision="day", institution="Cape Peninsula University of Technology", institution_type="university of technology", province="Western Cape", campus="all campuses (Bellville, District Six, Wellington)",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="Draft 2027 Financial Recovery Plan: upfront R3,500 (+R3,500 for residence), end of debt-pledge (AOD) registration, higher registration fee", affected_group="self-funded / unfunded and postgraduates", rule_set_by="university council",
   escalation_max=3, buildings_or_assets_hit="security vehicle burnt (Wellington); arson attack reported before evacuation", damage_rand_low="", damage_rand_high="", damage_note="Not quantified",
   arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="yes - all campuses shut, residences evacuated (18 Aug)",
   leadership="SRC-led (central SRC; other student organisations joined)", outcome="Council withdrew plan on 12-13 Aug; violence continued; Minister intervened",
   source_url="https://www.ewn.co.za/2026/08/13/cput-council-withdraws-2027-draft-financial-recovery-plan", source_2_url="https://businesstech.co.za/news/government/871253/shutdown-at-major-university-will-continue/", verification="excerpt",
   notes="Student debt reported as R4.2bn (BusinessTech) and R2.1bn (Daily Maverick): sources disagree. Coded 3, not 4: the building hit by the arson is not named.")
ev(event_id="E29", start_date="2026-08-11", date_precision="day", institution="University of Fort Hare", institution_type="comprehensive university", province="Eastern Cape", campus="Alice",
   fuse="Other", trigger_category="accommodation conditions", primary_trigger="Deteriorating on-campus residence conditions", affected_group="residence students", rule_set_by="",
   escalation_max=2, buildings_or_assets_hit="objects thrown at cars; attempt to set police vehicle alight", arrests="2", injuries_reported="", police_force_used="yes", court_interdict="", campus_closed_or_online="yes - classes suspended",
   leadership="unclear", outcome="",
   source_url="https://www.ewn.co.za/2026/08/15/protesters-at-university-of-fort-hare-warned-against-lawlessness-following-violent-clashes", source_2_url="https://www.sabcnews.com/sabcnews/protests-continue-at-fort-hare-university-despite-student-arrests/", verification="excerpt", notes="")
ev(event_id="E30", start_date="2026-09-29", date_precision="day", institution="Rhodes University", institution_type="university", province="Eastern Cape", campus="Makhanda",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="2027 fee payment protocol: self-funded students must clear at least 50% of debt and fees to register", affected_group="self-funded (5,039 of 9,532 students)", rule_set_by="university management",
   escalation_max=2, buildings_or_assets_hit="", arrests="13", injuries_reported="reported", police_force_used="rubber bullets, stun grenades", court_interdict="yes (interim, after 3 days)", campus_closed_or_online="SRC shutdown",
   leadership="SRC-led (SRC committed to peaceful protest)", outcome="Talks agreed between SRC and executive",
   source_url="https://www.dailymaverick.co.za/article/2026-10-02-rubber-bullets-fired-at-rhodes-graduation-ceremony.md", source_2_url="https://www.dailymaverick.co.za/article/2026-10-11-student-funding.md", verification="excerpt", notes="Arrests on 2 Oct outside graduation for defying the interdict.")
ev(event_id="E31", start_date="2026-10-26", date_precision="day", institution="University of Johannesburg", institution_type="university", province="Gauteng", campus="Auckland Park Kingsway",
   fuse="B", trigger_category="fee increase", primary_trigger="Possible 2027 fee increases", affected_group="all fee-paying (self-funded hardest)", rule_set_by="university council",
   escalation_max=3, buildings_or_assets_hit="vandalism", damage_rand_low="", damage_rand_high="", damage_note="Not yet confirmed by UJ",
   arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="exams disrupted, resumed same day",
   leadership="unaffiliated (EFF Johannesburg called it unauthorised)", outcome="Classes and exams resumed",
   source_url="https://www.ewn.co.za/uj-campus-protests-turn-destructive-as-exams-disrupted/", source_2_url="https://www.ewn.co.za/2026/10/26/classes-and-exams-resume-at-uj-auckland-park-campus-after-disruptions", verification="excerpt", notes="")
ev(event_id="E32", start_date="2026-11-26", date_precision="day", institution="Durban TVET colleges", institution_type="TVET college", province="KwaZulu-Natal", campus="Durban",
   fuse="A", trigger_category="NSFAS allowance delay", primary_trigger="Final 2026 NSFAS TVET payment postponed; TVET budget depleted", affected_group="NSFAS-funded", rule_set_by="NSFAS",
   escalation_max=0, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="student organisation (SATVETSA demanded payment)", outcome="",
   source_url="https://allafrica.com/stories/202611260502.html", source_2_url="https://www.timeslive.co.za/news/south-africa/2026-11-24-tvet-student-body-demands-final-2026-payments-after-repeated-delays/", verification="excerpt", notes="Escalation not described in the excerpt; coded 0 until checked.")
ev(event_id="E33", start_date="2026-08-18", date_precision="day", institution="Cape Peninsula University of Technology", institution_type="university of technology", province="Western Cape", campus="Parliament, Cape Town",
   fuse="B", trigger_category="registration and debt rules", primary_trigger="Revised memorandum on the 2027 recovery plan, debt and withheld transcripts", affected_group="self-funded / unfunded", rule_set_by="university council",
   escalation_max=0, buildings_or_assets_hit="", arrests="", injuries_reported="", police_force_used="", court_interdict="", campus_closed_or_online="",
   leadership="SRC-led", outcome="Parliament's committee said CPUT must own its cash crunch",
   source_url="https://www.ewn.co.za/2026/08/18/parlys-higher-education-committee-says-cput-should-bear-responsibility-for-its-cash-crunch", source_2_url="", verification="excerpt", notes="500+ students marched to Parliament; part of the E28 wave (kept as its own peaceful action).")

for r in E:
    y, m, _ = r["start_date"].split("-")
    r["year"], r["month"] = int(y), int(m)
    r["season"] = season(int(m))
    r["escalation_label"] = LABEL[r["escalation_max"]]
    for f in EVENT_FIELDS:
        r.setdefault(f, "")

E.sort(key=lambda r: r["start_date"])

# ---------------- institution context ----------------
INST_FIELDS = ["institution", "indicator", "value", "unit", "as_of", "source_url", "verification", "notes"]
INST = [
    ["Rhodes University", "students", 9532, "students", "2026-10", "https://www.dailymaverick.co.za/article/2026-10-11-student-funding/", "excerpt", ""],
    ["Rhodes University", "self-funded students", 5039, "students", "2026-10", "https://www.dailymaverick.co.za/article/2026-10-11-student-funding/", "excerpt", "52.9% of students"],
    ["Rhodes University", "NSFAS-funded students", 4493, "students", "2026-10", "https://www.dailymaverick.co.za/article/2026-10-11-student-funding/", "excerpt", ""],
    ["Rhodes University", "student debt", 853000000, "rand", "2026-09", "https://www.citizen.co.za/news/watch-police-open-fire-on-rhodes-university-students/", "excerpt", "Reported total accumulated debt"],
    ["Cape Peninsula University of Technology", "student debt", 4200000000, "rand", "2026-08", "https://businesstech.co.za/news/government/870195/r4-2-billion-shutdown-hits-major-university-in-south-africa/", "excerpt", "Conflicts with R2.1bn in Daily Maverick"],
    ["Cape Peninsula University of Technology", "student debt (alternative figure)", 2100000000, "rand", "2026-10", "https://www.dailymaverick.co.za/article/2026-10-11-student-funding/", "excerpt", "Conflicts with R4.2bn in BusinessTech"],
    ["University of the Free State", "student debt over five years", 1000000000, "rand (approx.)", "2025-10", "https://www.ufs.ac.za/templates/news-archive-item/campus-news/2025/october/university-of-the-free-state-suspends-on-campus-academic-activities-after-student-protests", "page", "'close to a billion rand'"],
    ["University of the Free State", "share provisionally registered each year", 8, "% of students", "2025-10", "https://www.ufs.ac.za/templates/news-archive-item/campus-news/2025/october/university-of-the-free-state-suspends-on-campus-academic-activities-after-student-protests", "page", "Average"],
    ["University of Cape Town", "self-funded students still blocked from registering", 1400, "students", "2026-02", "https://www.dailymaverick.co.za/article/2026-02-19-uct-fee-crisis-1400-selffunded-students-in-limbo-as-campus-calm-returns.md", "excerpt", ""],
    ["University of Cape Town", "students helped by fee debt relief", 2883, "students", "2026-02", "https://www.news.uct.ac.za/article/-2026-02-17-update-on-student-protest-action-on-campus", "excerpt", "Includes NSFAS-funded"],
    ["University of Cape Town", "residence beds vs students", "6680 / 27000", "beds / students", "2016-02", "https://iol.co.za/news/2016-02-17-uct-students-held-after-protest-chaos/", "excerpt", "Shackville context"],
    ["University of the Witwatersrand", "debt ceiling for undergraduate registration", 150000, "rand", "2025-02", "https://ewn.co.za/2025/02/22/more-students-can-now-register-following-wits-revising-its-policies", "excerpt", "Revised after protests"],
    ["University of the Witwatersrand", "debt ceiling for AOD (funded students)", 120000, "rand", "2026-02", "https://www.academicjobs.com/higher-education-news/wits-university-student-protests-nsfas-funding-delays-braamfontein-5866", "excerpt", "Secondary source"],
    ["Sol Plaatje University", "unpaid student fees", 80000000, "rand (approx.)", "2025-02", "https://dfa.co.za/news/2025-02-14-spu-students-protest-as-unpaid-fees-soar-to-r80-million", "excerpt", "'nearly R80 million'"],
    ["University of KwaZulu-Natal", "registration fee before / after", "10000 / 20000+", "rand", "2026-02", "https://allafrica.com/stories/202602100414.html", "excerpt", ""],
    ["Durban University of Technology", "students paid allowances after March protest", 5862, "students", "2026-03", "https://www.academicjobs.com/za/higher-education-news/dut-nsfas-protests-violent-clashes-force-online-shift-or-academicjobs-10682", "excerpt", "Secondary source"],
]

# ---------------- national funding indicators ----------------
NAT_FIELDS = ["indicator", "value", "unit", "as_of", "source_url", "verification", "notes"]
NAT = [
    ["NSFAS household income threshold", 350000, "rand per year", "2026", "https://static.pmg.org.za/RCW143-2026-04-16.pdf", "page", ""],
    ["Missing middle upper income bound", 600000, "rand per year", "2024", "https://ewn.co.za/2024/10/15/nsfas-announces-r3bn-funding-for-missing-middle-students", "excerpt", "Band R350k-R600k"],
    ["NSFAS first-time students approved, 2026", 696105, "students", "2026-03", "https://static.pmg.org.za/RCW143-2026-04-16.pdf", "page", "Earlier Jan 2026 figure: 626,000+"],
    ["NSFAS accommodation cap", 45000, "rand per student per year", "2023-", "https://groundup.org.za/article/students-disrupt-classes-over-housing-crisis", "excerpt", "Cut from R60,000 in 2023"],
    ["NSFAS Personal Care Allowance", 316, "rand per month", "2026-07", "https://www.gov.za/news/media-statements/deputy-minister-yusuf-cassim-engages-nsfas-administrator-over-delay-student", "excerpt", ""],
    ["Unisa students affected by July 2026 allowance delay", 93000, "students", "2026-07", "https://www.gov.za/news/media-statements/deputy-minister-yusuf-cassim-engages-nsfas-administrator-over-delay-student", "excerpt", "'Over 93 000'"],
    ["Missing middle fund initial capitalisation", 3800000000, "rand", "2024-01", "https://www.sanews.gov.za/index.ph%70/node/67124", "excerpt", ""],
    ["Missing middle students that fund covers", 31884, "students", "2024-01", "https://www.sanews.gov.za/index.ph%70/node/67124", "excerpt", "47% of estimated 68,446"],
    ["Estimated missing middle students", 68446, "students", "2024-01", "https://www.sanews.gov.za/index.ph%70/node/67124", "excerpt", ""],
    ["Sector historic student debt", 30000000000, "rand (estimate)", "2026-10", "https://www.dailymaverick.co.za/article/2026-10-11-student-funding.md", "excerpt", ""],
    ["New funding model incl. missing-middle instrument", "Cabinet 2027", "milestone", "2026-04", "https://static.pmg.org.za/RCW143-2026-04-16.pdf", "page", "Four-tier funding architecture"],
]

# ---------------- damage and insurance ----------------
COST_FIELDS = ["scope", "period", "measure", "value_rand_low", "value_rand_high", "count", "source_url", "verification", "notes"]
COST = [
    ["Sasria all special-risk claims", "2015/16", "claims value", 729000000, 729000000, 2262, "https://www.bizcommunity.com/Article/196/363/152312.html", "page", "Up from R525m; 74% of claims from service-delivery protests"],
    ["Sasria student-protest claims", "2015/16 (to Mar 2016)", "claims value", 134000000, 134000000, 220, "https://www.bizcommunity.com/Article/196/363/152312.html", "page", "About 10% of unrest claims"],
    ["Sasria student-protest claims", "Jan-Feb 2016", "claims value", 92000000, 92000000, 188, "https://www.dispatchlive.co.za/news/2016-03-09-claims-for-damage-from-student-protests-totalled-r92m/", "excerpt", "140 claims (about R42m) from #FeesMustFall"],
    ["DHET: university infrastructure damage", "2015/16", "damage", 300000000, "", "", "https://www.bizcommunity.com/Article/196/363/152312.html", "page", "'in excess of R300m'"],
    ["18 universities", "Oct 2015-May 2016", "damage", 460000000, 460000000, 18, "https://mg.co.za/?p=62794", "excerpt", "'almost R460-million'"],
    ["All universities (#FeesMustFall)", "2015-Oct 2016", "damage", 600000000, 800000000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", "DHET R600m; USAf R700m-R800m"],
    ["University of Johannesburg", "to Oct 2016", "damage", 120295000, 120295000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", "Incl. R100m auditorium"],
    ["University of KwaZulu-Natal", "to Apr 2016", "damage", 82000000, 82000000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", "DHET figure; later >R150m reported"],
    ["North-West University", "Oct 2015-Sep 2016", "damage", 54046169, 54046169, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", "R52.6m from 15-25 Feb 2016"],
    ["University of the Western Cape", "to Apr 2016", "damage", 46000000, 46000000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", "Excludes 2016"],
    ["Nelson Mandela Metropolitan University", "Oct 2015-Oct 2016", "damage", 6600000, 6600000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", ""],
    ["Tshwane University of Technology", "to Apr 2016", "damage", 5073747, 5073747, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", ""],
    ["University of Zululand", "to Apr 2016", "damage", 4500000, 4500000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", ""],
    ["University of Cape Town", "Feb 2016", "damage", 3200000, 3200000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", ""],
    ["University of the Free State", "to Apr 2016", "damage", 2800000, 2800000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", ""],
    ["University of the Witwatersrand", "2015-Oct 2016", "damage", 2044000, 2044000, "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", ""],
    ["Rhodes University", "to Apr 2016", "damage", 250000, "", "", "https://businesstech.co.za/news/general/141635/how-much-the-feesmustfall-protests-are-costing-universities-in-south-africa/", "page", "'R250,000+'"],
    ["University of Fort Hare", "Oct 2025", "damage (preliminary)", 250000000, 500000000, "", "https://iol.co.za/news/2025-10-09-r250m-to-r500m-in-damage-court-interdicts-fort-hare-students-amid-violent-protests/", "excerpt", "University spokesperson estimate"],
]


def write_csv(name, fields, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(fields)
        for r in rows:
            w.writerow([r[k] for k in fields] if isinstance(r, dict) else r)


write_csv("protest_events.csv", EVENT_FIELDS, E)
write_csv("institution_context.csv", INST_FIELDS, INST)
write_csv("national_funding_indicators.csv", NAT_FIELDS, NAT)
write_csv("damage_and_insurance_costs.csv", COST_FIELDS, COST)
print(len(E), "events;", len(INST), "institution rows;", len(NAT), "national rows;", len(COST), "cost rows")

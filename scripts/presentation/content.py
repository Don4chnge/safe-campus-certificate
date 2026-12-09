"""Shared content for the final presentation: slide scripts, speaker briefs, Q&A.
Numbers come from results/model_results.json, the EDA charts and the real event table.
Style: simple, active voice, no em dashes, no semicolons."""
import json

TEAM = {
    "zwayi": {"name": "Zwayi Mbokane", "part": "Introduction, problem, solution and data", "slides": [1, 2, 3, 4, 5], "time": "3 min 30 s", "start": "0:00"},
    "unarine": {"name": "Unarine Luvhengo", "part": "Method, EDA and findings", "slides": [6, 7, 8, 9], "time": "3 min", "start": "3:30"},
    "katlego": {"name": "Katlego Bopape", "part": "Machine learning: Models 1 and 2", "slides": [10, 11, 12], "time": "3 min", "start": "6:30"},
    "thabang": {"name": "Thabang Manyama", "part": "Model 3, the marshal programme, deployment and demo, close", "slides": [13, 14, 15, 16, 17, 18], "time": "5 min 30 s", "start": "9:30"},
}

# One entry per slide: who speaks, how long, and the words to say.
SLIDES = [
    {"n": 1, "who": "zwayi", "secs": 15, "title": "Safe Campus Certificate",
     "say": "Good morning. We are Team Eduvators from Eduvos. I am Zwayi Mbokane, with Unarine Luvhengo, Katlego Bopape and our team lead, Thabang Manyama. Our project is the Safe Campus Certificate."},
    {"n": 2, "who": "zwayi", "secs": 50, "title": "Protest is a right. Damage costs education",
     "say": "Students in South Africa protest every year, mostly about money: NSFAS payments, fees and debt. Protest is a right under section 17 of the Constitution, and most protests stay peaceful. The trouble starts when a protest turns violent. In 2015 and 2016, damage at the University of Johannesburg reached about R120 million. In 2018, a fire at Maluti TVET College cost about R15 million. In 2025, the first estimate for Fort Hare ran from R250 to R500 million. Sasria, the state insurer for riot damage, pays these claims. Every rand spent on repairs leaves education."},
    {"n": 3, "who": "zwayi", "secs": 40, "title": "The challenge question and our four goals",
     "say": "The challenge asked one question: how do Sasria, students, SRCs and university management work together to cut property damage during protests, without hurting the right to protest peacefully? We set four goals from the brief. One, find what turns a protest into damage. Two, design a plan where all four groups win. Three, prevent escalation in practice. Four, teach students what damage costs."},
    {"n": 4, "who": "zwayi", "secs": 55, "title": "Our answer: the Safe Campus Certificate",
     "say": "Our answer is the Safe Campus Certificate. A university or TVET campus earns it with five measures. Answer complaints within 14 days. Offer mediation before a protest. Publish NSFAS and fee payment dates. Run fair SRC elections with named march leaders and trained marshals. And talk about the cost of damage at registration. Certified campuses get full cover with no excess and faster claims. Sasria shares part of the money it saves with the certified group, paid into a fund the SRC and management run together. A peaceful protest never counts against a campus. The mentors pushed us on the marshals, and Thabang shows the full marshal programme later."},
    {"n": 5, "who": "zwayi", "secs": 50, "title": "Five data sources, real and simulated",
     "say": "We used five data sources. 855 protest reports from the Institute for Security Studies, from 2013 and 2014. 47 student protests from 2015 to 2026, which we coded ourselves from news and official statements, each with a source link. NSFAS payment notices for 2026. Real cost figures from DHET, NSFAS, Sasria and universities. And Sasria's five datasets for this challenge: grievances, incidents, claims, a student survey and university operations. The Sasria data is simulated by the organisers, so we read it for patterns only, and every chart from it says so. Unarine now shows what the data told us."},
    {"n": 6, "who": "unarine", "secs": 40, "title": "Clean first, then explore, then model",
     "say": "Before any chart, we cleaned. The Sasria files mixed separators, three date formats and money stored as text. We fixed planted typos, removed repeated rows and set impossible negative amounts to blank. In the ISS reports we removed 21 duplicate or contradictory rows and logged every removal. Then we explored, and only then did we model."},
    {"n": 7, "who": "unarine", "secs": 45, "title": "Protests follow the money calendar",
     "say": "First finding: protests follow the money calendar. 17 of our 47 real protests began in February, at registration, when fees and funding bite. Most start over NSFAS payments, fees or debt. In Sasria's data, the chance of a damaging protest during registration is four times the chance during recess. Funding delays matter too. In Sasria's data, campuses with the longest funding delays had about five times the damaging protests of campuses with the shortest. So prevention has to start in January."},
    {"n": 8, "who": "unarine", "secs": 50, "title": "Silence turns complaints into damage",
     "say": "Second finding: silence turns complaints into damage. When students reported the same complaint five times or more before a protest, 30% of those protests caused property damage, against 14% when nobody had to repeat it. When management talked to students before the protest and offered mediation, 13% caused damage, against 26% with no engagement. Talking first halves the risk. And the type of complaint barely changes the risk. Funding, housing and food complaints all sit near 20%. What matters is whether someone answers."},
    {"n": 9, "who": "unarine", "secs": 45, "title": "Named leaders, less damage",
     "say": "Third finding, from real protests: leadership matters. In 22 protests led by the SRC or a known student organisation, 4 reached property damage or arson, 18%. In 25 protests where leadership was unclear or disputed, 10 did, 40%. The sample is small, so we read this as a signal, not proof. It points straight at named march leaders and trained marshals. Katlego now shows how we turned these patterns into models."},
    {"n": 10, "who": "katlego", "secs": 40, "title": "Three models, three jobs",
     "say": "We built three models, each with one job. Model 1 reads protest reports. Model 2 tests whether anyone is able to predict which protest turns violent. Model 3 works out the damage each campus should expect. We tested every model on data it never saw during training."},
    {"n": 11, "who": "katlego", "secs": 70, "title": "Model 1: 81% right on reports it never saw",
     "say": "Model 1 is a report reader. It turns the words of a protest report into numbers, called TF-IDF, and a logistic regression decides violent or peaceful. We trained it on ISS reports and tested it on 171 reports it never saw. It got 81% right, against 55% for always guessing the most common answer. Its AUC, a score from 0.5 for guessing to 1 for perfect, is 0.88. The words make sense. Residents, tyres, burning and arrested push towards violent. March, marched and memorandum push towards peaceful. Why it matters: Sasria uses it to sort incident reports, so a peaceful protest never counts against a campus."},
    {"n": 12, "who": "katlego", "secs": 70, "title": "Model 2: violence is close to impossible to predict",
     "say": "Model 2 asked a hard question: is it possible to tell in advance which student protest ends in damage? We used our 47 real protests, 14 of which reached damage or arson, and a regularised logistic regression with five features, such as the trigger, the registration period and an earlier protest. We tested it by leaving one protest out at a time. The AUC was 0.56, close to a coin toss. We then shuffled the answers 1,000 times, and luck alone matched the model 41% of the time. So the honest result: this data does not predict which protest turns violent. That finding shaped our solution. Instead of predicting strikes, we reward prevention. Thabang now shows Model 3, the model the certificate runs on."},
    {"n": 13, "who": "thabang", "secs": 60, "title": "Model 3 sets a fair damage target for every campus",
     "say": "Model 3 is the damage calculator. For each campus it predicts two things: how often claims happen, with a Poisson model, and how big each claim is, with a Gamma model. Multiply them and you get expected damage. It uses only things a campus cannot control: student numbers, funding delays, poverty and the value of its buildings. We trained on ten years and tested on the four years after. It beat gradient boosting, random forest and a Tweedie model, with an average error of R14.0 million against R19.2 million for next year equals last year. Then the key check. Campuses which engaged students most before protests claimed 82% of their expected damage. Those which engaged least claimed 124%."},
    {"n": 14, "who": "thabang", "secs": 60, "title": "Judge the group, not one campus",
     "say": "One campus over three years is mostly luck. For a single campus, luck alone shows an 18% drop more than half the time. For a group of 40 campuses, only 9% of the time. So Sasria judges the certified group, not one campus. In the simulated data, the 40 most engaged campuses claimed 64% of expected damage and the other 80 claimed 132%. That gap is worth R790 million. Sasria pays 25% back, about R198 million, into SRC and management funds, and keeps the rest. Across the sector, Sasria's net saving after the rebate is about 14%."},
    {"n": 15, "who": "thabang", "secs": 35, "title": "Why marshals: the law and the data agree",
     "say": "The mentors asked us to go deeper on marshals. The law already asks for them. The Regulation of Gatherings Act makes the convener appoint marshals, list them in the notice and make them clearly visible. The same Act makes organisers liable for riot damage unless they took all reasonable steps to prevent it, and the Constitutional Court upheld this in 2012. And our real data agrees: named leaders, 18% damage, unclear leaders, 40%."},
    {"n": 16, "who": "thabang", "secs": 40, "title": "The Safe Marshal Programme",
     "say": "Today nobody trains student marshals. Our programme: the SRC appoints one marshal for every 10 marchers and a chief marshal. Every marshal does a one-day course in January, before registration, and a refresher in July: the law, the route, calm talk to bring tempers down, keeping doors and emergency routes open, first aid, and one contact point with campus security and the police. Sasria pays for the training as part of the certificate. A trained marshal team protects students, and it protects the SRC from liability."},
    {"n": 17, "who": "thabang", "secs": 90, "title": "Live demo",
     "say": "Let me show it working. [Open the demo, click tab 2, Check a campus.] This is UJ Soweto Campus. Model 3 expects R129 million of damage over three years. The diamond shows the real damage, R32 million, below its luck band, and the campus meets the checklist, so the certificate stamp appears. [Click tab 3, Group rebate.] Here is the group. I move the slider from 25% to 40%. The rebate grows, and Sasria still keeps most of the saving. [Click tab 4, Freedom check, then the Peaceful example button.] And the freedom check. I paste a peaceful report about students handing over a memorandum. The model gives it about a 29% chance of violence, so it never counts against the campus."},
    {"n": 18, "who": "thabang", "secs": 45, "title": "Protests continue. Damage falls. Rights stay",
     "say": "So: protests continue, damage falls, and students keep their rights. Next steps: a pilot with a few TVET colleges and one university, an independent assessor to check the measures, and a marshals-present field added to Sasria's incident records so the effect gets measured. Our limits: Sasria's data is simulated, and our results show links, not proof of cause. That is why we start with a pilot. Thank you. We welcome your questions."},
]

MARSHAL = {
    "law": [
        ("Section 3", "The gathering notice lists how many marshals there are, their names where possible, and how people tell them apart."),
        ("Section 8(1)", "The convener appoints the marshals. They keep the gathering peaceful and must be clearly distinguishable."),
        ("Section 8(4), 8(9), 8(10)", "Marshals take reasonable steps to keep weapons out, keep entrances and emergency routes open, and make sure nobody gets forced to join."),
        ("Section 11", "Organisers are jointly liable for riot damage, unless they show they took all reasonable steps to prevent it. The Constitutional Court upheld this in SATAWU v Garvas (2012)."),
    ],
    "plan": [
        ("Who", "The SRC picks student volunteers and one chief marshal. Their names go in the gathering notice."),
        ("How many", "One marshal for every 10 marchers, the ratio a South African protest guide reports from the authorities."),
        ("When", "A one-day course every January, before registration, and a half-day refresher in July. 17 of our 47 real protests started in February."),
        ("What they learn", "1. Rights and the law. 2. The route and the notice. 3. Calm talk to bring tempers down. 4. Keep doors and emergency routes open, keep weapons out, force nobody. 5. First aid and emergency numbers. 6. One contact point with campus security and the police, then an incident log and a debrief."),
        ("Kit", "Bright numbered bibs, a chief marshal phone group, first aid kits."),
        ("Who trains", "Campus protection services with an independent conflict-resolution trainer. The SRC helps design the course."),
        ("Who pays", "Sasria, as part of the certificate. One Maluti-size fire costs about R15 million."),
        ("How Sasria checks", "A marshal register, a copy of the notice, a short debrief after each march, a survey question on whether marshals helped, and a new marshals-present field in Sasria's incident records."),
    ],
}

QA_ALL = [
    ("Is your data real?", "Partly. Our 47 student protests, the ISS reports and the cost figures are real, and every row has a source. Sasria's five datasets are simulated by the organisers, so we read them for patterns only, and every chart from them says so."),
    ("Does this stop students from striking?", "No, and it is designed not to. A peaceful protest never counts against a campus. We aim at the fire, not the march. The SRC co-signs the certificate, and an independent survey asks students twice a year whether they feel free to protest."),
    ("Who pays the rebate and who gets it?", "Sasria pays it out of the claims it saves, so it costs Sasria nothing extra. The certified campuses get it as a group, split by size, into a fund the SRC and management run together. Nobody pays anything back."),
    ("What happens to a campus which does badly?", "It gets a review visit from Sasria, not a fine. Uncertified campuses keep normal cover with the normal excess."),
    ("Why not predict which protest turns violent?", "We tried. Model 2 scored an AUC of 0.56, close to a coin toss. So we reward prevention instead of predicting strikes."),
    ("What is new in your idea?", "Sasria's 2026 policy asks for additional risk mitigation measures and never defines them. We define them, give a fair way to measure them, and share the saving with the campuses and students who made it happen."),
    ("How would this start?", "With a pilot: a few TVET colleges and one university, an independent assessor, a dispute rule with the SRC, and a comparison against similar campuses."),
]

QA = {
    "zwayi": [
        ("Why did you pick this problem?", "The brief asks how Sasria, students, SRCs and management work together to tackle the causes of property damage without undermining the right to peaceful protest. Our certificate gives each of those four groups a role and a reward."),
        ("Where do the 47 protests come from?", "We coded them ourselves from news reports and official statements, from 2015 to 2026. Every row has a source link and a verification flag. On 7 December we rechecked them, and 11 now carry a full-page check."),
        ("Why use ISS reports from 2013 and 2014?", "They are the only public protest reports with a violent or peaceful label, 855 after cleaning. We use them to train the report reader. On the education reports alone, the model still scores an AUC of 0.86."),
        ("What does no excess mean?", "An excess is the part of a claim the insured pays before insurance pays. Certified campuses pay none. If no excess is already Sasria's normal deal, the reward becomes an excess for uncertified campuses instead."),
        ("Why marshals?", "Three reasons. The law already requires them. Our real data shows protests with named leaders reached damage 18% of the time, against 40% without. And trained marshals help organisers show they took reasonable steps, which matters for liability."),
        ("Does simulated data weaken the work?", "It limits the numbers, not the direction. The real events point the same way: talking early and clear leadership go with less damage. That is why we propose a pilot to measure the real effect."),
    ],
    "unarine": [
        ("How did you clean the data?", "We fixed mixed separators, three date formats and money stored as text. We fixed planted typos such as Pri-urban, removed repeated rows and set impossible negative amounts to blank. In the ISS reports we removed 21 duplicate or contradictory rows and logged each one."),
        ("Why February?", "February is registration. Fees, NSFAS and debt all land at once. 17 of our 47 real protests started in February, and Sasria's data shows four times the risk during registration compared with recess."),
        ("How strong is the leadership finding?", "It is a signal, not proof. 47 protests is a small sample. The Sasria data points the same way: engagement before a protest goes with less damage."),
        ("Is this correlation or causation?", "Correlation. Our charts show links. A pilot with similar campuses for comparison is the way to test cause."),
        ("What surprised you?", "The type of complaint barely changes the risk. Funding, housing and food complaints all sit near 19 to 21%. What matters is whether someone answers."),
        ("Do TVET colleges differ from universities?", "Not much in our real data: 5 of 15 TVET protests and 9 of 32 university protests reached damage or arson."),
        ("Do awareness campaigns work?", "In the survey, students who attended a campaign knew the money cost of damage more often: 64% against 47%."),
    ],
    "katlego": [
        ("Why logistic regression and not deep learning?", "We have 855 reports. A simple model trains fast, shows which words drive each answer and runs inside the demo in a browser. We tuned it with cross-validation, and its AUC stayed between 0.88 and 0.89 across 10 different splits."),
        ("What is AUC?", "A score for ranking. 0.5 means guessing, 1 means perfect. Model 1 scores 0.88, Model 2 scores 0.56."),
        ("Does Model 1 ever call a peaceful protest violent?", "Yes, 15 of 94 peaceful test reports. So the model sorts reports and a person decides. A peaceful protest never counts against a campus."),
        ("Did the model cheat by reading the label?", "We removed duplicates and split by report text, so the same story never sits in both training and test. With words like violent removed, the AUC stays at 0.90."),
        ("Why keep Model 2 when it failed?", "An honest no is a result. It showed prediction is the wrong path and pushed us to reward prevention."),
        ("Why only 47 protests?", "Those are the student protests we could back with a source. Quality over quantity."),
    ],
    "thabang": [
        ("Why the two-part GLM over gradient boosting?", "Lower average error, R14.0 million against R14.6 million, and it won in 98% of 2,000 bootstrap re-draws against gradient boosting. Insurers already price this way, how often times how big, and every factor reads as a plain multiplier."),
        ("Why leave out the measures a campus controls?", "Fairness. The model expects damage from what a campus cannot change. The gap between expected and actual then shows behaviour."),
        ("Why 25%?", "An example. Sasria sets the share. The demo slider shows the trade-off from 10% to 50%."),
        ("Could a campus game the certificate?", "An independent assessor checks the measures, the SRC co-signs, students answer an independent survey, and Sasria judges the group, not one campus."),
        ("Who trains the marshals and who pays?", "Campus protection services with an independent conflict-resolution trainer, and the SRC helps design the course. Sasria pays for the training as part of the certificate."),
        ("Could marshals be used to stop protests?", "No. The SRC appoints them, not management. Their job is a safe march, not no march. The law also bars forcing anyone to join."),
        ("How is it deployed?", "Today as a website: Model 1 runs in the browser and Model 3's results load from a data file. The code and notebooks are on GitHub. Next, a pilot dashboard for Sasria and the certified campuses."),
        ("What does Sasria save?", "In the simulated data, about 14% of claims after paying the rebate. A pilot measures the real number."),
    ],
}

WHY = {
    "zwayi": "The brief's scope asks how Sasria, students, SRCs and management work together to address the causes of property damage, promote responsible protest and build lasting risk measures without undermining the right to peaceful protest. Your part shows the judges we answer that exact question: four groups, one plan, and rights protected.",
    "unarine": "Compulsory objective 1 asks what makes protests escalate into property destruction, and why some campuses lose more than others. Your findings answer it: the money calendar, unanswered complaints, no engagement and unclear leadership. Each finding maps to one of the five measures.",
    "katlego": "The brief asks for evidence-based investigation. Your models show we tested ideas instead of assuming them. Model 1 protects the right to protest by telling peaceful from violent. Model 2's honest result explains why we chose prevention over prediction.",
    "thabang": "Compulsory objective 2 asks how students, SRCs, management and Sasria work together on risk mitigation. Optional objectives 3 and 4 ask for prevention and education. Model 3, the group rebate, the marshal programme and the demo show how the plan works in practice and who gains.",
}

ELI5 = {
    "zwayi": "Picture a school where pupils keep complaining the tuck shop opens late. Most pupils complain and move on. Once in a while a few break a window, and an insurance company pays for the glass. Our idea: the school earns a gold star and some money back when it listens early, so fewer windows break. Pupils still complain as loud as they like.",
    "unarine": "Before you build a puzzle, you tip out all the pieces and sort them. That is EDA. We sorted the pieces and found three things. Protests happen most in February, when money is due. They turn rough when nobody answers. And they go better when someone clearly leads.",
    "katlego": "Model 1 is like a teacher who reads a story and says: this one sounds angry, this one sounds calm. Model 2 tried to guess which party gets out of hand, and it did no better than flipping a coin. So we stopped guessing and started rewarding good behaviour.",
    "thabang": "Model 3 is a weather forecast for damage: how much a campus should expect. When a group of campuses gets less than the forecast, Sasria shares the money it saved. Marshals are like class monitors on a school trip: they keep everyone together, calm and safe. The demo website lets anyone try all of this.",
}

BRIEF = {
    "zwayi": ["You open the talk and set the scene in 3 minutes 30 seconds.", "You explain the problem, the challenge question, our solution in one picture, and the data we used.", "You hand over to Unarine with: Unarine now shows what the data told us."],
    "unarine": ["You show how we cleaned the data and what we found, in 3 minutes.", "Three findings: the money calendar, silence turns complaints into damage, and named leaders mean less damage.", "Each finding links to one of the five measures. You hand over to Katlego."],
    "katlego": ["You explain the machine learning in 3 minutes.", "Model 1 reads reports (81% right). Model 2 shows violence is close to impossible to predict (AUC 0.56).", "Model 2's result is why we reward prevention. You hand over to Thabang."],
    "thabang": ["You run the last 5 minutes 30 seconds: Model 3, the group rebate, the marshal programme, the live demo and the close.", "You show how the plan works in practice and who gains.", "You end with the ask: a pilot, then you invite questions."],
}

FIGS = {
    "zwayi": [("q7_costs.png", "The cost of damage", "Each bar is one campus. The longer the bar, the more money the damage cost. Fort Hare 2025 tops the list."),
              ("q2_map.png", "Where our 47 real protests happened", "Each dot is a protest. Bigger and darker dots reached damage or arson. Protests happen in every province."),
              ("d1_data_quality.png", "How complete our data is", "Left: how full each column is. Right: protests per year, and how many we checked on the full source page.")],
    "unarine": [("q1_when.png", "When protests happen", "Right chart: February towers over every other month. That is registration."),
                ("s1_repeat_reports.png", "Repeated complaints raise the risk", "Simulated Sasria data. The more often students repeat a complaint, the more often the protest causes damage: 14% up to 30%."),
                ("s2_engagement.png", "Talking first halves the risk", "Simulated Sasria data. No engagement 26%, engagement plus mediation 13%."),
                ("f_leadership.png", "Named leaders, less damage", "Real protests. With a named leader, 18% reached damage or arson. With unclear leadership, 40%."),
                ("s3_funding_delay.png", "Late money, more damage", "Simulated Sasria data. Campuses with the longest funding delays had about five times the damaging protests of the shortest.")],
    "katlego": [("m1_test_results.png", "Model 1 on 171 unseen reports", "Left: 79 peaceful and 60 violent reports labelled right. Right: the curve sits far above guessing, AUC 0.88."),
                ("m1_word_weights.png", "The words Model 1 learned", "Red words push towards violent (residents, tyres, burning). Blue words push towards peaceful (march, memorandum)."),
                ("m2_permutation_test.png", "Model 2 against pure luck", "Blue bars: scores from 1,000 shuffled answer sets. The red line, our model, sits in the middle. Luck does as well."),
                ("m2_damage_by_trigger.png", "Damage rate by trigger, real protests", "Leadership fights reached damage 3 times out of 3. NSFAS failures 2 times out of 15.")],
    "thabang": [("m3_model_comparison.png", "Model 3 against the other models", "Left: average error, shorter is better. The two-part GLM (dark bar) is the shortest."),
                ("m3_engagement_check.png", "The key check", "Simulated Sasria data. Low engagement 124% of expected damage, high engagement 82%."),
                ("m3_luck_by_group.png", "Luck shrinks in a group", "One campus swings from 13% to 237% of expected by luck alone. Forty campuses: 83% to 118%."),
                ("demo_campus.png", "The demo: one campus", "UJ Soweto Campus. Expected R129 million, actual R32 million, below the luck band, stamp shown.")],
}

if __name__ == "__main__":
    json.dump({"team": TEAM, "slides": SLIDES, "marshal_law": MARSHAL["law"]}, open("/home/claude/pres/content.json", "w"), indent=1)
    for k in TEAM:
        s = [x for x in SLIDES if x["who"] == k]
        w = sum(len(x["say"].split()) for x in s); t = sum(x["secs"] for x in s)
        print(k, "words", w, "secs", t, "wpm", round(w / t * 60))
    print("total secs", sum(x["secs"] for x in SLIDES))

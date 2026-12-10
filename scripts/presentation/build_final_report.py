import sys; sys.path.insert(0, '/home/claude/pres')
from build_pdfs import *  # shared styles and helpers
from reportlab.platypus import CondPageBreak

OUT = '/home/claude/pres/pdfs/Final_Report_Safe_Campus_Certificate.pdf'
FIG = '/home/claude/eduvators-tvet-pulse._/figures/'

def tbl(rows, widths, head=True):
    t = Table([[P(c, B) for c in r] for r in rows], colWidths=widths)
    st = [('GRID', (0, 0), (-1, -1), 0.5, LINE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
          ('LEFTPADDING', (0, 0), (-1, -1), 5), ('RIGHTPADDING', (0, 0), (-1, -1), 5)]
    if head: st.append(('BACKGROUND', (0, 0), (-1, 0), PALE))
    t.setStyle(TableStyle(st)); return t

def fig(name, cap, h=7.5 * cm):
    return KeepTogether([img(FIG + name, maxh=h), P(cap, SM), Spacer(1, 8)])

def bullets(items):
    return [P('&bull; ' + x, B) for x in items]

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.7 * cm,
                        bottomMargin=1.7 * cm, title='The Safe Campus Certificate: final report',
                        author='Team Eduvators')
f = []

# ---------------- Cover
logos = [ASSET + n for n in ['dirisa_sdc.png', 'nicis_dirisa.png', 'eduvos.png', 'sasria.png']]
lt = Table([[img(p, maxw=W / 4 - 12, maxh=2 * cm) for p in logos]], colWidths=[W / 4] * 4)
lt.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER'), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
f += [lt, Spacer(1, 16),
      P('DIRISA Student Datathon Challenge 2026. Sasria challenge. Final submission.', SM),
      P('The Safe Campus Certificate', H1),
      P('Rewarding the campuses where protest stays peaceful', H3),
      Spacer(1, 6),
      tbl([['Team', 'Eduvators, Eduvos'],
           ['Members', 'Thabang Manyama (team lead), Zwayi Mbokane, Unarine Luvhengo, Katlego Bopape'],
           ['Theme', 'Understanding Student Protest Dynamics in South Africa'],
           ['Date', '10 December 2026'],
           ['This report', 'Our final problem statement, and every earlier deliverable brought up to date: ideas, proposed solution and data understanding, data exploration, models and results, and the final solution.']],
          [3.2 * cm, W - 3.2 * cm], head=False),
      Spacer(1, 12),
      box(P('<b>In one paragraph.</b> Students protest every year, mostly about money, and most protests stay peaceful. When a protest turns violent, Sasria pays for the damage, and every rand spent on repairs leaves education. Our data shows damage follows late money, unanswered complaints and unclear leadership, and we found no way to predict which single protest turns violent. So we reward prevention instead. The Safe Campus Certificate asks a campus for five measures. Sasria judges the certified group against a fair damage target from our Model 3, and shares 25% of the saving with a fund the SRC and management run together. A peaceful protest never counts against anyone.', B)),
      Spacer(1, 10),
      P('<b>Data notice.</b> Datasets 1 to 4 are real, and every row carries a source link. The five Sasria datasets are simulated by the organisers: we read them for patterns only, and every result from them says so.', SM),
      ]

# ---------------- Contents
f += [PageBreak(), P('Contents', H2)]
for x in ['1. How our work grew across the five deliverables',
          '2. Problem statement',
          '3. Objectives and scope',
          '4. The proposed solution: the Safe Campus Certificate',
          '5. Data sources and data understanding',
          '6. Methodology',
          '7. Data exploration: three findings',
          '8. Models and results',
          '9. The demo website',
          '10. Societal impact, recommendations and future work',
          '11. Limitations',
          '12. Reproducibility and files']:
    f += [P(x, B)]

# ---------------- 1. Evolution
f += [Spacer(1, 10), P('1. How our work grew across the five deliverables', H2),
      P('Our earlier submissions described the Complaint Clock, a tool that tracks every student complaint until someone answers. The data from submissions 3 and 4 changed our solution. This report replaces the earlier problem statement and solution with the final ones.', B),
      tbl([['Deliverable', 'What we submitted', 'What changed it'],
           ['1. Ideas', 'Early intervention and awareness (brief objectives 3 and 4).', 'Mentor review of the ideas.'],
           ['2. Proposed solution and data understanding', 'The Complaint Clock, our four real datasets and their quality checks.', 'Sasria released five more datasets, so we added them.'],
           ['3. Data exploration and visualisation', 'The money calendar, unanswered complaints and leadership as the paths to damage.', 'Silence and leadership mattered more than the type of complaint, so the solution had to reward behaviour.'],
           ['4. Models and results', 'Three models: report reader, escalation checker, damage calculator.', 'Model 2 showed violence cannot be predicted from our data. Model 3 showed one campus is mostly luck.'],
           ['5. Final', 'The Safe Campus Certificate: reward prevention, judge the group, protect the right to protest.', 'This report.']],
          [4 * cm, 6.5 * cm, W - 10.5 * cm]),
      Spacer(1, 6),
      P('The two results from deliverable 4 decided the final design. We could not predict strikes, so we stopped trying and rewarded prevention. One campus over three years is mostly luck, so Sasria judges a group of campuses.', B)]

# ---------------- 2. Problem statement
f += [PageBreak(), P('2. Problem statement', H2),
      box(P('<b>Problem statement.</b> Student protest is a constitutional right, and most protests in South Africa stay peaceful. When a protest turns violent, the damage falls on Sasria, the state insurer for riot damage, and on students, because every rand spent on repairs leaves education. Campuses have no clear, rewarded way to lower that risk, and Sasria has no fair way to tell a well-run campus from a lucky one.', B)),
      Spacer(1, 8),
      P('Why the problem matters', H3)]
f += bullets(['Damage runs to hundreds of millions of rand: about R120 million at the University of Johannesburg in 2015 and 2016, about R15 million for the Maluti TVET College fire in 2018, and a first estimate of R250 to R500 million for Fort Hare in 2025.',
              'The Sasria challenge brief reports 582 university claims worth about R1.34 billion between 2011/12 and 2025/26.',
              'Students lose most: one R15 million fire equals about 4,900 monthly TVET allowances.'])
f += [P('Three gaps we found', H3)]
f += bullets(['<b>A gap in the rules.</b> Sasria\'s 2026 policy wording requires "Additional Risk Mitigation Measures" without defining them for universities and colleges. Our certificate defines them.',
              '<b>A gap in the reward.</b> In the simulated data, the premium for tertiary cover is tiny, about R178,000 a year across the sector, so a premium discount gives a campus no reason to act. The money sits in claims, so the reward has to come from claims.',
              '<b>A gap in practice.</b> The Regulation of Gatherings Act already asks the convener of a march to appoint marshals, and makes organisers liable for riot damage unless they took all reasonable steps (section 11, upheld by the Constitutional Court in SATAWU v Garvas, 2012). Nobody trains student marshals.'])
f += [P('The challenge question', H3),
      P('How do Sasria, students, SRCs and university management work together to cut property damage during protests, without undermining the right to protest peacefully?', B)]

# ---------------- 3. Objectives
f += [P('3. Objectives and scope', H2),
      tbl([['Goal (from the brief)', 'Where we answer it'],
           ['1. Find what turns a protest into damage', 'Sections 7 and 8: the three findings, Models 2 and 3'],
           ['2. Design a plan where all four groups win', 'Section 4: the certificate and the group rebate'],
           ['3. Prevent escalation in practice', 'Section 4: the five measures and the Safe Marshal Programme'],
           ['4. Teach students what damage costs', 'Section 4: cost talks at registration'],
           ],
          [7.5 * cm, W - 7.5 * cm]),
      Spacer(1, 6),
      P('<b>Scope.</b> Public universities and TVET colleges in South Africa. We cover damage during student protest, not crime unrelated to protest. We do not limit protest: the certificate measures damage, never the number of protests.', B)]

# ---------------- 4. Solution
f += [PageBreak(), P('4. The proposed solution: the Safe Campus Certificate', H2),
      P('A university or TVET campus earns the certificate with five measures. Each one comes from a finding in our data.', B),
      tbl([['Measure', 'The finding behind it'],
           ['1. Answer student complaints within 14 days', 'Repeated, unanswered complaints doubled the damage rate (section 7)'],
           ['2. Offer mediation before a protest', 'Talking first halved the damage rate (section 7)'],
           ['3. Publish NSFAS and fee payment dates', 'Protests follow the money calendar (section 7)'],
           ['4. Fair SRC elections, named march leaders and trained marshals', 'Named leaders 18% damage, unclear leaders 40% (section 7)'],
           ['5. Talk about the cost of damage at registration', 'One fire equals thousands of monthly allowances']],
          [7.5 * cm, W - 7.5 * cm]),
      Spacer(1, 8),
      P('What each group gets', H3),
      tbl([['Group', 'What it gets'],
           ['Sasria', 'Fewer and smaller claims: about 14% net saving after the rebate (simulated data). A clear meaning for "Additional Risk Mitigation Measures".'],
           ['Campus management', 'Full cover with no excess and faster claims. A share of the group rebate.'],
           ['SRC and students', 'The rebate goes into a fund the SRC and management run together. Trained marshals protect students and the SRC from liability.'],
           ['Everyone', 'A peaceful protest never counts against a campus.']],
          [4 * cm, W - 4 * cm]),
      Spacer(1, 8),
      P('The group rebate', H3),
      P('Sasria compares the certified group\'s claims over three years with Model 3\'s expected damage. When the certified group beats its target by more than uncertified campuses do, 25% of the saving returns to the group. Nobody pays money back: without a saving there is no rebate. Model 3 showed that one campus\'s three-year damage is mostly luck, so the rebate judges the group, never one campus.', B),
      P('Protecting the right to protest', H3)]
f += bullets(['Sasria counts rand of damage, never the number of protests.',
              'The SRC co-signs the certificate.',
              'An independent student survey, twice a year, asks whether students still feel free to protest.'])
f += [P('The Safe Marshal Programme', H3),
      P('The SRC appoints one marshal for every 10 marchers, plus a chief marshal. Each marshal trains for a day in January, before registration, and again in July: the law, the route, calming tempers and first aid. Sasria pays for the training as part of the certificate. The law already asks for marshals:', B)]
import json
ml = json.load(open('/home/claude/pres/content.json'))['marshal_law']
f += [tbl([['Regulation of Gatherings Act 205 of 1993', 'What it says']] + [[a, b] for a, b in ml], [5 * cm, W - 5 * cm])]

# ---------------- 5. Data
f += [Spacer(1, 10), P('5. Data sources and data understanding', H2),
      tbl([['Dataset', 'Rows', 'Source'],
           ['1. ISS protest reports, 2013 to 2014', '855 (21 duplicate or contradictory rows removed and logged)', 'Institute for Security Studies, Protest and Public Violence Monitor'],
           ['2. Student protest events, 2015 to 2026', '47 (15 TVET, 32 university)', 'Coded by our team from news and official statements, one source link per row'],
           ['3. NSFAS TVET payment notices, 2026', '5', 'NSFAS, government and media statements'],
           ['4. Cost and funding figures', '45', 'DHET, NSFAS, Sasria, universities, Parliament'],
           ['5. Sasria datasets (SIMULATED)', '150,000 grievances, 25,000 incidents, 30,000 claim lines, 100,000 survey answers, 21,600 operations rows', 'Supplied by Sasria and DIRISA for this challenge']],
          [5 * cm, 5.2 * cm, W - 10.2 * cm]),
      Spacer(1, 8),
      P('Data quality and cleaning', H3),
      P('The organisers planted errors in the Sasria files. A model fed these errors learns wrong lessons, so we cleaned first.', B),
      tbl([['Problem', 'Example', 'Our fix'],
           ['Exact duplicate rows', 'the same protest twice', 'drop the copy'],
           ['Repeated IDs with changed text', '"A CAMPUS GATHERING..." beside "A campus gathering..."', 'keep the first row per ID'],
           ['Mixed separators', 'commas in one file, semicolons in two others', 'read each file with its own separator'],
           ['Three date formats', '2020-03-10, 2020/03/10, 10/03/2020', 'read every format into one date'],
           ['Money stored as text', '"R 1,341,847.29"', 'strip "R" and commas, store a number'],
           ['Extra spaces and capitals', '" MARCH " beside "March"', 'trim spaces, use the most common spelling'],
           ['Spelling mistakes', '"Pri-urban" beside "Peri-urban"', 'replace with the correct spelling'],
           ['Negative amounts and counts', 'a negative damage value', 'mark as missing']],
          [4.2 * cm, 6.3 * cm, W - 10.5 * cm]),
      Spacer(1, 6),
      P('<b>Verification.</b> On 7 December 2026 we rechecked every figure and event named in our work against its source. We rejected two public GitHub "protest" datasets because scripts had generated them.', B)]

# ---------------- 6. Methodology
f += [P('6. Methodology', H2),
      P('We worked in three steps, in this order, and kept every step in a notebook.', B)]
f += bullets(['<b>Clean</b> (notebooks 01 and 04): load every file, fix the problems above, log every removed row.',
              '<b>Explore</b> (notebooks 02 and 04): ten questions on the real data and seven on the Sasria data, one chart per question.',
              '<b>Model</b> (notebook 03): three models, each with one job, each tested on data it never saw. We kept honest results, including the weak one.'])

# ---------------- 7. EDA
f += [CondPageBreak(12 * cm), P('7. Data exploration: three findings', H2),
      P('Finding 1: protests follow the money calendar', H3),
      P('17 of our 47 real protests began in February, at registration, when fees and funding bite. Most start over NSFAS payments, fees or debt. In the Sasria data, a damaging protest is four times as likely during registration as during recess, and campuses with the longest funding delays had about five times the damaging protests of campuses with the shortest. Prevention has to start in January.', B),
      fig('q1_when.png', 'Real student protests by month they started, 2015 to 2026 (n = 47).'),
      P('Finding 2: silence turns complaints into damage', H3),
      P('When students reported the same complaint five times or more before a protest, 30% of those protests caused property damage, against 14% when nobody had to repeat it. When management talked to students first and offered mediation, 13% caused damage, against 26% with no engagement. The type of complaint barely mattered: funding, housing and food all sit near 20%. What matters is whether someone answers. (Sasria data, simulated.)', B),
      fig('s2_engagement.png', 'Share of protests with property damage, by engagement before the protest. Sasria data, simulated.'),
      P('Finding 3: named leaders, less damage', H3),
      P('In 22 real protests led by the SRC or a known student organisation, 4 reached property damage or arson (18%). In 25 protests where leadership was unclear or disputed, 10 did (40%). The sample is small, so we read this as a signal, not proof. It points straight at named march leaders and trained marshals.', B),
      fig('f_leadership.png', 'Real student protests reaching damage or arson, by who led them (n = 47).')]

# ---------------- 8. Models
f += [PageBreak(), P('8. Models and results', H2),
      tbl([['Model', 'Job', 'Method', 'Headline result'],
           ['1. Report reader', 'Read a protest report: violent or peaceful?', 'TF-IDF and logistic regression', '81% right on 171 unseen reports'],
           ['2. Escalation checker', 'Can we predict which protest turns violent?', 'Regularised logistic regression, 5 features', 'AUC 0.56: close to a coin toss'],
           ['3. Damage calculator', 'Expected damage for each campus', 'Poisson GLM (how often) times Gamma GLM (how big)', 'Lowest error of six methods']],
          [3.3 * cm, 4.3 * cm, 4.6 * cm, W - 12.2 * cm]),
      Spacer(1, 8),
      P('Model 1: the report reader', H3),
      P('Trained on ISS reports, with reports split so no text appears in both training and test sets. On 171 test reports: accuracy 81.3% (55% for always guessing the most common answer), precision 0.80, recall 0.78, F1 0.79, AUC 0.88. Words such as residents, tyres, burning and arrested push towards violent. March, marched and memorandum push towards peaceful. <b>Use in the solution:</b> Sasria sorts incident reports, so a peaceful protest never counts against a campus.', B),
      fig('m1_test_results.png', 'Model 1 on 171 reports it never saw.', h=6.5 * cm),
      P('Model 2: the escalation checker', H3),
      P('On our 47 real protests, 14 of which reached damage or arson, tested by leaving one protest out at a time: AUC 0.56 and Brier score 0.26. When we shuffled the answers 1,000 times, luck alone matched the model 41% of the time (p = 0.41). <b>The honest result:</b> this data does not predict which protest turns violent. That finding shaped our solution: instead of predicting strikes, we reward prevention.', B),
      fig('m2_permutation_test.png', 'Model 2 against 1,000 shuffled versions of the answers.', h=6 * cm)]
f += [CondPageBreak(9 * cm), P('Model 3: the damage calculator', H3),
      P('Model 3 predicts how often a campus claims and how big each claim is, from things a campus cannot control: student numbers, funding delays, poverty and building value. We trained on 2012/13 to 2021/22 and tested on 2022/23 to 2025/26. Each year, expected damage gets scaled so all campuses together add up to what Sasria actually paid that year. (Sasria data, simulated.)', B),
      tbl([['Method', 'Average error (R million)', 'Ranking (Spearman)'],
           ['Next year equals last year', '19.2', '0.29'],
           ['Campus 3-year average', '16.5', '0.31'],
           ['Tweedie GLM', '15.4', '0.58'],
           ['Random forest', '14.8', '0.57'],
           ['Gradient boosting', '14.6', '0.55'],
           ['<b>Two-part GLM (Model 3)</b>', '<b>14.0</b>', '<b>0.58</b>']],
          [7 * cm, 5 * cm, W - 12 * cm]),
      Spacer(1, 6),
      P('In bootstrap re-draws of the test years, Model 3 had the smaller average error than gradient boosting 98% of the time, and than random forest and Tweedie 100% of the time. <b>The key check:</b> campuses which engaged students most claimed 82% of their expected damage, those which engaged least claimed 124%.', B),
      fig('m3_engagement_check.png', 'Actual damage as a share of Model 3 expected damage, by engagement before protests. Sasria data, simulated.', h=6.5 * cm),
      KeepTogether([P('Why Sasria judges the group', H3),
      P('One campus over three years is mostly luck: for one campus, luck alone shows an 18% drop 56% of the time. For a group of 40 campuses, only 9% of the time. The luck range we built for each campus covers 8 in 10 normal periods by design; on the test years, 73% of campuses landed inside it.', B),
      fig('m3_luck_by_group.png', 'Chance that luck alone shows an 18% drop, by number of campuses judged together. Sasria data, simulated.', h=6.5 * cm)]),
      P('The business case', H3),
      P('In the simulated data, the 40 most engaged campuses claimed 64% of expected damage and the other 80 claimed 132%. That gap is worth about R790 million over three years. A 25% rebate pays about R198 million into SRC and management funds. If every campus engaged like the top third, claims over three years would fall from R5.32 billion to R4.36 billion, and after rebates Sasria would save about R723 million, 13.6% of claims today.', B)]

# ---------------- 9. Demo
f += [PageBreak(), P('9. The demo website', H2),
      P('One web page that turns the three models into something a judge can click. Model 1 runs inside the browser. The other tabs read results from our notebooks.', B),
      tbl([['Tab', 'What it shows'],
           ['1 The idea', 'The problem, the certificate and the headline numbers'],
           ['2 Check a campus', 'One campus against its Model 3 forecast and luck range. Example: UJ Soweto Campus, expected R129 million, actual R32 million, stamp awarded'],
           ['3 Group rebate', 'The certified group against the rest, with a slider for the rebate share'],
           ['4 Freedom check', 'Model 1 reads a protest report live. A peaceful report scores about 29% chance of violence'],
           ['5 Who pays?', 'Real damage figures and what they cost in NSFAS allowances']],
          [3.5 * cm, W - 3.5 * cm]),
      Spacer(1, 6),
      P('<b>Live:</b> <link href="https://don4chnge.github.io/safe-campus-certificate/demo/" color="#0f8a64"><u>https://don4chnge.github.io/safe-campus-certificate/demo/</u></link>', B),
      P('Or run it from the <font face="Courier">demo</font> folder with <font face="Courier">python -m http.server 8000</font>, then open http://localhost:8000.', B)]

# ---------------- 10. Impact
f += [P('10. Societal impact, recommendations and future work', H2),
      P('Societal impact', H3)]
f += bullets(['<b>Protests continue.</b> The certificate never counts protest, only damage.',
              '<b>Damage falls.</b> Money stays in education: residences, libraries and allowances instead of repairs.',
              '<b>Rights stay.</b> The SRC co-signs, and students say twice a year whether they still feel free to protest.',
              '<b>Safer marches.</b> Trained marshals protect students and help an SRC show it took all reasonable steps.'])
f += [P('Recommendations', H3)]
f += bullets(['Sasria adopts the five measures as its definition of "Additional Risk Mitigation Measures" for universities and TVET colleges.',
              'Sasria pays the group rebate after each three-year review, into joint SRC and management funds.',
              'Sasria funds the Safe Marshal Programme as part of the certificate.'])
f += [P('Future work', H3)]
f += bullets(['A pilot with a few TVET colleges and one university, checked by an independent assessor.',
              'A "marshals present" field in Sasria\'s incident records, so the effect of marshals gets measured.',
              'Test whether a yearly payout on a rolling three-year window keeps students more motivated than a three-year payout.',
              'Retrain Model 3 on real Sasria claims once a pilot starts.'])

# ---------------- 11. Limitations
f += [P('11. Limitations', H2)]
f += bullets(['The Sasria datasets are simulated by the organisers. Every Sasria number in this report shows a pattern, not a real event.',
              'Our results show links, not proof of cause. That is why we start with a pilot.',
              'The leadership finding rests on 47 real protests. We read it as a signal.',
              'Model 1 learned from ISS reports from 2013 and 2014. Reports written today may use other words.'])

# ---------------- 12. Files
f += [CondPageBreak(9 * cm), P('12. Reproducibility and files', H2),
      tbl([['What', 'Where'],
           ['Presentation', 'docs/presentation/Safe_Campus_Final_Presentation.pptx (PDF copy beside it)'],
           ['Notebooks', 'notebooks/01 to 04, and as web pages in docs/notebook_pages/'],
           ['Datasets', 'data/processed/, data/sasria_raw/, data/reference/'],
           ['Code', 'scripts/, demo/, models/, results/, figures/'],
           ['Earlier deliverables', 'docs/earlier_submissions/ (they describe the Complaint Clock, which grew into this solution)'],
           ['This report', 'docs/Final_Report_Safe_Campus_Certificate.pdf']],
          [4 * cm, W - 4 * cm]),
      Spacer(1, 6),
      P('<b>How to run.</b> Install the libraries with <font face="Courier">pip install -r requirements.txt</font>, then run the notebooks in order: 01, 02, 04, then 03. On 9 December 2026 we cloned the repository into an empty folder and ran all four notebooks from start to finish with no errors and with the same results.', B),
      P('<b>Live demo.</b> <link href="https://don4chnge.github.io/safe-campus-certificate/demo/" color="#0f8a64"><u>https://don4chnge.github.io/safe-campus-certificate/demo/</u></link>', B),
      P('<b>Animated presentation.</b> <link href="https://don4chnge.github.io/safe-campus-certificate/docs/presentation/animated/" color="#0f8a64"><u>https://don4chnge.github.io/safe-campus-certificate/docs/presentation/animated/</u></link>', B),
      P('<b>Repository.</b> <link href="https://github.com/Don4chnge/safe-campus-certificate" color="#0f8a64"><u>https://github.com/Don4chnge/safe-campus-certificate</u></link>', B)]

doc.build(f)
print(OUT)

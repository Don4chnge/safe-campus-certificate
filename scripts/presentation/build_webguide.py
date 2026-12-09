import sys, re; sys.path.insert(0, '/home/claude/pres')
from build_pdfs import *  # styles and helpers shared with the speaker guides
from content import TEAM, SLIDES
from reportlab.platypus import CondPageBreak

OUT = '/home/claude/pres/pdfs/Website_and_Demo_Guide.pdf'
DEMO = 'https://claude.ai/artifact/66Vj8p6igcms6DfqsFWLt4'
DECK = 'https://claude.ai/artifact/KVLHmFkzLQs3CXYNfv9MXJ'
SHOT = '/tmp/web/'

def crop(name, y0=182, y1=1350):
    out = f'/tmp/web/c_{name}.jpg'
    PI.open(SHOT + f'w_{name}.png').convert('RGB').crop((0, y0, 2160, y1)).save(out, quality=88)
    return out

def table(rows, widths, head=True):
    t = Table([[P(c if isinstance(c, str) else str(c), B) for c in r] for r in rows], colWidths=widths)
    sty = [('GRID', (0, 0), (-1, -1), 0.5, LINE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
           ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6)]
    if head: sty += [('BACKGROUND', (0, 0), (-1, 0), PALE)]
    t.setStyle(TableStyle(sty)); return t

s17 = [s for s in SLIDES if s['n'] == 17][0]
parts = re.split(r'\[(.*?)\]', s17['say'])   # words, action, words, action, words ...
intro = parts[0].strip()
steps = [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]
assert len(steps) == 3, steps

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.7 * cm,
                        bottomMargin=1.7 * cm, title='Website and demo guide', author='Team Eduvators')
f = []

# Cover
logos = [ASSET + n for n in ['dirisa_sdc.png', 'nicis_dirisa.png', 'eduvos.png', 'sasria.png']]
lt = Table([[img(p, maxw=W / 4 - 12, maxh=2.2 * cm) for p in logos]], colWidths=[W / 4] * 4)
lt.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER'), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
f += [lt, Spacer(1, 18),
      P('DIRISA Student Datathon 2026, Sasria challenge. Team Eduvators, Eduvos.', SM),
      P('Website and demo guide', H1),
      P('What the website is, what Thabang shows on slide 17, the exact words, and how to run the animated presentation.', B),
      Spacer(1, 10),
      box(P('<b>One rule for everyone.</b> The words in this guide match the speaker guides, the animated deck notes and the PowerPoint notes word for word. Nobody changes a number on the day. If a number on screen differs from the script, say the number on screen.', B)),
      Spacer(1, 10),
      P('<b>The two links</b> (private to Thabang until he shares them, so present from his laptop, signed in to Claude):', B),
      P(f'&bull; Animated presentation: <link href="{DECK}" color="#0f8a64">{DECK}</link>', B),
      P(f'&bull; Demo website: <link href="{DEMO}" color="#0f8a64">{DEMO}</link>', B),
      Spacer(1, 10),
      P('<b>Data notice.</b> Campus figures, claims and survey readings come from Sasria\'s datasets, simulated by the organisers: patterns only, not real events. Protest counts, ISS reports and the damage figures on tab 5 are real.', SM),
      ]

# Part 1: the website
f += [PageBreak(), P('1. What the website is', H2),
      P('One web page that turns our three models into something a judge can click. It runs in the browser with no server. Model 1 runs live in the page, the same model as notebook 03. The other tabs read results we computed in the notebooks.', B),
      Spacer(1, 6),
      table([['Tab', 'What it shows', 'When we use it'],
             ['1 The idea', 'The problem, the certificate and the headline numbers: 82% against 124% of expected damage, about 14% net saving for Sasria.', 'Opening view. We start the demo here.'],
             ['2 Check a campus', 'One campus: expected damage from Model 3, its luck band, actual damage as a diamond, the five measures and survey readings. A certified campus gets the stamp.', 'Demo step 1 (UJ Soweto Campus).'],
             ['3 Group rebate', 'Certified pool against the rest. A slider sets the rebate share. Cards show damage avoided, rebate, what Sasria keeps.', 'Demo step 2 (slider 25% to 40%).'],
             ['4 Freedom check', 'Model 1 reads a protest report and gives the chance it turned violent. Words light up red (violent) or green (peaceful).', 'Demo step 3 (Peaceful example button).'],
             ['5 Who pays?', 'Real damage figures by university and what that money buys in NSFAS allowances.', 'Only in questions, if a judge asks who pays.']],
            [3.2 * cm, 8.4 * cm, W - 11.6 * cm]),
      Spacer(1, 8),
      P('Top bar buttons', H3),
      P('&bull; <b>Speaker notes</b> shows a short script under each tab. &bull; <b>Present</b> starts a guided tour with Next and Back. We do not use the tour on the day: slide 17 is about a minute, so Thabang clicks the tabs himself.', B),
      ]

# Part 2: slide 17
who = TEAM[s17['who']]['name']
f += [PageBreak(), P(f'2. Slide 17, live demo: {who}, {s17["secs"]} seconds', H2),
      P('Before slide 17, have the website open in a second browser tab on tab 1. On slide 17, switch to that tab. Do three clicks, say the words, then switch back to the deck for slide 18.', B),
      Spacer(1, 4), box(P(f'<b>Say first:</b> "{E(intro)}"', SAY))]
shots = ['campus', 'rebate', 'reader']
checks = ['Check on screen: Soweto Campus, Expected R129m, diamond at about R32m, green stamp at top right.',
          'Check on screen: Rebate share reads 40%. Sasria keeps R474m, more than the R316m rebate.',
          'Check on screen: 29%, and the line "The model reads this as a peaceful protest".']
for k, ((act, say), sh, chk) in enumerate(zip(steps, shots, checks), 1):
    f += [CondPageBreak(11 * cm), P(f'Step {k}: {E(act)}', H3), img(crop(sh), maxh=8.2 * cm),
          P(E(chk), SM), Spacer(1, 3), box(P(f'"{E(say)}"', SAY)), Spacer(1, 6)]
f += [P('Then say "Back to the slides" and switch to the deck for slide 18.', B)]

# Part 3: the animated deck
f += [PageBreak(), P('3. Running the animated presentation', H2),
      P('The deck is one web page with 18 slides. Charts draw themselves when a slide opens: bars grow, the month line traces January to December. The charts use the same style and numbers as our Jupyter notebooks.', B),
      Spacer(1, 6),
      table([['Key or button', 'What it does'],
             ['Right arrow, Space, Page Down, or click the slide', 'Next slide'],
             ['Left arrow, Page Up', 'Previous slide'],
             ['N', 'Show or hide the speaker notes: speaker, target time and the exact script'],
             ['R', 'Reset the clock to 0:00. Press it the moment the timekeeper says go'],
             ['Home', 'Back to slide 1'],
             ['Full screen button (bottom bar)', 'Fill the screen. Press it before you start']],
            [6.5 * cm, W - 6.5 * cm]),
      Spacer(1, 8),
      P('The clock', H3),
      P('The bottom bar shows the slide number and the time since you pressed R. The clock turns red when the team falls more than 10 seconds behind the plan for that slide. Red means the next speaker shortens, not rushes.', B),
      P('Who speaks when', H3),
      table([['Speaker', 'Slides', 'Starts at', 'Time']] +
            [[t['name'], f"{t['slides'][0]} to {t['slides'][-1]}", t['start'], t['time']] for t in TEAM.values()],
            [5.2 * cm, 3 * cm, 3 * cm, W - 11.2 * cm]),
      Spacer(1, 8),
      P('Before 09:00 checklist', H3)]
for x in ['Open the deck in one browser tab and the website in a second tab, on tab 1.',
          'On the website: Rebate share back at 25%, Freedom check box empty.',
          'Set browser zoom to 100%. Turn off notifications.',
          'Press Full screen on the deck. Press R when the timekeeper says go.',
          'Keep the PowerPoint file on a flash drive and in NextCloud as the backup.']:
    f += [P('&bull; ' + E(x), B)]

# Part 4: backup and questions
f += [PageBreak(), P('4. If something fails', H2),
      table([['Problem', 'What to do'],
             ['No internet or the link will not open', 'Present from the PowerPoint file. For slide 17, show the three screenshots in section 2 of this guide and say the same words.'],
             ['Website opens but a tab looks wrong', 'Say "Here is what it shows" and read the numbers from the script. Do not debug in front of the judges.'],
             ['Running late on the clock', 'Cut step 2 of the demo (the slider) and keep steps 1 and 3.']],
            [5.5 * cm, W - 5.5 * cm]),
      P('5. Questions judges may ask about the website', H2)]
QAW = [
    ('Is this real data?', 'The campus figures are Sasria\'s simulated data, given to us by the organisers, so the website shows patterns, not real events. The protest reports and damage figures on tab 5 are real.'),
    ('Is the model really running?', 'Yes. Model 1 runs in the browser, the same model as notebook 03. Type any report into tab 4 and it scores it live.'),
    ('Why does a peaceful report get 29%, not 0%?', 'The model gives a chance, never a certainty. Under 50% reads as peaceful. And a peaceful protest never counts against a campus. Sasria counts damage, never protest.'),
    ('What is the green band on tab 2?', 'The luck range. 8 in 10 normal three-year periods land inside it. A diamond below the band means the campus did better than luck explains.'),
    ('Why does the rebate slider stop at 50%?', 'So Sasria always keeps at least half of the damage the group avoids. At our proposed 25%, Sasria saves about 14% net.'),
    ('Can a campus fake the checklist?', 'Three measures come from Sasria\'s own data. The other two come from campus reports that the SRC signs off. Students answer a survey twice a year on whether they feel free to protest.'),
    ('Where will the website live after the datathon?', 'It is one web page with one data file, so it moves to any web host or to Sasria\'s own site.'),
]
for q, a in QAW:
    f += [KeepTogether([P(E(q), H3), P(E(a), B)])]
f += [Spacer(1, 10), P('AI use: We used Claude, an AI assistant, to help write code, format charts and edit text.', SM)]

doc.build(f)
print(OUT)

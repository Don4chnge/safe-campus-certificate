import sys, re; sys.path.insert(0, '/home/claude/pres')
from build_pdfs import *  # shared styles and helpers
from content import SLIDES
from reportlab.platypus import CondPageBreak
from PIL import ImageDraw, ImageFont

OUT = '/home/claude/pres/pdfs/Live_Demo_Explained.pdf'
FB = ImageFont.truetype('/home/claude/anim/DejaVuSans-Bold.ttf', 34)
ORANGE = (224, 123, 36)

def mark(src, out, pts, crop=None, scale=1.08):
    """Draw numbered orange circles. pts are (n, x, y) in the 2000-wide display coordinates."""
    im = PI.open(src).convert('RGB'); d = ImageDraw.Draw(im)
    for n, x, y in pts:
        x, y, r = x * scale, y * scale, 30
        d.ellipse((x - r, y - r, x + r, y + r), fill=ORANGE, outline='white', width=5)
        d.text((x, y), str(n), font=FB, fill='white', anchor='mm')
    if crop: im = im.crop(crop)
    im.save(out, quality=90); return out

def num(n):
    return f'<font color="#E07B24"><b>({n})</b></font>'

def keyed(items):
    out = []
    for n, head, text in items:
        out += [P(f'{num(n)} <b>{E(head)}</b>', B), P(E(text), B), Spacer(1, 3)]
    return out

def qa(pairs):
    out = []
    for q, a in pairs:
        out += [KeepTogether([P(f'<b>{E(q)}</b>', B), P(E(a), B), Spacer(1, 4)])]
    return out

s17 = [s for s in SLIDES if s['n'] == 17][0]
parts = re.split(r'\[(.*?)\]', s17['say'])
intro = parts[0].strip()
steps = [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts), 2)]
assert len(steps) == 3

img1 = mark('/tmp/web/w_campus.png', '/tmp/web/x_campus.jpg',
            [(1, 1336, 700), (2, 1600, 786), (3, 928, 830), (4, 1660, 567), (5, 1040, 1064)],
            crop=(int(745*1.08), int(478*1.08), int(1868*1.08), 1350))
img2 = mark('/tmp/web/c_rebate.jpg', '/tmp/web/x_rebate.jpg',
            [(1, 677, 560), (2, 455, 697), (3, 822, 697), (4, 455, 861), (5, 1795, 340), (6, 1760, 650), (7, 822, 861)],
            crop=(int(125*1.08), int(290*1.08), int(1870*1.08), int(1075*1.08)))
img3 = mark('/tmp/web/c_reader.jpg', '/tmp/web/x_reader.jpg',
            [(1, 480, 880), (2, 1440, 420), (3, 1336, 512), (4, 1100, 665), (5, 1440, 742)],
            crop=(int(125*1.08), int(290*1.08), int(1870*1.08), int(1010*1.08)))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.6 * cm,
                        bottomMargin=1.6 * cm, title='Live demo explained', author='Team Eduvators')
f = []

# Page 1: the idea of the demo
logos = [ASSET + n for n in ['dirisa_sdc.png', 'nicis_dirisa.png', 'eduvos.png', 'sasria.png']]
lt = Table([[img(p, maxw=W / 4 - 12, maxh=1.6 * cm) for p in logos]], colWidths=[W / 4] * 4)
lt.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER'), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
f += [lt, Spacer(1, 12), P('Live demo explained', H1),
      P('Slide 17, Thabang, 65 seconds. What each screen means, in plain words, so you can talk about it like you built it.', B),
      Spacer(1, 8),
      P('The demo in one sentence', H2),
      box(P('We show the judges three screens. Each one answers a question they already have in their head.', B)),
      Spacer(1, 6),
      table3 := Table([[P('<b>Screen</b>', B), P('<b>The judge is thinking</b>', B), P('<b>The screen shows</b>', B)],
                       [P('Tab 2, Check a campus', B), P('"Does your calculator work on a real campus?"', B), P('Yes. Soweto Campus claimed far less damage than a campus like it normally would, so it gets the stamp.', B)],
                       [P('Tab 3, Group rebate', B), P('"Who gets money, and does Sasria still win?"', B), P('The certified group gets a share of the damage it avoided. Sasria keeps the rest.', B)],
                       [P('Tab 4, Freedom check', B), P('"Will this punish students for protesting?"', B), P('No. A peaceful report reads as peaceful. Sasria counts damage, never protest.', B)]],
                      colWidths=[3.6 * cm, 5.4 * cm, W - 9 * cm]),
      Spacer(1, 10),
      P('A picture to keep in your head', H2),
      P('Think of Model 3 as a weather forecast for damage. Before the season it says: "A campus like this one usually claims about this much." Then we look at what really happened. If the campus did much better than the forecast, and it did the work on the checklist, it earns the certificate.', B),
      P('Tab 2 shows one campus against its forecast. Tab 3 shows the whole certified group against its forecast, because one campus can get lucky but 40 campuses together cannot. Tab 4 shows that a peaceful protest never counts against anyone.', B),
      Spacer(1, 8),
      P('Before you start', H2)]
table3.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.5, LINE), ('BACKGROUND', (0, 0), (-1, 0), PALE),
                            ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
for x in ['Website open in a second browser tab, on tab 1.',
          'Rebate share slider at 25%. Freedom check box empty.',
          'In the circled pictures, the orange numbers match the numbered notes under each picture.']:
    f += [P('&bull; ' + E(x), B)]

# Screen 1
f += [PageBreak(), P('Screen 1: Check a campus', H2),
      P('<b>The question:</b> did this campus do better than a campus like it normally would?', B),
      img(img1, maxh=12 * cm), Spacer(1, 6)]
f += keyed([
    (1, 'Expected R129m (the black line)', 'The forecast. Model 3 says a normal campus like Soweto, with the same number of students, the same funding delays, the same poverty and the same buildings, would claim about R129 million over three years. The campus cannot control any of those things, so the forecast is fair.'),
    (2, 'The green band (R49m to R222m)', 'Normal luck. Even an ordinary campus bounces around: some years are quiet, some are bad. 8 in 10 normal three-year periods land inside this band. Inside the band means "ordinary".'),
    (3, 'The diamond (actual R31.8m)', 'What Soweto really claimed. The diamond sits to the left of the band, so Soweto did better than luck can explain. It claimed about a quarter of its forecast (the 25% under the chart).'),
    (4, 'The stamp', 'The certificate. The stamp appears because Soweto meets the three checklist measures we can see in Sasria\'s data. The other two measures come from campus reports, and the SRC signs them off.'),
    (5, 'Certificate measures and survey readings', 'The checklist with ticks, and on the right what students say in the survey: do they know where to complain, will they join dialogue, do they trust the SRC. This is the students\' voice in the certificate.'),
])
f += [CondPageBreak(5 * cm), P('Say this', H3), box(P(f'"{E(steps[0][1])}"', SAY)),
      P('<b>Point at:</b> the black line, then the diamond, then the stamp.', SM), Spacer(1, 6),
      P('If a judge asks', H3)]
f += qa([
    ('"11.2 claims a year times R3.28m times three years is about R110m, not R129m. Why?"', 'Model 3 gets adjusted each year so all campuses together add up to what Sasria actually paid that year. That adjustment moves Soweto from about R110 million to R129 million.'),
    ('"Is this a real campus?"', 'The campus name is real. The numbers are Sasria\'s simulated data for the challenge, so they show patterns, not real events.'),
    ('"One good campus proves nothing."', 'Agreed. That is why Sasria judges the whole group. That is the next screen.'),
])

# Screen 2
f += [PageBreak(), P('Screen 2: Group rebate', H2),
      P('<b>The question:</b> who gets money, and does Sasria still win?', B),
      img(img2, maxh=12 * cm), Spacer(1, 6)]
f += keyed([
    (5, 'The two bars: 64% against 132%', 'The 40 certified campuses claimed 64% of their forecast. The other 80 campuses claimed 132% of theirs. The dashed line is "exactly the forecast". Green is well under the line, red is well over.'),
    (2, 'R790m: damage avoided', 'The gap between the green bar and the red bar, in rand. If the certified campuses had behaved like the others, Sasria would have paid about R790 million more.'),
    (1, 'The slider: rebate share', 'How much of that R790 million Sasria gives back. We propose 25%. In the demo you drag the slider to 40% to show that Sasria still wins even when it gives back more.'),
    (3, 'R316m: the rebate (at 40%)', '40% of R790 million, shared by the 40 certified campuses. The money goes into a fund the SRC and management run together. At our proposed 25%, the rebate is about R198 million.'),
    (4, 'R474m: what Sasria keeps', 'The other 60% of the saving. Sasria keeps more than it gives away.'),
    (7, '11%: Sasria\'s net saving', 'How much less Sasria pays in claims overall, after paying the rebate, if every campus engaged like the top third. At 25% this reads about 14%. Give back more, keep less: that trade-off is what the slider shows.'),
    (6, 'The blue chart: why a group', 'Each bar shows how much a normal result swings. One campus (the tall bar on the left) swings a lot, so one good result could be luck. Forty campuses together barely swing. The small number above each bar is the chance luck alone fakes an 18% drop: 56% for one campus, 9% for 40.'),
])
f += [CondPageBreak(5 * cm), P('Say this', H3), box(P(f'"{E(steps[1][1])}"', SAY)),
      P('<b>Point at:</b> drag the slider, then point at R316m, then at R474m.', SM), Spacer(1, 6),
      P('If a judge asks', H3)]
f += qa([
    ('"Who pays the money back?"', 'Nobody. Sasria pays the rebate out of claims it no longer has to pay. If the group does not cut damage, there is no saving and no rebate.'),
    ('"When does the money get paid?"', 'Sasria compares the group with Model 3\'s forecast over three years and pays after each three-year review.'),
    ('"Why give money back at all?"', 'The premium for a campus is tiny, so a premium discount changes nothing. The real money sits in claims, so the reward has to come from the claims side.'),
])

# Screen 3
f += [PageBreak(), P('Screen 3: Freedom check', H2),
      P('<b>The question:</b> will this certificate punish students for protesting?', B),
      img(img3, maxh=12 * cm), Spacer(1, 6)]
f += keyed([
    (1, 'Peaceful example button', 'Fills the box with a short protest report: students marched peacefully to the campus office and handed over a memorandum about late allowance payments.'),
    (2, '29%', 'Model 1 reads the report and gives the chance this protest turned violent. Under 50% means peaceful. The number is never 0%, because the model never claims to be certain.'),
    (3, 'The colour bar', 'Green on the left is peaceful, red on the right is violent. The black marker shows where this report sits: well on the green side.'),
    (4, 'The coloured words', 'Green words pulled the score towards peaceful: marched, memorandum, handed, office. Red words pulled towards violent: students, campus, late, allowance. Those red words appear in almost every report, and a bit more in violent ones. The model weighs the whole report, and the peaceful words win.'),
    (5, 'The two lists', 'The same words, ranked by how hard each one pushed.'),
])
f += [CondPageBreak(5 * cm), P('Say this', H3), box(P(f'"{E(steps[2][1])}"', SAY)),
      P('<b>Point at:</b> the 29%, then the green words.', SM), Spacer(1, 6),
      P('If a judge asks', H3)]
f += qa([
    ('"Can I type my own report?"', 'Yes. Model 1 runs inside the browser. Type any sentence into the box and the score updates.'),
    ('"How good is the model?"', '81% right on 171 reports it never saw in training. Katlego covers this on slide 11.'),
    ('"Does this score decide claims?"', 'No. The certificate counts rand of damage. The freedom check shows that a peaceful protest is never the problem. Sasria counts damage, never protest.'),
])

# Last page: rehearsal card
f += [PageBreak(), P('Rehearsal card: the full 65 seconds', H2),
      P('The words match your speaker guide, the deck notes and the PowerPoint notes exactly. Read it out loud three times with a timer.', B),
      Spacer(1, 6), box(P(f'"{E(intro)}"', SAY)), Spacer(1, 6)]
cues = ['the black line, the diamond, the stamp', 'drag the slider, then R316m, then R474m', 'the 29%, then the green words']
for (act, say), cue in zip(steps, cues):
    f += [P(f'<font color="#E07B24"><b>Click:</b></font> {E(act)}', B), box(P(f'"{E(say)}"', SAY)),
          P(f'<b>Point at:</b> {E(cue)}', SM), Spacer(1, 8)]
f += [P('Then say "Back to the slides" and switch to the deck for slide 18.', B), Spacer(1, 10),
      P('If something breaks', H3),
      P('Do not fix it live. Say "Here is what it shows", and say the same words using the pictures in this guide.', B),
      Spacer(1, 10),
      P('Data notice: campus figures come from Sasria\'s datasets, simulated by the organisers. They show patterns, not real events.', SM),
      P('AI use: We used Claude, an AI assistant, to help write code, format charts and edit text.', SM)]

doc.build(f)
print(OUT)

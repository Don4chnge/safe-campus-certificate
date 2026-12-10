"""One plain-language PDF guide per notebook: every chart from the notebook, what it shows, and how it links to the Safe Campus Certificate."""
import sys, json, re, base64, io, os
sys.path.insert(0, '/home/claude/pres')
from build_pdfs import *  # shared styles and helpers
from reportlab.platypus import CondPageBreak

REPO = '/home/claude/eduvators-tvet-pulse._/notebooks/'
OUTDIR = '/home/claude/pres/pdfs/notebook_guides/'
os.makedirs(OUTDIR, exist_ok=True)
TMP = '/tmp/nbimg/'; os.makedirs(TMP, exist_ok=True)

SUBS = {'≥': '>=', '≤': '<=', '−': '-', '→': 'to', '–': '-', '—': '-', '≈': 'about ', '✓': 'yes', '✗': 'no',
        '…': '...', '‘': "'", '’': "'", '“': '"', '”': '"', '•': '-', 'χ': 'chi', '²': '2', '≠': 'not ', 'μ': 'mu'}
DROP = ('Complaint Clock', 'TVET Pulse', 'Bridge Fund', 'the clock', 'The clock')

def clean(t):
    for a, b in SUBS.items(): t = t.replace(a, b)
    return t.encode('latin-1', 'ignore').decode('latin-1')

def inline(t):
    t = clean(t)
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'`([^`]+)`', r'<font face="Courier">\1</font>', t)
    t = re.sub(r'(?<![\w*])\*([^*]+)\*(?!\w)', r'<i>\1</i>', t)
    return t

def md(text):
    """A small markdown renderer: paragraphs, bullets, numbered lists, quotes, tables."""
    out, para, tbl = [], [], []
    def flush():
        if para: out.append(P(inline(' '.join(para)), B)); para.clear()
    def flush_tbl():
        if tbl:
            rows = [r for r in tbl if not re.match(r'^\|\s*:?-{2,}', r)]
            cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
            n = max(len(r) for r in cells); cells = [r + [''] * (n - len(r)) for r in cells]
            t = Table([[P(inline(c), SM) for c in r] for r in cells], colWidths=[W / n] * n, repeatRows=1)
            t.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.4, LINE), ('BACKGROUND', (0, 0), (-1, 0), PALE),
                                   ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
            out.append(t); out.append(Spacer(1, 4)); tbl.clear()
    for line in text.split('\n'):
        s = line.strip()
        if any(d in s for d in DROP): flush(); continue
        if s.startswith('<a id') or s == '---': continue
        if re.fullmatch(r'\*\*What (the|we) [^*]+\*\*:?', s): flush(); continue
        if s.startswith('|'): flush(); tbl.append(s); continue
        flush_tbl()
        if not s: flush(); continue
        if s.startswith('#'): flush(); continue
        m = re.match(r'^(?:[-*]|\d+\.)\s+(.*)', s)
        if m: flush(); out.append(P('&bull; ' + inline(m.group(1)), B)); continue
        if s.startswith('>'):
            flush(); q = s.lstrip('> ').strip()
            if q: out.append(box(P(inline(q), B)))
            continue
        para.append(s)
    flush(); flush_tbl()
    return out

def cells_of(name):
    return json.load(open(REPO + name + '.ipynb'))['cells']

def walk(name):
    """Yield (heading, intro_md, image_paths, after_md) for each chart in the notebook."""
    cells = cells_of(name); heading, intro = '', []
    items = []
    for i, c in enumerate(cells):
        src = ''.join(c['source'])
        if c['cell_type'] == 'markdown':
            hs = [l for l in src.split('\n') if re.match(r'^#{1,3} ', l)]
            if hs:
                heading = re.sub(r'^#+\s*', '', hs[-1]).strip()
                after_head = src.split(hs[-1], 1)[1]
                intro = [after_head]
            else:
                intro.append(src)
            continue
        pngs = [o['data']['image/png'] for o in c.get('outputs', []) if 'image/png' in o.get('data', {})]
        if not pngs: continue
        paths = []
        for k, b64 in enumerate(pngs):
            p = f'{TMP}{name}_{i}_{k}.png'; open(p, 'wb').write(base64.b64decode(b64)); paths.append(p)
        # explanation: following markdown cells up to the next heading or code cell with an image
        after = []
        for c2 in cells[i + 1:]:
            if c2['cell_type'] != 'markdown': break
            s2 = ''.join(c2['source']); lines = s2.split('\n'); keep = []
            stop = False
            for l in lines:
                if re.match(r'^#{1,3} ', l) or l.startswith('<a id'): stop = True; break
                keep.append(l)
            after.append('\n'.join(keep))
            if stop: break
        items.append((heading, '\n'.join(intro), paths, '\n'.join(after)))
        intro = []
    return items

GUIDES = {
 '01_data_understanding': dict(
   title='Notebook 01: Data understanding',
   job='Loads our four real datasets, describes each one and checks its quality before any analysis. It answers: what data do we have, where does it come from, and can we trust it?',
   steps=['Loads the ISS protest reports, our 47 student protest events, the 2026 NSFAS payment notices and the cost and funding figures.',
          'Describes each dataset: rows, columns, date range and what each field means.',
          'Runs quality checks on the event table we coded ourselves, and shows where it is complete.',
          'Lists the 22 rows we removed, 21 ISS reports and 1 repeated protest event, with a log of each one.'],
   results=['855 ISS reports after cleaning, 45% violent, so the two labels are close to balanced.',
            '47 real student protests from 2015 to 2026, each with a source link.',
            'Every core field in our event table is 100% complete.'],
   links={}),
 '02_exploration_visualisation': dict(
   title='Notebook 02: Data exploration and visualisation',
   job='Asks ten questions of our real data: when, where and why student protests happen, how far they escalate, and what the damage costs. Each question gets one chart and a plain answer.',
   steps=['Q1 to Q7 use our 47 real student protests and the cost figures.',
          'Q8 and Q9 use 855 ISS protest reports to see which protests turn violent and how violent reports read.',
          'Q10 places the 2026 NSFAS payment notices beside TVET protests on one timeline.'],
   results=['February is the peak month: 17 of 47 protests started then.',
            'NSFAS failures start most TVET protests. Fee and debt rules start university protests.',
            'Leadership fights ended in arson in 3 of 3 cases, an early signal.',
            'One TVET fire cost about R15 million: about 4,900 monthly TVET allowances.'],
   note='This notebook was written for Submission 3, when our solution was called the Complaint Clock. We left the notebook as submitted. This guide links each finding to the final solution, the Safe Campus Certificate.',
   links={'Q1': 'Measure 3 (publish NSFAS and fee payment dates) and the January marshal training both land before the February peak.',
          'Q2': 'The certificate is open to every university and TVET campus, including colleges in small towns that national news rarely covers.',
          'Q3': 'Measure 3 targets the NSFAS trigger. Measures 1 and 2 send fee and debt complaints to the university, which can fix them.',
          'Q4': 'Most protests stop before damage, so there is time to act. Measure 1 (answers within 14 days) and measure 2 (mediation) work in that gap.',
          'Q5': 'Leadership fights turn protests destructive, so measure 4 asks for fair SRC elections, named march leaders and trained marshals.',
          'Q6': 'Fee-block complaints from self-funded and missing-middle students count under measure 1, the 14-day answer rule.',
          'Q7': 'These costs feed measure 5, cost talks at registration: one burnt office equals thousands of missed allowances.',
          'Q8': 'The protest topic alone does not decide violence, so the certificate rewards how a campus handles protest, not which protests happen.',
          'Q9': 'Organised protests with a leader and a written demand read as peaceful. Measure 4 and the Safe Marshal Programme push protests that way. The same words train Model 1.',
          'Q10': 'Students feel a missed payment before any official notice, so measure 3 asks campuses to publish payment dates in advance.'}),
 '03_models_and_results': dict(
   title='Notebook 03: Models and results',
   job='Builds and tests three models, each with one job in the Safe Campus Certificate. Every model gets tested on data it never saw during training.',
   steps=['Part A, Model 1: reads a protest report and says violent or peaceful (TF-IDF and logistic regression).',
          'Part B, Model 2: tests whether anyone can predict which student protest turns violent (regularised logistic regression).',
          'Part C, Model 3: sets the expected damage for every campus (Poisson GLM for how often, Gamma GLM for how big).',
          'Part D: the results summary and conclusions.'],
   results=['Model 1: 81% right on 171 reports it never saw, AUC 0.88 (guessing: 55%).',
            'Model 2: AUC 0.56, close to a coin toss. Violence cannot be predicted from our data, so we reward prevention.',
            'Model 3: lowest error of the candidates, R14.0 million against R19.2 million for next year equals last year.',
            'Engaged campuses claimed 82% of expected damage, unengaged campuses 124%. One campus is mostly luck, so Sasria judges a group.'],
   note='Part C uses the Sasria datasets, which the organisers simulated. Results from Part C show patterns, not real events.',
   links={}),
 '04_sasria_data_exploration': dict(
   title='Notebook 04: Sasria data exploration',
   job='Cleans the five Sasria datasets (grievances, incidents, claims, a student survey and university operations) and follows the path from a student complaint to damage.',
   steps=['Loads the five files, each with its own format and separator.',
          'Cleans the planted errors: duplicates, three date formats, money stored as text, typos and negative amounts.',
          'Asks seven questions, S1 to S7, from ignored complaints to where the money goes.'],
   results=['A complaint repeated 5 or more times: 30% of protests caused damage, against 14% at first report.',
            'Engagement before the protest: 18% damage. Engagement plus mediation: 13%. None: 26%.',
            'The longest funding delays show about five times the damaging protests of the shortest.',
            'Complaint type barely matters: every type sits between 18% and 22%.'],
   note='The Sasria datasets are simulated by the organisers: every chart shows patterns, not real events. This notebook was written for Submission 3, when our solution was called the Complaint Clock. This guide links each finding to the final solution, the Safe Campus Certificate.',
   links={'S1': 'Measure 1: answer complaints within 14 days, so nobody has to repeat a complaint five times.',
          'S2': 'Measure 2: offer mediation before a protest. Using the channel matters, not having one on paper.',
          'S3': 'Model 3 counts funding delays as a risk the campus cannot control, so a campus is not punished for late NSFAS money.',
          'S4': 'Measure 3 (publish payment dates) and the January marshal training land before registration, the riskiest time.',
          'S5': 'The type of complaint barely matters. What matters is whether someone answers, which the certificate rewards.',
          'S6': 'Measure 5, cost talks at registration, raises what students know about who pays for damage.',
          'S7': 'Claims bunch in a few years and campuses, so Model 3 gives each campus its own fair target instead of one rule for all.'}),
}

def build(name):
    g = GUIDES[name]; out = OUTDIR + name.split('_', 1)[0] + '_' + '_'.join(w.capitalize() for w in name.split('_')[1:]) + '_Guide.pdf'
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=1.6 * cm,
                            bottomMargin=1.6 * cm, title=g['title'], author='Team Eduvators')
    logos = [ASSET + n for n in ['dirisa_sdc.png', 'nicis_dirisa.png', 'eduvos.png', 'sasria.png']]
    lt = Table([[img(p, maxw=W / 4 - 12, maxh=1.5 * cm) for p in logos]], colWidths=[W / 4] * 4)
    lt.setStyle(TableStyle([('ALIGN', (0, 0), (-1, -1), 'CENTER'), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
    f = [lt, Spacer(1, 10), P('Team Eduvators. The Safe Campus Certificate. A guide for the judges.', SM),
         P(g['title'], H1), P('<b>What this notebook does.</b> ' + g['job'], B), Spacer(1, 4),
         P('Inside the notebook', H3)] + [P('&bull; ' + s, B) for s in g['steps']] + \
        [P('Key results', H3)] + [P('&bull; ' + s, B) for s in g['results']]
    if g.get('note'): f += [Spacer(1, 6), box(P(g['note'], B))]
    f += [Spacer(1, 6), P('<b>How to read this guide.</b> Each chart below comes straight from the notebook. Under each chart: what the chart shows, in the notebook\'s own words, and how the finding links to our solution.', B),
          P('<b>Open the notebook:</b> <font face="Courier">notebooks/' + name + '.ipynb</font>, or the web page in <font face="Courier">docs/notebook_pages/' + name + '.html</font>.', SM)]
    items = walk(name); seen = set()
    for k, (head, intro, paths, after) in enumerate(items, 1):
        block = [P(f'Chart {k}. ' + inline(head), H2)]
        intro_flow = md(intro)
        f += [CondPageBreak(12 * cm)] + block + intro_flow
        for p in paths:
            f += [img(p, maxh=10.5 * cm), Spacer(1, 4)]
        exp = md(after)
        first = next((l.strip() for l in after.split('\n') if l.strip() and not re.fullmatch(r'\*\*What (the|we) [^*]+\*\*:?', l.strip())), '')
        if exp:
            f += ([] if first.startswith('**') else [P('What the chart shows', H3)]) + exp
        key = head.split('.')[0].strip()
        if key in g['links'] and exp and key not in seen:
            seen.add(key)
            f += [Spacer(1, 2), box(P('<b>Link to the Safe Campus Certificate.</b> ' + g['links'][key], B))]
        f += [Spacer(1, 10)]
    doc.build(f); return out, len(items)

if __name__ == '__main__':
    for n in GUIDES: print(build(n))

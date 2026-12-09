import sys; sys.path.insert(0,'/home/claude/pres')
from content import TEAM, SLIDES, MARSHAL, QA_ALL, QA, WHY, ELI5, BRIEF, FIGS
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, KeepTogether, PageBreak
from PIL import Image as PI
from xml.sax.saxutils import escape as E

GREEN=colors.HexColor('#00463c'); SOFT=colors.HexColor('#4b5d58'); PALE=colors.HexColor('#eef4f1'); LINE=colors.HexColor('#cfdcd7')
st=lambda n,**k: ParagraphStyle(n,fontName=k.pop('font','Helvetica'),**k)
H1=st('h1',fontSize=22,leading=26,textColor=GREEN,font='Helvetica-Bold',spaceAfter=4)
H2=st('h2',fontSize=15,leading=19,textColor=GREEN,font='Helvetica-Bold',spaceBefore=12,spaceAfter=6)
H3=st('h3',fontSize=12,leading=15,font='Helvetica-Bold',spaceBefore=6,spaceAfter=3)
B=st('b',fontSize=11,leading=15.5)
SM=st('sm',fontSize=9,leading=12,textColor=SOFT)
SAY=st('say',fontSize=11.5,leading=17,leftIndent=8)
FIGDIR='/home/claude/eduvators-tvet-pulse/figures/'; ASSET='/home/claude/pres/assets/'
W=A4[0]-4*cm

def img(path,maxw=W,maxh=11*cm):
    w,h=PI.open(path).size; s=min(maxw/w,maxh/h); return Image(path,w*s,h*s)
def box(flow,bg=PALE):
    t=Table([[flow]],colWidths=[W]); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),bg),('BOX',(0,0),(-1,-1),0.5,LINE),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),9)])); return t
def P(t,s=B): return Paragraph(t,s)

NUMS={
 'zwayi':[('R250m to R500m','Fort Hare 2025, first estimate'),('R120m','UJ, 2015 to 2016'),('R15m','Maluti TVET fire, 2018'),('855','ISS protest reports (real)'),('47','student protests we coded (real)'),('5 files','Sasria datasets (simulated)'),('5','measures in the certificate')],
 'unarine':[('21','duplicate or contradictory ISS rows removed'),('17 of 47','protests began in February'),('4x','damage risk at registration against recess'),('5x','damaging protests with the longest funding delays'),('30% vs 14%','damage with 5+ repeated complaints against none'),('13% vs 26%','damage with engagement and mediation against none'),('18% vs 40%','damage with named leaders against unclear leaders'),('about 20%','damage rate for any complaint type')],
 'katlego':[('171','unseen test reports for Model 1'),('81% vs 55%','Model 1 against always guessing'),('0.88','Model 1 AUC'),('15 of 94','peaceful reports wrongly called violent'),('47 / 14','Model 2 protests / with damage or arson'),('0.56','Model 2 AUC, close to a coin toss'),('41%','of 1,000 shuffles matched Model 2')],
 'thabang':[('R14.0m vs R19.2m','Model 3 error against next year = last year'),('82% vs 124%','damage share, high against low engagement'),('56% vs 9%','luck shows an 18% drop: 1 campus against 40'),('64% vs 132%','engaged pool against the rest'),('R790m / R198m','damage avoided / 25% rebate'),('about 14%','Sasria net saving after rebate'),('1 per 10','marshals per marchers'),('R129m / R32m','UJ Soweto expected / actual (demo)')],
}
NEXT={'zwayi':'Unarine now shows what the data told us.','unarine':'Katlego now shows how we turned these patterns into models.','katlego':'Thabang now shows Model 3, the model the certificate runs on.','thabang':'Thank you. We welcome your questions. (Stay at the front for the 5 minutes of questions.)'}

def build(k):
    t=TEAM[k]; out=f"/home/claude/pres/pdfs/{t['name'].split()[0]}_Presentation_Guide.pdf"
    doc=SimpleDocTemplate(out,pagesize=A4,leftMargin=2*cm,rightMargin=2*cm,topMargin=1.7*cm,bottomMargin=1.7*cm,title=f"{t['name']}: presentation guide",author='Team Eduvators')
    f=[]
    f+= [P('Safe Campus Certificate: final presentation, 10 December 2026',SM), P(f"{E(t['name'])}: {E(t['part'])}",H1),
         P(f"You speak for <b>{t['time']}</b>, starting at <b>{t['start']}</b>, on slides <b>{', '.join(map(str,t['slides']))}</b>. The whole team has 15 minutes, then 5 minutes of questions. Our talk runs 13 min 30 s, so we keep 1 min 30 s spare. A timekeeper warns at 5, 2 and 1 minute left.",B),
         Spacer(1,8), P('1. Your part in brief',H2)]
    f+= [P('&bull; '+E(x),B) for x in BRIEF[k]]
    f+= [P('2. Explain it like I am five',H2), box(P(E(ELI5[k]),B)), P('3. Why we did this, and how it answers the brief',H2), P(E(WHY[k]),B)]
    f+= [P('The brief in one line: "investigate how Sasria, students, student representative bodies and university management collaboratively identify and address the underlying causes of property damage during student protests ... without undermining students\' right to peaceful protest." (DIRISA challenge brief, section 3)',SM)]
    f+= [PageBreak(), P('4. The pictures behind your part',H2), P('Read each caption. These are the charts your slides come from, so you know what each number means.',B)]
    for fn,title,cap in FIGS[k]:
        path=(FIGDIR+fn) if not fn.startswith('demo') else ASSET+fn
        f+= [KeepTogether([P(E(title),H3), img(path,maxh=9*cm), P(E(cap),SM), Spacer(1,6)])]
    f+= [PageBreak(), P('5. Your slides and what to say',H2), P('Say the words below in your own voice. Do not read them off the slide. Bold times are targets, so practise with a timer. The same words sit in the PowerPoint speaker notes.',B)]
    for s in [x for x in SLIDES if x['who']==k]:
        mins,secs=divmod(s['secs'],60); tm=(f"{mins} min " if mins else "")+(f"{secs} s" if secs else "")
        say=E(s['say']).replace('[','<i>[').replace(']',']</i>')
        f+= [KeepTogether([P(f"Slide {s['n']}: {E(s['title'])} &nbsp; <font color='#0f8a64'>{tm}</font>",H3), img(f"/home/claude/pres/hi-{s['n']:02d}.jpg",maxw=W*0.72,maxh=7.5*cm), Spacer(1,4), P(say,SAY), Spacer(1,8)])]
    f+= [box(P(f"<b>Your hand-over line:</b> {E(NEXT[k])}",B))]
    f+= [PageBreak(), P('6. The Safe Marshal Programme',H2), P('The marshals are our strongest practical idea, so every speaker needs to know this page. Thabang presents it on slides 15 and 16.',B), P('What the law already says (Regulation of Gatherings Act 205 of 1993)',H3)]
    rows=[[P('<b>'+E(a)+'</b>',B),P(E(b),B)] for a,b in MARSHAL['law']]
    tb=Table(rows,colWidths=[4*cm,W-4*cm]); tb.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),0.4,LINE),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)])); f+=[tb]
    f+= [P('Our programme',H3)]
    rows=[[P('<b>'+E(a)+'</b>',B),P(E(b),B)] for a,b in MARSHAL['plan']]
    tb=Table(rows,colWidths=[4*cm,W-4*cm]); tb.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),0.4,LINE),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)])); f+=[tb]
    f+= [Spacer(1,6), box(P('<b>Why the SRC wants it:</b> section 11 makes organisers liable for riot damage unless they took all reasonable steps. A trained, registered marshal team is strong evidence of reasonable steps. <b>Why Sasria wants it:</b> in our 47 real protests, damage or arson happened 18% of the time with named leaders and 40% without.',B))]
    f+= [P('7. Questions you may get, with answers',H2)]
    for q,a in QA[k]: f+= [KeepTogether([P('Q: '+E(q),H3), P(E(a),B)])]
    f+= [P('Questions anyone on the team may get',H2)]
    for q,a in QA_ALL: f+= [KeepTogether([P('Q: '+E(q),H3), P(E(a),B)])]
    f+= [P('If you do not know an answer, say so and pass it to the teammate who owns that part. An honest "we did not test that" beats a guess.',SM)]
    f+= [P('8. Numbers to remember',H2)]
    rows=[[P('<b>'+E(a)+'</b>',B),P(E(b),B)] for a,b in NUMS[k]]
    tb=Table(rows,colWidths=[4.6*cm,W-4.6*cm]); tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),('LINEBELOW',(0,0),(-1,-1),0.6,colors.white),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('VALIGN',(0,0),(-1,-1),'TOP')])); f+=[tb]
    f+= [Spacer(1,8), P('Simulated-data rule: any number from Sasria\'s datasets (Model 3 results, the rebate, engagement) is simulated. Say "in the simulated data" at least once when you use one.',SM)]
    def foot(c,d):
        c.saveState(); c.setFont('Helvetica',8); c.setFillColor(SOFT); c.drawString(2*cm,1*cm,f"Team Eduvators, {t['name']}'s guide"); c.drawRightString(A4[0]-2*cm,1*cm,f"Page {d.page}"); c.restoreState()
    doc.build(f,onFirstPage=foot,onLaterPages=foot); print(out)
import os; os.makedirs('/home/claude/pres/pdfs',exist_ok=True)
for k in TEAM: build(k)

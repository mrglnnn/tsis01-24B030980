from pathlib import Path
import csv,re,json,html
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from PIL import Image as PILImage
r=Path(__file__).resolve().parents[1]; s=r/'submission'
for n,f in [('DejaVu','DejaVuSans.ttf'),('DejaVu-Bold','DejaVuSans-Bold.ttf')]: pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/'+f))
styles=getSampleStyleSheet(); ink='#202b3c'; muted='#4d5869'; accent='#e3e8f1'
styles.add(ParagraphStyle(name='BodyX',fontName='DejaVu',fontSize=9.0,leading=13.5,textColor=colors.HexColor('#202938'),spaceAfter=6))
styles.add(ParagraphStyle(name='HeadX',fontName='DejaVu-Bold',fontSize=17,leading=21,textColor=colors.HexColor(ink),spaceAfter=10,spaceBefore=6))
styles.add(ParagraphStyle(name='SubX',fontName='DejaVu-Bold',fontSize=11,leading=15,textColor=colors.HexColor(ink),spaceBefore=8,spaceAfter=5))
styles.add(ParagraphStyle(name='CoverX',fontName='DejaVu-Bold',fontSize=30,leading=35,textColor=colors.HexColor(ink),spaceAfter=16))
styles.add(ParagraphStyle(name='SmallX',fontName='DejaVu',fontSize=7.4,leading=10.5,textColor=colors.HexColor(muted),spaceAfter=4))
styles.add(ParagraphStyle(name='CellX',fontName='DejaVu',fontSize=7.2,leading=10,textColor=colors.HexColor('#202938')))
styles.add(ParagraphStyle(name='CellHeadX',fontName='DejaVu-Bold',fontSize=7.2,leading=10,textColor=colors.white))
def p(t,style='BodyX'): return Paragraph(html.escape(str(t)).replace('\n','<br/>'),styles[style])
def table(rows,widths):
 data=[[p(c,'CellHeadX' if i==0 else 'CellX') for c in row] for i,row in enumerate(rows)]
 t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor(ink)),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#eef1f6')]),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.3,colors.HexColor('#cbd2df')),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]));return t
def md(text):
 a=[]; lines=text.splitlines(); i=0
 while i<len(lines):
  l=lines[i].strip(); i+=1
  if not l: continue
  if l.startswith('|'):
   rr=[]; raw=[l]
   while i<len(lines) and lines[i].strip().startswith('|'): raw.append(lines[i]); i+=1
   for row in raw:
    z=[x.strip() for x in row.strip().strip('|').split('|')]
    if all(re.fullmatch(r'[:\- ]+',x) for x in z):continue
    rr.append(z)
   if rr:a.append(table(rr,[495/len(rr[0])]*len(rr[0])));a.append(Spacer(1,9))
  elif l.startswith('# '):a.append(p(l[2:],'HeadX'))
  elif l.startswith('## '):a.append(p(l[3:],'SubX'))
  elif l.startswith('- '):a.append(p('• '+l[2:]))
  elif l=='---': continue
  else:a.append(p(l))
 return a
def image(path,maxw=495,maxh=480):
 im=PILImage.open(path); w,h=im.size; f=min(maxw/w,maxh/h); return Image(str(path),width=w*f,height=h*f,hAlign='LEFT')
def footer(c,d):
 c.setStrokeColor(colors.HexColor('#cbd2df'));c.line(50,42,545,42);c.setFont('DejaVu',8);c.setFillColor(colors.HexColor(muted));c.drawString(50,29,'TSIS #01  |  Aman Margulan  |  MRG / iteration 6 — final evidence audit');c.drawRightString(545,29,str(d.page))
def pdf(path,story):SimpleDocTemplate(str(path),pagesize=A4,leftMargin=50,rightMargin=50,topMargin=45,bottomMargin=55,title=path.stem,author='Aman Margulan (AI-assisted draft)').build(story,onFirstPage=footer,onLaterPages=footer)
report=[Spacer(1,20),p('SOFTWARE ENGINEERING / TSIS #01','SmallX'),p('MRG / BEHIND THE INTERFACE','CoverX'),p('Engineering report · Final evidence audit','HeadX'),p('Aman Margulan | 24B030980 | Tue, 13 - 16','SubX'),p('6 December 2026 | Student-reported deployment; final tag pending'),p('18 functional requirements / 9 non-functional requirements / 18 acceptance criteria / 38 current local checks passed; 21 commits before final evidence update.'),Spacer(1,14),image(r/'docs/evidence/release-host-hero.png',495,345),p('Figure 1. Student-supplied view of the reported hosted MRG release. Address bar not visible.','SmallX'),PageBreak()]
for name in ['01_requirements.md','02_content_privacy.md','03_design.md']:
 report+=md((r/'docs'/name).read_text())+[PageBreak()]
report += [p('Editable UML and layout sources','HeadX'),p('Component model','SubX'),table([['Component','Responsibility'],['index.html','Semantic sections, original SVG, native dialog'],['style.css','Dark-only responsive CSS, viewport motion and reduced-motion rules'],['content.js','Three translation dictionaries'],['app.js','Language, preferences, filters, API and room simulations, terminal, skill map, quick navigation'],['Storage / links','Optional language; external GitHub links']],[140,355]),Spacer(1,10),p('Sequence — simulated HTTP request','SubX'),table([['Visitor','Client controller','View'],['Select method and endpoint; Send','Check route and method; return deterministic JSON','Localize status, show JSON and pipeline'],['GET valid / unknown / POST','200 / 404 / 405','No actual server request']],[160,185,150]),Spacer(1,10),p('Sitemap and low-fidelity wireframes','SubX'),table([['Desktop','Mobile 375 px'],['Header, languages, search','Wrapped header and controls'],['Hero text | MRG core','Hero text then core'],['Education, skill map, bento projects','Stacked education, skills and projects'],['API | room, terminal, workflow','Stacked lab, terminal and workflow'],['Journal, activities, plans, contact, privacy','Same content, single column']],[247,248]),p('Editable Mermaid files and wireframes.md are under docs/diagrams/.','SmallX'),PageBreak(),p('T4–T5 — Implementation and multilingual interface','HeadX'),p('Original first usable output, initial request and previous Git history are retained. The current static source has four files, all eight required sections and all three required language buttons. Native controls, translations and reduced-motion behavior are implemented without an external runtime dependency. Review translations and public personal content before release.'),image(r/'docs/evidence/release-regression-mobile.png',220,450),p('Figure 2. Local Kazakh view at 375 px.','SmallX'),PageBreak(),image(r/'docs/evidence/release-host-invalid-room.png',495,390),p('Figure 3. Student-provided Backend Lab screenshot, successful simulated response and rejected 360-minute duration.','SmallX'),PageBreak()]
report+=md((r/'docs/04_testing.md').read_text())
rows=list(csv.DictReader((r/'docs/tests.csv').open())); report += [p('Traceability and test evidence','HeadX'),p('T-01–T-101: historical evidence. T-102–T-139: 38 current local PASS. T-140–T-143: limited student screenshot observations. AC-08 hosted gate remains incompletely verified; T-18 is historical.'),table([['Test / AC','Category','Expected','Observed','Result']]+[[x['test_id']+' / '+x['ac_id'],x['category'],x['expected'],x['actual'],x['result']] for x in rows],[65,65,105,220,40]),PageBreak(),p('Prior regression screenshots','HeadX'),image(r/'docs/evidence/mrg-t-73.png',495,320),p('Figure 4. T-73: simulated unsupported POST returns 405.','SmallX'),image(r/'docs/evidence/mrg-t-78.png',495,320),p('Figure 5. T-78: fictional booking overlap.','SmallX'),PageBreak(),p('Historical repository evidence','HeadX'),image(r/'docs/evidence/host-github-insights.png',495,330),p('Student-provided screenshot: 13 commits during displayed week, not a total count.','SmallX'),p('Earlier hosted screenshots and peer feedback are retained separately from the current student-provided views.'),PageBreak()]
report += [p('Latest student-provided release evidence','HeadX'),image(r/'docs/evidence/release-host-api.png',495,295),p('Figure 6. GET /api/profile returns simulated 200 OK.','SmallX'),image(r/'docs/evidence/release-host-invalid-room.png',495,295),p('Figure 7. 360-minute booking is rejected.','SmallX'),PageBreak(),image(r/'docs/evidence/release-host-terminal.png',495,295),p('Figure 8. Safe predefined terminal and workflow.','SmallX'),image(r/'docs/evidence/release-github-insights.png',495,295),p('Figure 9. GitHub weekly activity; not a total count.','SmallX'),PageBreak(),image(r/'docs/evidence/release-git-terminal.png',495,340),p('Figure 10. Successful push, 21 local and remote commits and clean tree. Local account and machine name redacted.','SmallX'),PageBreak()]+md((r/'docs/evidence/release-student-feedback.md').read_text())+[PageBreak()]
for name in ['05_ai_review.md','06_deployment.md','08_checkpoints.md','07_reflection.md']:
 report+=md((r/'docs'/name).read_text())+[Spacer(1,12)]
report += [p('Final submission gate','HeadX'),p('Teacher checkpoints were not conducted. Review remaining hosted checks, translation and code quality; verify final tag and SHA. New guide: commit submission.json in repository root before v1.0; do not attach it to the form. Group: Tue, 13 - 16. Microsoft Forms is mandatory. Deadline 6 December 2026, 23:59 (UTC+5).')]
pdf(s/'01_Report.pdf',report)
ai=[p('MRG / TSIS #01 — AI evidence','CoverX'),p('Aman Margulan | 24B030980 | Tue, 13 - 16','SubX'),p('Seven actual chat exchanges are transcribed below. Interactive controls are represented by their visible labels. Student evaluation and verification are required. The original request, first usable output and current redesign approval are preserved; the review includes current local regression and student screenshot observations.'),p('Initial request','HeadX')]+md((r/'docs/evidence/initial-prompt.txt').read_text())+[p('First usable output: docs/evidence/first-output/index.html and style.css.'),PageBreak()]
for path in sorted((r/'ai').glob('exchange-*.md')):ai+=[p(path.name,'HeadX')]+md(path.read_text())+[Spacer(1,12)]
ai += [PageBreak()]+md((r/'docs/evidence/mrg-redesign-request.md').read_text())+md((r/'docs/05_ai_review.md').read_text())
pdf(s/'03_AI_Evidence.pdf',ai)
prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
C=RGBColor(244,246,250);M=RGBColor(165,180,203);B=RGBColor(8,10,14);W=RGBColor(255,255,255)
def text(sl,t,x,y,w,h,size=22,bold=False,col=C):
 box=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=box.text_frame;tf.word_wrap=True;tf.margin_left=0;tf.margin_right=0;tf.margin_top=0;tf.margin_bottom=0
 for i,l in enumerate(t.split('\n')):
  pp=tf.paragraphs[0] if i==0 else tf.add_paragraph();pp.text=l;pp.font.name='Aptos';pp.font.size=Pt(size);pp.font.bold=bold;pp.font.color.rgb=col;pp.space_after=Pt(8)
 return box
def slide(title,kicker='TSIS #01 / SOFTWARE ENGINEERING'):
 sl=prs.slides.add_slide(prs.slide_layouts[6]);sl.background.fill.solid();sl.background.fill.fore_color.rgb=B
 text(sl,kicker,.6,.36,12,.35,11,True,M);text(sl,title,.6,.92,12,1.0,34,True);text(sl,f'AMAN MARGULAN   /   FINAL EVIDENCE AUDIT   /   {len(prs.slides):02}',.6,7.05,12,.3,10,True,M);return sl
def pic(sl,path,x,y,w,h):
 im=PILImage.open(path);a,b=im.size;scale=min(w/a,h/b);sl.shapes.add_picture(str(path),Inches(x),Inches(y),width=Inches(a*scale),height=Inches(b*scale))
sl=slide('BEHIND THE INTERFACE.');text(sl,'MRG / Personal developer portfolio\n\nAman Margulan\n24B030980\nTue, 13 - 16',.6,2,5,4.5,25,True);pic(sl,r/'docs/evidence/release-host-hero.png',5.8,2,6.9,4.7)
sl=slide('Six iterations, one engineering history');text(sl,'01  Requirements + English prototype\n02  Multilingual interface and navigation\n03  Personalized portfolio, theme and peer feedback\n04  MRG redesign and interactive lab\n05  Dark-only and viewport motion\n06  Cursor-reactive core',.7,2,6.8,4.6,25,True);text(sl,'18 functional requirements\n9 non-functional requirements\n18 acceptance criteria\n\nKeep the same repository and meaningful Git history.',8,2,4.7,4.7,23)
sl=slide('MRG visual identity');pic(sl,r/'docs/evidence/release-host-hero.png',.7,1.95,8.3,5);text(sl,'Original silver SVG curves\nFloating lines and reactive core\nDark-only; viewport-wide ribbons\nNo current personal photo\nPause and reduced motion',9.2,2.25,3.5,4.6,20)
sl=slide('Backend lab — interactive, not a real server');pic(sl,r/'docs/evidence/release-host-invalid-room.png',.7,1.95,8.2,5);text(sl,'GET / profile, projects, skills\n200 / 404 / 405\nFictional room overlap and duration validation\nSafe predefined terminal',9.15,2.15,3.55,4.7,20)
sl=slide('Architecture and interaction');text(sl,'index.html — semantic structure + SVG\nstyle.css — responsive bento, dark, motion\ncontent.js — KK / RU / EN\napp.js — local controllers and simulations',.7,2,7.4,4.8,24,True);text(sl,'Optional localStorage\nSkill explorer\nSearchable native dialog\nKeyboard navigation\nNo network API or database',8.55,2,4.1,4.6,22)
sl=slide('Mobile and accessibility');pic(sl,r/'docs/evidence/release-regression-mobile.png',.7,1.95,3.15,5.0);text(sl,'375 px verified locally in all three languages\nReadable mobile spacing from peer feedback\nReduced-motion support and pause control\nKeyboard focus, Escape and search\nEnglish fallback without scripts',4.35,2.2,8.1,4.5,25)
sl=slide('Verification and review');text(sl,'38 / 38 current local checks PASS',.7,2,12,1.0,36,True);text(sl,'HTTP / booking edge cases, translation and navigation, dark-only and language adapter, accessibility, storage denial and privacy.\n\n33 regression + 5 core checks on iteration 6. Exact-source Chromium harness; real hosted reload and complete hosted checks not independently confirmed.',.7,3.15,11.8,3.5,23)
sl=slide('Deployment and evidence');text(sl,'Student reports latest MRG published and peer reviewed. Terminal shows 21 commits on HEAD and origin/main before final documentation. No teacher checkpoints.\n\nhttps://portfolio-freedev.xo.je/\nhttps://github.com/mrglnnn/tsis01-24B030980',.7,2,8.0,4.8,23);pic(sl,r/'docs/evidence/release-git-terminal.png',8.9,2.1,3.75,3.9)
sl=slide('Release gate: new submission guide');text(sl,'1. Verify remaining HTTPS / languages / mobile gates.\n2. Review code, translations, reflection and AI evidence.\n3. Commit root submission.json: Tue, 13 - 16.\n4. Push final main and v1.0 tag; obtain exact 40-character SHA.\n5. Complete Microsoft Forms. Do not attach submission.json.',.7,2,11.8,4.7,23);text(sl,'Deadline: 6 December 2026, 23:59 (UTC+5).',.7,6.65,11.8,.35,16,True,M)
prs.save(s/'05_presentation.pptx')

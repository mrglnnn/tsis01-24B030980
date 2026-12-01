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
styles=getSampleStyleSheet(); ink='#173c36'; muted='#51665e'; accent='#dbe9d8'
styles.add(ParagraphStyle(name='BodyX',fontName='DejaVu',fontSize=9.0,leading=13.5,textColor=colors.HexColor('#233832'),spaceAfter=6))
styles.add(ParagraphStyle(name='HeadX',fontName='DejaVu-Bold',fontSize=17,leading=21,textColor=colors.HexColor(ink),spaceAfter=10,spaceBefore=6))
styles.add(ParagraphStyle(name='SubX',fontName='DejaVu-Bold',fontSize=11,leading=15,textColor=colors.HexColor(ink),spaceBefore=8,spaceAfter=5))
styles.add(ParagraphStyle(name='CoverX',fontName='DejaVu-Bold',fontSize=30,leading=35,textColor=colors.HexColor(ink),spaceAfter=16))
styles.add(ParagraphStyle(name='SmallX',fontName='DejaVu',fontSize=7.4,leading=10.5,textColor=colors.HexColor(muted),spaceAfter=4))
styles.add(ParagraphStyle(name='CellX',fontName='DejaVu',fontSize=7.2,leading=10,textColor=colors.HexColor('#22382f')))
styles.add(ParagraphStyle(name='CellHeadX',fontName='DejaVu-Bold',fontSize=7.2,leading=10,textColor=colors.white))
def p(t,style='BodyX'): return Paragraph(html.escape(str(t)).replace('\n','<br/>'),styles[style])
def table(rows,widths):
 data=[[p(c,'CellHeadX' if i==0 else 'CellX') for c in row] for i,row in enumerate(rows)]
 t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor(ink)),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#eff4ed')]),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.3,colors.HexColor('#cbd9ce')),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]));return t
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
 c.setStrokeColor(colors.HexColor('#b8c9bf'));c.line(50,42,545,42);c.setFont('DejaVu',8);c.setFillColor(colors.HexColor(muted));c.drawString(50,29,'TSIS #01  |  Aman Margulan  |  Release candidate — not submitted');c.drawRightString(545,29,str(d.page))
def pdf(path,story):SimpleDocTemplate(str(path),pagesize=A4,leftMargin=50,rightMargin=50,topMargin=45,bottomMargin=55,title=path.stem,author='Aman Margulan (AI-assisted draft)').build(story,onFirstPage=footer,onLaterPages=footer)
report=[Spacer(1,25),p('SOFTWARE ENGINEERING / TSIS #01','SmallX'),p('Personal website\nEngineering report','CoverX'),p('Aman Margulan · 24B030980','SubX'),p('Practice: Tuesday, 13:00–16:00 | Group: not yet provided'),p('Prepared: 01 December 2026 | Release candidate — peer feedback update'),p('26 local checks passed, including one storage test double. Student supplied hosted screenshots and peer feedback. Revised CSS requires upload and retest; group, checkpoints and complete AI evidence remain outstanding.'),Spacer(1,12),image(r/'docs/evidence/desktop.png',495,330),p('Figure 1. Local Chromium screenshot, English. No hosting claim.','SmallX'),PageBreak()]
for name in ['01_requirements.md','02_content_privacy.md','03_design.md']:
 report+=md((r/'docs'/name).read_text())+[Spacer(1,12)]
# Add diagram representations, with editable sources retained
report += [p('Design visualizations','HeadX'),p('Sitemap: one page; language buttons remain in its header. Editable source: docs/diagrams/sitemap.mmd.'),table([['Home / header','Content sections'],['One document, KK / RU / EN','Intro · Education · Subjects · Projects · Journal · Activities · Plans · Contact · Privacy']],[135,360]),Spacer(1,10),p('Sequence diagram — language switching','SubX'),table([['Visitor','UI / controller','Dictionary'],['Select language','setLanguage(code)','Return localized keys'],['Read translated content','Update text, lang, metadata, aria-pressed','Optional preferences']],[130,205,160]),Spacer(1,10),p('Component diagram — static website','SubX'),table([['Component','Responsibility'],['index.html','Semantic structure, links and fallback'],['style.css','Responsive themes and keyboard focus'],['app.js','Language, theme, filters and input allowlist'],['content.js','Three language dictionaries'],['Portrait / storage','Local WebP asset; optional preferences'],['GitHub','External professional links']],[150,345]),Spacer(1,10),p('Wireframes','SubX'),table([['Desktop','Mobile (375 px)'],['Header / navigation','Header / language buttons'],['Intro | Portrait','Intro, portrait'],['Education | Learning','Education, learning'],['Interests / four project cards','Interests / stacked project cards'],['Plans / contact / privacy','Plans / contact / privacy']],[247,248]),PageBreak(),p('T4–T5 — Implementation and language experience','HeadX'),p('The repository contains the actual first usable English-only snapshot and the new personalized version, the initial request, three language dictionaries, source files and multiple meaningful local commits. No external runtime packages or authentication. Theme, filters and optional preferences are implemented. The current local version has 8 required content section markers and three required data-testid controls. Student review of translations and biography is still required.'),image(r/'docs/evidence/mobile-kk.png',200,340),p('Figure 2. Kazakh at 375 px, dark theme.','SmallX'),PageBreak()]
report += md((r/'docs/04_testing.md').read_text())
rows=list(csv.DictReader((r/'docs/tests.csv').open())); report += [p('Requirements traceability / executed tests','SubX'),table([['Test / AC','Category','Expected','Observed','Result']]+[[x['test_id']+' / '+x['ac_id'],x['category'],x['expected'],x['actual'],x['result']] for x in rows],[62,61,112,213,47]),p('T-18 was not executed in the local harness; hosted evidence is separate. T-30 is a real peer-reported issue, with local fix tested in T-27.','SmallX'),PageBreak(),p('Browser evidence','HeadX'),image(r/'docs/evidence/t-02.png',495,560),p('Figure 3. Russian language (local source harness).','SmallX'),PageBreak(),image(r/'docs/evidence/desktop-dark.png',495,570),p('Figure 4. Dark theme (local).','SmallX'),PageBreak()]
report += [p('Hosted evidence — student supplied','HeadX'),image(r/'docs/evidence/host-desktop-dark-kk.png',495,350),p('Kazakh dark desktop, prior to mobile readability change.','SmallX'),image(r/'docs/evidence/host-projects-dark-kk.png',495,320),p('Hosted project cards; details are closed in screenshot.','SmallX'),PageBreak(),p('Repository history evidence','HeadX'),image(r/'docs/evidence/host-github-insights.png',495,340),p('GitHub Insights: 13 commits in the displayed week; not a total count.','SmallX'),p('Peer usability issue and local correction','HeadX'),image(r/'docs/evidence/t-27.png',205,385),p('T-27 local regression: mobile readability and spacing after CSS update. Original feedback stored in docs/evidence/peer-feedback.md.','SmallX'),PageBreak()]
for name in ['05_ai_review.md','06_deployment.md','08_checkpoints.md','07_reflection.md']:
 report += md((r/'docs'/name).read_text())+[Spacer(1,10)]
report += [p('Final submission gate','HeadX'),p('Pending: revised CSS upload and retest, public repo verification, v1.0 tag/SHA, group, approved personal content and translations, peer retest, checkpoints, six complete AI exchanges and Microsoft Forms response. The mandatory form link is in MS Teams. Only the tagged commit SHA supplied there is graded. Deadline: 6 December 2026, 23:59 (UTC+5).')]
pdf(s/'01_Report.pdf',report)
ai=[p('TSIS #01 / AI evidence','CoverX'),p('Aman Margulan · 24B030980 · Tuesday 13:00–16:00','SubX'),p('Draft: two genuine chat exchanges (04 and 05) are transcribed below. The initial request and first usable artifact are also preserved. Other slots are proposed prompts, not transcripts; six complete evaluated exchanges are still required. No fabricated responses or approvals.'),p('Actual initial request','HeadX')]+md((r/'docs/evidence/initial-prompt.txt').read_text())+[p('First usable output: docs/evidence/first-output/index.html and style.css. Exact source and local Git history are included in the repository.'),PageBreak()]
for path in sorted((r/'ai').glob('exchange-*.md')):ai+=[p(path.name,'HeadX')]+md(path.read_text())+[Spacer(1,12)]
ai+= [PageBreak()]+md((r/'docs/05_ai_review.md').read_text())
pdf(s/'03_AI_Evidence.pdf',ai)
# Slide deck
prs=Presentation();prs.slide_width=Inches(13.333);prs.slide_height=Inches(7.5)
C=RGBColor(23,60,54);M=RGBColor(80,102,94);B=RGBColor(244,246,238);W=RGBColor(255,255,255)
def text(sl,t,x,y,w,h,size=22,bold=False,col=C):
 box=sl.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h));tf=box.text_frame;tf.word_wrap=True;tf.margin_left=0;tf.margin_right=0;tf.margin_top=0;tf.margin_bottom=0
 for i,l in enumerate(t.split('\n')):
  pp=tf.paragraphs[0] if i==0 else tf.add_paragraph();pp.text=l;pp.font.name='Aptos';pp.font.size=Pt(size);pp.font.bold=bold;pp.font.color.rgb=col;pp.space_after=Pt(8)
 return box
def slide(title,kicker='TSIS #01 / SOFTWARE ENGINEERING'):
 sl=prs.slides.add_slide(prs.slide_layouts[6]);sl.background.fill.solid();sl.background.fill.fore_color.rgb=B
 text(sl,kicker,.6,.36,12,.35,11,True,M);text(sl,title,.6,.92,12,1.0,34,True);text(sl,f'AMAN MARGULAN   /   RELEASE CANDIDATE   /   {len(prs.slides):02}',.6,7.05,12,.3,10,True,M);return sl
def pic(sl,path,x,y,w,h):
 im=PILImage.open(path);a,b=im.size;scale=min(w/a,h/b);sl.shapes.add_picture(str(path),Inches(x),Inches(y),width=Inches(a*scale),height=Inches(b*scale))
sl=slide('Building my path into backend.');text(sl,'Personal portfolio\nAman Margulan\n24B030980\nTuesday, 13:00–16:00\nGroup: not provided',.6,2,5,3.5,23,True);pic(sl,r/'docs/evidence/desktop.png',6.0,2,6.7,4.6)
sl=slide('Requirements and scope');text(sl,'11 functional requirements\n8 non-functional requirements\n11 user stories and acceptance criteria\n3 local development iterations',.8,2,6,4,26,True);text(sl,'Three languages: Kazakh, Russian, English.\n\nNo login, tracking, secrets or contact form. Square portrait crop; background passer-by blurred; metadata removed.\n\nStudent supplied biography; public content, translations and teacher approvals remain pending.',7,2,5.5,4.3,22)
sl=slide('Architecture: a static website');text(sl,'index.html — semantic structure\nstyle.css — responsive design\ncontent.js — translation dictionaries\napp.js — language, theme, filters',.8,2,6.4,4.4,24,True);text(sl,'Single page, anchor navigation.\nNo database or runtime dependencies.\nTrade-off: optional localStorage preferences, no language-specific SEO routes.',7.4,2,5.2,4.3,22)
sl=slide('Multilingual and responsive');pic(sl,r/'docs/evidence/desktop.png',.6,2,8.1,4.8);pic(sl,r/'docs/evidence/mobile-kk.png',9.0,1.9,3.2,5.0);text(sl,'English desktop / Kazakh mobile (local screenshots)',.6,6.63,8.3,.3,12,False,M)
sl=slide('Quality and security');text(sl,'26 local checks passed',.8,2,7,1,34,True);text(sl,'Three-language switching and metadata\n375 px layout, keyboard focus and internal anchors\nUnknown language/theme/filter rejected; no unsafe markup\nEnglish fallback without scripts',.8,3,7,3.5,21);text(sl,'Hosted screenshots + student checks supplied.\nPeer identified small text and spacing; local fix passed.\nRe-test after upload.',8.3,2.4,4.4,4,21)
sl=slide('AI-assisted review and changes');text(sl,'Accepted: privacy navigation, disabled inactive language buttons, allowlisted language selection.\nCorrected: direct navigation blocked; inline harness and storage test double do not prove hosted behavior.\nAccepted: guarded preference storage; rejected: contact backend.',.8,2,11.7,4.2,23);text(sl,'Six genuine exchange transcripts and student approval are still required.',.8,6.1,11.8,.6,18,True)
sl=slide('Release and launch');text(sl,'1. Confirm group, biography and translations.\n2. Upload revised CSS to InfinityFree and retest.\n3. Complete teacher and AI evidence.\n4. Commit final documents, tag v1.0.\n5. Enter SHA and attach submission.json in MS Forms.',.8,2,11.7,4.7,24)
sl=slide('Final engineering decision');text(sl,'RELEASE CANDIDATE — RETEST REQUIRED',.8,2,11.5,1.0,32,True);text(sl,'Student supplied launch screenshots and peer feedback. Revised CSS passed local checks; upload, peer retest and evidence gates remain.\n\nDeadline: 6 December 2026, 23:59 (UTC+5).\nMicrosoft Forms is mandatory.',.8,3.1,11.6,3.5,24)
sl=slide('Deployment evidence and peer feedback');pic(sl,r/'docs/evidence/host-desktop-dark-kk.png',.6,2,7.0,3.9);text(sl,'InfinityFree: portfolio-freedev.xo.je\nGitHub history: 13 commits in displayed week\nPeer: iPhone 17 Pro Max\nMobile readability fix: 17 px text, 24 px card gap; re-test pending.',8,2,4.6,4.7,19);text(sl,'Student-supplied screenshot, prior to CSS update.',.6,6.2,7,.5,12,False,M)
prs.save(s/'05_presentation.pptx')

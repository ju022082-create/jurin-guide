from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from xml.sax.saxutils import escape
base=Path(__file__).resolve().parents[1]
for n,file in [('Body','DejaVuSans.ttf'),('Body-Bold','DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/'+file))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Body-Bold');pdfmetrics.registerFont(UnicodeCIDFont('HYSMyeongJo-Medium'))
S={
 'title':ParagraphStyle('title',fontName='Body-Bold',fontSize=20,leading=24,spaceAfter=8,textColor=colors.black),
 'sub':ParagraphStyle('sub',fontName='Body',fontSize=9.7,leading=13,spaceAfter=8,textColor=colors.HexColor('#3e3e3e')),
 'h':ParagraphStyle('h',fontName='Body-Bold',fontSize=11.5,leading=14,spaceBefore=8,spaceAfter=4),
 'body':ParagraphStyle('body',fontName='Body',fontSize=9.7,leading=13.4,spaceAfter=4),
 'small':ParagraphStyle('small',fontName='Body',fontSize=9,leading=12.2,spaceAfter=3),
 'table':ParagraphStyle('table',fontName='Body',fontSize=9,leading=11.7),
 'warn':ParagraphStyle('warn',fontName='Body-Bold',fontSize=10,leading=14,spaceAfter=6),
}
story=[]
def p(t,style='body'):story.append(Paragraph(t,S[style]))
def h(t):p(t,'h')
def table(rows,widths):
  t=Table([[Paragraph(x,S['table']) for x in r] for r in rows],colWidths=widths,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#eeeeee')),('GRID',(0,0),(-1,-1),.45,colors.HexColor('#a7a7a7')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7)]));story.append(t);story.append(Spacer(1,4))
def bul(t):p('• '+t,'body')
def page(c,doc):
  c.setFont('Body',8.5);c.setFillColor(colors.HexColor('#666666'));c.drawString(47,27,'Data Literacy Foundations  |  Assignment 4');c.drawRightString(A4[0]-47,27,f'{doc.page}');c.setStrokeColor(colors.HexColor('#c7c7c7'));c.line(47,38,A4[0]-47,38)
p('Jurin Guide <font name="HYSMyeongJo-Medium">(주린이 가이드)</font>','title');p('Product Requirements Document (PRD)<br/>Data Literacy Foundations | 2026 Fall | Assignment 4<br/>Joo Si-eon (20260870) | December 17, 2026','sub')
h('1. Product Overview');p('Jurin Guide is a Korean-language educational web service designed to help stock market beginners read charts using actual historical Korean stock data. It enables users to learn visual patterns, compare conditional historical outcomes, and practice interpretation. The goal is learning from data, not predicting future prices or making trading recommendations.')
h('2. Target Users');p('Korean-speaking university students and novice investors who are unfamiliar with chart terminology and want practical examples from recognizable domestic companies. They need clear explanations, transparent sample counts, and a simple way to test historical claims without treating patterns as guarantees.')
h('3. Project Goals');bul('Explain candlesticks, volume, moving averages and seven reproducible analysis conditions.');bul('Provide at least three navigable sections and an interactive historical statistics explorer.');bul('Show observed up, down and flat proportions, mean/median price change and a same-universe baseline, including unsuccessful cases.');bul('Use four real Korean stock series, disclose source and limitations, and deploy a static website through GitHub and Vercel.')
h('4. Core User Scenario');p('A beginner reads the candle guide and selects the large upward day pattern. They choose Samsung Electronics and a 3% threshold, compare next-day historical outcomes with the baseline, and inspect an example that subsequently fell. In the practice section, they view a past chart, guess the next day’s direction and reveal its actual result. They learn that a pattern may fail.')
h('5. Feature List and Priorities');table([['<b>Feature</b>','<b>Priority</b>','<b>Description</b>'],['Chart learning','Must-have','Definitions, visual examples and links to seven analysis rules.'],['Historical analysis','Must-have','Filters, sample size, direction distribution, return statistics and baseline.'],['Real cases and quiz','Must-have','Actual daily candles, result filter, next-day prediction and reveal.'],['Navigation, provenance, deployment','Must-have','Four sections, methodology, source and online Vercel deployment.'],['Custom conditions and mobile layout','Should-have','Four stock choices, period, volume, threshold and horizon controls.'],['Broader data and validation','Nice-to-have','More securities, updated data and held-out period testing.']],[130,84,285])
story.append(PageBreak())
p('Product Requirements (continued)','title')
h('6. Page Structure');table([['<b>Section</b>','<b>Content and interaction</b>'],['Learn','Candlestick anatomy, volume and moving average basics; selectable pattern cards.'],['Historical analysis','Stock, pattern, threshold, volume, date period and forward horizon filters; conditional statistics and actual matching cases.'],['Practice','Historical chart with the next observation hidden until the learner answers; reveal actual direction and price change.'],['Data and methodology','Original source files, date range, calculation methodology and limitations.']],[119,380]);
h('7. Technical Requirements');p('HTML5, CSS3 and vanilla JavaScript; Canvas 2D charts; original JSON snapshots; Python for independent data validation and Node.js for automated tests. No backend, account system, API key or build process is required. GitHub stores source and data; Vercel hosts the static web service.')
p('Data source: Korean Stock Data (aikstockdata.com), underlying source Financial Services Commission public data portal (KRX confirmed daily prices). Snapshot: December 15, 2026. Source data are unadjusted, factual historical OHLCV prices. Original files are retained unchanged, with attribution and non-commercial use conditions.')
table([['<b>Company (KRX)</b>','<b>Date range</b>','<b>Daily records</b>'],['Samsung Electronics (005930)','2020-01-02 to 2026-12-15','1,707'],['SK hynix (000660)','2020-01-02 to 2026-12-15','1,707'],['NAVER (035420)','2020-01-02 to 2026-12-15','1,707'],['Hyundai Motor (005380)','2020-01-02 to 2026-12-15','1,707'],['<b>Total</b>','','<b>6,828</b>']],[193,193,113]);
p('Forward price change (%) = (end-day close / signal-day close - 1) × 100. Signals use only observations available at the signal day. Baseline includes all eligible rows from the same selected companies, date interval and lookback/horizon. Incomplete windows are excluded.','small')
h('8. Design Requirements');p('Use a clean light background, clear typography, concise Korean labels, and consistent navigation. Red and blue candles follow Korean chart convention; legends identify their meaning. Charts and statistics must be readable on desktop and mobile, with explicit sample counts and warnings for small samples.')
h('9. Milestones');table([['<b>Milestone</b>','<b>Output</b>'],['1. Requirements/data','PRD and four source snapshots.'],['2. Prototype','Four sections and data import.'],['3. Implementation','Analysis, charts, quiz and responsive design.'],['4. Verification','Independent reference statistics and code tests.'],['5. Deployment','GitHub upload, Vercel publication and verified links.']],[153,346])
story.append(PageBreak())
p('AI-Assisted Development Report','title')
h('AI Tool and Tasks');p('ChatGPT was used to brainstorm the service, refine requirements, locate Korean OHLCV data, generate HTML/CSS/JavaScript, implement deterministic chart-pattern conditions, produce visualizations and independently test calculations.')
h('Representative Prompts');p('The following are English translations of actual user requests:','small');bul('“Is there something worth making related to stocks?”');bul('“How about a website that shows how to read actual historical charts, explains when similar graphs appeared and what tended to happen afterward, so beginners can easily learn?”');bul('“Let’s use the name Jurin Guide, and use stocks from South Korea for the data.”')
h('Modifications and Improvements');p('The initial portfolio-management concept was replaced with historical chart education at the student’s direction. The initially considered American-stock sample data were replaced with four Korean equity series; the site name was changed to Jurin Guide. The analysis was designed to show actual observed frequencies, baselines, small-sample warnings and failure cases instead of giving predictions. A self-contained HTML preview was added.')
h('Verification, Issues and Limitations');p('Python validated all 6,828 records and independently computed reference results. Node.js tests matched the four independent references and checked seven rules across four horizons, volume filters, use of past-only data for pattern detection and zero-match behavior. JavaScript syntax checks passed.')
table([['<b>Example analysis</b>','<b>Observed result</b>'],['Condition','Daily close increases 3% or more; all four stocks; next trading day; no volume filter.'],['Matched sample','705 (350 rises, 333 falls, 22 flat); rise frequency 49.65%.'],['Baseline','6,744 eligible rows; rise frequency 47.57%.'],['Mean price change','-0.0083% following the condition.']],[155,344])
p('The result is descriptive, not predictive. Unadjusted price changes omit dividends, taxes and fees; the selected stocks are not representative of the market; outcomes may overlap. The initial browser setup failed, but an alternative Chromium enabled desktop/mobile UI tests, screenshots and offline preview verification. An initial scroll/header overlap was fixed. Public deployment still needs verification.','small')
h('Deployment Status');p('GitHub repository: pending upload.<br/>Vercel deployment URL: pending deployment and verification.','warn');p('Before submission, publish the repository, import it into Vercel, verify the public URL, and insert the actual link in this report and the README.','small')
p('Data attribution: Korean Stock Data (aikstockdata.com), underlying source Financial Services Commission public data portal. Documentation: https://aikstockdata.com/downloads/history . Non-commercial educational use; original source conditions apply.','small')
path=base/'Jurin_Guide_PRD_AI_Report.pdf';SimpleDocTemplate(str(path),pagesize=A4,leftMargin=48,rightMargin=48,topMargin=38,bottomMargin=48,title='Jurin Guide - PRD and AI Development Report',author='Joo Si-eon').build(story,onFirstPage=page,onLaterPages=page)
print(path)

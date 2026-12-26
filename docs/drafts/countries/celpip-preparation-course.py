#!/usr/bin/env python3
"""/celpip-preparation-course rebuilt as the page for 'best online CELPIP classes in Canada' (HELD). Title, H1, description, address and form fields stay the same.
PrepEve facts: only what this page, /celpip-mock-test and /our-trainers already say. CELPIP facts: celpip.ca, read 26 December 2026. CLB by route: same table as /ielts-coaching-canada.
Usage: python3 -I page.py <site>   (safe to run twice)"""
import html, json, os, re, sys, urllib.parse
R = sys.argv[1]; SL = 'celpip-preparation-course'; URL = f'https://www.prepeve.com/{SL}'; DAY, ISO = '26 December 2026', '2026-12-26'
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, t): open(os.path.join(R, p), 'w', encoding='utf-8').write(t)
s = rd('ielts-coaching-canada/index.html'); old = rd(f'{SL}/index.html')
T = html.unescape(re.search(r'<title>(.*?)</title>', old).group(1)); D = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', old).group(1)); H1 = re.search(r'<h1>(.*?)</h1>', old, re.S).group(1)
if 'nowrap' not in H1: H1 = H1.replace('1-on-1', '<span style="white-space:nowrap">1-on-1</span>')
WA = lambda t: 'https://wa.me/919877714284?text=' + urllib.parse.quote(t, safe='')
SVG = re.search(r'data-cta="ielts-coaching-canada-top-wa">(<svg.*?</svg>)', s, re.S).group(1)
def wab(cta, msg, label, cls='btn c-wa'):
    c = f'class="{cls}" ' if cls else ''
    return f'<a {c}href="{WA(msg)}" target="_blank" rel="noopener" data-cta="{SL}-{cta}">{SVG if "c-" in cls else ""}{label}</a>'
ASK = "Hi PrepEve! I live in Canada and want to know about online CELPIP classes."
OV = 'https://www.celpip.ca/take-celpip/overview/'; ext = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
form = re.search(r'<aside class="lead-box".*?</aside>', old, re.S).group()   # the same form, untouched

def trainer(n, role, txt, alt):
    lo = n.lower()
    return f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{lo}-240.webp" type="image/webp"><img src="/assets/img/{lo}-240.jpg" alt="{alt}" width="84" height="84" loading="lazy"></picture><div><b>{n}</b><span>{role}</span><p>{txt}</p></div></div>\n'
TR = trainer('Sanjita', 'Founder and CELPIP trainer · Regulated Canadian Immigration Consultant', 'Plans your CELPIP practice around the CLB level your application needs.', 'Sanjita, founder and CELPIP trainer at PrepEve') \
   + trainer('Jennifer', 'CELPIP trainer · 14 years of experience', 'Marks your emails and survey answers, and runs your speaking practice.', 'Jennifer, CELPIP trainer at PrepEve') \
   + trainer('Ashna', 'CELPIP trainer, Reading and Speaking specialist · 10 years of experience', 'Teaches exam strategies and builds your fluency and confidence.', 'Ashna, CELPIP trainer at PrepEve')
JOIN = "Hi PrepEve! I'm in Canada and I want to join the one-to-one CELPIP course. My target CLB and test date are: "
SIX = [('Does it teach CELPIP-General?', 'PR needs CELPIP-General. CELPIP-General LS is only for citizenship.', 'We teach CELPIP-General, all four parts.'),
       ('Does a trainer listen to your Speaking?', 'You talk to a screen in this test, so nobody tells you what went wrong.', 'A trainer you know by name checks your recorded answers.'),
       ('Who marks your emails and survey answers?', 'Tone and structure are hard to judge on your own.', 'Every Writing task is marked by your trainer.'),
       ('Do you practise on a computer, with the timer?', 'The real test is on a computer from start to finish.', 'Timed computer practice on all four parts, reviewed with you.'),
       ('Can you move a class when your shift changes?', 'A fixed evening class does not suit a changing roster.', 'Yes. You and your trainer agree each time, so you can move it.'),
       ('Can you try it before you pay?', 'One class tells you more than any website.', 'Your first class is free, and so are three practice tests online.')]
six = ''.join(f'<li><h3>{a}</h3><p>{b}</p><p class="b-us">{c}</p></li>\n' for a, b, c in SIX)
PARTS = [('Listening', '46 to 55 minutes', 'Everyday talks, news and opinions in Canadian English. We train you to note the reason and the feeling, not only the facts.'),
         ('Reading', '43 to 56 minutes', 'Emails, diagrams, information and viewpoints. We work on finding the answer fast and leaving time for the last part.'),
         ('Writing', '53 minutes', 'One email and one survey answer. We fix tone first, then structure, then vocabulary.'),
         ('Speaking', '15 minutes', 'You answer prompts on a screen while a timer runs. We build answers that fill the time without repeating.')]
parts = ''.join(f'<div><dt>{a}</dt><dd><b>{b}</b>{c}</dd></div>\n' for a, b, c in PARTS)
CLB = [('Express Entry, strong target', '9'), ('Federal Skilled Worker, minimum', '7'), ('Canadian Experience Class, TEER 0 or 1 job', '7'), ('Canadian Experience Class, TEER 2 or 3 job', '5'), ('PGWP after a university program', '7'), ('PGWP after a college program', '5'), ('Citizenship, age 18 to 54', '4 <small>Listening and Speaking only</small>')]
clb = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>\n' for a, b in CLB)
FEE = [('CELPIP-General, for PR', 'CA$299'), ('CELPIP-General LS, for citizenship', 'CA$199'), ('Move your test date, 7 or more days before', 'CA$50')]
fee = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>\n' for a, b in FEE)
VS = [('You talk to', 'A screen, with a timer', 'A live examiner'), ('Where', 'All four parts in one sitting', 'Speaking can be at a separate time'), ('English', 'Canadian, everyday situations', 'International accents'), ('For CLB 9 you need', '9 in every part', '8.0 Listening, 7.0 in the rest')]
vs = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in VS)
TZ = [('Pacific', 'Vancouver, Surrey, Abbotsford'), ('Alberta', 'Calgary, Edmonton'), ('Central', 'Winnipeg'), ('Eastern', 'Toronto, Brampton, Mississauga, Ottawa'), ('Atlantic', 'Halifax, Moncton')]
tz = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in TZ)
FAQ = [('Which are the best online CELPIP classes in Canada?', 'No course is best for everyone. Look for CELPIP-General classes where a trainer hears your Speaking, marks every Writing task and lets you practise on a computer with the timer, at times that fit your work. PrepEve does all of this in live one-to-one classes. It is rated 4.7 on Google from 300+ reviews, and your first class is free.'),
       ('How much are online CELPIP classes in Canada?', 'It depends on your level now and the CLB you need, because your trainer sets the course length after your free class. Message us on WhatsApp and we tell you the fee, usually in 5 to 15 minutes. The CELPIP test fee is separate: CA$299 plus taxes for CELPIP-General, paid to CELPIP.'),
       ('What time are the CELPIP classes in Canada?', 'You choose. Every class is one-to-one, so there is no fixed timetable. Pick early morning, evening, late night or weekend in your own time zone, and move a class if your shift changes.'),
       ('How long is the CELPIP preparation course?', 'It depends on your current level and the CLB you need. Your trainer sets the length in your free class, after checking your English.'),
       ('Is CELPIP easier than IELTS?', 'No test is easier for everyone. CELPIP suits people who type well and are used to Canadian English. IELTS suits people who speak better to a real person. Take one free practice test of each before you decide. See <a href="/celpip-vs-ielts">CELPIP vs IELTS</a>.'),
       ('Does the course include CELPIP practice tests?', 'Yes. You take timed, computer-based practice on Listening, Reading, Writing and Speaking, and your trainer reviews it with you. You can also take <a href="/celpip-mock-test">three free CELPIP practice tests</a> online without joining.'),
       ('Which CLB level should I target for Express Entry?', 'CELPIP levels match CLB levels one to one, so CELPIP 7 equals CLB 7. Many Express Entry applicants aim for CLB 9 in every skill because it earns more CRS points. Your trainer plans the course around the level your profile needs.'),
       ('Do I need CELPIP-General or CELPIP-General LS?', 'For permanent residence you need CELPIP-General, which tests all four skills. CELPIP-General LS tests only Listening and Speaking and is for citizenship. Our course is for CELPIP-General.'),
       ('How soon do I get my CELPIP result, and when can I take it again?', 'CELPIP says results are online within 3 to 4 business days. You can book only one test session within five calendar days.'),
       ('Can I take a CELPIP preparation course online while living in Canada?', "Yes. PrepEve's CELPIP course is live and online, so you join from anywhere in Canada. Every class is one-to-one with a trainer, at a time you choose in your own time zone."),
       ('Who are the trainers?', "Sanjita, PrepEve's founder and a Regulated Canadian Immigration Consultant (RCIC licence R710792), Jennifer and Ashna. They teach CELPIP alongside IELTS and PTE, so they can also help you choose between the tests.")]
det = lambda x: ''.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in x)
faq = det(FAQ[:6]) + f'<details class="fq-m"><summary>{len(FAQ) - 6} more questions</summary><div class="faq">{det(FAQ[6:])}</div></details>'
REL = [('/celpip', 'CELPIP guide and levels'), ('/celpip-mock-test', 'Free CELPIP practice tests'), ('/celpip-score-chart', 'CELPIP score chart'), ('/celpip-vs-ielts', 'CELPIP vs IELTS'), ('/celpip-exam-fee', 'CELPIP exam fee'), ('/ielts-coaching-canada', 'Online IELTS classes in Canada')]

BEST = '''<style id="best-css">
/* how to choose, and side-by-side comparison */
.bw{margin:0}.art-body .bw>h2{margin-bottom:10px}.art-body .bw>.b-in{margin:0 0 22px;max-width:44em;font-size:1.06rem;line-height:1.6}
.bw ol{list-style:none;margin:0;padding:0;counter-reset:b;border-top:1px solid var(--line)}
.art-body .bw ol>li{counter-increment:b;position:relative;margin:0;padding:20px 0 20px 50px;border-bottom:1px solid var(--line);line-height:1.55}
.art-body .bw ol>li::before{content:counter(b);position:absolute;left:0;top:18px;width:34px;height:34px;border-radius:50%;background:var(--blue-lt);color:var(--blue);font:800 1rem/34px var(--f-head);text-align:center}
.art-body .bw li h3{margin:0 0 4px;font:700 1.12rem/1.35 var(--f-head);color:var(--ink)}.art-body .bw li p{margin:0;color:var(--ink-2)}
.art-body .bw li .b-us{position:relative;margin:8px 0 0;padding:0 0 0 26px;color:#0B5F31;font-weight:500}.bw li .b-us::before{content:"";position:absolute;left:4px;top:.3em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
.bw table{margin:18px 0 0;width:100%;border-collapse:separate;border-spacing:0;border:1px solid var(--line-2);border-radius:16px;overflow:hidden;table-layout:fixed;font-size:1rem}
.art-body .bw th,.art-body .bw td{padding:14px 16px;text-align:left;vertical-align:top;border:0;border-top:1px solid var(--line);line-height:1.45;background:#fff;color:var(--ink-2);font-weight:400}
.art-body .bw thead th{border-top:0;background:#F6F8FC;color:var(--ink);font:700 1rem/1.35 var(--f-head)}.art-body .bw tbody th{color:var(--ink);font-weight:600}.art-body .bw td.b-y{background:#F3FAF6;color:var(--ink)}.art-body .bw thead th.b-y{background:#E8F6EE;color:#0B5F31}
.b-tz{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0}.art-body .b-tz div{margin:0;padding:16px;border:1px solid var(--line-2);border-radius:14px;background:#fff}.art-body .b-tz dt{margin:0;font:700 1.08rem/1.3 var(--f-head);color:var(--blue)}.art-body .b-tz dd{margin:4px 0 0;font-size:.98rem;line-height:1.45;color:var(--ink-2)}
.art-body .b-f{margin:18px 0 0}
.b-go{display:grid;gap:10px;margin:24px 0 0}.art-body .b-go .btn{display:flex;width:100%;min-width:0;min-height:54px;margin:0;border-radius:12px;box-shadow:none}
@media(max-width:560px){.art-body .bw th,.art-body .bw td{padding:12px 10px;font-size:.95rem}.bw table{border-radius:12px}}
@media(min-width:760px){.b-tz{grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.b-go{grid-template-columns:auto auto;justify-content:start;gap:14px}.art-body .b-go .btn{width:auto;padding:0 28px}}
@media(min-width:1000px){.art-body .bw ol>li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:44px;padding:24px 0 24px 58px}.art-body .bw ol>li::before{top:23px}.art-body .bw li h3{grid-column:1}.art-body .bw li p{grid-column:1}.art-body .bw li .b-us{grid-column:2;grid-row:1/span 2;margin:0;align-self:center}}
</style>
'''
CSS = """<style id="cel-css">
@media(min-width:760px){.b-tz.cel5{grid-template-columns:repeat(5,minmax(0,1fr))}}
@media(max-width:759px){.b-tz.cel5 div:last-child{grid-column:1/-1}}
.art-body .trs-card span:not(.trs-av){font-size:.96rem}
.art-body .clean-top h1{font-size:clamp(1.55rem,5.6vw,2.45rem)}
/* two ways to start */
.cb.cel2 article{display:flex;flex-direction:column}.cb.cel2 article ul{flex:1}
@media(min-width:760px){.cb.cel2{grid-template-columns:minmax(0,1.25fr) minmax(0,1fr)!important}}
@media(min-width:1000px){.art-body .cb li{white-space:normal}}
/* the four parts */
.cel-p{display:grid;gap:12px;margin:0}.art-body .cel-p div{margin:0;padding:18px;border:1px solid var(--line-2);border-radius:14px;background:#fff}.art-body .cel-p dt{margin:0;font:700 1.12rem/1.3 var(--f-head);color:var(--ink)}.art-body .cel-p dd{margin:4px 0 0;line-height:1.55;color:var(--ink-2)}.cel-p dd b{display:block;margin:0 0 6px;color:var(--blue);font-weight:600}
@media(min-width:760px){.cel-p{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}}
/* short tables: number on the right */
.cel-t small{display:block;font:400 .97rem/1.4 var(--f-body);color:var(--muted)}.art-body .cel-t td{font:700 1.1rem/1.4 var(--f-head);color:var(--ink)}.cel-t th:first-child{width:62%}
.cel-n{display:grid;gap:4px;margin:18px 0 0;padding:20px 22px;border-radius:16px;background:var(--blue-lt)}.art-body .cel-n b{font:800 1.7rem/1.2 var(--f-head);color:var(--blue)}.art-body .cel-n p{margin:0;color:var(--ink-2)}
@media(min-width:760px){.cel-n{grid-template-columns:auto minmax(0,1fr);gap:28px;align-items:center}}
/* score report */
.cel-r{display:grid;gap:22px}.art-body .cel-r h2{margin-bottom:10px}.cel-r figure{margin:0}.cel-r img{display:block;width:100%;max-width:340px;height:auto;margin:0 auto;border:1px solid var(--line-2);border-radius:14px}
.cel-l{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin:18px 0}.art-body .cel-l div{margin:0;padding:12px 6px;border-radius:12px;background:#F6F8FC;text-align:center}.art-body .cel-l dt{margin:0;font-size:.95rem;color:var(--muted)}.art-body .cel-l dd{margin:0;font:800 1.5rem/1.3 var(--f-head);color:var(--ink)}
@media(min-width:760px){.cel-r{grid-template-columns:minmax(0,1fr) 340px;gap:56px;align-items:center}}
</style>
"""

body = f"""<main id="main" class="art">
<div class="wrap">
<article class="art-body">
<div class="clean-top">
<div class="ct-l">
<p class="crumbs"><a href="/">Home</a> › <a href="/celpip">CELPIP</a> › CELPIP preparation course for Canada</p>
<div class="tp-h">
<h1>{H1}</h1>
<p class="city-banner" style="--pos:97%;--h:172%"><img src="/assets/img/celpip-prepeve.jpg" alt="Online CELPIP class on a laptop, with the CN Tower in Toronto" width="1500" height="844" fetchpriority="high" decoding="async"></p>
</div>
<p class="city-ans">Looking for the best online CELPIP classes in Canada? Learn one-to-one at a time you pick, with a trainer who hears your Speaking and marks every Writing task. <b>Start with a free class.</b></p>
<div class="tp-c">{wab('top-wa', ASK, 'WhatsApp a trainer now')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="answer">PrepEve's CELPIP preparation course is live, online and one-to-one, for people in Canada who need a CLB score for PR. Your trainer checks your recorded Speaking answers, marks every Writing task and reviews your timed computer practice on all four parts. You pick the class times, from Pacific to Atlantic.</p>
</div>
{form}
</div>

<section class="trs" aria-labelledby="trs-h">
<h2 id="trs-h">Who will teach you CELPIP?</h2>
<div class="trs-list">
{TR}</div>
</section>

<section class="co" aria-labelledby="included">
<h2 id="included">What is included in the CELPIP preparation course?</h2>
<div class="cb cel2">
<article><h3>Live CELPIP course</h3><p>For CELPIP-General, all four parts</p><div class="cb-n"><b>One-to-one</b><span>one student, one trainer, every class</span></div><ul><li>Pick any class time</li><li>Your Speaking checked answer by answer</li><li>Every Writing task marked</li><li>Timed computer practice, reviewed with you</li><li>A plan built around your CLB target</li><li>WhatsApp help between classes</li></ul>{wab('join', JOIN, 'Join on WhatsApp')}</article>
<article><h3>Free practice tests</h3><p>Start here if you are not ready to talk</p><div class="cb-n"><b>3 tests</b><span>in the CELPIP-General format</span></div><ul><li>All four parts, with a timer</li><li>Listening and Reading answers explained</li><li>AI feedback on Writing and Speaking</li><li>An estimated level for each part</li></ul><a class="btn c-sp" href="/celpip-mock-test" data-cta="{SL}-mock">Take a free practice test</a></article>
</div>
<p class="cb-q">Not sure? {wab('course-wa', "Hi PrepEve! I'm in Canada. Should I take CELPIP or IELTS for my PR? My target CLB is: ", 'Ask us which test fits you', '')}.</p>
</section>

<section class="bw" aria-labelledby="best">
<h2 id="best">How do you choose the best online CELPIP classes in Canada?</h2>
<p class="b-in">No course is best for everyone. Check these six things before you pay anyone, including us.</p>
<ol>
{six}</ol>
<div class="b-go">{wab('best-wa', ASK, 'Ask a trainer on WhatsApp')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-best-book">Book my free class</a></div>
</section>

<section class="cel-r" aria-labelledby="proof">
<div><h2 id="proof">A CELPIP result from Canada</h2>
<p>This PrepEve student sat CELPIP-General in Scarborough, Ontario, and reached level 7 or higher in every part. That is CLB 7 or higher in all four skills.</p>
<dl class="cel-l"><div><dt>Listening</dt><dd>9</dd></div><div><dt>Reading</dt><dd>8</dd></div><div><dt>Writing</dt><dd>7</dd></div><div><dt>Speaking</dt><dd>7</dd></div></dl>
<p>Every student starts from a different place, so we never promise a level. PrepEve is rated <a href="/#google-reviews">4.7 on Google from 300+ reviews</a>.</p></div>
<figure><picture><source srcset="/assets/img/results/f02-v2.webp" type="image/webp"><img src="/assets/img/results/f02-v2.jpg" alt="CELPIP-General score report, average 8, shared by a PrepEve student. Personal details hidden." width="591" height="802" loading="lazy"></picture></figure>
</section>

<section class="bw" aria-labelledby="parts">
<h2 id="parts">What is in the CELPIP test, and what do we fix?</h2>
<p class="b-in">CELPIP-General takes under 3 hours, on a computer, in one sitting.</p>
<dl class="cel-p">
{parts}</dl>
<p class="b-f">Test times from {ext(OV, 'celpip.ca')}, checked {DAY}.</p>
</section>

<section class="bw" aria-labelledby="clb">
<h2 id="clb">Which CELPIP level do you need in Canada?</h2>
<p class="b-in">In CELPIP the level is the CLB: CELPIP 9 is CLB 9. You need this level in every skill.</p>
<table class="cel-t"><caption class="sr-only">CELPIP level needed by goal in Canada</caption><thead><tr><th scope="col">Your goal</th><th scope="col">CELPIP level</th></tr></thead><tbody>
{clb}</tbody></table>
<div class="cel-n"><b>+56 points</b><p>Moving from CLB 7 to CLB 9 in all four skills adds this to a single applicant's CRS score, for first language alone.</p></div>
<p class="b-f">Provincial streams set their own minimum. See <a href="/canada-pr-language-requirements">Canada PR language requirements</a>, the <a href="/celpip-score-chart">CELPIP score chart</a> and the <a href="/pgwp-canada">PGWP rules</a>. Rules change, so check IRCC before you apply.</p>
</section>

<section class="bw" aria-labelledby="cost">
<h2 id="cost">What does CELPIP cost in Canada?</h2>
<p class="b-in">You pay the test fee to CELPIP. For our course fee, message us on WhatsApp. We usually reply in 5 to 15 minutes.</p>
<table class="cel-t"><caption class="sr-only">CELPIP test fees in Canada before tax</caption><thead><tr><th scope="col">Test or change</th><th scope="col">Fee before tax</th></tr></thead><tbody>
{fee}</tbody></table>
<p class="b-f">From {ext(OV, 'celpip.ca')}, checked {DAY}. If you cancel 7 or more days before the test, you get half the fee back. Results come online in 3 to 4 business days. More in <a href="/celpip-exam-fee">CELPIP exam fee</a>.</p>
</section>

<section class="bw" aria-labelledby="vs">
<h2 id="vs">CELPIP or IELTS: which one suits you?</h2>
<p class="b-in">IRCC accepts both for Express Entry. We teach both, so your free class can help you decide.</p>
<table><caption class="sr-only">CELPIP-General compared with IELTS General Training</caption><thead><tr><th scope="col"></th><th scope="col">CELPIP</th><th scope="col">IELTS General</th></tr></thead><tbody>{vs}</tbody></table>
<p class="b-f">More in <a href="/celpip-vs-ielts">CELPIP vs IELTS</a>, or see our <a href="/ielts-coaching-canada">online IELTS classes in Canada</a>.</p>
</section>

<section class="bw" aria-labelledby="timezones">
<h2 id="timezones">What time are the CELPIP classes in Canada?</h2>
<p class="b-in">Any time you choose: morning, evening, late night or weekend. We book it in your local time.</p>
<dl class="b-tz cel5">{tz}</dl>
</section>

<section class="fq" aria-labelledby="faq">
<h2 id="faq">Frequently asked questions</h2>
<div class="faq">{faq}</div>
</section>

<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">Find out what is holding your CLB back</h2>
<p>Tell us the CLB you need and your test date. We set your free class around them.</p>
<div class="btn-row"><a href="#enquiry" class="btn btn-primary" data-cta="{SL}-end-form">Book my free class</a>{wab('end-whatsapp', ASK, 'WhatsApp a trainer', 'btn c-wa')}</div>
</section>
<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">Related pages</h2><div class="grid g3">{"".join(f'<a href="{u}" class="card card-hover"><h3>{t}</h3></a>' for u, t in REL)}</div></section>
<p class="meta-line">Last updated: {DAY} · Written by the <a href="/about">PrepEve team</a></p>
</article>
</div>
</main>"""
for bad in ('₹', 'INR', '—', 'batch', 'practice-room', 'number one', 'guarantee'): assert bad.lower() not in body.lower(), bad

# ---------- data for search engines: keep the page's own, refresh the questions ----------
strip = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x))
lds = re.findall(r'<script type="application/ld\+json">.*?</script>\s*', old, re.S); assert lds
def fresh(x):
    j = json.loads(re.search(r'>(.*)</script>', x, re.S).group(1))
    for g in j.get('@graph', [j]):
        if g['@type'] == 'WebPage': g['dateModified'] = ISO
        if g['@type'] == 'FAQPage': g['mainEntity'] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]
    return '<script type="application/ld+json">\n' + json.dumps(j, ensure_ascii=False, indent=1) + '\n</script>\n'
LD = ''.join(fresh(x) for x in lds)

# ---------- page shell ----------
o = s; e = lambda x: html.escape(x, quote=True).replace('&#x27;', "'"); IMG = re.search(r'<meta property="og:image" content="([^"]*)"', old).group(1)
o = re.sub(r'<title>.*?</title>', lambda m: re.search(r'<title>.*?</title>', old).group(), o, count=1)
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"', 'property="og:title"', 'name="twitter:title"', 'property="og:image"', 'name="twitter:image"'):
    v = re.search(rf'<meta {k} content="([^"]*)"', old); v = v.group(1) if v else {'d': e(D), 't': e(T), 'i': IMG}[k.split(':')[-1][0] if ':' in k else 'd']
    o, n = re.subn(rf'<meta {k} content="[^"]*"', lambda m: f'<meta {k} content="{v}"', o); assert n == 1, k
o, n = re.subn(r'(<link rel="canonical" href="|<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + URL, o); assert n == 2, n
for i, x in enumerate(re.findall(r'<script type="application/ld\+json">.*?</script>\s*', o, re.S)): o = o.replace(x, LD if i == 0 else '')
o = re.sub(r'<style id="best-css">.*?</style>\s*', '', o, flags=re.S)
o, n = re.subn(r'<main id="main".*?</main>', lambda m: body, o, count=1, flags=re.S); assert n == 1
o = o.replace('</head>', BEST + CSS + '</head>', 1)
o, n = re.subn(r'href="[^"]*"( class="btn btn-primary nav-cta" data-cta="nav">)[^<]*', r'href="#enquiry"\1Book a free class', o); assert n == 1
o, n = re.subn(r'href="[^"]*"( class="btn btn-primary btn-block" data-cta="mnav">)[^<]*', r'href="/book-demo"\1Book my free class', o); assert n == 1
o, n = re.subn(r'(<div class="mcta mcta-wa".*?<a href=")[^"]*(".*?data-cta=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + WA(ASK) + m.group(2) + SL + '-sticky-wa' + m.group(3) + 'WhatsApp for CELPIP classes<small>Live 1-on-1 classes, Canadian time</small>' + m.group(4), o, count=1, flags=re.S); assert n == 1
o = o.replace('%28from%3A%20IELTS%20Coaching%20Canada%20page%29', '%28from%3A%20CELPIP%20course%20page%29')
rest = re.sub(r'<footer.*?</footer>|<header.*?</header>|<nav class="mnav".*?</nav>|<main.*?</main>', '', o, flags=re.S); assert 'ielts-coaching-canada' not in rest, re.findall(r'.{60}ielts-coaching-canada.{40}', rest)
ids = re.findall(r'\bid="([^"]+)"', o); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
for u in set(re.findall(r'href="(/[a-z0-9/-]*)["#?]', body)): assert u == '/' or os.path.exists(os.path.join(R, u[1:], 'index.html')), u
for u in set(re.findall(r'(?:src|srcset)="(/assets/[^" ]+)', body)): assert os.path.exists(os.path.join(R, u[1:])), u
assert f'<title>{T}</title>' in html.unescape(o) and f'<h1>{H1}</h1>' in o and form in o
wr(f'{SL}/index.html', o)

# ---------- links from the other CELPIP pages, sitemap date, llms.txt ----------
LK = f'Living in Canada? See our <a href="/{SL}">online CELPIP classes in Canada</a>.'
for p, a, b in [('celpip', f'Living in Canada? See our <a href="/{SL}">CELPIP preparation course for Canada</a>.', LK),
                ('celpip-exam-fee', 'See our <a href="/celpip">CELPIP coaching</a>.</p>', f'See our <a href="/celpip">CELPIP coaching</a>. {LK}</p>'),
                ('celpip-score-chart', 'See our <a href="/celpip">CELPIP coaching</a>. Booking', f'See our <a href="/celpip">CELPIP coaching</a>. {LK} Booking'),
                ('celpip-vs-ielts', 'See our <a href="/celpip">CELPIP coaching</a>. Booking', f'See our <a href="/celpip">CELPIP coaching</a>. {LK} Booking'),
                ('celpip-mock-test', 'also starts with a free demo class.</p>', f'also starts with a free demo class. {LK}</p>')]:
    x = rd(f'{p}/index.html')
    if LK in x: continue
    assert x.count(a) == 1, (p, x.count(a)); wr(f'{p}/index.html', x.replace(a, b))
x = rd('sitemap.xml'); x, n = re.subn(rf'({re.escape(URL)}</loc><lastmod>)[^<]*', rf'\g<1>{ISO}', x); assert n == 1; wr('sitemap.xml', x)
x = rd('llms.txt'); x, n = re.subn(rf'- \[[^\]]*\]\({re.escape(URL)}\)[^\n]*', f'- [CELPIP Preparation Course Online for Canada (1-on-1, your time zone)]({URL}): live one-to-one CELPIP-General classes for people living in Canada, any class time from Pacific to Atlantic, every Speaking answer and Writing task checked by a trainer, first class free; six checks for choosing a course; CELPIP level by PR route; test fees in Canada (checked {DAY})', x); assert n == 1; wr('llms.txt', x)
print('built', SL, '| questions', len(FAQ), '| words', len(strip(re.sub(r'<svg.*?</svg>', '', body, flags=re.S)).split()))

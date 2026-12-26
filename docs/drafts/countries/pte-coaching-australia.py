#!/usr/bin/env python3
"""New page /pte-coaching-australia: 'best online PTE coaching in Australia' for people who already live there.
PrepEve facts: only what /pte-coaching, /our-trainers and /pte-mock-test already say. Country facts: official pages, checked 26 December 2026.
Shell and CSS come from /ielts-coaching-canada (clean city page), the lead form from /pte-coaching.
Usage: python3 -I page.py <site>   (safe to run twice)"""
import html, json, os, re, sys, urllib.parse
R = sys.argv[1]; SL = 'pte-coaching-australia'; URL = f'https://www.prepeve.com/{SL}'; DAY, ISO = '26 December 2026', '2026-12-26'
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, t): open(os.path.join(R, p), 'w', encoding='utf-8').write(t)
s = rd('ielts-coaching-canada/index.html'); pte = rd('pte-coaching/index.html')
T = 'Best Online PTE Coaching in Australia? Free 1-on-1 Class'
D = 'How to choose the best online PTE coaching in Australia: six checks, the PTE scores each visa needs now, and live 1-on-1 classes in your time zone.'
H1 = 'Online PTE coaching in Australia, one-to-one'
assert len(T) <= 60 and len(D) <= 155, (len(T), len(D))
WA = lambda t: 'https://wa.me/919877714284?text=' + urllib.parse.quote(t, safe='')
SVG = re.search(r'data-cta="ielts-coaching-canada-top-wa">(<svg.*?</svg>)', s, re.S).group(1)
def wab(cta, msg, label, cls='btn c-wa'): return f'<a class="{cls}" href="{WA(msg)}" target="_blank" rel="noopener" data-cta="{SL}-{cta}">{SVG if "c-" in cls else ""}{label}</a>'
def ext(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
ASK = "Hi PrepEve! I live in Australia and want to know about online PTE coaching."
HA = 'https://immi.homeaffairs.gov.au/'; EL = HA + 'help-support/meeting-our-requirements/english-language/'
S485 = HA + 'visas/getting-a-visa/visa-listing/temporary-graduate-485/post-higher-education-work'
S500 = HA + 'visas/getting-a-visa/visa-listing/student-500'
S482 = HA + 'visas/getting-a-visa/visa-listing/skills-in-demand-visa-subclass-482/sufficient-english'
AHP = 'https://www.ahpra.gov.au/Registration/Registration-Standards/English-language-skills/Accepted-English-language-tests.aspx'
RMIT = 'https://www.rmit.edu.au/study-with-us/levels-of-study/pre-university-study/english-language/pte'
PAU = 'https://www.pearsonpte.com/destination-australia/'; PSC = 'https://www.pearsonpte.com/help-center/scoring/'; PRT = 'https://www.pearsonpte.com/policy-center/retake-policy/'
IFEE = 'https://ielts.com.au/australia/prepare/article-how-much-does-ielts-cost'; IRES = 'https://ielts.com.au/australia/results/faster-test-results'; IOSR = 'https://ielts.com.au/australia/about/ielts-one-skill-retake'
REG = 'https://www.legislation.gov.au/F2026L01742/asmade/2026-12-15/text/original/pdf'

# ---------- the lead form: exactly the PTE form, with this page's name ----------
form = re.search(r'<aside class="lead-box".*?</aside>', pte, re.S).group()
form = form.replace('data-src="pte-coaching"', f'data-src="{SL}"').replace('data-cta="pte-coaching-mid-wa"', f'data-cta="{SL}-mid-wa"')
form = re.sub(r'(<p class="lb-alt">.*?<a href=")[^"]*', lambda m: m.group(1) + WA(ASK), form, flags=re.S)
assert f'data-src="{SL}"' in form and 'data-kind="pte"' in form and form.count(SL) == 2

# ---------- content ----------
def trainer(n, role, txt, alt):
    lo = n.lower()
    return f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{lo}-240.webp" type="image/webp"><img src="/assets/img/{lo}-240.jpg" alt="{alt}" width="84" height="84" loading="lazy"></picture><div><b>{n}</b><span>{role}</span><p>{txt}</p></div></div>\n'
TR = trainer('Sanjita', 'Founder and PTE trainer', 'Looks at the score you need in each skill, then plans your PTE practice around it.', 'Sanjita, founder and PTE trainer at PrepEve') \
   + trainer('Jennifer', 'PTE trainer · 14 years of experience', 'Corrects your summaries and essays, runs speaking practice and clears every doubt.', 'Jennifer, PTE trainer at PrepEve') \
   + trainer('Ashna', 'PTE trainer, Reading and Speaking specialist · 10 years of experience', 'Works on your fluency, your confidence and a plan for each task type.', 'Ashna, PTE trainer at PrepEve')
CARDS = [('Complete', 'The full course with your own trainer', '22 sessions', 'live, just you and your trainer', ['Pick any class time', 'Watch every class again', 'Timed mocks, reviewed with you', '2 official scored practice tests', '<b>Self-Paced course included</b>'], 'join-complete', "Hi PrepEve! I'm in Australia and I want to join the PTE 1-on-1 Complete plan (22 sessions). Please share the fee and class times.", 'Join on WhatsApp', 'btn c-wa'),
         ('Starter', 'Shorter, for your weakest tasks', '10 sessions', 'live, just you and your trainer', ['Pick any class time', 'Watch every class again', 'Speaking recordings reviewed', 'WhatsApp help after class', '<b>Self-Paced course included</b>'], 'join-starter', "Hi PrepEve! I'm in Australia and I want to join the PTE 1-on-1 Starter plan (10 sessions). Please share the fee and class times.", 'Join on WhatsApp', 'btn c-wa'),
         ('Self-Paced', 'Recorded, learn on your own', 'Every task type', 'in recorded lessons, any time', ['Strategies for all four skills', 'WhatsApp for questions', 'One-time payment', 'Included in both live plans'], 'join-selfpaced', "Hi PrepEve! I'm in Australia and I want the PTE Self-Paced course. Please share the price.", 'Start Self-Paced', 'btn c-sp')]
cards = ''.join(f'<article><h3>{a}</h3><p>{b}</p><div class="cb-n"><b>{c}</b><span>{d}</span></div><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul>{wab(cta, msg, lab, cls)}</article>\n' for a, b, c, d, li, cta, msg, lab, cls in CARDS)
SIX = [('Does it use the new PTE scores?', 'Australia changed its PTE scores on 7 August 2025. If a website still tells you “79 in everything”, its advice is out of date.', 'We set your target from the score each skill needs now.'),
       ('Does a person listen to your speaking?', 'PTE uses software to score your speaking. A practice app gives you a number too, but it may not tell you which habit to fix.', 'Your trainer hears your recordings and names the habit: pauses, restarts, fillers or unclear word endings.'),
       ('Do they teach you to think, or to memorise?', 'One fixed template cannot fit every image, lecture and essay question.', 'You learn a clear structure, then practise adapting it to each question.'),
       ('Can you choose the class time?', 'Rosters, lectures and placements move. A fixed evening class does not.', 'You choose, in your own city’s time. If your roster changes, you can move the class.'),
       ('Will you take an official practice test?', 'Pearson’s scored practice test uses its own scoring engine. It shows where you stand before you pay for the real test.', '2 are included in the 22-session plan, plus timed mock tests reviewed with you.'),
       ('Can you try a class first?', 'One class shows you how a trainer works. A website cannot.', 'Your first class is free. A trainer finds the tasks that cost you marks.')]
six = ''.join(f'<li><h3>{a}</h3><p>{b}</p><p class="b-us">{c}</p></li>\n' for a, b, c in SIX)
CMP = [('Getting there', 'Train, bus or a drive each time', 'Open your laptop at home'), ('Class times', 'The centre’s timetable', 'Your choice, in your local time'), ('Speaking practice', 'Time shared with the group', 'Your trainer listens only to you'), ('Like the real test', 'Depends on the room', 'Computer and headset, as in PTE'), ('If you miss a class', 'Ask someone for notes', 'Watch the recording')]
cmp_ = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="b-y">{c}</td></tr>' for a, b, c in CMP)
SCO = [('Temporary Graduate visa (485)', 'Overall 55. Test from the 12 months before you apply.', (40, 42, 41, 39)),
       ('Skilled visa: Competent English', '0 points. The minimum for 189, 190 and 491.', (47, 48, 51, 54)),
       ('Skilled visa: Proficient English', '10 points', (58, 59, 69, 76)), ('Skilled visa: Superior English', '20 points', (69, 70, 85, 88)),
       ('Nurse registration with Ahpra', 'Overall 63. Tests from 23 April 2026.', (58, 59, 60, 76))]
SK = ('Listening', 'Reading', 'Writing', 'Speaking')
sco = ''.join(f'<tr role="row"><th scope="row" role="rowheader">{a}<span>{b}</span></th>' + ''.join(f'<td role="cell" data-l="{k}">{v}</td>' for k, v in zip(SK, n)) + '</tr>\n' for a, b, n in SCO)
PVI = [('Test fee in Australia', 'About AU$490', 'AU$505'),
       ('Results', 'Usually 2 business days, sometimes 5', 'Usually 1 day, sometimes 5'),
       ('Speaking test', 'You talk to a computer', 'You talk to an examiner'),
       ('One skill too low?', 'Sit the whole test again', 'Retake one skill, if your visa accepts it')]
pvi = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in PVI)
TZ = [('Eastern', 'Sydney, Melbourne, Canberra, Hobart'), ('Queensland', 'Brisbane, Gold Coast, Cairns'), ('Central', 'Adelaide, Darwin'), ('Western', 'Perth')]
tz = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in TZ)
FAQ = [('Which is the best online PTE coaching in Australia?', 'No course is best for everyone. Look for a trainer who listens to your speaking, a target set from the current score for each skill, official scored practice tests and class times in your own time zone. PrepEve offers all four in live one-to-one classes, with 2 official practice tests in the 22-session plan. It is rated 4.7 on Google from 300+ reviews, and your first class is free.'),
       ('Is there a PrepEve centre in Sydney or Melbourne?', 'No. Every class is live online, so there is no centre to visit. You join on video from Sydney, Melbourne, Brisbane, Perth, Adelaide or any other town, and it is just you and your trainer.'),
       ('How much does online PTE coaching cost in Australia?', 'It depends on the plan you pick: 22 sessions, 10 sessions or the recorded Self-Paced course. We tell you on WhatsApp, usually in 5 to 15 minutes. The first class is free. The PTE test fee is separate, and you pay it to Pearson.'),
       ('How much is the PTE test in Australia?', f'About AU$490. That is the price, GST included, on the website of RMIT’s PTE test centre in Melbourne (checked {DAY}). Pearson sets the fee for each country and shows the final price when you book.'),
       ('What PTE score do I need for a 485 visa?', 'For the Post-Higher Education Work stream, Home Affairs asks for 55 overall, with at least 40 in Listening, 42 in Reading, 41 in Writing and 39 in Speaking, for a test taken on or after 7 August 2025. The test must be from the 12 months before you apply.'),
       ('I took PTE before 7 August 2025. Can I still use it?', 'Maybe. Home Affairs says an older result may still count for up to 3 years, depending on the visa. It is judged on the old scores: 50 in each skill for Competent, 65 for Proficient and 79 for Superior. The 485 visa needs a test from the 12 months before you apply, so a result that old is now too late for it.'),
       ('How soon can I sit PTE again?', 'As soon as your scores arrive. Pearson says most people get them within two business days, and some wait up to five. You can take the test up to 12 times in 12 months.'),
       ('Can nurses use PTE for Ahpra registration?', 'Yes. Ahpra accepts PTE Academic. For tests taken on or after 23 April 2026 it asks for 63 overall, with 58 in Listening, 59 in Reading, 60 in Writing and 76 in Speaking. Check your own case with Ahpra before you book.'),
       ('Does PrepEve give Australian visa advice?', 'No. We teach the English test. For your visa, check the Home Affairs website or speak to a registered migration agent.')]
det = lambda x: ''.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in x)
faq = det(FAQ[:6]) + f'<details class="fq-m"><summary>{len(FAQ) - 6} more questions</summary><div class="faq">{det(FAQ[6:])}</div></details>'
REL = [('/pte-coaching', 'PTE coaching: plans and method'), ('/pte-score-australia-pr', 'PTE score for Australia PR'), ('/australia-pr-points-calculator', 'Australia PR points calculator'), ('/pte-question-types', 'All 22 PTE question types'), ('/pte-vs-ielts', 'PTE vs IELTS'), ('/ielts-coaching-for-australia', 'IELTS coaching for Australia')]
for u, _ in REL + [('/pte-mock-test', 0), ('/australia-pr-from-india', 0)]: assert os.path.exists(os.path.join(R, u[1:], 'index.html')), u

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
CSS = '''<style id="pte-au-css">
/* scores by goal: a table on computers, one block per goal on phones */
.art-body .au-s th span{display:block;margin:3px 0 0;font:400 .97rem/1.4 var(--f-body);color:var(--muted)}
.art-body .au-s tbody td{font:700 1.2rem/1.3 var(--f-head);color:var(--ink)}
.art-body .au-n{margin:14px 0 0;max-width:46em}.art-body .au-src{margin:14px 0 0;max-width:50em;font-size:.95rem;line-height:1.55;color:var(--muted)}
@media(max-width:699px){.au-s,.au-s tbody{display:block}.au-s thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.au-s tbody tr{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));padding:16px 14px;border-top:1px solid var(--line)}.au-s tbody tr:first-child{border-top:0}
.art-body .au-s tbody th{grid-column:1/-1;border:0;padding:0 0 10px;font-size:1.05rem}.art-body .au-s tbody td{border:0;padding:0;font-size:1.3rem}
.au-s tbody td::before{content:attr(data-l);display:block;font:400 .95rem/1.4 var(--f-body);color:var(--muted)}}
@media(min-width:700px){.au-s th:first-child{width:46%}.art-body .au-s tbody td{vertical-align:middle}}
/* trainers: 15px or more */
.art-body .trs-card span:not(.trs-av){font-size:.96rem}
/* free mock tests */
.au-m{display:grid;gap:24px}.art-body .au-m h2{margin-bottom:10px}.art-body .au-m ul{list-style:none;margin:0 0 20px;padding:0;display:grid;gap:9px}.art-body .au-m li{position:relative;margin:0;padding:0 0 0 26px;line-height:1.5}
.art-body .au-m li::before{content:"";position:absolute;left:4px;top:.34em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
.au-m .btn{width:100%;min-height:54px;border-radius:12px;box-shadow:none}.art-body .au-m .au-n{font-size:.97rem;color:var(--muted)}
.au-m figure{margin:0}.au-m img{display:block;width:100%;max-width:240px;height:auto;margin:0 auto;border:1px solid var(--line-2);border-radius:20px}
@media(max-width:759px){.au-m figure{display:none}}
@media(min-width:760px){.au-m{grid-template-columns:minmax(0,1fr) 250px;gap:56px;align-items:center}.au-m .btn{width:auto;min-width:260px}}
@media(min-width:1000px){.art-body .cb li{white-space:normal}.tp-h h1{font-size:2.6rem}}
.qu blockquote,.art-body .qu p{text-wrap:balance}
.art-body .qu .au-q{margin:14px auto 0;max-width:36em;color:var(--ink-2);font-size:1rem}
</style>
'''
body = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">
<div class="clean-top">
<div class="ct-l">
<p class="crumbs"><a href="/">Home</a> › <a href="/pte">PTE</a> › <a href="/pte-coaching">PTE coaching</a> › Australia</p>
<div class="tp-h">
<h1>{H1}</h1>
<p class="city-banner" style="--pos:91%;--h:215%"><img src="/assets/img/pte-score-australia-pr-prepeve.jpg" alt="Sydney Opera House and Harbour Bridge" width="1500" height="844" fetchpriority="high" decoding="async"></p>
</div>
<p class="city-ans">The best online PTE coaching in Australia has three things: a trainer who listens to your speaking, a plan built on the scores that count now, and class times that fit your city. PrepEve gives you all three. <b>Your first class is free.</b></p>
<div class="tp-c">{wab('top-wa', ASK, 'WhatsApp a trainer now')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="answer">You learn PTE Academic live on video, one student with one trainer. Join from Sydney, Melbourne, Brisbane, Perth, Adelaide or anywhere else in Australia. Your trainer finds which of the 22 task types cost you marks and works on those first.</p>
</div>
{form}
</div>

<section class="trs" aria-labelledby="trs-h">
<h2 id="trs-h">Who will teach you PTE?</h2>
<div class="trs-list">
{TR}</div>
</section>

<section class="co" aria-labelledby="courses">
<h2 id="courses">What you can join</h2>
<div class="cb">
{cards}</div>
<p class="cb-q">Not sure? {wab('course-wa', "Hi PrepEve! I'm in Australia. Which PTE plan fits me? My target score and test date are: ", 'Ask us which plan fits you', '').replace('class="" ', '')}.</p>
</section>

<section class="bw" aria-labelledby="best">
<h2 id="best">How do you choose the best online PTE coaching in Australia?</h2>
<p class="b-in">No course is best for everyone. Ask these six questions before you pay anyone, including us.</p>
<ol>
{six}</ol>
<div class="b-go">{wab('best-wa', ASK, 'Ask a trainer on WhatsApp')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-best-book">Book my free class</a></div>
</section>

<section class="bw" aria-labelledby="scores">
<h2 id="scores">What PTE score do you need in Australia?</h2>
<p class="b-in">It depends on what you are applying for. Every skill must reach its own number. Look at Speaking: for extra points and for nursing, it is the highest one.</p>
<table class="au-s" role="table"><caption class="sr-only">PTE Academic minimum scores in Australia by goal, for tests taken on or after 7 August 2025</caption><thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">Your goal</th>{"".join(f'<th scope="col" role="columnheader">{k}</th>' for k in SK)}</tr></thead><tbody role="rowgroup">
{sco}</tbody></table>
<p class="au-n"><b>Student visa:</b> Home Affairs asks for {ext(S500, "47 overall")}, and your university sets its own score. <b>Employer-sponsored 482 visa:</b> it has {ext(S482, "its own, lower scores")}.</p>
<p class="au-n"><b>Planning for PR?</b> English will count for more. In the new points test for visa applications from 1 July 2027, Superior English gives {ext(REG, "40 points and Proficient English 20")}. See <a href="/australia-pr-from-india">what changes in the points test</a>.</p>
<p class="au-src">Checked {DAY}. Visa scores are for PTE Academic tests taken on or after 7 August 2025, from the Department of Home Affairs: {ext(S485, "485 visa")}, {ext(EL + "competent-english", "Competent")}, {ext(EL + "proficient-english", "Proficient")} and {ext(EL + "superior-english", "Superior")} English, and the {ext(HA + "visas/getting-a-visa/visa-listing/skilled-independent-189/points-table", "points table")}. Nursing scores are from {ext(AHP, "Ahpra")}. General information, not migration advice.</p>
</section>

<section class="bw" aria-labelledby="compare">
<h2 id="compare">PTE classes near you or online: which suits you?</h2>
<table><caption class="sr-only">A PTE classroom course compared with PrepEve one-to-one online classes</caption><thead><tr><th scope="col"></th><th scope="col">Classroom</th><th scope="col" class="b-y">PrepEve online</th></tr></thead><tbody>{cmp_}</tbody></table>
<p class="b-f">Do you study better with classmates around you? Then a classroom may suit you more.</p>
</section>

<section class="bw" aria-labelledby="which-test">
<h2 id="which-test">PTE or IELTS if you already live in Australia?</h2>
<p class="b-in">Home Affairs accepts both. The price is close and both are quick, so choose the way you like to be tested.</p>
<table><caption class="sr-only">PTE Academic and IELTS in Australia: fee, results, speaking and retakes</caption><thead><tr><th scope="col"></th><th scope="col">PTE Academic</th><th scope="col">IELTS</th></tr></thead><tbody>{pvi}</tbody></table>
<p class="b-f">You sit PTE at a test centre, not at home. {ext(PAU, "Pearson lists centres")} in Sydney, Melbourne, Brisbane, Perth, Adelaide and Canberra. We teach both tests, so your free class can help you decide. More in <a href="/pte-vs-ielts">PTE vs IELTS</a>.</p>
<p class="au-src">Checked {DAY}. PTE fee with GST from {ext(RMIT, "RMIT’s PTE test centre")} in Melbourne, PTE results from {ext(PSC, "Pearson")}. IELTS {ext(IFEE, "fee")}, {ext(IRES, "results")} and {ext(IOSR, "One Skill Retake")} from IDP. You see the final price when you book.</p>
</section>

<section class="bw" aria-labelledby="tz">
<h2 id="tz">What time are the PTE classes in Australia?</h2>
<p class="b-in">You choose: before work, after a night shift, late evening or weekend. Sydney and Brisbane are an hour apart in summer, so tell us your city and we book in your local time.</p>
<dl class="b-tz">{tz}</dl>
</section>

<section class="au-m" aria-labelledby="mock">
<div><h2 id="mock">Want to check your PTE level tonight?</h2>
<p>Take a free PrepEve mock test before you talk to us, or to anyone.</p>
<ul><li>3 free tests in the PTE Academic format</li><li>An estimated score from 10 to 90 in each skill</li><li>Every Reading and Listening answer explained</li></ul>
<a class="btn btn-primary" href="/pte-mock-test" data-cta="{SL}-mock">Take a free PTE mock test</a>
<p class="au-n">Shorter than the real test. The score is an estimate, not a Pearson score.</p></div>
<figure><img src="/assets/img/mock/pte-mock-test.webp" alt="PrepEve PTE mock test on a phone: a Describe Image task with a line graph" width="750" height="1180" loading="lazy" decoding="async"></figure>
</section>

<section class="qu" aria-label="Google review"><blockquote>“They truly make it quite easy to understand the gist that you need to know to achieve your desired scores.”</blockquote><p>Shvi Pruthi · <a href="/#google-reviews">Google reviews</a></p>
<p class="au-q">4.7★ on Google from 300+ reviews. Many of these students took IELTS. The same trainers teach PTE.</p></section>

<section class="fq" aria-labelledby="faq">
<h2 id="faq">Frequently asked questions</h2>
<div class="faq">{faq}</div>
</section>

<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">Find the PTE tasks that cost you marks</h2>
<p>Tell us your target score and your city. A trainer checks your level in a free class and shows you what to fix first.</p>
<div class="btn-row"><a href="#enquiry" class="btn btn-primary" data-cta="{SL}-end-form">Book my free class</a>{wab('end-whatsapp', ASK, 'Ask us on WhatsApp', 'btn btn-ghost')}</div>
</section>
<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">Related pages</h2><div class="grid g3">{"".join(f'<a href="{u}" class="card card-hover"><h3>{t}</h3></a>' for u, t in REL)}</div></section>
<p class="meta-line">Last updated: {DAY} · Written by the <a href="/about">PrepEve team</a></p>
</article>
</div>
</main>'''
for bad in ('₹', 'INR', '—', 'batch', 'practice-room', 'number one', 'guarantee'): assert bad.lower() not in body.lower(), bad

# ---------- schema ----------
strip = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x))
base = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1))
org = [x for x in base['@graph'] if x.get('@id') == 'https://www.prepeve.com/#org' and x.get('name')]
org = org[0] if org else {"@type": "EducationalOrganization", "@id": "https://www.prepeve.com/#org", "name": "PrepEve", "url": "https://www.prepeve.com/", "logo": "https://www.prepeve.com/assets/img/prepeve-logo-512.png", "sameAs": ["https://www.youtube.com/@prepeveclasses", "https://www.instagram.com/prepeve.classes/"]}
IMG = 'https://www.prepeve.com/assets/img/pte-coaching-prepeve.jpg'
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": T, "headline": H1, "description": D, "datePublished": ISO, "dateModified": ISO, "author": {"@id": org["@id"]}, "publisher": {"@id": org["@id"]}, "image": IMG, "inLanguage": "en"},
  {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": "https://www.prepeve.com" + u} for i, (n, u) in enumerate([("Home", "/"), ("PTE", "/pte"), ("PTE coaching", "/pte-coaching"), ("PTE coaching in Australia", "/" + SL)], 1)]},
  {"@type": "Service", "name": "Online PTE coaching in Australia", "serviceType": "Online PTE Academic coaching", "description": "Live one-to-one online PTE Academic classes for people living in Australia, at class times they choose, with a free first class.", "url": URL, "provider": {"@id": org["@id"]}, "areaServed": [{"@type": "Country", "name": "Australia"}] + [{"@type": "City", "name": c} for c in ("Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Canberra", "Hobart", "Darwin")]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]}, org]}

# ---------- page shell ----------
e = lambda x: html.escape(x, quote=True).replace('&#x27;', "'")
o = s
o = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(T)}</title>', o, count=1)
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'): o, n = re.subn(rf'<meta {k} content="[^"]*"', lambda m: f'<meta {k} content="{e(D)}"', o); assert n == 1, k
for k in ('property="og:title"', 'name="twitter:title"'): o, n = re.subn(rf'<meta {k} content="[^"]*"', lambda m: f'<meta {k} content="{e(T)}"', o); assert n == 1, k
for k in ('property="og:image"', 'name="twitter:image"'): o, n = re.subn(rf'<meta {k} content="[^"]*"', lambda m: f'<meta {k} content="{IMG}"', o); assert n == 1, k
o, n = re.subn(r'(<link rel="canonical" href="|<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + URL, o); assert n == 2, n
lds = re.findall(r'<script type="application/ld\+json">.*?</script>\s*', o, re.S)
for i, x in enumerate(lds): o = o.replace(x, '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n</script>\n' if i == 0 else '')
o = re.sub(r'<style id="best-css">.*?</style>\s*', '', o, flags=re.S)
o, n = re.subn(r'<main id="main".*?</main>', lambda m: body, o, count=1, flags=re.S); assert n == 1
o = o.replace('</head>', BEST + CSS + '</head>', 1)
o, n = re.subn(r'href="[^"]*"( class="btn btn-primary (?:nav-cta|btn-block)" data-cta="m?nav">)[^<]*', r'href="#enquiry"\1Talk to a PTE Expert', o); assert n == 2, n
o, n = re.subn(r'(<div class="mcta mcta-wa".*?<a href=")[^"]*(".*?data-cta=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + WA("Hi PrepEve! I'm in Australia and looking for online PTE coaching. Please share the details.") + m.group(2) + SL + '-sticky-wa' + m.group(3) + 'WhatsApp for PTE coaching<small>Live 1-on-1 classes, Australian time</small>' + m.group(4), o, count=1, flags=re.S); assert n == 1
o = o.replace('%28from%3A%20IELTS%20Coaching%20Canada%20page%29', '%28from%3A%20PTE%20Coaching%20Australia%20page%29')
rest = re.sub(r'<footer.*?</footer>|<header.*?</header>|<nav class="mnav".*?</nav>', '', o, flags=re.S); assert 'ielts-coaching-canada' not in rest and 'clean-top' in s
ids = re.findall(r'\bid="([^"]+)"', o); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
ctas = re.findall(r'data-cta="([^"]+)"', body); assert all(c.startswith(SL) for c in ctas) and len(ctas) == len(set(ctas)), ctas
for u in set(re.findall(r'href="(/[a-z0-9/-]*)["#?]', body)): assert u == '/' or os.path.exists(os.path.join(R, u[1:], 'index.html')), u
for u in set(re.findall(r'(?:src|srcset)="(/assets/[^" ]+)', body)): assert os.path.exists(os.path.join(R, u[1:])), u
os.makedirs(os.path.join(R, SL), exist_ok=True); wr(f'{SL}/index.html', o)

# ---------- link from the PTE score page, sitemap, llms.txt ----------
p = 'pte-score-australia-pr/index.html'; a = rd(p)
if SL not in a:
    a, n = re.subn(r'(See our <a href="/pte-coaching">online PTE coaching</a>\.)', rf'\1 Already in Australia? See <a href="/{SL}">online PTE coaching in Australia</a>.', a, count=1); assert n == 1; wr(p, a)
a = rd('sitemap.xml')
if f'{URL}<' not in a:
    a, n = re.subn(r'([ \t]*<url><loc>https://www\.prepeve\.com/pte-coaching</loc>.*?</url>\n)', lambda m: m.group(1) + f'  <url><loc>{URL}</loc><lastmod>{ISO}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n', a, count=1); assert n == 1; wr('sitemap.xml', a)
a = rd('llms.txt')
if f'({URL})' not in a:
    a, n = re.subn(r'(- \[PTE Coaching Online[^\n]*\n)', lambda m: m.group(1) + f'- [Online PTE Coaching in Australia: 1-on-1 Classes]({URL}): live one-to-one PTE Academic classes for people living in Australia, class times in every Australian time zone, 22-session and 10-session plans, first class free; six checks for choosing a course; PTE scores for the 485 visa, skilled visa points and Ahpra nurse registration (checked {DAY})\n', a, count=1); assert n == 1; wr('llms.txt', a)
print('built', SL, '| title', len(T), '| description', len(D), '| questions', len(FAQ), '| words in main', len(strip(re.sub(r'<svg.*?</svg>', '', body, flags=re.S)).split()))

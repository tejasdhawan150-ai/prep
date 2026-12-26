#!/usr/bin/env python3
"""New page /ielts-pte-classes-uk (HELD): live one-to-one IELTS and PTE classes for people who already live in the UK.
PrepEve facts: only what the site already says. UK facts: GOV.UK, NMC, IELTS, British Council and Pearson, checked 26 December 2026.
Usage: python3 -I page.py <site>   (safe to run twice)"""
import html, json, os, re, sys
from urllib.parse import quote
R = sys.argv[1]; SL = 'ielts-pte-classes-uk'; URL = f'https://www.prepeve.com/{SL}'; DAY = '2026-12-26'; DAYT = '26 December 2026'
def rd(p):
    with open(os.path.join(R, p), encoding='utf-8') as f: return f.read()
def wr(p, t):
    p = os.path.join(R, p); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f: f.write(t)
s = rd('ielts-coaching-uae/index.html'); assert 'clean city page' in s
T = 'IELTS and PTE Online Classes in the UK, 1-on-1 | PrepEve'
D = 'Best online IELTS coaching in the UK? Live one-to-one IELTS and PTE classes in UK time, late evenings and weekends, essays marked. First class free.'
H1 = 'Online IELTS and PTE classes in the UK, one-to-one'
IMG = '/assets/img/ielts-coaching-for-uk-prepeve.jpg'
assert len(T) <= 60 and len(D) <= 155, (len(T), len(D))
WA = lambda t: 'https://wa.me/919877714284?text=' + quote(t, safe='')
M_TOP = "Hi PrepEve! I live in the UK and I'm looking for online IELTS or PTE classes. Please share the details."
svg = re.search(r'data-cta="ielts-coaching-uae-top-wa">(<svg.*?</svg>)', s, re.S).group(1)
def wa(msg, cta, label, cls='c-wa', icon=True): return f'<a class="btn {cls}" href="{WA(msg)}" target="_blank" rel="noopener" data-cta="{SL}-{cta}">{svg if icon else ""}{label}</a>'
ext = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

# ---------- official sources ----------
G = 'https://www.gov.uk/'
SRC = {'sw': G + 'skilled-worker-visa/knowledge-of-english', 'hc': G + 'health-care-worker-visa/knowledge-of-english', 'st': G + 'student-visa/knowledge-of-english', 'fam': G + 'uk-family-visa/knowledge-of-english',
       'selt': G + 'guidance/prove-your-english-language-abilities-with-a-secure-english-language-test-selt', 'cit': G + 'english-language', 'ex': G + 'english-language/exemptions',
       'set': G + 'government/publications/statement-of-changes-to-the-immigration-rules-hc-1619-5-march-2026/statement-of-changes-to-the-immigration-rules-hc-1691-5-march-2026-accessible-version',
       'nmc': 'https://www.nmc.org.uk/registration/joining-the-register/english-language-requirements/accepted-english-language-tests/',
       'ielts': 'https://ielts.org/take-a-test/test-types/ielts-tests-for-uk-visas-and-immigration', 'pte': 'https://www.pearsonpte.com/destination-uk/visas/', 'ptea': 'https://www.pearsonpte.com/pte-academic-ukvi/', 'bc': 'https://takeielts.britishcouncil.org/en-gb/book-ielts-test/test-dates-fees-locations', 'idp': 'https://ielts.idp.com/prepare/article-is-there-a-difference-between-ielts-ielts-ukvi-exams'}

# ---------- trainers ----------
TR = [('Sanjita', 'sanjita', 'Sanjita, founder and trainer at PrepEve', 'Founder and trainer · Regulated Canadian Immigration Consultant', 'Plans your IELTS or PTE practice around the exact score you need, skill by skill.'),
      ('Jennifer', 'jennifer', 'Jennifer, IELTS and PTE trainer at PrepEve', 'IELTS and PTE trainer · 14 years of experience', 'Marks your writing, runs speaking practice and explains every doubt until it is clear.'),
      ('Ashna', 'ashna', 'Ashna, IELTS and PTE trainer at PrepEve', 'IELTS and PTE trainer, Reading and Speaking specialist · 10 years of experience', 'Shows you how to read faster, answer better and speak with fewer pauses.')]
trs = ''.join(f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{i}-240.webp" type="image/webp"><img src="/assets/img/{i}-240.jpg" alt="{a}" width="84" height="84" loading="lazy"></picture><div><b>{n}</b><span>{r}</span><p>{p}</p></div></div>\n' for n, i, a, r, p in TR)

# ---------- courses ----------
IE = [('Live Coaching', '1-on-1 with a trainer, for 30 days', '22 hours', 'of live 1-on-1 classes', ['Pick any class time', 'Watch every class again', 'Unlimited essays marked', '5 full mocks, speaking mocks', '<b>Self-Paced course included</b>'], "Hi PrepEve! I live in the UK and I want to join Live Coaching for IELTS. Please share the fee and class times.", 'join-live', 'Join on WhatsApp', 'c-wa'),
      ('Exam Booster', 'Quick revision before your exam', '10 hours', 'of 1-on-1 revision classes', ['All 4 IELTS modules revised', 'Your weak areas first', 'Pick any class time', '2 full mock tests, marked', 'Speaking mock with feedback'], "Hi PrepEve! I live in the UK, my IELTS exam is soon and I want to join the Exam Booster course. Please share the details and fee.", 'join-booster', 'Join on WhatsApp', 'c-wa'),
      ('Self-Paced', 'Recorded, learn on your own', '30 lectures', 'recorded, to watch any time', ['All 4 IELTS modules', '2 full mock tests', 'Study notes', 'WhatsApp for questions', '30 days of access'], "Hi PrepEve! I live in the UK and I want to join the Self-Paced IELTS course. Please share the price.", 'join-selfpaced', 'Start Self-Paced', 'c-sp')]
cb = ''.join(f'<article><h3>{n}</h3><p>{p}</p><div class="cb-n"><b>{b}</b><span>{c}</span></div><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul>{wa(m, cta, lab, cls)}</article>\n' for n, p, b, c, li, m, cta, lab, cls in IE)
PT = [('22 classes', 'PTE Complete', 'One-to-one classes, timed mock tests reviewed with your trainer, and 2 official PTE scored practice tests.'),
      ('10 classes', 'PTE Starter', 'One-to-one classes. Your trainer listens to your speaking recordings and works on your fluency and pronunciation.'),
      ('Recorded', 'PTE Self-Paced', 'Lessons on every PTE task type, with questions answered on WhatsApp. Also included in both plans above.')]
pt = ''.join(f'<div><dt><b>{a}</b>{b}</dt><dd>{c}</dd></div>\n' for a, b, c in PT)

# ---------- six checks ----------
CK = [('Does it teach the exact test you need?', 'For a visa, GOV.UK accepts only the tests named on its list. Nurses have their own rule.', 'We teach IELTS and PTE, and we tell you if yours is a test we do not teach.'),
      ('Do the class times fit your shifts?', 'Care, hospital and warehouse shifts can change every week. A fixed class time does not.', 'You pick each time in UK time. If your shift changes, you can ask your trainer for a new time.'),
      ('Is the class only you and the trainer?', 'In a group, your speaking time is shared with everyone else.', 'Always one student and one trainer, for both IELTS and PTE.'),
      ('Does speaking practice match your test?', 'IELTS Speaking is a live talk with an examiner. PTE Speaking is recorded and scored by software. They need different practice.', 'Live speaking mocks for IELTS. For PTE, your trainer listens to your recordings.'),
      ('Who marks your writing?', 'You may write good English at work every day and still miss what the examiner wants.', 'A trainer you know by name, with no limit on essays in IELTS Live Coaching.'),
      ('Can you meet the trainer before you pay?', 'One class tells you more than any advert.', 'Your first class is free. You keep the study plan even if you never join.')]
ck = ''.join(f'<li><h3>{a}</h3><p>{b}</p><p class="b-us">{c}</p></li>\n' for a, b, c in CK)

# ---------- which test ----------
Y, N = '<span class="tg tg-y">We teach this</span>', '<span class="tg">Not our course</span>'
PL = [('B2', 'Skilled Worker or Health and Care Worker visa', 'For a new visa or a switch from another visa: <b>5.5 in each part of IELTS for UKVI</b>, or <b>59 in each part of PTE Academic UKVI</b>. The level is B1 if you held this visa before 8 January 2026 and are extending it.', Y),
      ('7.0', 'Nurse or midwife joining the NMC register', '<b>IELTS Academic: 7.0 in listening, reading and speaking, 6.5 in writing.</b> The NMC accepts IELTS or OET, not PTE. GOV.UK says nurses can use the test they passed for the NMC for the visa too. See <a href="/ielts-for-nurses">IELTS for nurses</a>.', Y),
      ('B2', 'Student visa or a university place', 'B2 for a degree, B1 for a course below degree level. Each university also sets its own score, so read your course page first.', Y),
      ('A1', 'Partner or spouse visa', 'A1 for the first visa, then A2 to extend. Speaking and listening only, usually IELTS Life Skills or PTE Home.', N),
      ('B1', 'Settlement or British citizenship', 'Speaking and listening only, usually IELTS Life Skills or PTE Home. <b>Settlement goes up to B2 if you apply on or after 26 March 2027.</b> Citizenship asks for B1 or higher.', N)]
pl = ''.join(f'<li><span class="lv" aria-label="Level {a}">{a}</span><div><h3>{b}</h3><p>{c}</p></div>{t}</li>\n' for a, b, c, t in PL)
src = f'Sources, checked {DAYT}: GOV.UK pages for the {ext(SRC["sw"], "Skilled Worker")}, {ext(SRC["hc"], "Health and Care Worker")}, {ext(SRC["st"], "Student")} and {ext(SRC["fam"], "family")} visas, {ext(SRC["cit"], "citizenship and settling")} and the {ext(SRC["set"], "March 2026 rule change")}; {ext(SRC["ielts"], "IELTS")}; {ext(SRC["idp"], "IDP")}; {ext(SRC["pte"], "Pearson")}; {ext(SRC["nmc"], "NMC")}. This is general information, not immigration advice.'

# ---------- FAQ (plain text, same words in the page and in the data) ----------
FAQ = [('Which is the best online IELTS coaching in the UK?', 'No course is best for everyone. Look for four things: the right test for your visa or course, class times that fit your shifts, a trainer who marks every essay, and one-to-one speaking practice. PrepEve offers all four in IELTS Live Coaching, in UK time. It is rated 4.7 on Google from 300+ reviews, and your first class is free.'),
 ('Can I take both IELTS and PTE classes online from the UK?', 'Yes. Sanjita, Jennifer and Ashna teach both, live online and one-to-one: IELTS Academic, IELTS General Training, PTE Academic and PTE Core. If you have not picked a test yet, the free class can help you choose.'),
 ('What English level do I need for a Skilled Worker visa?', 'GOV.UK asks for B2 in reading, writing, speaking and listening for a new application or a switch from another visa (checked 26 December 2026). That is 5.5 in each part of IELTS for UKVI, or 59 in each part of PTE Academic UKVI. If you held this visa before 8 January 2026 and are extending it, the level is B1.'),
 ('Do you teach IELTS Life Skills or PTE Home?', 'No. We do not have a course for IELTS Life Skills or PTE Home, the speaking and listening tests often used for partner visas, settlement and citizenship. We teach IELTS Academic, IELTS General Training, PTE Academic and PTE Core.'),
 ('I am a nurse in the UK. Should I take IELTS or PTE?', 'For the NMC register, take IELTS Academic or OET, because the NMC does not accept PTE. In IELTS Academic it asks for 7.0 in listening, reading and speaking, and 6.5 in writing. We teach IELTS Academic. We do not teach OET.'),
 ('What time are the classes in the UK?', 'Any time you choose, booked in UK time: early morning, evening, late night or weekend. Every live class is one-to-one, so the time is set around your work or studies. If your rota changes, message your trainer and you can agree a new time.'),
 ('How much do online IELTS and PTE classes cost in the UK?', 'Your first class is free. For the course fee, message us on WhatsApp and we tell you, usually in 5 to 15 minutes. The test fee is separate, and you pay it to the test company when you book.'),
 ('Do I need IELTS for UKVI or normal IELTS?', 'For a visa that needs an English test, book IELTS for UKVI, because GOV.UK accepts only the exact tests on its list. For a university degree or the NMC register, normal IELTS Academic can be enough, so check your course or job page first. The content and scoring are the same, so you prepare in the same way.')]
fq = lambda q, a: f'<details><summary>{q}</summary><div>{a}</div></details>'
faq = ''.join(fq(q, a) for q, a in FAQ)

# ---------- parts reused as they are ----------
form, n = re.subn(r'data-src="[^"]*"', f'data-src="{SL}"', re.search(r'<aside class="lead-box".*?</aside>', s, re.S).group()); assert n == 1
form, n = re.subn(r'data-cc="AE"', 'data-cc="GB"', form); assert n == 1   # country code starts at +44 instead of +971
form, n = re.subn(r'<a href="https://wa\.me/[^"]*"([^>]*)data-cta="ielts-coaching-uae-mid-wa"', lambda m: f'<a href="{WA(M_TOP)}"{m.group(1)}data-cta="{SL}-mid-wa"', form); assert n == 1
figs = re.findall(r'<figure class="sc-item">.*?</figure>', s, re.S); assert len(figs) >= 10
figs = [f for f in figs if 'CELPIP' not in f]                             # IELTS results only
fold = lambda h, b: f'<details class="fd"><summary><h2>{h}</h2></summary><div class="fd-b">{b}</div></details>\n'
REL = [('/ielts-coaching-for-uk', 'IELTS for UK visas and universities'), ('/uk-english-language-requirements', 'UK English requirements explained'), ('/pte-coaching', 'Online PTE coaching'), ('/pte-vs-ielts', 'PTE or IELTS'), ('/ielts-for-nurses', 'IELTS for nurses'), ('/ielts-coaching-for-working-professionals', 'IELTS for working people'), ('/our-trainers', 'Our trainers')]
REL = [x for x in REL if os.path.exists(os.path.join(R, x[0][1:], 'index.html'))]

CSS = '''<style id="uk-css">
.bw{margin:0}.art-body .bw>h2{margin-bottom:10px}.art-body .bw>.b-in{margin:0 0 22px;max-width:44em;font-size:1.06rem;line-height:1.6}
.bw ol{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}.bw ol.ck{counter-reset:b}
.art-body .bw ol.ck>li{counter-increment:b;position:relative;margin:0;padding:20px 0 20px 50px;border-bottom:1px solid var(--line);line-height:1.55}
.art-body .bw ol.ck>li::before{content:counter(b);position:absolute;left:0;top:18px;width:34px;height:34px;border-radius:50%;background:var(--blue-lt);color:var(--blue);font:800 1rem/34px var(--f-head);text-align:center}
.art-body .bw li h3{margin:0 0 4px;font:700 1.12rem/1.35 var(--f-head);color:var(--ink)}.art-body .bw li p{margin:0;color:var(--ink-2)}
.art-body .bw li .b-us{position:relative;margin:8px 0 0;padding:0 0 0 26px;color:#0B5F31;font-weight:500}.bw li .b-us::before{content:"";position:absolute;left:4px;top:.3em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
.bw table{margin:18px 0 0;width:100%;border-collapse:separate;border-spacing:0;border:1px solid var(--line-2);border-radius:16px;overflow:hidden;table-layout:fixed;font-size:1rem}
.art-body .bw th,.art-body .bw td{padding:14px 16px;text-align:left;vertical-align:top;border:0;border-top:1px solid var(--line);line-height:1.45;background:#fff;color:var(--ink-2);font-weight:400}
.art-body .bw thead th{border-top:0;background:#F6F8FC;color:var(--ink);font:700 1rem/1.35 var(--f-head)}.art-body .bw tbody th{color:var(--ink);font-weight:600}.art-body .bw td.b-y{background:#F3FAF6;color:var(--ink)}.art-body .bw thead th.b-y{background:#E8F6EE;color:#0B5F31}
.art-body .b-f{margin:18px 0 0}
.b-go{display:grid;gap:10px;margin:24px 0 0}.art-body .b-go .btn{display:flex;width:100%;min-width:0;min-height:54px;margin:0;border-radius:12px;box-shadow:none}
/* rating line under the buttons */
.art-body .uk-tr{display:flex;flex-wrap:wrap;gap:4px 22px;margin:16px 0 0;font-size:1rem;line-height:1.5;color:var(--muted)}.uk-tr b{color:var(--ink)}
/* PTE plans */
.uk-pt{margin:0;border-top:1px solid var(--line)}.uk-pt div{padding:18px 0;border-bottom:1px solid var(--line)}
.art-body .uk-pt dt{margin:0 0 4px;font:600 1rem/1.35 var(--f-body);color:var(--ink)}.uk-pt dt b{display:block;font:800 1.45rem/1.2 var(--f-head);color:var(--blue);letter-spacing:-.02em}
.art-body .uk-pt dd{margin:0;line-height:1.5;color:var(--ink-2)}
/* level list */
.art-body .bw ol.pl>li{display:grid;grid-template-columns:58px minmax(0,1fr);column-gap:14px;margin:0;padding:22px 0;border-bottom:1px solid var(--line);line-height:1.55}
.lv{font:800 1.75rem/1.15 var(--f-head);color:var(--blue);letter-spacing:-.02em}
.tg{grid-column:2;justify-self:start;margin:12px 0 0;padding:5px 13px;border-radius:99px;background:#F1F4F9;color:var(--ink-2);font:600 .95rem/1.45 var(--f-body);white-space:nowrap}.tg-y{background:#E8F6EE;color:#0B5F31}
.art-body .bw .uk-src{margin:18px 0 0;font-size:.95rem;line-height:1.6;color:var(--muted);max-width:54em}
/* teach and do not teach */
.uk-t{margin:26px 0 0;padding:20px;border:1px solid #BFE3CF;border-radius:16px;background:#F6FBF8}
.art-body .uk-t h3{margin:0 0 6px;font:700 1.12rem/1.35 var(--f-head);color:var(--ink)}.art-body .uk-t p{margin:0;line-height:1.55}.art-body .uk-t p+p{margin-top:10px}.uk-t b{color:var(--ink)}
.art-body .trs-card span:not(.trs-av){font-size:.96rem}.scs .sc-item figcaption{font-size:.96rem}
@media(max-width:560px){.art-body .bw th,.art-body .bw td{padding:12px 10px;font-size:.95rem}.bw table{border-radius:12px}}
@media(min-width:760px){.b-go{grid-template-columns:auto auto;justify-content:start;gap:14px}.art-body .b-go .btn{width:auto;padding:0 28px}.uk-t{padding:24px 28px}
.art-body .bw ol.pl>li{grid-template-columns:84px minmax(0,1fr) auto;column-gap:24px;align-items:start;padding:26px 0}.lv{font-size:2.1rem;line-height:1}.tg{grid-column:3;margin:0}}
@media(min-width:1000px){.tp-h .city-banner img{object-position:100% 0}.art-body .bw ol.ck>li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:44px;padding:24px 0 24px 58px}.art-body .bw ol.ck>li::before{top:23px}.art-body .bw .ck h3{grid-column:1}.art-body .bw .ck p{grid-column:1}.art-body .bw .ck .b-us{grid-column:2;grid-row:1/span 2;margin:0;align-self:center}
.uk-pt{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px;border:0}.uk-pt div{padding:18px 0 0;border:0;border-top:1px solid var(--line-2)}.art-body .pl p{max-width:46em}}
</style>
'''
body = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">

<div class="clean-top">
<div class="ct-l">
<p class="crumbs"><a href="/">Home</a> › <a href="/language-tests">Language Tests</a> › IELTS and PTE classes in the UK</p>
<div class="tp-h">
<h1>{H1}</h1>
<p class="city-banner"><img src="{IMG}" alt="IELTS and PTE online classes in the UK with PrepEve" width="1500" height="844" fetchpriority="high" decoding="async"></p>
</div>
<p class="city-ans">The best online IELTS coaching in the UK is one that teaches your exact test, fits your shifts and marks your work. PrepEve does this live, one-to-one, for IELTS and PTE. <b>Start with a free class.</b></p>
<div class="tp-c">{wa(M_TOP, 'top-wa', 'WhatsApp a trainer now')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="uk-tr"><span><b>4.7★</b> on Google from 300+ reviews</span><span><b>UK time</b>, late evenings and weekends too</span></p>
<p class="answer">Every live class is one student and one trainer. Your trainer marks your writing, practises speaking with you and tells you what to fix before the test.</p>
</div>
{form}
</div>

<section class="trs" aria-labelledby="trs-h">
<h2 id="trs-h">Who will teach you IELTS or PTE?</h2>
<div class="trs-list">
{trs}</div>
</section>

<section class="co" aria-labelledby="courses">
<h2 id="courses">Which online IELTS classes can you join from the UK?</h2>
<div class="cb">
{cb}</div>
<p class="cb-q">Not sure? <a href="{WA("Hi PrepEve! I live in the UK. Which course fits me? Please share the details.")}" target="_blank" rel="noopener" data-cta="{SL}-course-wa">Ask us which course fits you</a>.</p>
</section>

<section class="bw" aria-labelledby="pte">
<h2 id="pte">Which online PTE classes can you join from the UK?</h2>
<p class="b-in">The same three trainers teach PTE Academic, one-to-one, at times you choose.</p>
<dl class="uk-pt">
{pt}</dl>
<div class="b-go">{wa("Hi PrepEve! I live in the UK and I want to join PTE classes. Please share the fee and class times.", 'pte-wa', 'Ask about PTE classes')}</div>
</section>

<section class="bw" aria-labelledby="which">
<h2 id="which">Which English test do you need in the UK?</h2>
<p class="b-in">Find your plan. Levels go up from A1 (basic) to B1 and B2. For a visa, book the exact test named on the {ext(SRC["selt"], "GOV.UK approved list")}.</p>
<ol class="pl">
{pl}</ol>
<div class="uk-t"><h3>What do we teach?</h3><p><b>We teach</b> IELTS Academic, IELTS General Training, PTE Academic, and PTE Core for Canada. IELTS for UKVI and PTE Academic UKVI have the same content and scoring as the normal tests, so our classes prepare you for them too.</p><p><b>We have no course for</b> IELTS Life Skills, PTE Home or OET. If you need one of these, choose a course made for that test.</p></div>
<p class="uk-src">{src}</p>
</section>

<section class="bw" aria-labelledby="best">
<h2 id="best">How do you choose the best online IELTS coaching in the UK?</h2>
<p class="b-in">No course is best for everyone. Check these six things before you pay anyone, including us.</p>
<ol class="ck">
{ck}</ol>
<div class="b-go">{wa(M_TOP, 'best-wa', 'Ask a trainer on WhatsApp')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-best-book">Book my free class</a></div>
</section>

<section class="bw" aria-labelledby="compare">
<h2 id="compare">IELTS classes in London or online: which suits you?</h2>
<table><caption class="sr-only">A classroom IELTS course in London or another UK city compared with PrepEve one-to-one online classes</caption><thead><tr><th scope="col"></th><th scope="col">Classroom</th><th scope="col" class="b-y">PrepEve online</th></tr></thead><tbody><tr><th scope="row">Getting there</th><td>A trip for every class</td><td class="b-y">Join from home</td></tr><tr><th scope="row">Class times</th><td>Set by the centre</td><td class="b-y">Early morning, evening, late night or weekend, in UK time</td></tr><tr><th scope="row">Tests taught</th><td>Depends on the centre</td><td class="b-y">IELTS and PTE</td></tr></tbody></table>
<p class="b-f">We have no classroom in London. You join on video from London, Birmingham, Manchester, Glasgow, Cardiff, Belfast or anywhere else in the UK. A classroom suits you if you like to learn with other people and the timetable fits your work.</p>
</section>

<section class="scs" aria-labelledby="sc-h">
<h2 id="sc-h">IELTS scorecards from our students</h2>
<p>Pratishtha went from 6.0 to 8.0 and is now at UCL in the UK. Taranjeet went from 6.5 to 8.5. Results depend on where you start, so we never promise a band.</p>
<span class="rv-hint" aria-hidden="true">Swipe to see more →</span>
    <div class="sc-wall rv-wall sc-car">
      {(chr(10) + '      ').join(figs)}
    </div>
</section>

<section class="qu" aria-label="Google review"><blockquote>“The teachers were amazing… Highly recommend them to anyone who's serious about their IELTS journey.”</blockquote><p>Anooj Motghare, Band 8.5 · <a href="/#google-reviews">Google reviews</a></p></section>

<section class="lc" aria-labelledby="lc-h">
<h2 id="lc-h">Taking IELTS or PTE in the UK: what to know</h2>
<p>You book the test yourself with the test company. Still planning your move to the UK? Read <a href="/ielts-coaching-for-uk">IELTS for UK visas and universities</a> and <a href="/uk-english-language-requirements">UK English requirements</a>.</p>
{fold("IELTS or PTE: which is better for you?", '<p>First check which one your visa, university or employer accepts. If both are fine, choose the style that suits you.</p><ul><li><strong>IELTS:</strong> you speak with an examiner face to face, and trained examiners mark your Writing and Speaking. It suits you if you like talking to a person and writing full answers.</li><li><strong>PTE:</strong> you speak into a microphone, and software scores you, with human checks. It suits you if you type well and like short tasks.</li></ul><p>Still not sure? Read <a href="/pte-vs-ielts">PTE or IELTS</a>, or ask in your free class.</p>')}{fold("Who does not need an English test?", f"<p>It depends on the visa, so check the page for yours. GOV.UK says you may not need a test if one of these is true:</p><ul><li>You are a national of a listed country, such as Australia, Canada, Jamaica, New Zealand or the USA.</li><li>You have a UK degree taught in English, or a degree from another country that was taught in English and checked by Ecctis.</li><li>For a work or student visa: you have a GCSE or A level in English from a UK school.</li><li>For a visa: you already proved your English in an earlier application that was successful.</li><li>For settlement today: you hold a Skilled Worker visa, because you proved your English to get it. From 26 March 2027 the rules ask Skilled Workers for B2 in speaking and listening to settle.</li><li>For settlement and citizenship: you are 65 or over, or a long-term physical or mental condition stops you.</li></ul><p>Source: {ext(SRC['ex'], 'GOV.UK, who does not need to prove English')} and {ext(SRC['sw'], 'GOV.UK, Skilled Worker visa')}, checked {DAYT}.</p>")}{fold("Where do you take IELTS for UKVI or PTE Academic UKVI?", f"<p>In person, at a test centre approved by the Home Office. You cannot take these tests at home. GOV.UK updates the list of centres often, so open the {ext(SRC['selt'], 'GOV.UK list of approved centres')} first, then book with the {ext(SRC['bc'], 'British Council')} or {ext(SRC['ptea'], 'Pearson')}.</p><p>Bring a valid passport, or use your eVisa to prove who you are. GOV.UK stopped accepting expired BRP cards for the test on 9 December 2026.</p>")}{fold("What does the test cost in the UK?", f"<p>The test fee is separate from your classes. It depends on the test and the centre, so look at the price on the {ext(SRC['bc'], 'British Council')} or {ext(SRC['ptea'], 'Pearson')} page before you pay. Check the test name too. If your visa needs IELTS for UKVI, do not book normal IELTS.</p>")}{fold("How long does the result last?", f"<p>For a visa, your test must have been awarded in the two years before you apply. For citizenship, GOV.UK says you can still use an older result at B1 or higher if it was accepted when you settled in the UK.</p><p>Source: {ext(SRC['selt'], 'GOV.UK, English language tests')} and {ext(SRC['cit'] + '/approved-english-language-qualifications', 'GOV.UK, proving English for citizenship')}, checked {DAYT}.</p>")}</section>

<section class="fq" aria-labelledby="faq">
<h2 id="faq">Frequently asked questions</h2>
<div class="faq">{faq}</div>
</section>

<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">Try a free class in UK time</h2>
<p>Tell us your test, your score and your shifts. A trainer checks your level and shows you what to fix first.</p>
<div class="btn-row"><a href="#enquiry" class="btn btn-primary" data-cta="{SL}-end-book">Book my free class</a><a href="{WA(M_TOP)}" class="btn btn-ghost" data-cta="{SL}-end-wa" target="_blank" rel="noopener">Ask us on WhatsApp</a></div>
</section>
<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">Related pages</h2><div class="grid g3">{"".join(f'<a href="{u}" class="card card-hover"><h3>{t}</h3></a>' for u, t in REL)}</div></section>
<p class="meta-line">Last updated: {DAYT} · Written by the <a href="/about">PrepEve team</a></p>
</article>
</div>
</main>'''

# ---------- structured data ----------
org = {"@type": "EducationalOrganization", "@id": "https://www.prepeve.com/#org", "name": "PrepEve", "url": "https://www.prepeve.com/", "logo": "https://www.prepeve.com/assets/img/prepeve-logo-512.png", "sameAs": ["https://www.youtube.com/@prepeveclasses", "https://www.instagram.com/prepeve.classes/"]}
uk = {"@type": "Country", "name": "United Kingdom"}; prov = {"@id": org["@id"]}
def course(name, desc, load):
    ci = {"@type": "CourseInstance", "courseMode": "online", "location": {"@type": "VirtualLocation", "url": URL}}
    if load: ci["courseWorkload"] = load
    return {"@type": "Course", "name": name, "description": desc, "provider": prov, "inLanguage": "en", "hasCourseInstance": ci, "audience": {"@type": "Audience", "geographicArea": uk}}
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": T, "headline": H1, "description": D, "datePublished": DAY, "dateModified": DAY, "inLanguage": "en", "author": prov, "publisher": prov, "image": ["https://www.prepeve.com" + IMG], "mainEntityOfPage": URL},
  {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": a, "item": "https://www.prepeve.com" + b} for i, (a, b) in enumerate([('Home', '/'), ('Language Tests', '/language-tests'), ('IELTS and PTE classes in the UK', '/' + SL)], 1)]},
  {"@type": "Service", "name": "Online IELTS and PTE classes in the UK", "serviceType": "Online IELTS and PTE coaching", "provider": prov, "areaServed": uk},
  course('IELTS Live Coaching for learners in the UK', '30-day live online IELTS course, one-to-one: about 15 live classes of 1.5 hours, unlimited essay marking, speaking mocks and 5 full-length mock tests, for IELTS Academic or General Training.', 'PT22H'),
  course('PTE one-to-one coaching for learners in the UK', 'Live online PTE Academic coaching, one-to-one: 10 or 22 classes with the Self-Paced course included. The 22-class plan includes 2 official PTE scored practice tests.', None),
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, org]}

# ---------- head, header, footer ----------
e = lambda x: html.escape(x, quote=True).replace('&#x27;', "'")
o, n = re.subn(r'<title>.*?</title>', lambda m: f'<title>{e(T)}</title>', s, count=1, flags=re.S); assert n == 1
def meta(o, k, v):
    o, n = re.subn(rf'<meta {k} content="[^"]*"', lambda m: f'<meta {k} content="{e(v)}"', o); assert n == 1, k; return o
for k, v in (('name="description"', D), ('property="og:description"', D), ('name="twitter:description"', D), ('property="og:title"', T), ('name="twitter:title"', T), ('property="og:url"', URL), ('property="og:image"', 'https://www.prepeve.com' + IMG), ('name="twitter:image"', 'https://www.prepeve.com' + IMG)): o = meta(o, k, v)
o, n = re.subn(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{URL}"', o); assert n == 1
for i, x in enumerate(re.findall(r'<script type="application/ld\+json">.*?</script>', o, re.S)): o = o.replace(x, '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n</script>' if i == 0 else '', 1)
o = re.sub(r'<style id="best-css">.*?</style>\n?', '', o, flags=re.S).replace('</head>', CSS + '</head>', 1)
o, n = re.subn(r'<main id="main".*?</main>', lambda m: body, o, count=1, flags=re.S); assert n == 1
o = re.sub(r"<script>try\{sessionStorage\.setItem\('pv_cc'.*?</script>\n?", '', o).replace('?cc=971', '').replace('<a href="/ielts-coaching-uae" aria-current="page">', '<a href="/ielts-coaching-uae">')
o, n = re.subn(r'%28from%3A%20IELTS%20Coaching%20UAE%20page%29', '%28from%3A%20IELTS%20and%20PTE%20UK%20page%29', o); assert n == 1
o, n = re.subn(r'(<div class="mcta mcta-wa".*?<a href=")[^"]*(".*?data-cta=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + WA(M_TOP) + m.group(2) + SL + '-sticky-wa' + m.group(3) + 'WhatsApp for IELTS or PTE<small>Live online classes in UK time</small>' + m.group(4), o, count=1, flags=re.S); assert n == 1

# ---------- safety checks ----------
mn = o[o.index('<main'):o.index('</main>')]; txt = re.sub(r'<[^>]+>', ' ', mn)
bad = [w for w in ('₹', 'INR', 'Rs.', '—', 'practice-room', 'batch') if w in txt or w in mn]; assert not bad, bad
left = set(re.findall(r'ielts-coaching-uae[^"<\s]*|AE"|\b971\b', re.sub(r'<footer.*?</footer>', '', o, flags=re.S))); assert not left, left
ids = re.findall(r'\bid="([^"]+)"', o); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
im = re.findall(r'<img[^>]*src="([^"]+)"', mn); assert len(im) == len(set(im))
for u in set(re.findall(r'href="(/[^"#?]*)', mn)): assert u == '/' or os.path.exists(os.path.join(R, u[1:], 'index.html')), u
assert mn.count('<h1') == 1
# header and menu buttons stay on this page (the India page shows rupee prices)
o, n = re.subn(r'href="[^"]*"( class="btn btn-primary nav-cta" data-cta="nav")', r'href="#enquiry"\1', o); assert n == 1
o, n = re.subn(r'href="[^"]*"( class="btn btn-primary btn-block" data-cta="mnav")', r'href="/book-demo"\1', o); assert n == 1
wr(f'{SL}/index.html', o)

# ---------- link from /ielts-coaching-for-uk, sitemap, llms.txt ----------
p = 'ielts-coaching-for-uk/index.html'; a = rd(p)
if SL not in a:
    a, n = re.subn(r'(<p class="note"><strong>PrepEve\'s approach:.*?</p>\n)', lambda m: m.group(1) + f'<p>Already living in the UK? See our <a href="/{SL}">IELTS and PTE online classes in UK time</a>.</p>\n', a, count=1, flags=re.S); assert n == 1; wr(p, a)
p = 'sitemap.xml'; a = rd(p)
if SL not in a:
    k = '  <url><loc>https://www.prepeve.com/ielts-coaching-for-uk</loc>'; assert k in a
    wr(p, a.replace(k, f'  <url><loc>{URL}</loc><lastmod>{DAY}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n' + k, 1))
p = 'llms.txt'; a = rd(p)
if SL not in a:
    a, n = re.subn(r'(- \[IELTS for the UK: Visas & Universities\][^\n]*\n)', lambda m: m.group(1) + f'- [IELTS and PTE Online Classes in the UK, 1-on-1]({URL}): live one-to-one IELTS and PTE classes in UK time for people who already live in the UK; which English test each UK visa, settlement, citizenship and NMC registration asks for (checked {DAYT}); teaches IELTS Academic, IELTS General Training, PTE Academic and PTE Core, not IELTS Life Skills, PTE Home or OET\n', a, count=1); assert n == 1; wr(p, a)
print(f'{SL} built: {len(FAQ)} questions, {len(figs)} scorecards, title {len(T)}, description {len(D)}, {len(txt.split())} words')

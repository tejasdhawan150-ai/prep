#!/usr/bin/env python3
"""New page /pte-coaching-uk: PTE classes for people in the UK (HELD). IELTS has its own page: /ielts-coaching-for-uk.
PrepEve facts: only what /pte-coaching, /our-trainers and /pte-mock-test already say. UK facts: GOV.UK, NMC and Pearson, checked 26 December 2026.
Usage: python3 -I page.py <site>   (safe to run twice)"""
import html, json, os, re, sys, urllib.parse
R = sys.argv[1]; SL = 'pte-coaching-uk'; URL = f'https://www.prepeve.com/{SL}'; DAY, ISO = '26 December 2026', '2026-12-26'
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, t): open(os.path.join(R, p), 'w', encoding='utf-8').write(t)
s = rd('ielts-coaching-canada/index.html'); pte = rd('pte-coaching/index.html')
T = 'PTE Coaching in the UK: Online 1-on-1 Classes | PrepEve'
D = 'PTE coaching in the UK, live online and one-to-one: class times in UK time, your speaking checked by a trainer, and the PTE test your visa accepts.'
H1 = 'PTE coaching in the UK, online and one-to-one'
assert len(T) <= 60 and len(D) <= 155, (len(T), len(D))
WA = lambda t: 'https://wa.me/919877714284?text=' + urllib.parse.quote(t, safe='')
SVG = re.search(r'data-cta="ielts-coaching-canada-top-wa">(<svg.*?</svg>)', s, re.S).group(1)
def wab(cta, msg, label, cls='btn c-wa'): return f'<a class="{cls}" href="{WA(msg)}" target="_blank" rel="noopener" data-cta="{SL}-{cta}">{SVG if "c-" in cls else ""}{label}</a>'
def ext(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
ASK = "Hi PrepEve! I live in the UK and want to know about online PTE coaching."
G = 'https://www.gov.uk/'; SW = G + 'skilled-worker-visa/knowledge-of-english'; HC = G + 'health-care-worker-visa/knowledge-of-english'; ST = G + 'student-visa/knowledge-of-english'; SELT = G + 'guidance/prove-your-english-language-abilities-with-a-secure-english-language-test-selt'
NMC = 'https://www.nmc.org.uk/registration/joining-the-register/english-language-requirements/accepted-english-language-tests/'; PV = 'https://www.pearsonpte.com/destination-uk/visas/'; PU = 'https://www.pearsonpte.com/pte-academic-ukvi/'

# ---------- the lead form: exactly the PTE form, with this page's name ----------
form = re.search(r'<aside class="lead-box".*?</aside>', pte, re.S).group()
form = form.replace('data-src="pte-coaching"', f'data-src="{SL}"').replace('data-cta="pte-coaching-mid-wa"', f'data-cta="{SL}-mid-wa"')
form = re.sub(r'(<p class="lb-alt">.*?<a href=")[^"]*', lambda m: m.group(1) + WA(ASK), form, flags=re.S)
assert f'data-src="{SL}"' in form and 'data-kind="pte"' in form and form.count(SL) == 2

# ---------- content ----------
def trainer(n, role, txt, alt):
    lo = n.lower()
    return f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{lo}-240.webp" type="image/webp"><img src="/assets/img/{lo}-240.jpg" alt="{alt}" width="84" height="84" loading="lazy"></picture><div><b>{n}</b><span>{role}</span><p>{txt}</p></div></div>\n'
TR = trainer('Sanjita', 'Founder and PTE trainer', 'Checks the score your visa or course asks for and builds your study plan from it.', 'Sanjita, founder and PTE trainer at PrepEve') \
   + trainer('Jennifer', 'PTE trainer · 14 years of experience', 'Marks your written answers and practises Speaking with you until it sounds natural.', 'Jennifer, PTE trainer at PrepEve') \
   + trainer('Ashna', 'PTE trainer, Reading and Speaking specialist · 10 years of experience', 'Helps you read faster and speak smoothly, without long pauses.', 'Ashna, PTE trainer at PrepEve')
CARDS = [('Complete', 'The full course with your own trainer', '22 sessions', 'live, just you and your trainer', ['Pick any class time', 'Watch every class again', 'Timed mocks, reviewed with you', '2 official scored practice tests', '<b>Self-Paced course included</b>'], 'join-complete', "Hi PrepEve! I'm in the UK and I want to join the PTE 1-on-1 Complete plan (22 sessions). Please share the fee and class times.", 'Join on WhatsApp', 'btn c-wa'),
         ('Starter', 'Shorter, for your weakest tasks', '10 sessions', 'live, just you and your trainer', ['Pick any class time', 'Watch every class again', 'Speaking recordings reviewed', 'WhatsApp help after class', '<b>Self-Paced course included</b>'], 'join-starter', "Hi PrepEve! I'm in the UK and I want to join the PTE 1-on-1 Starter plan (10 sessions). Please share the fee and class times.", 'Join on WhatsApp', 'btn c-wa'),
         ('Self-Paced', 'Recorded, learn on your own', 'Every task type', 'in recorded lessons, any time', ['Strategies for all four skills', 'WhatsApp for questions', 'One-time payment', 'Included in both live plans'], 'join-selfpaced', "Hi PrepEve! I'm in the UK and I want the PTE Self-Paced course. Please share the price.", 'Start Self-Paced', 'btn c-sp')]
cards = ''.join(f'<article><h3>{a}</h3><p>{b}</p><div class="cb-n"><b>{c}</b><span>{d}</span></div><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul>{wab(cta, msg, lab, cls)}</article>\n' for a, b, c, d, li, cta, msg, lab, cls in CARDS)
SIX = [('Does it prepare you for the right PTE test?', 'PTE Academic UKVI, PTE Home and PTE Core are different tests. A UK visa accepts only the ones on the GOV.UK list.', 'We look at your visa page with you in the free class.'),
       ('Will someone tell you why your Speaking score is low?', 'Software scores the test, so your report shows a number and not the reason.', 'Your trainer plays back your answers and shows you the pauses, repeats and unclear words.'),
       ('Can you study around shifts?', 'Night shifts and a changing rota do not fit a fixed evening class.', 'You choose each class in UK time, and you can move it.'),
       ('Do you get real feedback, or a script to copy?', 'A copied script breaks when the question changes.', 'You learn one simple structure and use it on new questions each week.'),
       ('How will you know when to book the test?', 'You pay the full fee each time you sit it, so check first.', 'The 22-session plan includes 2 scored practice tests made by Pearson.'),
       ('Can you meet the trainer first?', 'You will work with this person for weeks.', 'Yes. The free class shows you your weakest tasks before you pay.')]
six = ''.join(f'<li><h3>{a}</h3><p>{b}</p><p class="b-us">{c}</p></li>\n' for a, b, c in SIX)
CMP = [('Travel', 'A journey for each class', 'None'), ('Timetable', 'Fixed for the group', 'Morning, evening, late night or weekend, in UK time'), ('Your speaking', 'Shared with others', 'Heard and corrected all class'), ('Set-up', 'Depends on the centre', 'Screen and microphone, like the test'), ('Missed class', 'May be lost', 'Recorded for you')]
cmp_ = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="b-y">{c}</td></tr>' for a, b, c in CMP)
PL = [('59', 'Skilled Worker or Health and Care Worker visa', '<b>59 in each part of PTE Academic UKVI</b> for a new visa or a switch from another visa. That is level B2. The level is B1 if you held this visa before 8 January 2026 and are extending it.', 1),
      ('Uni', 'Student visa or a university place', 'Level B2 for a degree and B1 below degree level. Each university sets its own PTE score and says which PTE test it takes, so read your course page first.', 1),
      ('A1–B2', 'Partner visa, settlement or citizenship', 'Speaking and listening only, usually PTE Home.', 0),
      ('NMC', 'Nurse or midwife', 'The NMC register does not accept PTE. It takes IELTS Academic or OET. See <a href="/ielts-coaching-for-uk">IELTS coaching in the UK</a>.', 0)]
pl = ''.join(f'<li><span class="lv">{a}</span><div><h3>{b}</h3><p>{c}</p></div><span class="tg{" tg-y" if t else ""}">{"We teach this" if t else ("Take IELTS" if a == "NMC" else "Not our course")}</span></li>\n' for a, b, c, t in PL)
FAQ = [('Which is the best online PTE coaching in the UK?', 'The one that teaches the PTE test your visa or course accepts, at hours you can keep, with a person who corrects your speaking. PrepEve does this in live one-to-one classes in UK time, and the 22-session plan includes 2 scored practice tests made by Pearson. It is rated 4.7 on Google from 300+ reviews. Try a free class before you decide.'),
       ('Is PTE Academic UKVI different from PTE Academic?', 'The questions and scoring are the same, according to Pearson. PTE Academic UKVI is the version on the GOV.UK list for visas, and you take it at an approved centre, not at home.'),
       ('What PTE score do I need for a UK Skilled Worker visa?', 'For a new visa or a switch, 59 in each part of PTE Academic UKVI, which is level B2 (checked 26 December 2026). If you held this visa before 8 January 2026 and are extending it, the level is B1.'),
       ('Do you have PTE classes in London?', 'We have no classroom in London. Every class is live online, just you and your trainer, so you can join from London, Birmingham, Manchester, Leicester, Glasgow or anywhere else in the UK.'),
       ('What time are the PTE classes in the UK?', 'Any time you choose, booked in UK time: early morning, evening, late night or weekend. If your rota changes, message your trainer and move the class.'),
       ('How much does PTE coaching cost in the UK?', 'It depends on the plan you pick: 22 sessions, 10 sessions or the recorded Self-Paced course. We tell you on WhatsApp, usually in 5 to 15 minutes. The first class is free. The test fee is separate, and you pay it to Pearson.'),
       ('Can nurses use PTE in the UK?', 'Not for the NMC register, which accepts IELTS Academic or OET. We teach IELTS Academic too. See <a href="/ielts-for-nurses">IELTS for nurses</a>.')]
det = lambda x: ''.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in x)
faq = det(FAQ)
REL = [('/pte-coaching', 'PTE coaching: plans and method'), ('/ielts-coaching-for-uk', 'IELTS coaching in the UK'), ('/uk-english-language-requirements', 'UK English requirements explained'), ('/pte-question-types', 'All 22 PTE question types'), ('/pte-vs-ielts', 'PTE vs IELTS'), ('/our-trainers', 'Our trainers')]
for u, _ in REL + [('/pte-mock-test', 0)]: assert os.path.exists(os.path.join(R, u[1:], 'index.html')), u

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
/* level list */
.art-body .bw ol.pl>li{display:grid;grid-template-columns:64px minmax(0,1fr);column-gap:14px;margin:0;padding:22px 0;border-bottom:1px solid var(--line);line-height:1.55}
.lv{font:800 1.5rem/1.25 var(--f-head);color:var(--blue);letter-spacing:-.02em}
.tg{grid-column:2;justify-self:start;margin:12px 0 0;padding:5px 13px;border-radius:99px;background:#F1F4F9;color:var(--ink-2);font:600 .95rem/1.45 var(--f-body);white-space:nowrap}.tg-y{background:#E8F6EE;color:#0B5F31}
.art-body .bw .uk-src{margin:18px 0 0;font-size:.95rem;line-height:1.6;color:var(--muted);max-width:54em}
.art-body .bw ol.pl>li::before{content:none}.art-body .bw ol.pl>li:first-child{border-top:0}
@media(min-width:760px){.art-body .bw ol.pl>li{grid-template-columns:104px minmax(0,1fr) auto;column-gap:24px;align-items:start;padding:26px 0}.lv{font-size:1.9rem;line-height:1.1}.tg{grid-column:3;margin:0}.art-body .bw ol.pl>li h3,.art-body .bw ol.pl>li p{grid-column:auto}}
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
<p class="crumbs"><a href="/">Home</a> › <a href="/pte">PTE</a> › <a href="/pte-coaching">PTE coaching</a> › UK</p>
<div class="tp-h">
<h1>{H1}</h1>
<p class="city-banner" style="--pos:100%;--h:204%"><img src="/assets/img/uk-english-language-requirements-prepeve.jpg" alt="Big Ben in London and the Union Jack" style="object-position:100% 0" width="1500" height="844" fetchpriority="high" decoding="async"></p>
</div>
<p class="city-ans">Looking for the best online PTE coaching in the UK? Learn live with your own trainer, in UK time, for the exact PTE test your visa or course accepts. <b>Your first class is free.</b></p>
<div class="tp-c">{wab('top-wa', ASK, 'WhatsApp a trainer now')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="answer">PrepEve teaches PTE Academic online, with one student and one trainer in each class. Your trainer plays back your recordings, marks your summaries and essays, and builds your plan around the score you need in each part. You can join from any town in England, Scotland, Wales or Northern Ireland.</p>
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
<p class="cb-q">Not sure? {wab('course-wa', "Hi PrepEve! I'm in the UK. Which PTE plan fits me? My target score and test date are: ", 'Ask us which plan fits you', '').replace('class="" ', '')}.</p>
</section>

<section class="bw" aria-labelledby="which">
<h2 id="which">Which PTE test do you need in the UK?</h2>
<p class="b-in">It depends on your plan. For a visa, book the exact test on the {ext(SELT, "GOV.UK approved list")}, at an approved centre.</p>
<ol class="pl">
{pl}</ol>
<p class="au-src">Sources, checked {DAY}: GOV.UK pages for the {ext(SW, "Skilled Worker")}, {ext(HC, "Health and Care Worker")} and {ext(ST, "Student")} visas; Pearson on {ext(PV, "UK visas")} and {ext(PU, "PTE Academic UKVI")}; {ext(NMC, "NMC")}. General information, not immigration advice.</p>
</section>

<section class="bw" aria-labelledby="best">
<h2 id="best">How do you choose the best online PTE coaching in the UK?</h2>
<p class="b-in">The best course is the one that fits your visa, your hours and your weak skill. Ask six things before you pay.</p>
<ol>
{six}</ol>
<div class="b-go">{wab('best-wa', ASK, 'Ask a trainer on WhatsApp')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-best-book">Book my free class</a></div>
</section>

<section class="bw" aria-labelledby="compare">
<h2 id="compare">PTE classes in London or online: which suits you?</h2>
<table><caption class="sr-only">A PTE classroom course compared with PrepEve one-to-one online classes</caption><thead><tr><th scope="col"></th><th scope="col">Classroom</th><th scope="col" class="b-y">PrepEve online</th></tr></thead><tbody>{cmp_}</tbody></table>
<p class="b-f">A classroom is a good choice if you enjoy studying in a group. Still choosing between tests? See <a href="/pte-vs-ielts">PTE vs IELTS</a>.</p>
</section>

<section class="au-m" aria-labelledby="mock">
<div><h2 id="mock">Try a free PTE test before you join</h2>
<p>See your level first, then decide.</p>
<ul><li>Three tests, all free</li><li>Your estimated score in each skill, out of 90</li><li>Reasons for the Reading and Listening answers</li></ul>
<a class="btn btn-primary" href="/pte-mock-test" data-cta="{SL}-mock">Take a free PTE mock test</a>
<p class="au-n">These are PrepEve tests, a little shorter than the real one. Your official score comes only from Pearson.</p></div>
<figure><img src="/assets/img/mock/pte-mock-test.webp" alt="PrepEve PTE mock test on a phone: a Describe Image task with a line graph" width="750" height="1180" loading="lazy" decoding="async"></figure>
</section>

<section class="qu" aria-label="Google review"><blockquote>“They truly make it quite easy to understand the gist that you need to know to achieve your desired scores.”</blockquote><p>Shvi Pruthi · <a href="/#google-reviews">Google reviews</a></p>
<p class="au-q">Rated 4.7★ from 300+ Google reviews. Many reviewers took IELTS with the same three trainers.</p></section>

<section class="fq" aria-labelledby="faq">
<h2 id="faq">Frequently asked questions</h2>
<div class="faq">{faq}</div>
</section>

<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">Not sure which PTE test to book?</h2>
<p>Send us your visa or course and the score you need. A trainer checks your level in a free class and plans what to work on.</p>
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
  {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": "https://www.prepeve.com" + u} for i, (n, u) in enumerate([("Home", "/"), ("PTE", "/pte"), ("PTE coaching", "/pte-coaching"), ("PTE coaching in the UK", "/" + SL)], 1)]},
  {"@type": "Service", "name": "Online PTE coaching in the UK", "serviceType": "Online PTE Academic coaching", "description": "Live one-to-one online PTE Academic classes for people in the UK, at class times they choose, with a free first class.", "url": URL, "provider": {"@id": org["@id"]}, "areaServed": {"@type": "Country", "name": "United Kingdom"}},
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
o, n = re.subn(r'(<div class="mcta mcta-wa".*?<a href=")[^"]*(".*?data-cta=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + WA("Hi PrepEve! I'm in the UK and looking for online PTE coaching. Please share the details.") + m.group(2) + SL + '-sticky-wa' + m.group(3) + 'WhatsApp for PTE coaching<small>Live 1-on-1 classes, UK time</small>' + m.group(4), o, count=1, flags=re.S); assert n == 1
o = o.replace('%28from%3A%20IELTS%20Coaching%20Canada%20page%29', '%28from%3A%20PTE%20Coaching%20UK%20page%29')
rest = re.sub(r'<footer.*?</footer>|<header.*?</header>|<nav class="mnav".*?</nav>', '', o, flags=re.S); assert 'ielts-coaching-canada' not in rest and 'clean-top' in s
ids = re.findall(r'\bid="([^"]+)"', o); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
ctas = re.findall(r'data-cta="([^"]+)"', body); assert all(c.startswith(SL) for c in ctas) and len(ctas) == len(set(ctas)), ctas
for u in set(re.findall(r'href="(/[a-z0-9/-]*)["#?]', body)): assert u == '/' or os.path.exists(os.path.join(R, u[1:], 'index.html')), u
for u in set(re.findall(r'(?:src|srcset)="(/assets/[^" ]+)', body)): assert os.path.exists(os.path.join(R, u[1:])), u
os.makedirs(os.path.join(R, SL), exist_ok=True); wr(f'{SL}/index.html', o)

# ---------- sitemap, llms.txt ----------
a = rd('sitemap.xml')
if f'{URL}<' not in a:
    a, n = re.subn(r'([ \t]*<url><loc>https://www\.prepeve\.com/pte-coaching</loc>.*?</url>\n)', lambda m: m.group(1) + f'  <url><loc>{URL}</loc><lastmod>{ISO}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n', a, count=1); assert n == 1; wr('sitemap.xml', a)
a = rd('llms.txt')
if f'({URL})' not in a:
    a, n = re.subn(r'(- \[PTE Coaching Online[^\n]*\n)', lambda m: m.group(1) + f'- [PTE Coaching in the UK: Online 1-on-1 Classes]({URL}): live one-to-one PTE Academic classes in UK time, which PTE test each UK visa accepts (checked {DAY}), 22-session and 10-session plans, first class free\n', a, count=1); assert n == 1; wr('llms.txt', a)
print('built', SL, '| title', len(T), '| description', len(D), '| questions', len(FAQ), '| words in main', len(strip(re.sub(r'<svg.*?</svg>', '', body, flags=re.S)).split()))

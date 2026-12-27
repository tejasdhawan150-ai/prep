#!/usr/bin/env python3
"""Turns the live /ielts-coaching-fees-india into the new clean page.  Usage: python3 -I page.py <site>
Texts that carry the exam fee are lifted from the live page as they are, so the 1 January edit is never lost.
Running it on its own output stops with "already done"."""
import html, importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = next(p for p in (os.path.join(HERE, '..', 'shared.py'), os.path.join(HERE, 'shared.py')) if os.path.exists(p))
spec = importlib.util.spec_from_file_location('shared', KIT)
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)

F = os.path.join(sys.argv[1], 'ielts-coaching-fees-india', 'index.html')
S = 'ielts-coaching-fees-india'
s = open(F, encoding='utf-8').read()
if 'id="cv-css"' in s:
    print('already done')
    sys.exit(0)


def one(pattern, text=s, group=0):
    """Exactly one match, or stop: the live page has changed and needs a look."""
    m = list(re.finditer(pattern, text, re.S))
    if len(m) != 1:
        sys.exit(f'stopped: {len(m)} matches for {pattern[:70]}')
    return m[0].group(group)


def swap(text, old, new):
    if old not in text:
        sys.exit(f'stopped: not found: {old[:70]}')
    return text.replace(old, new)


def wa(msg, cta, label, cls):
    return f'<a class="btn {cls}" href="{k.WA(msg)}" target="_blank" rel="noopener" data-cta="{S}-{cta}">{k.SVG}{label}</a>'


# ---------------------------------------------------------------- pieces kept from the live page
def part(i):          # everything under one <h2 id="..."> up to the next heading or section
    return one(rf'<h2 id="{i}">.*?</h2>\s*(.*?)\s*(?=<h2|<h3 id|<section)', group=1)


def plain(t):         # simple words, one spelling of one-to-one
    for a, b in (('1-on-1 speaking:</strong>', 'One-to-one speaking:</strong>'),
                 ('Writing evaluations:</strong>', 'Essay marking:</strong>'),
                 ('Extra writing evaluations:</strong>', 'Extra essay marking:</strong>')):
        t = t.replace(a, b)
    return t.replace('1-on-1', 'one-to-one')


crumbs = one(r'<p class="crumbs">.*?</p>')
h1 = one(r'<h1>.*?</h1>')
img = one(r'<p class="city-banner"><img (.*?)></p>', group=1)
form = one(r'<aside class="lead-box".*?</aside>')
exam_fact = one(r'<dt>Exam fee</dt><dd>(.*?)</dd>', group=1)
related = one(r'<section class="related".*?</section>')

form = re.sub(r'<h3>.*?</h3>', '<h3>Try a free class before you pay</h3>', form, count=1)
form = re.sub(r'<p class="lb-sub">.*?</p>', '<p class="lb-sub">A trainer checks your level and tells you which course fits. After you tap the button, WhatsApp opens with your message ready. Tap Send.</p>', form, count=1)

# ---------------------------------------------------------------- top
# the first paragraph: A trainer first, B a small fee list, C free class first (PARA picks one)
PARA = os.environ.get('PARA', 'C')
TOP = {
 'A': f'<p class="city-ans"><b class="fa">Get your own IELTS trainer.</b> Your trainer teaches only you, marks every essay and shows why you lose marks. Message us for the fee. Prefer to study alone? The recorded course is {k.PX}.</p>',
 'B': f'<ul class="city-ans fl"><li><span><b>Live one-to-one classes</b>About 22 hours with your own trainer</span><strong>Fee on WhatsApp</strong></li><li><span><b>Recorded course</b>30 lectures, learn on your own</span><strong>{k.PX}</strong></li></ul>',
 'C': f'<p class="city-ans"><b class="fa">Try a free class first. Pay only if you want to join.</b> Live one-to-one classes: we send the fee on WhatsApp, usually in 5 to 15 minutes. Recorded course: {k.PX}, one time.</p>',
}[PARA]
top = f'''<div class="ct-l">
{crumbs}
<div class="tp-h">
{h1}
<p class="city-banner"><img {img.replace(' decoding="async"', ' fetchpriority="high" decoding="async"')}></p>
</div>
{TOP}
{k.gpt('Asked ChatGPT about IELTS fees? Ask us for the exact fee.')}<div class="tp-c">{wa('What is the fee for Live Coaching? Please send it here.', 'top-wa', 'Send me the Live Coaching fee', 'c-wa')}<a class="btn c-sp" href="#enquiry" data-cta="{S}-top-book">Book my free class</a></div>
{k.proof([f'<a href="{k.REVIEWS}" target="_blank" rel="noopener"><b>4.7★</b> on Google, 300+ reviews</a>', '<b>15,000+</b> IELTS students'])}<p class="answer">IELTS coaching fees in India depend mainly on three things: live or recorded classes, how much feedback a trainer gives you, and how many <span class="nw">one-to-one</span> hours you get. Recorded courses cost the least. <span class="nw">One-to-one</span> <span class="nw">(1-on-1)</span> coaching costs the most, because the trainer works only with you.</p>
<p class="answer ex"><b>The IELTS exam fee is separate</b> and paid to the test centre (IDP): ₹20,900 from <span class="nw">1 January 2027</span>.</p>
</div>
'''

chips = '<div class="cv-row">' + k.chips(S, 'Tell us one thing. We send the right course and its fee.', [
    ('I am stuck at 6.5', 'I am stuck at 6.5. Which course fits me, and what is the fee?'),
    ('My exam is soon', 'My exam is soon. What is the Exam Booster fee? My test date is:'),
    ('I need 7 in each', 'I need 7 in each module. Which course fits me, and what is the fee?'),
    ('I am new to IELTS', 'I am new to IELTS. Which course fits me, and what is the fee?')]).strip() + '</div>\n'


# ---------------------------------------------------------------- the three course boxes
def box(name, line, big, small, items, fee, fee_line, button):
    li = ''.join(f'<li>{x}</li>' for x in items)
    return f'<article><h3>{name}</h3><p>{line}</p><div class="cb-n"><b>{big}</b><span>{small}</span></div><ul>{li}</ul><div class="cb-f"><b>{fee}</b><span>{fee_line}</span></div>{button}</article>\n'


boxes = f'''<section class="co" aria-labelledby="fees">
<h2 id="fees">What does each fee buy?</h2>
<p class="co-f">The Self-Paced fee is on this page. We send the Live Coaching and Exam Booster fees on WhatsApp, usually in 5 to 15 minutes.</p>
<div class="cb">
''' + box('Live Coaching', 'One-to-one with a trainer, for 30 days', '22 hours', 'of live one-to-one classes',
          ['Pick any class time', 'Watch every class again', 'Unlimited essays marked', '5 full mocks, speaking mocks', '<b>Self-Paced course included</b>'],
          'Fee on WhatsApp', 'usually in 5 to 15 minutes',
          wa('What is the fee for Live Coaching? Please share the class times too.', 'join-live', 'Ask the Live Coaching fee', 'c-wa')) \
  + box('Exam Booster', 'Quick revision before your exam', '10 hours', 'of one-to-one revision classes',
        ['All 4 IELTS modules revised', 'Your weak areas first', 'Pick any class time', '2 full mock tests, marked', 'Speaking mock with feedback'],
        'Fee on WhatsApp', 'usually in 5 to 15 minutes',
        wa('What is the fee for Exam Booster? My test date is:', 'join-booster', 'Ask the Exam Booster fee', 'c-wa')) \
  + box('Self-Paced', 'Recorded, learn on your own', '30 lectures', 'recorded, for 30 days',
        ['All 4 IELTS modules', '2 full mock tests', 'Study notes', 'WhatsApp for questions', 'No live classes'],
        f'Fee {k.PX}', 'one time, no extra fee for the mocks',
        wa('I want to join the Self-Paced IELTS course at Rs. 4,999.', 'join-selfpaced', 'Start Self-Paced', 'c-sp')) + '''</div>
</section>
'''

compare = '''<section class="cmpr" aria-labelledby="compare">
<h2 id="compare">How to compare us with other courses</h2>
<p>Divide the fee by the live hours. Then ask every institute these three questions.</p>
<dl class="qa3">
<div><dt>How many live hours do I get?</dt><dd><b>About 22</b> in Live Coaching. <b>10</b> in Exam Booster.</dd></div>
<div><dt>How many students are in the class?</dt><dd><b>One.</b> Every live class is one-to-one.</dd></div>
<div><dt>How many essays will a trainer mark?</dt><dd><b>Unlimited</b> in Live Coaching, with no charge per essay.</dd></div>
</dl>
</section>
'''

promises = '<section class="prm" aria-labelledby="safe">\n<h2 id="safe">What if I pay and do not like it?</h2>\n' + k.safe([
    ('Your first class is free', 'A trainer checks your level. You keep the study plan even if you never join.'),
    ('Full refund', 'Within 3 days of payment, if you attended no more than one live class or watched no more than one recorded lecture. <a href="/refund"><span class="nw">Refund policy</span></a>'),
    ('We reply on WhatsApp', 'Usually in 5 to 15 minutes.')]) + '</section>\n'

# ---------------------------------------------------------------- proof
reviews = f'''<section class="gr" aria-labelledby="gr-h">
<h2 id="gr-h">What PrepEve students say on Google</h2>
<div class="qu"><blockquote>“…for speaking and writing, human feedback and <span class="nw">real-time</span> guidance are irreplaceable, and I understood the reason behind that while preparing with Prepeve.”</blockquote><p>Meera Bhatia, IELTS student · <a href="{k.REVIEWS}" target="_blank" rel="noopener">Google reviews</a></p></div>
<h3 class="rs-h">Results of three students</h3>
<ul class="rs"><li><b>6.5 to 8.5</b><span>Taranjeet, 30 days, Canada PR</span></li><li><b>6.0 to 8.0</b><span>Pratishtha, now at UCL, UK</span></li><li><b>6.5 to 7.5</b><span>Deepanshu</span></li></ul>
<p class="rs-n">Every student starts from a different place, so we never promise a band. <a href="/#scorecards">See the scorecards</a></p>
</section>
'''


def face(n, alt, line):
    return f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{n}-240.webp" type="image/webp"><img src="/assets/img/{n}-240.jpg" alt="{alt}" width="64" height="64" loading="lazy"></picture><div><b>{n.title()}</b><p>{line}</p></div></div>\n'


trainers = '''<section class="trs" aria-labelledby="trs-h">
<h2 id="trs-h">Who will teach you?</h2>
<div class="trs-list">
''' + face('sanjita', 'Sanjita, founder and trainer at PrepEve', 'Founder and trainer. Regulated Canadian Immigration Consultant.') \
    + face('jennifer', 'Jennifer, IELTS trainer at PrepEve', '14 years of experience. Marks essays and runs speaking mocks.') \
    + face('ashna', 'Ashna, IELTS trainer at PrepEve', '10 years of experience. Reading and Speaking specialist.') + '''</div>
<p class="tr-n">A named trainer marks your essays and hears your speaking. <a href="/our-trainers">Meet our trainers</a></p>
</section>
'''

end = f'''<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">Ask for the exact fee</h2>
<p>One message is enough. You do not need to fill a form or book a class first.</p>
<div class="btn-row">{wa('Please send me the fees for Live Coaching and Exam Booster.', 'end-wa', 'Send me the fee on WhatsApp', 'c-wa')}</div>
</section>
'''


# ---------------------------------------------------------------- folded guide
def table(caption, head, rows):     # a real table on computers, a list on phones (labels come from data-l)
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    tr = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td data-l="{h}">{c}</td>' for h, c in zip(head[1:], r[1:])) + '</tr>\n' for r in rows)
    return f'<table class="tl"><caption class="sr-only">{caption}</caption><thead><tr>{th}</tr></thead><tbody>\n{tr}</tbody></table>'


levels = '<p>At every level, you should know exactly what you get before you pay. Here is a fair expectation for each type.</p>\n' + table(
    'What each level of IELTS coaching should include', ['Level', 'Should include', 'Usually not included'], [
        ['Free (official material, demo classes)', 'Practice tests, sample answers, one-off live sessions', 'Personal feedback on your writing or speaking'],
        ['Low (recorded or app courses)', 'Lessons for all 4 modules, a few mock tests, notes, a way to ask questions', 'Trainer-marked writing, live speaking practice'],
        ['Mid (live group coaching)', 'Regular live classes, trainer-marked writing, speaking practice, several full mock tests, help with doubts', 'Daily one-to-one time'],
        ['High (one-to-one coaching)', 'Classes just for you, a custom plan, fast feedback, plus everything in live group coaching', 'Nothing from the lists above']]) \
    + "\n<p>Levels are relative, not quotes. Check each provider's current price and what it includes on its own page.</p>"

example = "<p>This example uses PrepEve's own courses, so you can see the method. Ask any institute, including us, for its current fee and use the same steps.</p>\n" + table(
    "PrepEve's courses as a worked value example", ['Course', 'Fee', 'What the trainer time looks like'], [
        ['Self-Paced', f'{k.PX} (30 days)', '30 recorded lectures, 2 full mock tests, notes, questions on WhatsApp. No live classes.'],
        ['Live Coaching', 'On WhatsApp (30 days)', '15 live one-to-one classes of 1.5 hours, about 22 hours. Unlimited essays marked, one-to-one speaking mocks, 5 full mock tests.'],
        ['Exam Booster', 'On WhatsApp', '10 live one-to-one hours. All 4 modules, your weak areas first, 2 full mock tests marked, a speaking mock with feedback.']]) + '''
<p>For example, Live Coaching runs about every other day for 30 days. That is about 15 classes, or roughly 22 hours of live teaching, before counting the marked essays and speaking mocks. Divide the fee by those hours. For Exam Booster, divide the fee by 10. Do the same sum for any course you are considering.</p>'''

plans = '''<p>Our courses cover IELTS Academic and General Training. Classes are live online, so there is no travel cost, and every live class is one-to-one, at times set around your day. We put your fee into trainer time, not extra PDFs.</p>
''' + table('What each PrepEve IELTS course includes', ['', 'Self-Paced', 'Live Coaching', 'Exam Booster'], [
    ['Fee', k.PX, 'On WhatsApp', 'On WhatsApp'],
    ['Length', '30 days', '30 days', '10 hours, before your exam'],
    ['Teaching', '30 recorded lectures, all 4 modules', '15 live one-to-one classes of 1.5 hours', '10 hours of live one-to-one revision, all 4 modules'],
    ['Writing', 'No trainer marking', 'Unlimited essays marked by a trainer', 'Marked in your 2 mock tests'],
    ['Speaking', 'No', 'One-to-one speaking mocks', 'A speaking mock with feedback'],
    ['Full mock tests', '2', '5', '2, marked'],
    ['Study plan', 'Fixed course', 'Built from your assessment', 'Your weak areas first'],
    ['Questions', 'On WhatsApp', 'On WhatsApp', 'Ask us']]) + '''
<p>There are no per-essay charges and no paid add-ons for mocks. You can get a full refund within 3 days of payment if you have attended no more than one class: see the <a href="/refund">refund policy</a>. The IELTS exam fee (₹20,900 from 1 January 2027) is paid separately to IDP: see <a href="/how-to-book-ielts-exam">IELTS exam fee and booking</a>.</p>
<p>15,000+ students trained and 4.7★ on Google from 300+ reviews. Taranjeet went from 6.5 to 8.5 in 30 days for Canada PR. Pratishtha went from 6.0 to 8.0 and got into UCL in the UK. Deepanshu went from 6.5 to 7.5.</p>'''

facts = f'''<dl class="kf">
<dt>What sets the price</dt><dd>Live or recorded teaching, trainer feedback, and one-to-one trainer time.</dd>
<dt>Exam fee</dt><dd>{exam_fact}</dd>
<dt>PrepEve courses</dt><dd>Self-Paced {k.PX}, one time. Live Coaching and Exam Booster: fee on WhatsApp, usually in 5 to 15 minutes.</dd>
<dt>Hidden costs</dt><dd>A retake exam fee, extra mock tests, paid material, and extra essay marking.</dd>
<dt>How to compare</dt><dd>Price per hour of live trainer time, and price per trainer-marked essay.</dd>
</dl>'''


def fold(i, title, body):
    return f'<details class="fd"><summary><h2 id="{i}">{title}</h2></summary><div class="fd-b">{body}</div></details>\n'


guide = '<section class="lc" aria-labelledby="lc-h">\n<h2 id="lc-h">How to compare IELTS fees</h2>\n' + ''.join([
    fold('facts', 'Key facts', facts),
    fold('drivers', 'What decides the price of IELTS coaching?', plain(part('drivers'))),
    fold('levels', 'What should be included at each price level?', levels),
    fold('duration', 'How long is an IELTS course?', part('duration')),
    fold('hidden', 'What hidden costs should you plan for?', plain(part('hidden'))),
    fold('exam-fee', 'Is the IELTS exam fee included in coaching fees?', part('exam-fee')),
    fold('value', 'How do you compare value between IELTS courses?', part('value')),
    fold('example', "A worked example with PrepEve's courses", example),
    fold('cheap', 'Is the cheapest IELTS course the right choice?', part('cheap')),
    fold('why-prepeve', "What PrepEve's IELTS courses include", plans)]) + '</section>\n'

# ---------------------------------------------------------------- FAQ: one list feeds the page and the data
P = '₹4,999'
FAQ = [
    ('How much does IELTS coaching cost in India?', f'It depends mainly on live or recorded teaching, how much feedback you get and one-to-one time. Recorded courses cost the least, live group classes cost more, and one-to-one coaching costs the most. The recorded PrepEve Self-Paced course is {P}, one time. For Live Coaching (one-to-one, with unlimited essays marked) and Exam Booster (10 hours of one-to-one revision before your exam), we send the current fee on WhatsApp, usually in 5 to 15 minutes.'),
    ('How much does one-to-one IELTS coaching cost?', f'One-to-one coaching usually costs the most per course, because a trainer works only with you, but it gives the most correction per hour. At PrepEve, every live class is one-to-one. We tell you the Live Coaching and Exam Booster fees on WhatsApp, usually in 5 to 15 minutes. The recorded Self-Paced course is {P}.'),
    ('Is IELTS coaching charged per month?', 'Many institutes charge per month or per course. PrepEve charges one fee per course: Live Coaching and Self-Paced run for 30 days, and Exam Booster is 10 hours. Compare total live hours, trainer-marked essays and mock tests, not only the monthly figure.'),
    ('Can I get a refund on IELTS coaching fees?', 'At PrepEve you can ask for a full refund within 3 days of paying, as long as you have attended no more than one live class (or watched no more than one recorded lecture). After that, fees are not refundable. Read the <a href="/refund">refund policy</a>.'),
    ('How long is an IELTS course?', None),
    ('Is the IELTS exam fee included in the coaching fee?', None),
    ('How do I compare two IELTS courses on value?', 'Work out the price per live trainer hour and the price per trainer-marked essay. Then check who corrects your work and what is included in writing. PrepEve Live Coaching gives about 22 hours of live teaching in 30 days, with unlimited trainer-marked essays included. Exam Booster gives 10 hours of one-to-one revision before your exam.'),
    ('Are expensive IELTS courses always better?', None),
    ('What hidden costs come with IELTS preparation?', 'A retake exam fee if you miss your band, extra mock tests, extra essay marking, paid material and extension fees.'),
]
ld_raw = one(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', group=1)
ld = json.loads(ld_raw)
faqpage = next(g for g in ld['@graph'] if g['@type'] == 'FAQPage')
live = {q['name']: q['acceptedAnswer']['text'] for q in faqpage['mainEntity']}
if list(live) != [q for q, _ in FAQ]:
    sys.exit('stopped: the questions on the live page have changed')
FAQ = [(q, a or live[q]) for q, a in FAQ]                                        # None = the live answer, word for word
bare = lambda t: html.unescape(re.sub(r'<[^>]+>', '', t))
faqpage['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': bare(a)}} for q, a in FAQ]
next(g for g in ld['@graph'] if g['@type'] == 'Article')['dateModified'] = '2026-12-27'
row = lambda q, a: f'<details><summary>{q}</summary><div><p>{a.replace(P, k.PX)}</p></div></details>\n'
faq = '<section class="fq" aria-labelledby="faq">\n<h2 id="faq">Frequently asked questions</h2>\n<div class="faq all">\n' + ''.join(row(*x) for x in FAQ[:5]) \
    + f'<details class="fq-m"><summary class="fq-s">{len(FAQ) - 5} more questions</summary><div class="faq">\n' + ''.join(row(*x) for x in FAQ[5:]) + '</div></details>\n</div>\n</section>\n'

meta = '<p class="meta-line">Last updated: 27 December 2026 · Written by the <a href="/about">PrepEve team</a></p>\n'
OPEN = '''<script>
/* Links to a folded part open it */
(function(){function o(h){var e=h.length>1&&document.getElementById(h.slice(1)),d=e&&e.closest('details');for(;d;d=d.parentElement.closest('details'))d.open=true}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a)o(a.hash)});addEventListener('hashchange',function(){o(location.hash)});o(location.hash)})();
</script>
'''

CSS = r'''<style id="cln">
/* clean page, same look as /online-ielts-coaching-india */
.art{padding:16px 0 56px;background:linear-gradient(180deg,var(--bg-3),#fff 320px)}
.art-body{font-size:1.03rem;line-height:1.6;color:var(--ink-2)}
.art-body p,.art-body ul,.art-body ol{margin:0 0 1.1em}.art-body ul,.art-body ol{padding-left:20px}.art-body li{margin-bottom:.45em}
.art-body>section{margin:64px 0 0}
.art-body section h2{font-size:1.5rem;line-height:1.2;letter-spacing:-.02em;margin:0 0 18px;color:var(--ink)}
.art h2,#enquiry{scroll-margin-top:calc(var(--nav-h) + 16px)}
.art-body .crumbs{margin:0;font-size:.875rem;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.crumbs a{color:var(--blue)}
.tp-h{display:grid;grid-template-columns:minmax(0,1fr) 34%;column-gap:14px;align-items:center;margin-top:10px}
.tp-h h1{margin:0;font-size:clamp(1.5rem,7vw,1.95rem);line-height:1.14;letter-spacing:-.025em;overflow-wrap:break-word}
.tp-h .city-banner{position:relative;margin:0 -20px 0 0;min-height:160px;overflow:hidden;border-radius:80px 0 0 80px;background:var(--blue-lt)}
.tp-h .city-banner img{position:absolute;inset:0;width:100%;height:118%;max-width:none;object-fit:cover;object-position:96% 0}
.art-body .city-ans{margin:20px 0;font-size:1.08rem;line-height:1.55}
.city-ans .fa{display:block;margin:0 0 6px;font:800 1.3rem/1.35 var(--f-head);letter-spacing:-.015em;color:var(--ink)}.fa .px,.cb-f .px{color:var(--blue)}.cb-f b .px{display:inline;margin:0;font:inherit}
.tp-c{display:grid;gap:12px}
.tp-c .btn{width:100%;min-height:54px;padding:0 12px;font-size:1.06rem;border-radius:12px;box-shadow:none}
.c-wa{background:#128C4A;color:#fff!important;text-decoration:none!important}.c-wa:hover{background:#0E733C}.c-wa svg,.c-sp svg{flex:0 0 20px}
.art-body .c-sp{background:#fff;color:var(--blue)!important;border:1.5px solid var(--blue);text-decoration:none!important}.art-body .c-sp:hover{background:var(--blue-lt)}
.art-body .answer{margin:26px 0 0;font-size:1.03rem;line-height:1.65;color:var(--ink)}.art-body .answer.ex{margin-top:12px}.rs-h{margin:32px 0 12px;font-size:1.15rem}.art-body .fl{list-style:none;margin:20px 0 18px;padding:0;border-top:1px solid var(--line)}.art-body .fl li{display:flex;justify-content:space-between;align-items:center;gap:14px;margin:0;padding:13px 0;border-bottom:1px solid var(--line);font-size:1rem;line-height:1.4;color:var(--ink-2)}.fl b{display:block;color:var(--ink);font-size:1.08rem}.fl strong{flex:none;color:var(--blue);font:700 1.05rem/1.3 var(--f-head)}.nw{white-space:nowrap}
/* form: white, two fields, one button, one quiet way out */
.art-body .lead-box{margin:64px 0 0;border:1px solid var(--line-2);border-radius:18px;box-shadow:none;background:#fff}
.art-body .lead-box .lb-head{background:none;padding:22px 20px 0;color:var(--ink)}
.art-body .lead-box .lb-eye,.art-body .lead-box .lb-or,.art-body .lead-box .lb-wa{display:none!important}
.art-body .lead-box .lb-head h3{color:var(--ink);font-size:1.3rem;line-height:1.25;margin:0 0 6px}
.art-body .lead-box .lb-sub{color:var(--ink-2);font-size:1rem;line-height:1.5}
.art-body .lead-box .lb-form{padding:18px 20px 20px;gap:12px}
.art-body .lead-box .lb-btn{box-shadow:none;min-height:54px}
.art-body .lead-box .lb-trust{text-align:center;font-weight:400;color:var(--muted)}.art-body .lead-box .lb-trust b{font-weight:500;color:var(--muted)}
.art-body .lead-box .lb-alt{display:block;text-align:center;font-size:1rem}
/* course boxes: name, hours, what you get, fee, button. The fee and the button line up in all three */
.art-body .co-f{margin:0 0 20px;font-size:1.05rem}.co-f b{color:var(--ink)}
.cb{display:grid;gap:14px}
.cb article{display:flex;flex-direction:column;border:1px solid var(--line-2);border-radius:16px;padding:20px;background:#fff}
.art-body .cb h3{margin:0;font:800 1.22rem/1.25 var(--f-head);color:var(--ink);letter-spacing:-.01em}
.art-body .cb p{margin:3px 0 14px;font-size:.96rem;color:var(--muted)}
.cb-n{margin:0 0 16px;padding:0 0 14px;border-bottom:1px solid var(--line)}
.cb-n b{display:block;font:800 1.75rem/1.1 var(--f-head);color:var(--blue);letter-spacing:-.02em}.cb-n span{display:block;margin-top:4px;font-size:.98rem;line-height:1.35}
.art-body .cb ul{list-style:none;margin:0 0 16px;padding:0;display:grid;gap:9px}
.art-body .cb li{margin:0;padding:0 0 0 26px;position:relative;line-height:1.45}.cb li b{font-weight:600;color:#0B5F31}
.art-body .cb li::before{content:"";position:absolute;left:3px;top:.36em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
.art-body .cb li.no{color:var(--muted)}.art-body .cb li.no::before{left:3px;top:.68em;width:11px;height:0;border-width:0 0 2.4px;border-color:var(--faint);transform:none}
.cb-f{margin:auto 0 16px;padding:14px 0 0;border-top:1px solid var(--line)}
.cb-f b{display:block;font:800 1.22rem/1.3 var(--f-head);color:var(--ink);letter-spacing:-.01em}.cb-f>span{display:block;margin-top:2px;font-size:.98rem;line-height:1.35}
.art-body .cb .btn{width:100%;min-height:50px;padding:0 14px;font-size:1rem;border-radius:12px;box-shadow:none}
/* three questions to ask everyone */
.qa3{margin:0}.qa3 div{padding:14px 0;border-top:1px solid var(--line)}.qa3 div:last-child{border-bottom:1px solid var(--line)}
.qa3 dt{font:700 1.06rem/1.35 var(--f-head);color:var(--ink);margin:0 0 3px}.qa3 dd{margin:0;line-height:1.55}.qa3 dd b{color:#0B5F31}
/* one review, three results, three faces */
.qu blockquote{margin:0 0 10px;max-width:27em;font:600 1.25rem/1.45 var(--f-head);color:var(--ink);letter-spacing:-.01em}
.art-body .qu p{margin:0;font-size:.95rem;color:var(--muted)}
.art-body .rs{list-style:none;margin:28px 0 0;padding:0}.art-body .rs li{display:grid;grid-template-columns:6.2rem 1fr;align-items:baseline;gap:12px;margin:0;padding:12px 0;border-top:1px solid var(--line);line-height:1.4}.art-body .rs li:last-child{border-bottom:1px solid var(--line)}
.rs b{font:800 1.12rem/1.3 var(--f-head);color:var(--ink);white-space:nowrap}
.art-body .rs-n{margin:14px 0 0;max-width:none;font-size:.98rem}
.trs-list{display:grid;gap:18px}.trs-card{display:flex;gap:14px;align-items:center}
.trs-av{flex:0 0 64px;width:64px;height:64px;border-radius:50%;overflow:hidden;background:var(--blue-lt)}.trs-av img{display:block;width:100%;height:100%;object-fit:cover}
.trs-card b{display:block;font:700 1.08rem/1.3 var(--f-head);color:var(--ink)}.art-body .trs-card p{margin:1px 0 0;font-size:.98rem;line-height:1.4}
.art-body .tr-n{margin:20px 0 0}
/* last ask */
.endcta{text-align:center}.art-body .endcta p{margin:0 auto 20px;max-width:38em}
.endcta .btn-row{justify-content:center}.endcta .btn{width:100%;min-height:54px;border-radius:12px;box-shadow:none}
/* folded guide */
.fd{border-top:1px solid var(--line)}.fd:last-of-type{border-bottom:1px solid var(--line)}
.fd summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;column-gap:12px;min-height:60px;padding:10px 0}
.fd summary::-webkit-details-marker{display:none}
.fd summary::after{content:"+";content:"+" / "";font:400 1.5rem/1 var(--f-body);color:var(--muted)}.fd[open] summary::after{content:"−";content:"−" / ""}
.art-body .fd summary h2{font:600 1.05rem/1.35 var(--f-head);letter-spacing:0;margin:0}
.fd-b{padding:0 0 18px}.fd-b>:last-child{margin-bottom:0!important}
.kf{margin:0}.kf dt{font-weight:700;color:var(--ink)}.kf dd{margin:0 0 12px}
.tl{width:100%;border-collapse:collapse;margin:0 0 1.1em;font-size:1rem;line-height:1.5;text-align:left}
.tl th,.tl td{padding:12px 16px 12px 0;border-bottom:1px solid var(--line);vertical-align:top}.tl th{font-weight:700;color:var(--ink)}
@media(max-width:759px){.tl,.tl tbody,.tl tr,.tl th,.tl td{display:block;padding:0;border:0}.tl thead{display:none}.tl tr{padding:12px 0;border-top:1px solid var(--line)}.tl tr:last-child{border-bottom:1px solid var(--line)}.tl tbody th{font:700 1.04rem/1.35 var(--f-head);margin:0 0 4px}.tl td{margin:2px 0 0}.tl td::before{content:attr(data-l) ": ";font-weight:600;color:var(--ink)}}
/* questions */
.fq .faq{display:block;margin:0;max-width:none;border-top:1px solid var(--line)}
.fq .faq details{border:0;border-bottom:1px solid var(--line);border-radius:0;box-shadow:none;background:none}
.fq .faq summary{display:flex;align-items:center;padding:14px 34px 14px 0;font-size:1.05rem;font-weight:600;line-height:1.35;min-height:60px}.fq .faq summary::after{right:6px;color:var(--muted)}
.fq .faq details>div{padding:0 0 16px;color:var(--ink-2)}.fq .faq details>div p{margin:0}
.fq .fq-m>summary{color:var(--blue)}.fq .fq-m>.faq{border:0}.fq .fq-m .faq details:last-child{border:0}
.art-body .related{margin-top:56px}.art-body .related h2{font-size:1rem;letter-spacing:0;margin:0 0 6px}.related .grid{display:block}
.art-body .related .card{display:inline-block;padding:0;margin:0 18px 4px 0;min-height:0;border:0;box-shadow:none;background:none;transform:none}.art-body .related .card p{display:none}
.art-body .related .card h3{margin:0;font:500 .97rem/2 var(--f-body);letter-spacing:0;color:var(--blue)}
.mcta-wa .btn-wa{flex-direction:row;padding:6px 18px}
.art-body .meta-line{margin:22px 0 0;font-size:.95rem;color:var(--muted)}
@media(min-width:480px) and (max-width:999px){.tp-h{grid-template-columns:minmax(0,1fr) 150px}}
@media(min-width:641px){.endcta .btn{width:auto;min-width:300px}.tp-c{grid-template-columns:1fr 1fr;max-width:600px}}
@media(min-width:760px){.art-body .rs{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}.art-body .rs li,.art-body .rs li:last-child{display:block;border:0;border-top:1px solid var(--line);padding:16px 0 0}.rs b{display:block;font-size:1.5rem;margin:0 0 3px}.trs-list{grid-template-columns:repeat(3,1fr);gap:28px}.trs-card{align-items:flex-start}
.qa3{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}.qa3 div,.qa3 div:last-child{border:0;border-top:1px solid var(--line);padding:16px 0 0}}
@media(max-width:999px){.lead-box{max-width:640px}}
@media(min-width:1000px){
.art{padding:36px 0 88px}.art .wrap{max-width:1080px}
.art-body{display:grid;grid-template-columns:minmax(0,1fr) 410px;column-gap:72px;align-items:start}.art-body>*{grid-column:1/-1}
.art-body>.ct-l{grid-column:1;grid-row:1}.art-body>.lead-box{grid-column:2;grid-row:1;margin:34px 0 0}
.art-body>section{margin-top:96px}.art-body section h2{font-size:1.95rem;margin-bottom:24px}
.tp-h{grid-template-columns:minmax(0,1fr) 180px;column-gap:26px;margin-top:16px}.tp-h h1{font-size:clamp(2.05rem,3.3vw,2.45rem);line-height:1.1}
.tp-h .city-banner{margin:0;min-height:200px;border-radius:100px 18px 18px 100px}
.art-body .city-ans{font-size:1.12rem;margin:24px 0}.city-ans .fa{font-size:1.34rem}
.tp-c{max-width:none}.tp-c .btn{font-size:1.02rem}
.cv-row{margin-top:28px}
.art-body .co-f{max-width:44em;margin-bottom:28px}
.cb{grid-template-columns:repeat(3,1fr);gap:24px}.cb article{padding:28px 26px}.art-body .cb li{white-space:nowrap}.art-body .cb ul{gap:11px}
.qu blockquote{font-size:1.55rem}
.lc,.fq{max-width:820px}
}
</style>'''

# ---------------------------------------------------------------- put the page together
article = '\n' + top + chips + boxes + compare + promises + form + '\n' + reviews + trainers + end + guide + faq + related + '\n' + meta
article = swap(article, '<li>No live classes</li>', '<li class="no">No live classes</li>')
n = s.replace(one(r'<style>\s*\.art\{.*?</style>'), CSS, 1)
n = n.replace(ld_raw, json.dumps(ld, ensure_ascii=False, indent=1), 1)
a0, a1 = n.index('<article class="art-body">') + len('<article class="art-body">'), n.index('</article>')
n = n[:a0] + article + n[a1:]
n = swap(n, '</main>', OPEN + '</main>')
old = one(r'<div class="mcta mcta-wa".*?</div></div>', n)
n = n.replace(old, k.sticky(old, S, 'Want the exact fee?', 'Get the fee on WhatsApp', 'Please send me your IELTS coaching fees and what is included.'), 1)
n = n.replace('</head>', k.HEAD + '</head>', 1)
i = n.rindex('</body>')
n = n[:i] + k.FOOT + n[i:]

# ---------------------------------------------------------------- nothing may get lost
main = n[n.index('<main'):n.index('</main>')]
for what, pat in (('title', r'<title>.*?</title>'), ('meta', r'<meta name="description"[^>]*>'), ('canonical', r'<link rel="canonical"[^>]*>'), ('h1', r'<h1>.*?</h1>')):
    if one(pat) != one(pat, n):
        sys.exit('stopped: changed ' + what)
for sent in re.findall(r'[^.;>]*(?:₹19,000|₹19,250|31 December 2026)[^.;<]*', s[s.index('<main'):s.index('</main>')]):
    if sent not in main:
        sys.exit('stopped: lost an exam fee sentence: ' + sent)
if re.search('mentorship|counsellor', main + json.dumps(ld), re.I):
    sys.exit('stopped: Mentorship is still on the page')
open(F, 'w', encoding='utf-8').write(n)
print('done')

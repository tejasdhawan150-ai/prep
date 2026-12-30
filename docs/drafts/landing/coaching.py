"""python3 -I page.py <site>  ->  improves <site>/online-ielts-coaching-india/index.html (run again: "already done").
Every replacement must match exactly the number of times given here, or the script stops and writes nothing."""
import sys, re, json, html, importlib.util
from pathlib import Path

here = Path(__file__).resolve().parent
kit = next(p for p in (here / 'shared.py', here.parent / 'shared.py') if p.exists())
spec = importlib.util.spec_from_file_location('shared', kit); k = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(k)

SLUG = 'online-ielts-coaching-india'
F = Path(sys.argv[1]) / SLUG / 'index.html'
s = old = F.read_text(encoding='utf-8')
if 'id="cv-css"' in s:
    print('already done'); sys.exit(0)

def sub(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit(f'STOP: expected {n}, found {c}: {a[:90]!r}')
    s = s.replace(a, b)

def between(a, b):
    """text from a up to (not including) b; both must exist once from a on"""
    i = s.index(a); assert s.count(a) == 1, a
    return s[i:s.index(b, i)]

def cut(a, b):
    global s
    t = between(a, b); s = s.replace(t, '', 1); return t

def wa(msg, label, cta, cls='btn c-wa'):
    return f'<a class="{cls}" href="{k.WA(msg)}" target="_blank" rel="noopener" data-cta="{SLUG}-{cta}">{k.SVG}{label}</a>'

BOOK = lambda cta: f'<a class="btn btn-primary" href="#enquiry" data-cta="{SLUG}-{cta}">Book my free class</a>'
FEE = 'Fee on WhatsApp, usually in 5 to 15 minutes'
exam_fee_lines = [x for x in old.split('\n') if '₹19,' in x and '<div class="faq">' not in x]     # a script rewrites these on 1 January: they must stay as they are

# ---------- 1. first screen ----------
sub('<p class="city-ans">Live 1-on-1 classes from anywhere in India. A trainer marks every essay and runs your speaking mocks. <b>Start with a free class.</b></p>',
    '<p class="city-ans">One student, one trainer. Classes at any time, in India or abroad, in your own time zone. Your trainer marks every essay and shows why you lose marks. <b>Your first class is free.</b></p>\n'
    + k.gpt('Asked ChatGPT about IELTS? Now ask a real trainer.').rstrip('\n'))
sub(between('<div class="tp-c">', '\n<p class="answer">'),
    '<div class="tp-c">' + wa('I want one-to-one IELTS coaching. What is the fee, and how do I book the free class?', 'WhatsApp a trainer now', 'top-wa') + BOOK('top-book') + '</div>\n'
    + k.proof([f'<a href="{k.REVIEWS}" target="_blank" rel="noopener" data-cta="{SLUG}-top-reviews"><b>4.7★</b> on Google, 300+ reviews</a>', '<b>15,000+</b> IELTS students']).rstrip('\n'))
sub(f'plus 5 full mock tests. Plans start at {k.PX}, and your first class is free.</p>',
    f'plus 5 full mock tests. If your exam is soon, <a href="#exam-booster" data-cta="{SLUG}-top-booster">Exam Booster</a> is 10 hours of one-to-one revision. The recorded Self-Paced course is {k.PX}. Your first class is free.</p>')

# ---------- 2. form column: new heading, then the four questions ----------
sub("<h3>Find out exactly where you're losing marks</h3><p class=\"lb-sub\">Book a free IELTS assessment class. A trainer checks your level and tells you what to fix first.</p>",
    '<h3>Book your free first class</h3><p class="lb-sub">A trainer checks your level and shows where you lose marks. After you tap the button, WhatsApp opens with your message ready. Tap Send.</p>')
sub('<aside class="lead-box" id="enquiry"', '<div class="ct-r">\n<aside class="lead-box" id="enquiry"')
sub('</form>\n</aside>\n</div>', '</form>\n</aside>\n' + k.chips(SLUG, 'Do not want to fill the form? Tap your question.', [
    ('Tell me the fee', 'What is the fee for Live Coaching?'),
    ('I am stuck at 6.5', 'I am stuck at 6.5. My weak module is: '),
    ('My exam is soon', 'My IELTS exam is soon. Can you help? My test date is: '),
    ('I need 7 in each', 'I need 7 in each module. Can you help?')]) + '</div>\n</div>')

# ---------- 3. trainers, with one review ----------
sub('<span>Founder and trainer · Regulated Canadian Immigration Consultant</span>', '<span>Founder and trainer · Regulated Canadian Immigration Consultant, licence R710792</span>')
sub('<p>Marks your essays, runs <span class="nw">1-on-1</span> speaking mocks and answers every doubt with a supporting explanation, so you walk into the test confident.</p>',
    '<p>Marks your essays, runs your speaking mocks and explains every doubt, so you walk into the test confident.</p>')
sub('<p>Brings extensive teaching and academic leadership experience. Focuses on exam strategies, personalised feedback, and fluency and confidence building to help you reach your target band.</p>',
    '<p>Teaches exam strategies, gives you personalised feedback, and builds your fluency and confidence.</p>')
cut('<section class="qu"', '<section class="lc"')
sub('which band you need for your CRS score.</p>\n</section>',
    'which band you need for your CRS score.</p>\n<div class="qu"><blockquote>“After just one month of classes, I achieved the high band score I was aiming for.”</blockquote>'
    f'<p>Abhishek Pandey · <a href="{k.REVIEWS}" target="_blank" rel="noopener" data-cta="{SLUG}-quote-reviews">Google review</a></p></div>\n</section>')

# ---------- 4. courses, fee line, three promises ----------
sub('<p>1-on-1 with a trainer, for 30 days</p>', '<p>One student, one trainer, 30 days</p>')
sub('<span>of live 1-on-1 classes</span>', '<span>of live one-to-one classes</span>')
sub('of live one-to-one classes</span></div><ul><li>Pick any class time</li>', 'of live one-to-one classes</span></div><ul><li>Any time, in your time zone</li>')
sub('<article><h3>Exam Booster</h3><p>Quick revision before your exam</p>', '<article id="exam-booster"><h3>Exam Booster</h3><p>Exam soon? Revise with a trainer</p>')
sub('<span>of 1-on-1 revision classes</span>', '<span>of one-to-one revision classes</span>')
for cta, label in (('join-live', 'Ask the Live Coaching fee'), ('join-booster', 'Ask the Exam Booster fee')):
    m = re.search(r'</ul>(<a class="btn c-wa" href="[^"]*" target="_blank" rel="noopener" data-cta="' + SLUG + '-' + cta + r'"><svg.*?</svg>)Join on WhatsApp</a>', s)
    sub(m.group(0), f'</ul><p class="cb-f">{FEE}</p>{m.group(1)}{label}</a>')
sub('<p class="cb-q">Not sure?', k.safe([
    ('Your first class is free', 'A trainer checks your level. You keep the study plan even if you never join.'),
    ('Full refund within 3 days', 'If you join and change your mind after no more than one live class. <a href="/refund">Refund&nbsp;rules</a>'),
    ('Reply in 5 to 15 minutes', 'Usually, on WhatsApp.')]) + '<p class="cb-q">Not sure?')

# ---------- 5. results: three names as text, scores readable on every card ----------
sub('<p>Taranjeet went from 6.5 to 8.5, Pratishtha from 6.0 to 8.0 and Deepanshu from 6.5 to 7.5. Every student starts from a different place, so we never promise a band.</p>',
    '<ul class="nm">'
    '<li><b>Taranjeet</b> <strong>6.5 <i>to</i> 8.5</strong> <span>in 30 days, for Canada PR</span></li>'
    '<li><b>Pratishtha</b> <strong>6.0 <i>to</i> 8.0</strong> <span>now at UCL in the UK</span></li>'
    '<li><b>Deepanshu</b> <strong>6.5 <i>to</i> 7.5</strong> <span>one full band higher</span></li></ul>\n'
    '<p>Every student starts from a different place, so we never promise a band. Below are scorecards our students sent us, with names hidden. Tap one to read it.</p>')
m = re.search(r'      <figure class="sc-item"><figcaption><b>8</b><span>CELPIP-General average</span>.*?</figure>\n', s); sub(m.group(0), '')      # a CELPIP card does not belong on an IELTS page
def caption(img, new):
    m = re.search(r'<figcaption>((?:<b>[^<]*</b>)?)<span>[^<]*</span></figcaption>(?=<picture><source srcset="/assets/img/results/' + img + r'\.webp")', s)
    sub(m.group(0) + f'<picture><source srcset="/assets/img/results/{img}.webp"', f'<figcaption>{m.group(1)}<span>{new}</span></figcaption><picture><source srcset="/assets/img/results/{img}.webp"')
GT, AC = 'IELTS General Training', 'IELTS Academic'
for img, test, scores in (('f10-v2', GT, 'L 9, R 8.5, W 8.5, S 7'), ('f09-v2', GT, 'L 9, R 8.5, W 7, S 7.5'), ('f04-v2', AC, 'L 7.5, R 7.5, W 7, S 7'), ('f13-v2', AC, 'L 7.5, R 6, W 6, S 8'),
                          ('f11-v2', AC, 'L 8.5, R 7.5, W 7, S 7.5'), ('f12-v2', GT, 'L 7.5, R 9, W 7, S 7'), ('f03-v2', AC, 'L 7, R 7, W 6.5, S 7.5'),
                          ('s05-v2', 'IELTS', 'L 8, R 9, W 7, S 7'), ('s18', 'IELTS', 'L 8.5, R 9, W 7, S 7'), ('s20-v2', 'IELTS', 'L 8.5, R 7.5, W 7.5, S 8'), ('s19-v2', AC, "Student's message")):
    caption(img, f'{test}<br>{scores}')

# we do not know which card belongs to which name, so no card may stand under a named result with the same band (8.5, 8.0, 7.5 on a computer)
cards = {n: re.search(r'      <figure class="sc-item">(?:(?!</figure>).)*?/' + n + r'\.webp".*?</figure>\n', s).group(0) for n in ('f10-v2', 'f09-v2', 's05-v2')}
for c in cards.values(): sub(c, '')
sub('<div class="sc-wall rv-wall sc-car">\n', '<div class="sc-wall rv-wall sc-car">\n' + ''.join(cards[n] for n in ('f09-v2', 'f10-v2', 's05-v2')).replace('<b>8</b>', '<b>8.0</b>'))

# ---------- 6. the 30-day course, stuck at 6.5 and which format: from open sections to folded parts ----------
def fold(hid):
    global s
    m = re.search(r'<section class="nr" aria-labelledby="' + hid + r'">\n(<h2 id="' + hid + r'">.*?</h2>)\n(.*?)\n</section>\n\n', s, re.S)
    s = s.replace(m.group(0), '', 1)
    return f'<details class="fd"><summary>{m.group(1)}</summary><div class="fd-b">{m.group(2)}</div></details>\n'
syllabus, six_five, which = fold('syllabus'), fold('six-five'), fold('which-format')
six_five = six_five.replace('</p>\n<p>So you rarely', ' If you need 7 in each skill, the average does not help: your weakest skill must reach 7.</p>\n<p>So you rarely'); assert 'weakest skill' in six_five
six_five = six_five.replace('and need 7? What', 'and need&nbsp;7? What', 1); syllabus = syllabus.replace('the 30-day IELTS', 'the <span class="nw">30-day</span> IELTS', 1); assert '&nbsp;7?' in six_five and 'class="nw"' in syllabus
sub('style="font-size:.92rem;color:var(--muted);margin:12px 0 0"', 'style="font-size:.95rem;color:var(--muted);margin:12px 0 0"')

# ---------- 7. last section, now before the long reading ----------
cut('<section class="endcta"', '<section class="related"')
end = ('<section class="endcta" aria-labelledby="end-h">\n<h2 id="end-h">Find out where you lose marks</h2>\n'
       '<p>In your free class, a trainer checks your speaking and writing. You keep the study plan, even if you never join.</p>\n'
       '<div class="tp-c">' + wa('I want to book the free class. My best time is: ', 'WhatsApp a trainer now', 'end-whatsapp') + BOOK('end-form') + '</div>\n</section>\n\n')
sub('<section class="lc" aria-labelledby="lc-h">', end + '<section class="lc" aria-labelledby="lc-h">')

# ---------- 8. folded reading: Exam Booster instead of Mentorship, seven topics one level down ----------
def part(hid):
    global s
    m = re.search(r'<details class="fd"><summary><h2 id="' + hid + r'">.*?</details>\n', s, re.S)
    s = s.replace(m.group(0), f'@@{hid}@@', 1); return m.group(0)
P = {h: part(h) for h in ('facts', 'plans', 'how', 'options', 'who', 'why-online', 'results', 'ielts-facts', 'start', 'how-to-choose')}
def ed(h, a, b, n=1):
    if P[h].count(a) != n: sys.exit(f'STOP in {h}: {P[h].count(a)} times: {a[:80]!r}')
    P[h] = P[h].replace(a, b)
PXO = re.search(r'<span class="px"[^>]*>₹4,999</span>', P['facts']).group(0)
ed('facts', 'with one-to-one and recorded options too.', 'with a recorded option too.')
ed('facts', f'Plans start at {PXO}, and your first demo class is free.', f'The recorded Self-Paced course is {PXO}, and your first demo class is free.')
ed('facts', '<li><b>Unlimited:</b>', '<li><b>10 hours:</b> Exam Booster, one-to-one revision before your exam</li>\n<li><b>Unlimited:</b>')
ed('facts', '1-on-1 mentorship with a dedicated coach, or recorded classes,', 'one-to-one revision before the exam (Exam Booster), or recorded classes,')
ed('facts', 'Live Coaching and 1-on-1 Mentorship: fees on request', 'Live Coaching and Exam Booster: fee on WhatsApp, usually in 5 to 15 minutes')
ed('facts', '<p>No anonymous graders: your essays', '<p>Your essays')
ed('plans', 'See full details on <a href="/#pricing">the pricing section</a> or compare <a href', 'See what to compare in <a href')
i, j = P['plans'].index('<div class="tbl-wrap">'), P['plans'].index('<p>Most students')
P['plans'] = (P['plans'][:i] + '<dl class="cg-l" id="plans-t">\n'
    f'<div><dt>Self-Paced</dt><dd>{k.PX}, one time, for 30 days. 30 recorded lectures for all 4 modules, 2 full mock tests, study notes, and WhatsApp for questions. Essay marking and speaking mocks are not included.</dd></div>\n'
    f'<div><dt>Live Coaching</dt><dd>{FEE}. 15 one-to-one classes of 1.5 hours over 30 days, unlimited essays marked, 1-on-1 speaking mock interviews, 5 full-length mock tests, doubt support on WhatsApp, and the Self-Paced course included.</dd></div>\n'
    f'<div><dt>Exam Booster</dt><dd>{FEE}. 10 hours of one-to-one revision before your exam: all 4 modules, your weak areas first, 2 full mock tests marked, and a speaking mock with feedback.</dd></div>\n</dl>\n' + P['plans'][j:])
ed('options', '1-on-1 mentorship with a dedicated coach and recorded classes.', 'one-to-one revision before the exam and recorded classes.')
ed('options', '<th scope="row">One-to-one personal coaching <span>1-on-1 Mentorship</span></th>', '<th scope="row">One-to-one revision before the exam <span>Exam Booster</span></th>')
# the owner never gave a band range for Exam Booster, so its row shows only the ticks
P['options'] = re.sub(r'(<span>Exam Booster</span></th>)((?:(?!</tr>).)*)', lambda m: m.group(1) + re.sub(r'\s*Band 6 to 8\+', '', m.group(2)), P['options'], count=1, flags=re.S); assert P['options'].count('Band 6 to 8+') == 4
ed('options', '<li><strong>One-to-one personal coaching (1-on-1 Mentorship):</strong> a dedicated coach, a 1.5-hour one-to-one session every other day, a study plan built for you and priority feedback within 4 hours.</li>',
   '<li><strong>One-to-one revision before the exam (Exam Booster):</strong> 10 hours with a trainer, all 4 modules, your weak areas first, 2 full mock tests marked and a speaking mock with feedback.</li>')
ed('options', 'usually choose live or one-to-one coaching, because', 'usually choose live one-to-one coaching, because')
ed('options', 'Format%3A%20live%20classes%20%2F%20one-to-one%20%2F%20recorded', 'Format%3A%20Live%20Coaching%20%2F%20Exam%20Booster%20%2F%20recorded')
s = re.sub(r'(?:@@[a-z-]+@@)+', lambda m: P['facts'] + P['plans'] + syllabus + six_five + which + P['start']
    + '<details class="fd fd-m"><summary class="fd-s">7 more topics</summary><div class="fd-n">\n' + ''.join(P[h] for h in ('how', 'options', 'who', 'why-online', 'results', 'ielts-facts', 'how-to-choose')) + '</div></details>\n', s, count=1)
assert '@@' not in s

# ---------- 9. questions: page and data together ----------
def faq(q, a, b, px=False):
    """replace words a by b in the answer to q, on the page and in the FAQ data; a=None: the whole answer"""
    global s
    m = re.search(r'("name": ' + re.escape(json.dumps(q, ensure_ascii=False)) + r',\s*"acceptedAnswer": \{\s*"@type": "Answer",\s*"text": )("(?:[^"\\]|\\.)*")', s)
    t = json.loads(m.group(2)); assert a is None or t.count(a) == 1, (q, a)
    s = s[:m.start(2)] + json.dumps(b if a is None else t.replace(a, b), ensure_ascii=False) + s[m.end(2):]
    h = re.search(re.escape(f'<summary>{q}</summary><div>') + r'(.*?)(?=</div></details>)', s)
    n = b.replace('₹4,999', k.PX) if a is None else h.group(1).replace(a, b); assert n != h.group(1), q
    s = s[:h.start(1)] + n + s[h.end(1):]
faq('What should I check before paying for IELTS coaching?', 'Be wary of band guarantees: no institute can guarantee an IELTS score.', 'Be careful if an institute promises you a band: nobody can promise an IELTS score.')
faq('How much does online IELTS coaching cost in India at PrepEve?', None, 'Self-Paced is ₹4,999, one time, for 30 days. For Live Coaching (about 22 hours over 30 days) and Exam Booster (10 hours before your exam), ask us on WhatsApp. We usually send the fee in 5 to 15 minutes.')
faq('Do you coach both Academic and General Training?', 'in every format: live classes, one-to-one or recorded.', 'in every format: live one-to-one classes or recorded lessons.')
faq('Do you offer one-to-one IELTS coaching online?', None, 'Yes, for Academic or General Training and any target band. Every live class is one student with one trainer. Live Coaching is 15 classes of 1.5 hours over 30 days, with unlimited essays marked and 5 full mock tests. If your exam is soon, Exam Booster is 10 hours of one-to-one revision: all 4 modules, your weak areas first, 2 full mock tests marked and a speaking mock with feedback.')
faq('Do you have recorded IELTS classes?', 'If you join Live Coaching or 1-on-1 Mentorship, the Self-Paced course is included.', 'If you join Live Coaching, the Self-Paced course is included.')
faq('Do you have recorded IELTS classes?', 'come only with the live plans.', 'come only with the live courses.')
faq('Which target bands do you coach for?', 'in live classes, one-to-one or recorded.', 'in live one-to-one classes or recorded lessons.')
faq('Which target bands do you coach for?', 'usually choose live or one-to-one coaching,', 'usually choose live one-to-one coaching,')
sub('<details class="fq-m"><summary>13 more questions</summary>', '<details class="fq-m"><summary class="fq-s">13 more questions</summary>')
sub('"dateModified": "2026-12-25"', '"dateModified": "2026-12-27"')
sub('Last updated: 25 December 2026', 'Last updated: 27 December 2026')

# ---------- 10. bar at the bottom, shared styles, page styles ----------
m = re.search(r'<div class="mcta mcta-wa".*?</div></div>', s, re.S)
sub(m.group(0), k.sticky(m.group(0), SLUG, 'Your first class is free.', 'Ask a trainer on WhatsApp', 'I want to improve my IELTS band. How do I start?'))
CSS = '''<style id="cva">
.cb-n b .px{display:inline;margin:0;font:inherit;color:inherit}
.cb{grid-template-columns:minmax(0,1fr)}@media(min-width:1000px){.cb{grid-template-columns:repeat(3,minmax(0,1fr))}.art-body .cb li{white-space:normal}}
/* text no smaller than 15px */
.trs-card span:not(.trs-av),.scs .sc-item figcaption,.art-body .rv-count,.cg-fb small,.art-body .meta-line,.art table.opt th span{font-size:.95rem}
/* trainers, then one review */
.art-body .tr-n{margin:28px 0 0}.trs .qu{margin:40px 0 0;padding:26px 22px;border:1px solid var(--line);border-radius:16px;background:#fff}
/* course boxes: fee line above the button */
.art-body .cb .cb-f{margin:auto 0 12px;color:var(--ink-2);line-height:1.4;text-wrap:balance}.art-body .co .cb .cb-f+.btn{margin-top:0}
#exam-booster{scroll-margin-top:calc(var(--nav-h) + 16px)}
.art-body .co .cv-safe{margin:28px 0 26px}
/* three named results */
.art-body .nm{list-style:none;margin:0 0 20px;padding:0;border-top:1px solid var(--line)}
.art-body .nm li{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;column-gap:16px;margin:0;padding:13px 0;border-bottom:1px solid var(--line);line-height:1.4}
.nm b{font:700 1.08rem/1.35 var(--f-head);color:var(--ink)}.nm span{grid-column:1}.nm strong{grid-column:2;grid-row:1/3;font:800 1.5rem/1.1 var(--f-head);letter-spacing:-.02em;color:var(--blue);white-space:nowrap}.nm i{font:500 1rem/1 var(--f-body);letter-spacing:0;color:var(--muted)}
.art-body .scs>p{margin:0 0 16px}
.scs .sc-item figcaption{align-items:center;gap:12px;line-height:1.35;min-height:66px}.scs .sc-item figcaption b{font-size:1.6rem}
/* last section: calm light panel before the long reading */
.art-body .fd-b #plans-t{font-size:1rem}#plans-t+p{margin-top:16px}
.mcta-wa .btn-wa{flex-direction:row;padding:6px 20px}
.art-body>section.endcta{background:#F4F7FE!important;border-radius:20px;padding:36px 20px 28px}
.endcta .tp-c{margin:0 auto}.art-body .endcta .tp-c .btn{width:100%;min-width:0}.art-body .endcta .tp-c .c-wa{background:#128C4A!important;color:#fff!important;border:0!important}.art-body .endcta .tp-c .c-wa:hover{background:#0E733C!important}
/* folded parts */
.fd .nw{white-space:nowrap}.fq .faq summary{display:flex;align-items:center}.fq .faq summary::after{line-height:1}.fd-m>.fd-s{color:var(--blue);font:600 1.05rem/1.35 var(--f-head)}.fd-n>.fd:first-child{border-top:1px solid var(--line)}.fd-n>.fd:last-of-type{border-bottom:0}
.lc,.fq{scroll-margin-top:calc(var(--nav-h) + 16px)}
@media(min-width:1000px) and (max-width:1139px){.cb article{padding:24px 20px}}
@media(min-width:1000px){
.ct-r .lead-box{margin:34px 0 0}
.art-body .nm{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;border:0;margin-bottom:28px}
.art-body .nm li{display:flex;flex-direction:column;align-items:flex-start;gap:4px;padding:24px 26px;border:1px solid var(--line-2);border-radius:16px}.nm strong{order:-1;font-size:2rem;margin-bottom:6px}
.trs .qu{margin-top:48px;padding:38px 40px 34px}.art-body .tr-n{margin-top:36px}
.art-body .co .cv-safe{margin:44px 0 40px}
.art-body>section.endcta{padding:64px 40px 60px;border-radius:24px}
.scs .sc-item figcaption{font-size:1rem;min-height:84px}.scs .sc-item figcaption b{font-size:2rem}
}
</style>
'''
sub('</head>', k.HEAD + CSS + '</head>')
sub('</body>', k.FOOT + '</body>')

# ---------- final checks, then write ----------
for w in ('Mentorship', 'mentorship', 'within 30 minutes', 'Plans start at', 'counsellor', 'on a call'):
    if w.lower() in s.lower(): sys.exit(f'STOP: "{w}" is still on the page')
scripts = [x for x in re.findall(r'<script>.*?</script>', old, re.S) if 'px-wait' in x]; assert len(scripts) == 2 and all(s.count(x) == 1 for x in scripts), 'the price scripts must stay byte for byte'
for x in exam_fee_lines: assert x in s, 'the exam fee line changed'
assert s.count('₹19,000') == old.count('₹19,000') and s.count('₹19,250') == old.count('₹19,250') and s.count('31 December 2026') == old.count('31 December 2026')
for t in (r'<title>.*?</title>', r'<h1>.*?</h1>', r'<meta name="description"[^>]*>', r'<link rel="canonical"[^>]*>', r'<form class="lb-form".*?</form>', r'<aside class="lead-box"[^>]*>'):
    assert re.search(t, old, re.S).group(0) == re.search(t, s, re.S).group(0), t
lost = set(re.findall(r'\bid="([^"]+)"', old)) - set(re.findall(r'\bid="([^"]+)"', s)); assert not lost, lost
for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(b)
F.write_text(s, encoding='utf-8'); print('done')

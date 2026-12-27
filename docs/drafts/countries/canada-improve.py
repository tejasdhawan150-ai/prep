#!/usr/bin/env python3
"""Small sure fixes on the Canada draft only (UAE page is not touched). Title, H1, description and form stay as they are.
Runs after the draft builder, safe to run twice. A text that is no longer there is reported and skipped, never guessed.
Usage: python3 -I improve.py <site>"""
import json, os, re, sys
f = os.path.join(sys.argv[1], 'ielts-coaching-canada', 'index.html'); s = s0 = open(f, encoding='utf-8').read()
KEEP = r'<title>.*?</title>|<meta name="description"[^>]*>|<h1.*?</h1>|<aside class="lead-box".*?</aside>'
keep0 = re.findall(KEEP, s, re.S); log = []
def sub(name, old, new):
    global s
    if new in s: return log.append(f'already done: {name}')
    if s.count(old) != 1: return log.append(f'SKIPPED ({s.count(old)} matches): {name}')
    s = s.replace(old, new); log.append(f'done: {name}')
def faq(name, old_q, q, a):
    """Change one question in the page and in the FAQPage data together."""
    global s
    plain = re.sub(r'<[^>]+>', '', a); new = f'<details><summary>{q}</summary><div>{a}</div></details>'
    if new in s: return log.append(f'already done: {name}')
    m = re.search(r'<details><summary>' + re.escape(old_q) + r'</summary><div>.*?</div></details>', s, re.S)
    lds = [x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S) if 'FAQPage' in x]
    hit = 0; t = s
    if m:
        t = t.replace(m.group(), new)
        for ld in lds:
            j = json.loads(ld)
            for x in j.get('@graph', [j]):
                for e in x.get('mainEntity', []) if x.get('@type') == 'FAQPage' else []:
                    if e['name'] == old_q: e['name'] = q; e['acceptedAnswer']['text'] = plain; hit += 1
            t = t.replace(ld, '\n' + json.dumps(j, ensure_ascii=False, indent=2) + '\n')
    if hit != 1: return log.append(f'SKIPPED: {name}')
    s = t; log.append(f'done: {name}')

# 1. The last button sent Canadian students to the India page (rupee prices). Keep them on this page's form.
sub('end button goes to this page form', 'href="/online-ielts-coaching-india?cc=1" class="btn btn-primary" data-cta="ielts-coaching-canada-end-lead">Talk to an IELTS Expert', 'href="#enquiry" class="btn btn-primary" data-cta="ielts-coaching-canada-end-lead">Book my free class')
m = re.search(r'data-cta="ielts-coaching-canada-top-wa">(<svg.*?</svg>)', s, re.S); e = re.search(r'<a [^>]*data-cta="ielts-coaching-canada-end-whatsapp"[^>]*>', s)
if m and e: sub('end WhatsApp button is green', e.group() + 'WhatsApp a Trainer', e.group().replace('btn-ghost', 'c-wa') + m.group(1) + 'WhatsApp a trainer') if 'btn-ghost' in e.group() else log.append('already done: end WhatsApp button is green')
sub('end line', '<h2 id="end-h">Find out what\'s holding your score back</h2>\n<div', '<h2 id="end-h">Find out what\'s holding your score back</h2>\n<p>Tell us the CLB you need, your test date and your shifts. We set your free class around them.</p>\n<div')
# 2. Atlantic Canada was left out, and Alberta stopped using Mountain Standard Time on 1 November 2026.
sub('Alberta label', '<dt>Mountain</dt><dd>Calgary, Edmonton</dd>', '<dt>Alberta</dt><dd>Calgary, Edmonton</dd>')
sub('Atlantic card', 'Toronto, Brampton, Mississauga, Ottawa</dd></div></dl>', 'Toronto, Brampton, Mississauga, Ottawa</dd></div><div><dt>Atlantic</dt><dd>Halifax, Moncton</dd></div></dl>')
sub('Atlantic in six checks', 'You pick the time, from Pacific to Eastern.', 'You pick the time, from Pacific to Atlantic.')
sub('Atlantic in the intro', 'with class times set in your time zone, from Pacific to Eastern, so you can join after a shift.', 'with class times set in your time zone, from Pacific to Atlantic, so you can join after a shift.')
if 'best-ca-css' not in s:
    s = s.replace('</head>', '<style id="best-ca-css">.art-body .endcta .btn-row .btn.c-wa{background:#128C4A!important;border-color:#128C4A!important;color:#fff!important}.b-tz>div:last-child:nth-child(odd){grid-column:1/-1}@media(min-width:760px){.b-tz>div:last-child:nth-child(odd){grid-column:auto}.b-tz{grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}}</style>\n</head>', 1)
# 3. Proof was only inside a closed question. Same words the site already uses.
sub('rating next to the review', 'Abhishek Pandey · <a href="/#google-reviews">Google reviews</a>', 'Abhishek Pandey · <a href="/#google-reviews">4.7 on Google from 300+ reviews</a>')
# 4. Grammar in a ready-made message.
sub('message grammar', 'I%27m%20in%20Canada%20and%20My%20IELTS%20exam%20is%20soon', 'I%27m%20in%20Canada%20and%20my%20IELTS%20exam%20is%20soon')
# 5. Questions: one-to-one was answered three times already, so that place goes to the retake question.
faq('best course answer', 'Which is the best online IELTS coaching in Canada?', 'Which is the best online IELTS coaching in Canada?', 'No course is best for everyone. Look for four things: General Training teaching, a trainer who marks every letter and essay, one-to-one speaking practice, and class times in your time zone. PrepEve offers all four: live one-to-one classes at a time you pick anywhere in Canada, unlimited essay marking, speaking mocks and 5 full mock tests in Live Coaching. It is rated 4.7 on Google from 300+ reviews, and your first class is free.')
faq('living in Canada answer', 'Can I take PrepEve IELTS classes while living in Canada?', 'Can I take PrepEve IELTS classes while living in Canada?', 'Yes. Classes are live, online and one-to-one, so you agree the time with your trainer, from Pacific to Atlantic time. Every Live Coaching class is recorded.')
faq('one skill retake', 'Are PrepEve IELTS classes one-to-one?', 'Can I retake only one IELTS skill for Canada PR?', 'No. IRCC says it does not accept IELTS One Skill Retake for Express Entry, so you sit the full General Training test again. That is why we work on your weakest skill first. See <a href="/ielts-retake">IELTS retake</a>.')
faq('PGWP answer', 'Can PGWP holders prepare for IELTS with PrepEve?', 'Can PGWP holders prepare for IELTS with PrepEve?', 'Yes. Classes fit around work shifts and focus on the CLB your stream needs, such as the <a href="/canadian-experience-class">Canadian Experience Class</a>. Still applying for the permit? IRCC asks university graduates for CLB 7 and college graduates for CLB 5 in all four skills. See <a href="/pgwp-canada">PGWP</a>.')
faq('citizenship answer', 'Do I need IELTS for Canadian citizenship?', 'Do I need IELTS for Canadian citizenship?', 'Not always. If you are 18 to 54, you must prove CLB 4 in speaking and listening. IRCC also accepts a high school, college or university diploma from studies in English or French. With IELTS General Training you need 4.5 in Listening and 4.0 in Speaking, and IRCC accepts expired results for citizenship.')
faq('test place answer', 'Where can I take the IELTS test in Canada?', 'Where can I take the IELTS test in Canada?', 'IDP and the British Council both have test centres in Canada. IELTS.org lists centres in Vancouver, Surrey, Calgary, Edmonton, Winnipeg, Toronto, Brampton, Mississauga, Ottawa and Halifax (checked 26 December 2026). Look up dates near you before you plan your classes.')
faq('cost answer', 'How much does it cost?', 'How much does online IELTS coaching cost in Canada?', 'The fee depends on the course: Live Coaching (22 hours one-to-one), Exam Booster (10 hours) or Self-Paced (30 recorded lectures). We tell you on WhatsApp, usually in 5 to 15 minutes. The first class is free. You pay the IELTS test fee separately to the test centre.')
assert re.findall(KEEP, s, re.S) == keep0, 'title, H1, description or form changed'
vis = re.findall(r'<details><summary>([^<]+)</summary><div>', s[s.index('<section class="fq"'):]); ld = [e['name'] for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S) for g in [json.loads(x)] for y in g.get('@graph', [g]) if y.get('@type') == 'FAQPage' for e in y['mainEntity']]
assert set(ld) == set(vis), ('questions and data differ', set(ld) ^ set(vis))
if s != s0: open(f, 'w', encoding='utf-8').write(s)
print('\n'.join(log)); print('changed' if s != s0 else 'nothing to change')

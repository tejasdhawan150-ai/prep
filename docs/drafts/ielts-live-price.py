#!/usr/bin/env python3
"""IELTS Live Coaching and Exam Booster (HELD until the owner says publish): the fees in place of "fee on WhatsApp", up to 3 extra classes free, start any day, any number of weeks or months in place of "30 days".
Homepage, refund page, titles, H1s and Google descriptions are not touched; 1-on-1 Mentorship and Self-Paced keep their own wording.
Visitors abroad see a round figure 10 to 15% higher in their own currency. Homepage and pages for cities abroad are not touched. Usage: python3 -I ielts-live-price.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; FEE = 16500
ABROAD = {14999: ('USD 185', 'CAD 265', 'AED 675', '£140', 'AUD 280'), 16500: ('USD 205', 'CAD 290', 'AED 750', '£155', 'AUD 310')}[FEE]
T = f'₹{FEE // 1000},{FEE % 1000:03d}'
PX = '<span class="px"' + ''.join(f' data-{c}="{v}"' for c, v in zip(('usd', 'cad', 'aed', 'gbp', 'aud'), [a.replace(' ', '\u00a0') for a in ABROAD])) + f'>{T}</span>'
B = '₹9,999'; BPX = '<span class="px"' + ''.join(f' data-{c}="{v}"' for c, v in zip(('usd', 'cad', 'aed', 'gbp', 'aud'), ('USD\u00a0120', 'CAD\u00a0175', 'AED\u00a0450', '£95', 'AUD\u00a0190'))) + f'>{B}</span>'   # Exam Booster, 10 hours
S = r'(<span class="px"[^>]*>₹4,999</span>|₹4,999)'
def live(m): return PX if '<span' in m.group(1) else T          # rupee text in the page data, switching price on the page
def boost(m): return BPX if '<span' in m.group(1) else B
def edit(slug, rules):
    f = os.path.join(R, slug, 'index.html'); s = open(f, encoding='utf-8').read()
    for old, new, n in rules:
        s, k = re.subn(old, new, s) if not isinstance(old, str) or not old.startswith('=') else (s.replace(old[1:], new), s.count(old[1:]))
        assert k == n, (slug, k, n, old[:90])
    assert "getAttribute('data-'+cur)" in s, slug      # the page can switch the price for visitors abroad
    open(f, 'w', encoding='utf-8').write(s)
SHARE = S + r'\. For Live Coaching and 1-on-1 Mentorship, a counsellor shares the current fees on a call or on WhatsApp\.'
def share(m): return f'{m.group(1)}. Live Coaching is {live(m)} and Exam Booster (10 hours before your exam) is {boost(m)}. For 1-on-1 Mentorship, a counsellor shares the current fee on a call or on WhatsApp.'
# 1. fees page
BOTH = 'We tell you the Live Coaching and Exam Booster fees on WhatsApp, usually in 5 to 15 minutes.'
edit('ielts-coaching-fees-india', [
    ('=Live one-to-one classes: we send the fee on WhatsApp, usually in 5 to 15 minutes. Recorded course:', f'Live one-to-one classes: {PX} for 22 hours. Exam Booster: {BPX} for 10 hours. Recorded course:', 1),
    (r'\s*<p class="cv-gpt">.*?</p>', '', 1),
    ('=Send me the Live Coaching fee', 'Ask about Live Coaching', 1),
    ('=What%20is%20the%20fee%20for%20Live%20Coaching%3F%20Please%20send%20it%20here.', 'I%20want%20to%20know%20more%20about%20Live%20Coaching.', 1),
    ('=The Self-Paced fee is on this page. ' + BOTH, 'The Live Coaching, Exam Booster and Self-Paced fees are all on this page.', 1),
    ('=What%20is%20the%20fee%20for%20Exam%20Booster%3F%20My%20test%20date%20is%3A', 'I%20want%20to%20join%20Exam%20Booster.%20My%20test%20date%20is%3A', 1),
    ('=Ask the Exam Booster fee', 'Join on WhatsApp', 1),
    ('=What%20is%20the%20Exam%20Booster%20fee%3F%20My%20test', 'I%20want%20to%20know%20more%20about%20Exam%20Booster.%20My%20test', 1),
    (r'(<th scope="row">Exam Booster</th><td data-l="Fee">)On WhatsApp</td>', lambda m: f'{m.group(1)}{BPX} (10 hours)</td>', 1),
    (r'(<b>Self-Paced course included</b></li></ul>)<div class="cb-f"><b>Fee on WhatsApp</b><span>usually in 5 to 15 minutes</span></div>', r'\1', 1),   # the fee now sits at the top of the box, see step 6
    ('=<div class="cb-f"><b>Fee on WhatsApp</b><span>usually in 5 to 15 minutes</span></div>', '', 1),
    ('=What%20is%20the%20fee%20for%20Live%20Coaching%3F%20Please%20share%20the%20class%20times%20too.', 'I%20want%20to%20join%20Live%20Coaching%20for%20IELTS.%20Please%20share%20the%20class%20times.', 1),
    ('=Ask the Live Coaching fee', 'Join on WhatsApp', 1),
    ('=, one time. Live Coaching and Exam Booster: fee on WhatsApp, usually in 5 to 15 minutes.</dd>', f', one time. Live Coaching {PX}. Exam Booster {BPX}.</dd>', 1),
    (r'(<th scope="row">Fee</th><td data-l="Self-Paced">[^\n]*?</td>)<td data-l="Live Coaching">On WhatsApp</td><td data-l="Exam Booster">On WhatsApp</td>', lambda m: f'{m.group(1)}<td data-l="Live Coaching">{PX}</td><td data-l="Exam Booster">{BPX}</td>', 1),
    (S + r', one time\. For Live Coaching \(one-to-one, with unlimited essays marked\) and Exam Booster \(10 hours of one-to-one revision before your exam\), we send the current fee on WhatsApp, usually in 5 to 15 minutes\.', lambda m: f'{m.group(1)}, one time. Live Coaching (one-to-one, with unlimited essays marked) is {live(m)}. Exam Booster (10 hours of one-to-one revision before your exam) is {boost(m)}.', 2),
    (re.escape(BOTH) + r' The recorded Self-Paced course is ' + S, lambda m: f'Live Coaching is {live(m)} for about 22 hours, and up to 3 extra classes are free if your trainer says you need them. Exam Booster is {boost(m)} for 10 hours. The recorded Self-Paced course is {m.group(1)}', 2),
])
# 2. coaching page
edit('online-ielts-coaching-india', [
    (SHARE, share, 2),
    ('=Exam%20Booster%20course.%20Please%20share%20the%20details%20and%20fee.', 'Exam%20Booster%20course.%20Please%20share%20the%20details.', 1),
    ('=Live%20Coaching%20for%20IELTS.%20Please%20share%20the%20fee%20and%20class%20times.', 'Live%20Coaching%20for%20IELTS.%20Please%20share%20the%20class%20times.', 1),
    ('= · Live Coaching and 1-on-1 Mentorship: fees on request', f' · Live Coaching {PX} · Exam Booster {BPX} · 1-on-1 Mentorship: fee on request', 1),
    (r'(<th scope="row">Fee</th><td>[^\n]*?</td>)<td>On request</td>', lambda m: f'{m.group(1)}<td>{PX}</td>', 1),
    (r'"offers":(\{"@type":"Offer","category":"Self-Paced","price":"4999","priceCurrency":"INR"\})', rf'"offers":[\1,{{"@type":"Offer","category":"Live Coaching","price":"{FEE}","priceCurrency":"INR"}},{{"@type":"Offer","category":"Exam Booster","price":"9999","priceCurrency":"INR"}}]', 1),
])
# 3. About and Self-Paced pages
edit('about', [(SHARE, share, 2), (r'(<strong>Live Coaching</strong></td>[^\n]*?)On request</td></tr>', lambda m: f'{m.group(1)}{PX}</td></tr>', 1)])
edit('ielts-self-paced-course', [
    (S + r' for 30 days of access\. Live Coaching and 1-on-1 Mentorship are priced separately; a counsellor shares current fees on WhatsApp\.', lambda m: f'{m.group(1)} for 30 days of access. Live Coaching is {live(m)}. 1-on-1 Mentorship is priced separately; a counsellor shares the current fee on WhatsApp.', 2),
    (r'(<th scope="row">Fee</th><td>[^\n]*?</td>)<td>On request</td>', lambda m: f'{m.group(1)}<td>{PX}</td>', 1),
    (r'the only PrepEve plan with a published price</li>', 'for 30 days of access</li>', 1),
    (r' It is also the only PrepEve plan with a published price\.', '', 2),
])
# 4. Indian city pages: the fee line, the FAQ answer and the button
n = 0
for f in sorted(glob.glob(os.path.join(R, 'ielts-coaching-*/index.html'))):
    s = o = open(f, encoding='utf-8').read()
    if not re.search(r'<p>Self-Paced costs <span class="px"', s): continue
    s, a = re.subn(r'<p>Self-Paced costs (<span class="px")', lambda m: f'<p>Live Coaching costs {PX}, Exam Booster costs {BPX} and Self-Paced costs {m.group(1)}', s)
    s, b = re.subn(SHARE, share, s)
    s, c = re.subn(S + r', and the Live Coaching and Mentorship fees are shared on WhatsApp\.', lambda m: f'{m.group(1)}, Live Coaching is {live(m)} and Exam Booster (10 hours before your exam) is {boost(m)}. The Mentorship fee is shared on WhatsApp.', s)
    s, d = re.subn(r'Ask for the Live Coaching fee on WhatsApp', 'Ask about Live Coaching on WhatsApp', s)
    s, e = re.subn(r'Please%20share%20the%20Live%20Coaching%20fee%20and%20class%20timings\.', 'Please%20share%20the%20Live%20Coaching%20class%20timings.', s)
    s, g = re.subn(r'(Exam%20Booster%20course\.%20Please%20share%20the%20details)%20and%20fee\.', r'\1.', s)
    assert (a, d, e, g) == (1, 1, 1, 1) and b + c in (0, 2) and "getAttribute('data-'+cur)" in s, (f, a, b, c, d, e)
    open(f, 'w', encoding='utf-8').write(s); n += 1
f = os.path.join(R, 'llms.txt'); s = open(f, encoding='utf-8').read()
old = 'Live Coaching and 1-on-1 Mentorship fees are shared on request on WhatsApp.'; assert s.count(old) == 1
open(f, 'w', encoding='utf-8').write(s.replace(old, f'Live Coaching {T} (about 22 hours, one-to-one, over as many weeks or months as the student wants; up to 3 extra classes free if the trainer says they are needed). Exam Booster {B} (10 hours of one-to-one revision before the exam). The 1-on-1 Mentorship fee is shared on request on WhatsApp.'))
# 5. flexible length instead of "30 days", only where the line is about Live Coaching
ANY = 'over as many weeks or months as you want'; PACE = 'at your own pace'
BOX = [(r'(1-on-1|One-to-one) with a trainer, for 30 days', r'\1 with a trainer'),
       (r'<li>Pick any class time</li><li>Watch every class again</li>', '<li>Start any day, any class time</li><li>Any number of weeks or months</li><li>Watch every class again</li>'),
       (r'<li><b>Self-Paced course included</b></li>', '<li>Up to 3 extra classes free, if your trainer says you need them</li><li><b>Self-Paced course included</b></li>')]
TEXT = [
    (r'(Live Coaching(?:</strong>)?) \(30 days\)((?::| gives you)) alternate-day (live sessions of 1\.5 hours|1\.5-hour sessions)', rf'\1 (22 hours, {PACE})\2 \3 on the days you choose'),
    (r'Live Coaching \(30 days\)', f'Live Coaching (22 hours, {PACE})'),
    (r'Live Coaching and Self-Paced run for 30 days, and Exam Booster is 10 hours', f'Live Coaching is 22 hours {PACE}, Self-Paced runs for 30 days, and Exam Booster is 10 hours'),
    (r'(about 22 hours of live teaching) in 30 days', rf'\1, {PACE}'),
    (r'Live Coaching runs about every other day for 30 days\. That is about 15 classes', 'Live Coaching is about 15 classes'),
    (r'<td data-l="Live Coaching">30 days</td>', '<td data-l="Live Coaching">Any number of weeks or months</td>'),
    (r'<td data-l="Fee">On WhatsApp \(30 days\)</td>', f'<td data-l="Fee">{PX} (22 hours)</td>'),
    (r'(?:Each plan runs for 30 days|Each is a 30-day program)\.', 'Self-Paced and 1-on-1 Mentorship run for 30 days; you can take Live Coaching ' + ANY + '.'),
    (r'(<td>30-day access</td><td>)30 days(</td>)', r'\1Any number of weeks or months\2'),
    (r'What does the 30-day (IELTS )?course cover\?', r'What does the \1course cover?'), (r'What the 30 days cover', 'What the course covers'),
    (r'30-day intensive: alternate-day live one-to-one sessions of 1\.5 hours', f'22 hours {PACE}: live one-to-one sessions of 1.5 hours'),
    (r'Alternate-day live one-to-one sessions \(1\.5 hrs\) at times you choose(.{0,120}?) · 30 days', r'Live one-to-one sessions (1.5 hrs) on days and times you choose\1 · any number of weeks or months'),
    (r'All three plans are for Academic or General Training and run for 30 days\.', 'All three plans are for Academic or General Training. Self-Paced and 1-on-1 Mentorship run for 30 days; you can take Live Coaching ' + ANY + '.'),
    (r'(<th scope="row">Length</th><td>)30 days(</td></tr>\s*<tr><th scope="row">Live teaching)', r'\1Any number of weeks or months\2'),
    (r'("name": "IELTS Live Coaching",(?:(?!"name": "IELTS).)*?"courseWorkload": ")P30D', r'\1PT22H'),
    (r'(15 (?:one-to-one )?(?:live )?classes[^.<"]{0,12}(?:\.5)? hours|22 hours of (?:live )?(?:classes|teaching)|live classes) (?:over|in) 30 days', rf'\1 {ANY}'),
    (r'(1\.5 hours at a time) over 30 days', rf'\1 {ANY}'), (r'(5 full-length mock tests) over 30 days', r'\1'),
    (r'every other day for 30 days(?!, with a study plan)', f'every other day or {PACE}'),
    (r'30-day live online IELTS course', 'Live online IELTS course'), (r'The 30-day Live Coaching course', 'The Live Coaching course'), (r'30-day live (online )?course', r'live \1course'),
    (r'runs for 30 days (on|in) ([A-Z][A-Za-z ]*?(?:time|Time)(?: \(GST\))?)', rf'runs {PACE} \1 \2'), (r'(<p>Live Coaching) runs for 30 days', rf'\1 runs {PACE}'),
    (r'<dd>30 days, live online', '<dd>Any number of weeks or months, live online'), (r'<dd>30 days of one-to-one live classes', '<dd>22 hours of one-to-one live classes'),
    (r'<p>Over 30 days you get around 15 one-to-one live classes', '<p>You get around 15 one-to-one live classes'), (r'PrepEve, 30 days online', 'PrepEve, online'),
]
KEEP = re.compile(r'<title>.*?</title>|<h1.*?</h1>|<meta[^>]*>|<script(?! type="application/ld\+json").*?</script>', re.S)
boxes = lines = 0
for f in sorted(glob.glob(os.path.join(R, '**/index.html'), recursive=True)) + [os.path.join(R, 'llms.txt')]:
    p = os.path.relpath(f, R)
    if p in ('index.html', 'refund/index.html') or p.startswith(('docs/', 'node_modules/')) or re.search(r'pte|celpip|french|tef|tcf', p): continue
    s = o = open(f, encoding='utf-8').read(); held = []
    if 'Live Coaching' not in s: continue
    s = KEEP.sub(lambda m: held.append(m.group()) or f'\x00{len(held) - 1}\x00', s)
    for a, b in BOX: s, k = re.subn(a, b, s); boxes += k
    if '<li>Up to 3 extra classes free' in s: assert s.count('.cb li{white-space:nowrap}') == 1, p; s = s.replace('.cb li{white-space:nowrap}', '')   # longer lines may wrap on a computer
    for a, b in TEXT:
        s, k = re.subn(a, b, s, flags=re.S if 'courseWorkload' in a else 0); lines += k
    s = re.sub(r'\x00(\d+)\x00', lambda m: held[int(m.group(1))], s)
    if s != o: open(f, 'w', encoding='utf-8').write(s)
# 6. the course boxes on every page that shows prices: the price big at the top, the hours under it
CSS = '<style id="cb-price">.cb-n b .px{display:inline;margin:0;font:inherit;color:inherit}.cb-n strong{font-weight:700;color:var(--ink)}</style>'
nb = 0
for f in sorted(glob.glob(os.path.join(R, '*ielts-coaching-*/index.html'))):
    s = open(f, encoding='utf-8').read()
    if '<div class="cb">' not in s or "getAttribute('data-'+cur)" not in s: continue
    s, a = re.subn(r'<div class="cb-n"><b>22 hours</b><span>(of [^<]*)</span></div>', lambda m: f'<div class="cb-n"><b>{PX}</b><span><strong>22 hours</strong> {m.group(1)}</span></div>', s)
    s, b = re.subn(r'<div class="cb-n"><b>10 hours</b><span>(of [^<]*)</span></div>', lambda m: f'<div class="cb-n"><b>{BPX}</b><span><strong>10 hours</strong> {m.group(1)}</span></div>', s)
    s, c = re.subn(r'(<div class="cb-n"><b><span class="px"[^>]*>₹4,999</span></b><span>one-time payment, for )30 days(</span></div>)', r'\1<strong>30 days</strong>\2', s)
    if not c:   # fees page: the Self-Paced fee was at the bottom of its box
        x = re.search(r'<div class="cb-f"><b>Fee (<span class="px"[^>]*>₹4,999</span>)</b><span>[^<]*</span></div>', s); s = s.replace(x.group(), '')
        s, c = re.subn(r'<div class="cb-n"><b>30 lectures</b><span>recorded, for 30 days</span></div>', lambda m: f'<div class="cb-n"><b>{x.group(1)}</b><span><strong>30 lectures</strong>, recorded, for 30 days</span></div>', s)
    assert (a, b, c) == (1, 1, 1) and 'class="cb-f"' not in s, (f, a, b, c)
    s = re.sub(r'<style id="cb-price">.*?</style>\n', '', s)   # self-paced-price.py may have run first
    open(f, 'w', encoding='utf-8').write(s.replace('</head>', CSS + '\n</head>', 1)); nb += 1
print(f'price first, hours under it, in the boxes of {nb} pages')
print(f'{boxes} box lines and {lines} other lines now say the length is flexible')
print(f'Live Coaching {T} and Exam Booster {B} set on 4 main pages, {n} Indian city pages and llms.txt; abroad: {", ".join(ABROAD)}')

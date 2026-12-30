#!/usr/bin/env python3
"""IELTS Live Coaching and Exam Booster PRICES only (HELD until the owner says publish): the fees in place of "fee on WhatsApp", price on top and hours under it in the boxes. Run live-coaching-box.py first: it has the new box lines, "up to 2 months" and 6 months of access.
Homepage, refund page, titles, H1s and Google descriptions are not touched.
Visitors abroad see a round figure 10 to 15% higher in their own currency. Homepage and pages for cities abroad are not touched. Usage: python3 -I ielts-live-price.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; FEE = 19999
assert 'Any number of weeks, up to 2\u00a0months</li>' in open(os.path.join(R, 'online-ielts-coaching-india/index.html'), encoding='utf-8').read(), 'run live-coaching-box.py first'
ABROAD = {14999: ('USD 185', 'CAD 265', 'AED 675', '£140', 'AUD 280'), 19999: ('USD 240', 'CAD 350', 'AED 900', '£190', 'AUD 370')}[FEE]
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
    (r'(course, for 6\u00a0months</b></li></ul>)<div class="cb-f"><b>Fee on WhatsApp</b><span>usually in 5 to 15 minutes</span></div>', r'\1', 1),   # the fee now sits at the top of the box, see step 5
    ('=<div class="cb-f"><b>Fee on WhatsApp</b><span>usually in 5 to 15 minutes</span></div>', '', 1),
    ('=What%20is%20the%20fee%20for%20Live%20Coaching%3F%20Please%20share%20the%20class%20times%20too.', 'I%20want%20to%20join%20Live%20Coaching%20for%20IELTS.%20Please%20share%20the%20class%20times.', 1),
    ('=Ask the Live Coaching fee', 'Join on WhatsApp', 1),
    ('=<td data-l="Fee">On WhatsApp (22 hours)</td>', f'<td data-l="Fee">{PX} (22 hours)</td>', 1),
    ('=, one time. Live Coaching and Exam Booster: fee on WhatsApp, usually in 5 to 15 minutes.</dd>', f', one time. Live Coaching {PX}. Exam Booster {BPX}.</dd>', 1),
    (r'(<th scope="row">Fee</th><td data-l="Self-Paced">[^\n]*?</td>)<td data-l="Live Coaching">On WhatsApp</td><td data-l="Exam Booster">On WhatsApp</td>', lambda m: f'{m.group(1)}<td data-l="Live Coaching">{PX}</td><td data-l="Exam Booster">{BPX}</td>', 1),
    (S + r', one time\. For Live Coaching \(one-to-one, with unlimited essays marked\) and Exam Booster \(10 hours of one-to-one revision before your exam\), we send the current fee on WhatsApp, usually in 5 to 15 minutes\.', lambda m: f'{m.group(1)}, one time. Live Coaching (one-to-one, with unlimited essays marked) is {live(m)}. Exam Booster (10 hours of one-to-one revision before your exam) is {boost(m)}.', 2),
    (re.escape(BOTH) + r' The recorded Self-Paced course is ' + S, lambda m: f'Live Coaching is {live(m)} for about 22 hours, and up to 3 extra classes are free if you need them. Exam Booster is {boost(m)} for 10 hours. The recorded Self-Paced course is {m.group(1)}', 2),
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
    (S + r' for 6 months of access\. Live Coaching and 1-on-1 Mentorship are priced separately; a counsellor shares current fees on WhatsApp\.', lambda m: f'{m.group(1)} for 6 months of access. Live Coaching is {live(m)}. 1-on-1 Mentorship is priced separately; a counsellor shares the current fee on WhatsApp.', 2),
    (r'(<th scope="row">Fee</th><td>[^\n]*?</td>)<td>On request</td>', lambda m: f'{m.group(1)}<td>{PX}</td>', 1),
    (r'the only PrepEve plan with a published price</li>', 'for 6 months of access</li>', 1),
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
open(f, 'w', encoding='utf-8').write(s.replace(old, f'Live Coaching {T} (22 hours, one-to-one, over any number of weeks, up to 2 months; up to 3 extra classes free if the student needs them; recordings of the IELTS course and of the Effective Communication and Grammar course for 6 months). Exam Booster {B} (10 hours of one-to-one revision before the exam). The 1-on-1 Mentorship fee is shared on request on WhatsApp.'))
# 5. the course boxes on every page that shows prices: the price big at the top, the hours under it
CSS = '<style id="cb-price">.cb-n b .px{display:inline;margin:0;font:inherit;color:inherit}.cb-n strong{font-weight:700;color:var(--ink)}</style>'
nb = 0
for f in sorted(glob.glob(os.path.join(R, '*ielts-coaching-*/index.html'))):
    s = open(f, encoding='utf-8').read()
    if '<div class="cb">' not in s or "getAttribute('data-'+cur)" not in s: continue
    s, a = re.subn(r'<div class="cb-n"><b>22 hours</b><span>(of [^<]*)</span></div>', lambda m: f'<div class="cb-n"><b>{PX}</b><span><strong>22 hours</strong> {m.group(1)}</span></div>', s)
    s, b = re.subn(r'<div class="cb-n"><b>10 hours</b><span>(of [^<]*)</span></div>', lambda m: f'<div class="cb-n"><b>{BPX}</b><span><strong>10 hours</strong> {m.group(1)}</span></div>', s)
    s, c = re.subn(r'(<div class="cb-n"><b><span class="px"[^>]*>₹4,999</span></b><span>one-time payment, for )6 months(</span></div>)', r'\1<strong>6 months</strong>\2', s)
    if not c:   # fees page: the Self-Paced fee was at the bottom of its box
        x = re.search(r'<div class="cb-f"><b>Fee (<span class="px"[^>]*>₹4,999</span>)</b><span>[^<]*</span></div>', s); s = s.replace(x.group(), '')
        s, c = re.subn(r'<div class="cb-n"><b>30 lectures</b><span>recorded, for 6 months</span></div>', lambda m: f'<div class="cb-n"><b>{x.group(1)}</b><span><strong>30 lectures</strong>, recorded, for 6 months</span></div>', s)
    assert (a, b, c) == (1, 1, 1) and 'class="cb-f"' not in s, (f, a, b, c)
    s = re.sub(r'<style id="cb-price">.*?</style>\n', '', s)   # self-paced-price.py may have run first
    open(f, 'w', encoding='utf-8').write(s.replace('</head>', CSS + '\n</head>', 1)); nb += 1
print(f'price first, hours under it, in the boxes of {nb} pages')
print(f'Live Coaching {T} and Exam Booster {B} set on 4 main pages, {n} Indian city pages and llms.txt; abroad: {", ".join(ABROAD)}')

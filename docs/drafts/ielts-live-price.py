#!/usr/bin/env python3
"""IELTS Live Coaching: show the fee in place of "fee on WhatsApp" (HELD until the owner agrees the figure). Only fee wording changes.
Visitors abroad see a round figure 10 to 15% higher in their own currency. Homepage and pages for cities abroad are not touched. Usage: python3 -I ielts-live-price.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; FEE = 14999
ABROAD = {14999: ('USD 185', 'CAD 265', 'AED 675', '£140', 'AUD 280'), 16500: ('USD 205', 'CAD 290', 'AED 745', '£155', 'AUD 310')}[FEE]
T = f'₹{FEE // 1000},{FEE % 1000:03d}'
PX = '<span class="px"' + ''.join(f' data-{c}="{v}"' for c, v in zip(('usd', 'cad', 'aed', 'gbp', 'aud'), [a.replace(' ', '\u00a0') for a in ABROAD])) + f'>{T}</span>'
S = r'(<span class="px"[^>]*>₹4,999</span>|₹4,999)'
def live(m): return PX if '<span' in m.group(1) else T          # rupee text in the page data, switching price on the page
def edit(slug, rules):
    f = os.path.join(R, slug, 'index.html'); s = open(f, encoding='utf-8').read()
    for old, new, n in rules:
        s, k = re.subn(old, new, s) if not isinstance(old, str) or not old.startswith('=') else (s.replace(old[1:], new), s.count(old[1:]))
        assert k == n, (slug, k, n, old[:90])
    assert "getAttribute('data-'+cur)" in s, slug      # the page can switch the price for visitors abroad
    open(f, 'w', encoding='utf-8').write(s)
SHARE = S + r'\. For Live Coaching and 1-on-1 Mentorship, a counsellor shares the current fees on a call or on WhatsApp\.'
def share(m): return f'{m.group(1)}. Live Coaching is {live(m)}. For 1-on-1 Mentorship, a counsellor shares the current fee on a call or on WhatsApp.'
# 1. fees page
BOTH = 'We tell you the Live Coaching and Exam Booster fees on WhatsApp, usually in 5 to 15 minutes.'
edit('ielts-coaching-fees-india', [
    ('=Live one-to-one classes: we send the fee on WhatsApp, usually in 5 to 15 minutes. Recorded course:', f'Live one-to-one classes: {PX} for 22 hours. Recorded course:', 1),
    (r'\s*<p class="cv-gpt">.*?</p>', '', 1),
    ('=Send me the Live Coaching fee', 'Ask about Live Coaching', 1),
    ('=What%20is%20the%20fee%20for%20Live%20Coaching%3F%20Please%20send%20it%20here.', 'I%20want%20to%20know%20more%20about%20Live%20Coaching.', 1),
    ('=The Self-Paced fee is on this page. ' + BOTH, 'The Live Coaching and Self-Paced fees are on this page. We tell you the Exam Booster fee on WhatsApp, usually in 5 to 15 minutes.', 1),
    (r'(<b>Self-Paced course included</b></li></ul>)<div class="cb-f"><b>Fee on WhatsApp</b><span>usually in 5 to 15 minutes</span></div>', lambda m: f'{m.group(1)}<div class="cb-f"><b>Fee {PX}</b><span>for the full 30 days</span></div>', 1),
    ('=What%20is%20the%20fee%20for%20Live%20Coaching%3F%20Please%20share%20the%20class%20times%20too.', 'I%20want%20to%20join%20Live%20Coaching%20for%20IELTS.%20Please%20share%20the%20class%20times.', 1),
    ('=Ask the Live Coaching fee', 'Join on WhatsApp', 1),
    ('=, one time. Live Coaching and Exam Booster: fee on WhatsApp, usually in 5 to 15 minutes.</dd>', f', one time. Live Coaching {PX}. Exam Booster: fee on WhatsApp, usually in 5 to 15 minutes.</dd>', 1),
    (r'(<th scope="row">Fee</th><td data-l="Self-Paced">[^\n]*?</td>)<td data-l="Live Coaching">On WhatsApp</td>', lambda m: f'{m.group(1)}<td data-l="Live Coaching">{PX}</td>', 1),
    (S + r', one time\. For Live Coaching \(one-to-one, with unlimited essays marked\) and Exam Booster \(10 hours of one-to-one revision before your exam\), we send the current fee on WhatsApp', lambda m: f'{m.group(1)}, one time. Live Coaching (one-to-one, with unlimited essays marked) is {live(m)}. For Exam Booster (10 hours of one-to-one revision before your exam), we send the current fee on WhatsApp', 2),
    (re.escape(BOTH) + r' The recorded Self-Paced course is ' + S, lambda m: f'Live Coaching is {live(m)} for about 22 hours. We tell you the Exam Booster fee on WhatsApp, usually in 5 to 15 minutes. The recorded Self-Paced course is {m.group(1)}', 2),
])
# 2. coaching page
edit('online-ielts-coaching-india', [
    (SHARE, share, 2),
    (r'(?<=<b>Self-Paced course included</b></li></ul>)(?=<a class="btn c-wa")', f'<div class="cb-f"><b>Fee {PX}</b><span>for the full 30 days</span></div>', 1),
    ('=Live%20Coaching%20for%20IELTS.%20Please%20share%20the%20fee%20and%20class%20times.', 'Live%20Coaching%20for%20IELTS.%20Please%20share%20the%20class%20times.', 1),
    ('= · Live Coaching and 1-on-1 Mentorship: fees on request', f' · Live Coaching {PX} · 1-on-1 Mentorship: fee on request', 1),
    (r'(<th scope="row">Fee</th><td>[^\n]*?</td>)<td>On request</td>', lambda m: f'{m.group(1)}<td>{PX}</td>', 1),
    (r'"offers":(\{"@type":"Offer","category":"Self-Paced","price":"4999","priceCurrency":"INR"\})', rf'"offers":[\1,{{"@type":"Offer","category":"Live Coaching","price":"{FEE}","priceCurrency":"INR"}}]', 1),
])
f = os.path.join(R, 'online-ielts-coaching-india/index.html'); s = open(f, encoding='utf-8').read()
if '.cb-f{' not in s:
    css = ''.join(dict.fromkeys(re.findall(r'\.cb-f[^{}]*\{[^}]*\}', open(os.path.join(R, 'ielts-coaching-fees-india/index.html'), encoding='utf-8').read())))
    if css: s = s.replace('</head>', f'<style>{css}</style>\n</head>', 1); open(f, 'w', encoding='utf-8').write(s)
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
    s, a = re.subn(r'<p>Self-Paced costs (<span class="px")', lambda m: f'<p>Live Coaching costs {PX} and Self-Paced costs {m.group(1)}', s)
    s, b = re.subn(SHARE, share, s)
    s, c = re.subn(S + r', and the Live Coaching and Mentorship fees are shared on WhatsApp\.', lambda m: f'{m.group(1)} and Live Coaching is {live(m)}. The Mentorship fee is shared on WhatsApp.', s)
    s, d = re.subn(r'Ask for the Live Coaching fee on WhatsApp', 'Ask about Live Coaching on WhatsApp', s)
    s, e = re.subn(r'Please%20share%20the%20Live%20Coaching%20fee%20and%20class%20timings\.', 'Please%20share%20the%20Live%20Coaching%20class%20timings.', s)
    assert (a, d, e) == (1, 1, 1) and b + c in (0, 2) and "getAttribute('data-'+cur)" in s, (f, a, b, c, d, e)
    open(f, 'w', encoding='utf-8').write(s); n += 1
f = os.path.join(R, 'llms.txt'); s = open(f, encoding='utf-8').read()
old = 'Live Coaching and 1-on-1 Mentorship fees are shared on request on WhatsApp.'; assert s.count(old) == 1
open(f, 'w', encoding='utf-8').write(s.replace(old, f'Live Coaching {T} (about 22 hours, one-to-one). The 1-on-1 Mentorship fee is shared on request on WhatsApp.'))
print(f'Live Coaching {T} set on 4 main pages, {n} Indian city pages and llms.txt; abroad: {", ".join(ABROAD)}')

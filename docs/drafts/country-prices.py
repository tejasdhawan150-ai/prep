#!/usr/bin/env python3
"""PUBLISHED (PR 386), do not run again; nine-prices.py then changed the figures to end in 9. IELTS course prices on the Canada, Gulf and UK pages, in each country's own currency. Same three boxes as the Indian city pages.
CAD, AED and GBP are the figures already used across the site; QAR, SAR, KWD, OMR and BHD follow the same rule: round figures 10 to 15% above the Indian price.
Usage: python3 -I country-prices.py <site>"""
import os, re, sys
R = sys.argv[1]; DAY, ISO = '1 January 2027', '2027-01-01'
INR = (19999, 9999, 4999); NB = '\u00a0'
CUR = {'CAD': (350, 175, 90), 'AED': (900, 450, 225), 'GBP': (190, 95, 50), 'QAR': (900, 450, 225), 'SAR': (900, 450, 225), 'KWD': (75, 37, 19), 'OMR': (95, 47, 23), 'BHD': (90, 45, 23)}
USD = 92.35; PEG = {'QAR': 3.64, 'SAR': 3.75, 'KWD': .307, 'OMR': .3845, 'BHD': .376}          # rupees per dollar, December 2026; local units per dollar
RATE = {'CAD': 63.86, 'AED': 25.15, 'GBP': 118.61, **{k: USD / v for k, v in PEG.items()}}
PAGE = {'canada': ('CAD', 'in Canada'), 'calgary': ('CAD', 'in Calgary'), 'edmonton': ('CAD', 'in Edmonton'), 'surrey': ('CAD', 'in Surrey and Vancouver'), 'toronto': ('CAD', 'in Toronto and Brampton'), 'winnipeg': ('CAD', 'in Winnipeg'),
        'uae': ('AED', 'in the UAE'), 'qatar': ('QAR', 'in Qatar'), 'kuwait': ('KWD', 'in Kuwait'), 'oman': ('OMR', 'in Oman'), 'bahrain': ('BHD', 'in Bahrain'),
        'saudi-arabia': ('SAR', 'in Saudi Arabia'), 'riyadh': ('SAR', 'in Riyadh'), 'jeddah': ('SAR', 'in Jeddah'), 'dammam': ('SAR', 'in Dammam and Al Khobar'), 'for-uk': ('GBP', 'in the UK')}
def fmt(c, n, sp=NB): return f'£{n}' if c == 'GBP' else f'{c}{sp}{n}'
def once(s, a, b, k=1):
    assert s.count(a) == k, (a[:90], s.count(a), k); return s.replace(a, b)
sm = open(os.path.join(R, 'sitemap.xml'), encoding='utf-8').read()
for slug, (c, where) in PAGE.items():
    f = os.path.join(R, f'ielts-coaching-{slug}', 'index.html'); s = open(f, encoding='utf-8').read(); L, B, S = (fmt(c, n) for n in CUR[c])
    # the three boxes
    s = once(s, '<div class="cb-n"><b>22 hours</b><span>of live 1-on-1 classes</span></div>', f'<div class="cb-n"><b>{L}</b><span><strong>22 hours</strong> of live 1-on-1 classes</span></div>')
    s = once(s, '<div class="cb-n"><b>10 hours</b><span>of 1-on-1 revision classes</span></div>', f'<div class="cb-n"><b>{B}</b><span><strong>10 hours</strong> of 1-on-1 revision classes</span></div>')
    s = once(s, '<div class="cb-n"><b>30 lectures</b><span>recorded, to watch any time</span></div><ul><li>All 4 IELTS modules</li><li>2 full mock tests</li><li>Study notes</li><li>WhatsApp for questions</li><li>6 months of access</li></ul>',
             f'<div class="cb-n"><b>{S}</b><span>one-time payment, for <strong>6 months</strong></span></div><ul><li>30 recorded video lectures</li><li>All 4 IELTS modules</li><li>2 full mock tests</li><li>Study notes</li><li>WhatsApp for questions</li></ul>')
    # the comparison table on computers
    for a, b in (('22 hours', L), ('10 hours', B), ('30 lectures', S)): s = once(s, f'<span class="pr">{a}</span>', f'<span class="pr">{b}</span>')
    # the ready-made Self-Paced message no longer has to ask for the price
    q = ('%C2%A3' + str(CUR[c][2])) if c == 'GBP' else f'{c}%20{CUR[c][2]}'
    s = once(s, 'Self-Paced%20IELTS%20course.%20Please%20share%20the%20price.', f'Self-Paced%20IELTS%20course%20at%20{q}.', 2)
    # "How much does it cost?"
    if '<h2 id="fees">' in s:
        s, n = re.subn(r'<p>From [^<]* or anywhere else, the plans are the same: Self-Paced, Live Coaching and 1-on-1 Mentorship\. Ask on WhatsApp for the current fees\.</p>', f'<p>Live Coaching costs {L}, Exam Booster costs {B} and Self-Paced costs {S} {where}.</p>', s); assert n == 1, slug
        s = once(s, 'Ask for the Live Coaching fee on WhatsApp', 'Ask about Live Coaching on WhatsApp'); s = once(s, 'Live%20Coaching%20fee%20and%20class%20timings', 'Live%20Coaching%20class%20timings')
    P = [fmt(c, n, ' ') for n in CUR[c]]
    if slug == 'canada':
        s = once(s, 'The fee depends on the course: Live Coaching (22 hours one-to-one), Exam Booster (10 hours) or Self-Paced (30 recorded lectures). We tell you on WhatsApp, usually in 5 to 15 minutes.', f'Live Coaching (22 hours one-to-one) costs {P[0]}, Exam Booster (10 hours) costs {P[1]} and Self-Paced (30 recorded lectures) costs {P[2]}.', 2)
    if slug == 'for-uk':
        s = once(s, 'For the course fee, message us on WhatsApp and we tell you, usually in 5 to 15 minutes.', f'Live Coaching (22 hours one-to-one) costs {P[0]}, Exam Booster (10 hours) costs {P[1]} and Self-Paced (30 recorded lectures) costs {P[2]}.', 2)
    if slug in ('uae', 'qatar'):
        a = "PrepEve's online plans are shared on WhatsApp," if slug == 'uae' else 'PrepEve shares its online plans on WhatsApp,'
        s = s.replace('PrepEve&#x27;s online plans are', "PrepEve's online plans are"); s = once(s, a, f'PrepEve costs {P[0]} for Live Coaching (22 hours, one-to-one), {P[1]} for Exam Booster (10 hours) and {P[2]} for Self-Paced,', 2)
    # the same Live Coaching price in the page data
    if '"@type": "Course"' in s:
        m = re.search(r'("@type": "Course",.*?)("hasCourseInstance": \{)', s, re.S); assert m and '"offers"' not in m.group(1), slug
        s = s[:m.start(2)] + f'"offers": {{"@type": "Offer", "category": "Paid", "price": "{CUR[c][0]}", "priceCurrency": "{c}"}}, ' + s[m.start(2):]
    assert not re.search(r'1-on-1 Mentorship|for the current fees|share(?:s|d)? (?:its|the) (?:price|online plans)', s), slug
    s, n = re.subn(r'Last updated: \d+ \w+ \d{4}', f'Last updated: {DAY}', s); assert n == 1, slug
    s, n = re.subn(r'"dateModified": "[^"]*"', f'"dateModified": "{ISO}"', s); assert n == 1, slug
    sm, n = re.subn(rf'(<loc>https://www\.prepeve\.com/ielts-coaching-{slug}</loc>\s*<lastmod>)[^<]*', rf'\g<1>{ISO}', sm); assert n == 1, slug
    open(f, 'w', encoding='utf-8').write(s)
open(os.path.join(R, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
for c, v in CUR.items(): print(c, *v, [f'{(n * RATE[c] / i - 1) * 100:+.1f}%' for n, i in zip(v, INR)])
print(f'local prices on {len(PAGE)} pages')

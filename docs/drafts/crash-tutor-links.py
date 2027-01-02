#!/usr/bin/env python3
"""PUBLISHED 1 January 2027 as PR 393, do not run again: small links to /ielts-crash-course and /online-ielts-tutor in "Related pages" on five pages.
Run after crash-tutor-pages.py. Usage: python3 -I crash-tutor-links.py <site>   (safe to run twice)"""
import os, re, sys
R = sys.argv[1].rstrip('/')
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, t): open(os.path.join(R, p), 'w', encoding='utf-8').write(t)
for x in ('ielts-crash-course', 'online-ielts-tutor'): assert os.path.exists(os.path.join(R, x, 'index.html')), x
# links: new cards at the end of "Related pages" on pages that have that list, nothing else on them changes
CARD = {'crash': ('/ielts-crash-course', 'IELTS crash course', '10 hours, one-to-one, before your exam.'), 'tutor': ('/online-ielts-tutor', 'Online IELTS tutor', 'Private one-to-one classes.')}
for f, ks in (('online-ielts-coaching-india', ('crash', 'tutor')), ('ielts-coaching-fees-india', ('crash', 'tutor')), ('our-trainers', ('tutor',)), ('ielts-writing-coaching', ('tutor',)), ('ielts-speaking-coaching', ('tutor',))):
    t = rd(f'{f}/index.html'); sec = re.search(r'<section class="related".*?</section>', t, re.S).group(); ps = '<p>' in sec; add = ''
    for k in ks:
        u, h, p = CARD[k]
        if f'href="{u}" class="card' not in sec: add += f'<a href="{u}" class="card card-hover"><h3>{h}</h3>{f"<p>{p}</p>" if ps else ""}</a>'
    if add:
        i = sec.rfind('</a>') + 4; t = t.replace(sec, sec[:i] + add + sec[i:], 1); wr(f'{f}/index.html', t)

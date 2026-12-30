#!/usr/bin/env python3
"""HELD preview: IELTS course boxes on the homepage and the 48 IELTS pages.
1. Exam Booster also gets the IELTS course recordings and the Effective Communication and Grammar course, for 6 months.
2. Live Coaching says "Custom study plan built for you" on every page (the homepage already does).
3. Computer only: Live Coaching goes across the top, a wider Exam Booster sits next to Self-Paced, so no box is left half empty. Phones keep their layout.
Usage: python3 -I course-boxes-fill.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; END = '<li>Speaking mock with feedback</li></ul>'
WEEKS = '<li>Any number of weeks, up to 2\u00a0months</li>'; PLAN = '<li>Custom study plan built for you</li>'
def css(p): return f'''<style>
/* course boxes on a computer: no empty space */
@media(min-width:1000px){{{p}{{grid-template-columns:1.5fr 1fr;grid-template-rows:none;gap:24px}}{p} article{{display:flex;grid-row:auto;padding:28px 30px}}
{p} article:not(:last-child) ul{{grid-template-columns:1fr 1fr;gap:12px 28px}}{p} article:not(:last-child) li:last-child:nth-child(odd){{grid-column:1/-1}}
{p} article:first-child{{grid-column:1/-1;display:grid;grid-template-columns:290px 1fr;grid-template-rows:auto auto 1fr auto;column-gap:52px}}
{p} article:first-child>*{{grid-column:1}}{p} article:first-child .cb-n{{border:0;padding:0;align-self:start}}
{p} article:first-child ul{{grid-column:2;grid-row:1/5;margin:0;gap:14px 32px;align-content:center}}}}
</style>
'''
n = 0
for f in sorted(glob.glob(os.path.join(R, '*/index.html'))) + [os.path.join(R, 'index.html')]:
    s = o = open(f, encoding='utf-8').read()
    if END not in s: continue
    home = f == os.path.join(R, 'index.html')
    assert s.count(END) == 1 and s.count(WEEKS) == 1 and s.count(PLAN) == (1 if home else 0), f
    assert re.findall(r'<article><h3>(.*?)</h3>', s) == ['Live Coaching', 'Exam Booster', 'Self-Paced'], f
    extra = re.search(r'<li><b>IELTS course recordings[^<]*</b></li><li><b>Effective Communication and Grammar course[^<]*</b></li>', s).group()
    s = s.replace(END, END[:-5] + extra + '</ul>')
    if home: s = s.replace('@media(min-width:900px){#courses .cb{grid-template-columns:repeat(3,1fr);gap:24px}#courses .cb article{padding:28px 26px}}\n', '')
    else: s = s.replace(WEEKS, WEEKS + PLAN)
    s = s.replace('</head>', css('#courses .cb' if home else '.art-body .cb.cb.cb') + '</head>', 1)
    for t in (r'<title>.*?</title>', r'<h1.*?</h1>', r'<meta name="description"[^>]*>', r'<form.*?</form>'): assert re.findall(t, s, re.S) == re.findall(t, o, re.S), (f, t)
    open(f, 'w', encoding='utf-8').write(s); n += 1
assert n == 49, n
print(f'course boxes filled on {n} pages')

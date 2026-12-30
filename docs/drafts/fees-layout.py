#!/usr/bin/env python3
"""Better layout for /ielts-coaching-fees-india (HELD until the owner says publish). Run after ielts-courses-all.py is live.
1. price list at the top instead of one long sentence; 2. the three course boxes line up on a computer; 3. the course table sits side by side on a phone too.
Prices, facts, title, H1, description, form and buttons stay as they are. Usage: python3 -I fees-layout.py <site>"""
import os, re, sys
F = os.path.join(sys.argv[1], 'ielts-coaching-fees-india/index.html'); s = o = open(F, encoding='utf-8').read()
def one(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
PX = {k: re.search(r'<span class="px"[^>]*>' + k + '</span>', s).group() for k in ('₹19,999', '₹9,999', '₹4,999')}
L, B, P = PX.values()
# 1. top of the page
top = re.search(r'<b class="fa">Try a free class first\. Pay only if you want to join\.</b> Live one-to-one classes: .*?, one time\.</p>', s).group()
row = lambda n, d, p: f'<li><span><b>{n}</b>{d}</span><strong>{p}</strong></li>'
one(top, '<b class="fa">Try a free class first. Pay only if you want to join.</b></p>\n<ul class="fp" aria-label="IELTS course fees">'
    + row('Live Coaching', '22 hours, one-to-one', L) + row('Exam Booster', '10 hours, one-to-one', B) + row('Self-Paced', 'Recorded course, one time', P) + '</ul>')
# 3. the course table
cap = '<table class="tl"><caption class="sr-only">What each PrepEve IELTS course includes</caption>'
tab = s[s.index(cap):s.index('</table>', s.index(cap)) + 8]
C = ('Live Coaching', 'Exam Booster', 'Self-Paced')
ROWS = [('Classes', '22 hours, live one-to-one', '10 hours, live one-to-one', '30 recorded lectures'), ('Length', 'Any number of weeks, up to 2 months', 'Before your exam', '6 months'),
        ('Study plan', 'Built from your assessment', 'Your 1 or 2 weakest modules', 'Fixed course, all 4 modules'), ('Essays marked', 'Unlimited', 'In your mock tests', 'No'),
        ('Mock tests', '15+', '15+, marked', '2'), ('Speaking mocks', 'One-to-one', '1, with feedback', 'No'), ('Questions on WhatsApp', 'Yes', 'Yes', 'Yes')]
one(tab, '<table class="ct"><caption class="sr-only">What each PrepEve IELTS course includes</caption><thead><tr><td></td>' + ''.join(f'<th scope="col">{n}<b>{p}</b></th>' for n, p in zip(C, (L, B, P)))
    + '</tr></thead><tbody>\n' + '\n'.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td{" class=no" if v == "No" else ""}>{v}</td>' for v in r[1:]) + '</tr>' for r in ROWS) + '\n</tbody></table>')
CSS = '''<style id="fee-lay">
.art-body .fp{list-style:none;margin:-8px 0 22px;padding:0;border-top:1px solid var(--line)}
.art-body .fp li{display:flex;align-items:center;justify-content:space-between;gap:16px;margin:0;padding:12px 0;border-bottom:1px solid var(--line)}
.art-body .fp li::before{display:none}
.fp span b{display:block;font:700 1.08rem/1.3 var(--f-head);color:var(--ink)}
.fp li>span{font-size:.96rem;line-height:1.4;color:var(--muted)}
.fp strong,.fp strong .px{font:800 1.4rem/1.1 var(--f-head);letter-spacing:-.02em;color:var(--blue);white-space:nowrap}
.ct{width:100%;border-collapse:collapse;table-layout:fixed;margin:4px 0 1.2em;font-size:1rem;line-height:1.4;text-align:left}
.ct th,.ct td{padding:13px 12px 13px 0;border-bottom:1px solid var(--line);vertical-align:top;color:var(--ink)}
.ct thead th{font:700 1.04rem/1.3 var(--f-head)}
.ct thead b,.ct thead b .px{display:block;margin:2px 0 0;font:800 1.3rem/1.15 var(--f-head);letter-spacing:-.02em;color:var(--blue)}
.ct tbody th{font-weight:600}
.ct td.no{color:var(--muted)}
@media(max-width:759px){.ct,.ct thead,.ct tbody{display:block}.ct tr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:12px;padding:11px 0;border-bottom:1px solid var(--line)}
.ct th,.ct td{display:block;padding:0;border:0;font-size:.95rem}.ct thead td{display:none}.ct thead th{font-size:.95rem}.ct thead b,.ct thead b .px{font-size:1.16rem}
.ct tbody th{grid-column:1/-1;margin:0 0 4px;font-size:.88rem;color:var(--muted)}}
@media(min-width:760px){@supports(grid-template-rows:subgrid){.cb{grid-template-rows:auto auto auto 1fr auto;row-gap:0}.cb article{display:grid;grid-row:span 5;grid-template-rows:subgrid;row-gap:0}.art-body .cb ul{align-content:start}}.ct thead td{width:21%}.ct th,.ct td{padding-right:20px}}
</style>
'''
one('</head>', CSS + '</head>')
for r in (r'<title>.*?</title>', r'<h1.*?</h1>', r'<meta name="description"[^>]*>', r'<form.*?</form>'): assert re.findall(r, s, re.S) == re.findall(r, o, re.S), r
open(F, 'w', encoding='utf-8').write(s); print('fees page: price list at the top, boxes in line, course table side by side')

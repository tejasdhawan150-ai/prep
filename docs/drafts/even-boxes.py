#!/usr/bin/env python3
"""City pages: three even course boxes (5 points each), centred on a computer. Usage: python3 -I even-boxes.py <site>   (HELD)"""
import glob, os, re, sys
def box(t, sub, pts): return f'<article><h3>{t}</h3><p>{sub}</p><ul>' + ''.join(f'<li>{x}</li>' for x in pts) + '</ul></article>'
BOX = '<div class="cb">\n' + '\n'.join([
 box('Live Coaching', '1-on-1 with a trainer, for 30 days', ['15 live classes of 1.5 hours', 'You choose the class times', 'Classes recorded to rewatch', 'Every essay marked', 'Speaking mocks, 5 full tests']),
 box('1-on-1 Mentorship', 'Your own coach, for 30 days', ['Everything in Live Coaching', 'One coach just for you', 'A study plan made for you', 'Feedback within 4 hours', 'WhatsApp support']),
 box('Self-Paced', 'Learn on your own, for 30 days', ['30 recorded lectures', 'All four skills covered', '2 full mock tests', 'Study notes', 'WhatsApp for questions'])]) + '\n</div>'
CSS = '''@media(min-width:900px) and (max-width:999px){.cb{grid-template-columns:1fr}}
@media(min-width:1000px){.co .cb{gap:24px;margin-bottom:32px}.cb article{padding:28px 26px}.art-body .cb li{white-space:nowrap}.art-body .cb ul{gap:11px}.art-body .co .btn{display:flex;width:340px;margin:0 auto}}
'''
n = 0
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'ielts-coaching-*/index.html'))):
    s = open(f, encoding='utf-8').read(); m = re.search(r'<div class="cb">.*?\n</div>', s, re.S)
    if not m or CSS in s: continue
    s = s[:m.start()] + BOX + s[m.end():]; i = s.index('/* one review */'); s = s[:i] + CSS + s[i:]
    open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, 'pages with even boxes')

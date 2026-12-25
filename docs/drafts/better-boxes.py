#!/usr/bin/env python3
"""Course boxes with stronger wording. Usage: python3 -I better-boxes.py <site> words|number   (HELD)
Facts already on the site: about 22 hours (15 classes of 1.5 hours), unlimited essay marking, classes recorded, 5 full mocks, feedback within 4 hours, 30 lectures."""
import glob, os, re, sys
R, KIND = sys.argv[1], sys.argv[2]
def box(t, sub, num, pts, plus):
    n = f'<div class="cb-n"><b>{num[0]}</b><span>{num[1]}</span></div>' if KIND == 'number' else ''
    p = pts if KIND == 'number' else ([pts[0], num[2]] + pts[1:] if 'Everything' in pts[0] else [num[2]] + pts)
    return f'<article><h3>{t}</h3><p>{sub}</p>{n}<ul>' + ''.join(f'<li>{x}</li>' for x in p) + f'</ul><div class="cb-p">{plus}</div></article>'
BOX = '<div class="cb">\n' + '\n'.join([
 box('Live Coaching', '1-on-1 with a trainer, for 30 days', ('22 hours', 'of live 1-on-1 classes', '22 hours of 1-on-1 teaching'), ['Pick any class time', 'Watch every class again', 'Unlimited essays marked', '5 full mocks, speaking mocks'], '<b>+ Self-Paced course</b> included'),
 box('1-on-1 Mentorship', 'Your own coach, for 30 days', ('4 hours', 'or less to get your feedback', 'Feedback within 4 hours'), ['Everything in Live Coaching', 'One coach just for you', 'A study plan made for you', 'WhatsApp support'], '<b>+ Self-Paced course</b> included'),
 box('Self-Paced', 'Learn on your own, for 30 days', ('30 lectures', 'recorded, to watch any time', '30 lectures, watch any time'), ['All four skills covered', '2 full mock tests', 'Study notes', 'WhatsApp for questions'], 'Comes with both live courses')]) + '\n</div>'
STRIP = '''.cb article{display:flex;flex-direction:column}.cb-p{margin-top:auto;padding:11px 14px;border-radius:10px;background:#E8F6EE;color:#0B5F31;font-size:.98rem;line-height:1.35}.art-body .cb ul{margin-bottom:18px}
'''
CSS = '''.cb-n{margin:0 0 16px;padding:0 0 14px;border-bottom:1px solid var(--line)}
.cb-n b{display:block;font:800 1.75rem/1.1 var(--f-head);color:var(--blue);letter-spacing:-.02em}.cb-n span{display:block;margin-top:4px;font-size:.98rem;line-height:1.35;color:var(--ink-2)}
''' if KIND == 'number' else ''
CSS += STRIP
n = 0
for f in sorted(glob.glob(os.path.join(R, '*ielts-coaching-*/index.html'))):
    s = open(f, encoding='utf-8').read(); m = re.search(r'<div class="cb">.*?\n</div>', s, re.S)
    if not m or 'class="cb-n"' in s or 'Pick any class time' in s: continue
    s = s[:m.start()] + BOX + s[m.end():]
    if CSS: i = s.index('/* one review */'); s = s[:i] + CSS + s[i:]
    open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, KIND)

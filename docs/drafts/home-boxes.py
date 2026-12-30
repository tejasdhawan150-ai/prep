#!/usr/bin/env python3
"""HELD preview: the homepage gets the same three IELTS course boxes as the other pages (Live Coaching, Exam Booster, Self-Paced).
The old boxes (with 1-on-1 Mentorship) go, and the three answers that named Mentorship match the new boxes. Only index.html changes.
Usage: python3 -I home-boxes.py <site>"""
import os, re, sys
R = sys.argv[1]; F = os.path.join(R, 'index.html')
s = o = open(F, encoding='utf-8').read()
src = open(os.path.join(R, 'online-ielts-coaching-india/index.html'), encoding='utf-8').read()
def one(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70]); s = s.replace(a, b)

box = re.search(r'<div class="cb">\n(?:<article>.*?</article>\n){3}</div>', src, re.S).group()
for a, b in (('online-ielts-coaching-india-join-live', 'pricing-live'), ('online-ielts-coaching-india-join-booster', 'pricing-booster'),
             ('online-ielts-coaching-india-join-selfpaced', 'pricing-selfpaced'),
             ('<li>Any number of weeks, up to 2\u00a0months</li>', '<li>Any number of weeks, up to 2\u00a0months</li><li>Custom study plan built for you</li>')):
    assert box.count(a) == 1, a; box = box.replace(a, b)

i = s.index('<section class="sec sec-alt" id="courses">'); e = s.index('</section>', i); sec = s[i:e]
new, k = re.subn(r'    <span class="m-hint m-only" aria-hidden="true">Swipe for more →</span>\n    <div class="grid g3 m-scroll".*(?=  </div>\n$)', lambda m: '    ' + box + '\n', sec, flags=re.S)
assert k == 1 and new.count('<article>') == 3 and new.count('<div') == new.count('</div>'); s = s.replace(sec, new)
one(' Ask a counsellor for Live Coaching and Mentorship fees.', '')
one('On Live Coaching and 1-on-1 Mentorship, a trainer marks', 'On Live Coaching, a trainer marks', 2)
one('Live Coaching and Mentorship are taught live', 'Live Coaching and Exam Booster are taught live', 2)
one('1-on-1 Mentorship gives you a dedicated coach and a 1.5-hour one-to-one session every other day for 30 days, with a study plan built for you and priority feedback within 4 hours. It includes everything in Live Coaching.',
    'Every live class is one student and one trainer. Live Coaching gives you 22 hours of classes, with a study plan built for you. If your exam is close, Exam Booster gives you 10 hours on your 1 or 2 weakest modules.', 2)
CSS = '''<style>
/* IELTS course boxes, same as the course pages */
#courses .cb{display:grid;gap:16px}
#courses .cb article{display:flex;flex-direction:column;border:1px solid var(--line-2);border-radius:16px;padding:26px 24px;background:#fff}
#courses .cb h3{margin:0;font:800 1.22rem/1.25 var(--f-head);color:var(--ink);letter-spacing:-.01em}
#courses .cb p{margin:3px 0 14px;font-size:.96rem;color:var(--muted)}
#courses .cb-n{margin:0 0 16px;padding:0 0 14px;border-bottom:1px solid var(--line)}
#courses .cb-n b{display:block;font:800 1.75rem/1.1 var(--f-head);color:var(--blue);letter-spacing:-.02em}
#courses .cb-n>span{display:block;margin-top:4px;font-size:.98rem;line-height:1.35;color:var(--ink-2)}
#courses .cb-n strong{font-weight:700;color:var(--ink)}
#courses .cb ul{list-style:none;margin:0 0 18px;padding:0;display:grid;gap:11px;align-content:start}
#courses .cb li{margin:0;padding:0 0 0 26px;position:relative;line-height:1.45;color:var(--ink-2)}
#courses .cb li::before{content:"";position:absolute;left:3px;top:.36em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
#courses .cb li b{font-weight:600;color:#0B5F31}
#courses .cb .btn{display:flex;width:100%;min-width:0;min-height:50px;margin:auto 0 0;padding:0 14px;font-size:1rem;border-radius:12px;box-shadow:none}
#courses .cb .c-wa{background:#128C4A;color:#fff}#courses .cb .c-wa:hover{background:#0E733C}#courses .cb .btn svg{flex:0 0 20px}
#courses .cb .c-sp{background:#fff;color:var(--blue);border:1.5px solid var(--blue)}#courses .cb .c-sp:hover{background:var(--blue-lt)}
@media(min-width:900px){#courses .cb{grid-template-columns:repeat(3,1fr);gap:24px}#courses .cb article{padding:28px 26px}}
</style>
'''
s = s.replace('</head>', CSS + '</head>', 1)
assert not re.search('mentorship', s, re.I)
for t in (r'<title>.*?</title>', r'<h1.*?</h1>', r'<meta name="description"[^>]*>', r'<form.*?</form>'): assert re.findall(t, s, re.S) == re.findall(t, o, re.S), t
open(F, 'w', encoding='utf-8').write(s); print('homepage: new IELTS course boxes')

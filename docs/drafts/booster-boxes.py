#!/usr/bin/env python3
"""Course boxes with a big number, the Self-Paced price (India pages only) and a join button in each box.
Works on the city pages and on the clean IELTS coaching page (run clean-coaching.py first).
Usage: python3 -I better-boxes.py <site>   (HELD). Facts come from the homepage course cards."""
import glob, os, re, sys
from urllib.parse import quote, unquote
R = sys.argv[1]
CSS = '''.cb article{display:flex;flex-direction:column}.cb-n{margin:0 0 16px;padding:0 0 14px;border-bottom:1px solid var(--line)}
.cb-n b{display:block;font:800 1.75rem/1.1 var(--f-head);color:var(--blue);letter-spacing:-.02em}.cb-n span{display:block;margin-top:4px;font-size:.98rem;line-height:1.35;color:var(--ink-2)}
.art-body .cb ul{margin-bottom:18px}.cb li b{font-weight:600;color:#0B5F31}
.art-body .co .cb .btn{display:flex;width:100%;min-width:0;min-height:50px;margin:auto 0 0;padding:0 14px;font-size:1rem}
.art-body .cb .c-sp{background:#fff;color:var(--blue)!important;border:1.5px solid var(--blue);text-decoration:none!important}.art-body .cb .c-sp:hover{background:var(--blue-lt)}
.art-body .cb-q{margin:0}@media(min-width:1000px){.art-body .cb-q{text-align:center;max-width:none}}
'''
n = 0
for f in sorted(glob.glob(os.path.join(R, '*ielts-coaching-*/index.html'))):
    s = open(f, encoding='utf-8').read(); slug = os.path.basename(os.path.dirname(f))
    m = re.search(r'<div class="cb">.*?\n</div>.*?(?=\n?</section>)', s, re.S)
    if not m or 'class="cb-n"' in s: continue
    old = m.group(); wa = re.search(r'href="https://wa\.me/919877714284\?text=([^"]+)"', old).group(1); svg = re.search(r'<svg.*?</svg>', old, re.S).group()
    p = re.search(r"I'm in ([^.]+)\.", unquote(wa)); place = f"I'm in {p.group(1)} and " if p else ''
    main = re.search(r'<main.*?</main>', s, re.S).group(); india = '₹' in main
    link = lambda t: 'https://wa.me/919877714284?text=' + quote(f'Hi PrepEve! {place}{t}', safe='')
    btn = lambda c, t, k, l: f'<a class="btn {c}" href="{link(t)}" target="_blank" rel="noopener" data-cta="{slug}-join-{k}">{svg}{l}</a>'
    box = lambda t, sub, num, pts, b: f'<article><h3>{t}</h3><p>{sub}</p><div class="cb-n"><b>{num[0]}</b><span>{num[1]}</span></div><ul>' + ''.join(f'<li>{x}</li>' for x in pts) + f'</ul>{b}</article>'
    sp_num = ('₹4,999', 'one-time payment, for 30 days') if india else ('30 lectures', 'recorded, to watch any time')
    sp_pts = ['30 recorded video lectures', 'All 4 IELTS modules', '2 full mock tests', 'Study notes', 'WhatsApp for questions'] if india else ['All 4 IELTS modules', '2 full mock tests', 'Study notes', 'WhatsApp for questions', '30 days of access']
    sp_txt = "I want to join the Self-Paced IELTS course at Rs. 4,999." if india else "I want to join the Self-Paced IELTS course. Please share the price."
    new = '<div class="cb">\n' + '\n'.join([
        box('Live Coaching', '1-on-1 with a trainer, for 30 days', ('22 hours', 'of live 1-on-1 classes'), ['Pick any class time', 'Watch every class again', 'Unlimited essays marked', '5 full mocks, speaking mocks', '<b>Self-Paced course included</b>'], btn('c-wa', 'I want to join Live Coaching for IELTS. Please share the fee and class times.', 'live', 'Join on WhatsApp')),
        box('Exam Booster', 'Quick revision before your exam', ('7 days', 'to revise everything, 1-on-1'), ['5 classes with your trainer', 'All 4 IELTS modules revised', '2 full mock tests, marked', 'Speaking mock with feedback', 'Your weak areas first'], btn('c-wa', 'My IELTS exam is soon and I want to join the Exam Booster course. Please share the details and fee.', 'booster', 'Join on WhatsApp')),
        box('Self-Paced', 'Recorded, learn on your own', sp_num, sp_pts, btn('c-sp', sp_txt, 'selfpaced', 'Start Self-Paced'))]) + f'\n</div>\n<p class="cb-q">Not sure? <a href="https://wa.me/919877714284?text={wa}" target="_blank" rel="noopener" data-cta="{slug}-course-wa">Ask us which course fits you</a>.</p>'
    s = s[:m.start()] + new + s[m.end():]; i = s.index('/* one review */'); s = s[:i] + CSS + s[i:]
    open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, 'pages with join buttons')

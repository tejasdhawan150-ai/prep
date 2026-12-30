#!/usr/bin/env python3
"""HELD preview: the homepage's course table (computers only) on the 48 other IELTS pages; phones keep the boxes.
Exam Booster also gets both recorded courses, and Live Coaching says "Custom study plan built for you", as on the homepage.
Pages that show no price keep showing none. The homepage only gets a spacing fix for small laptop screens. Usage: python3 -I pages-course-table.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; home = open(os.path.join(R, 'index.html'), encoding='utf-8').read()
END = '<li>Speaking mock with feedback</li></ul>'; WEEKS = '<li>Any number of weeks, up to 2\u00a0months</li>'; PLAN = '<li>Custom study plan built for you</li>'
body = re.search(r'<table class="cw">.*?(<tbody>.*?</tbody>)</table>', home, re.S).group(1)
P = '.art-body .co.co'
css = re.search(r'#courses \.cw\{display:none\}@media.*?\}\}', home, re.S).group().replace('#courses', P)
LEVEL = lambda p: f'@media(min-width:1000px){{{p} .cw thead th{{vertical-align:bottom}}}}'  # buttons stay level whatever wraps above them
css = css.replace(P + ' .cb{display:none}', P + ' .cb.cb{display:none}').replace('width:100%;border-collapse', 'width:100%;margin:0 0 32px;border-collapse')
# narrower tables: the small line under each name stays on one line, so prices and buttons stay level
def tidy(p, top): return f'@media(min-width:1000px){top}{{{p} .cw th,{p} .cw td{{padding-left:18px;padding-right:16px}}{p} .cw thead td{{width:21%;padding-left:24px;font-size:1.05rem}}{p} .cw tbody th{{padding-left:24px;font-size:.92rem}}{p} .cw thead th,{p} .cw thead th:nth-child(2){{width:auto;padding-left:18px;padding-right:16px}}{p} .cw .sb{{font-size:.88rem;white-space:nowrap}}{p} .cw{{font-size:.97rem}}}}'
CSS = '<style>\n/* course table on computers, same as the homepage */\n' + css + '\n' + tidy(P, '') + LEVEL(P) + '\n</style>\n'
assert home.count('</head>') == 1 and tidy('#courses', '') not in home
open(os.path.join(R, 'index.html'), 'w', encoding='utf-8').write(home.replace('</head>', '<style>' + tidy('#courses', ' and (max-width:1219px)') + LEVEL('#courses') + '</style>\n</head>'))
names = [('Live Coaching', '1-on-1 with a trainer'), ('Exam Booster', 'Quick revision before your exam'), ('Self-Paced', 'Recorded, learn on your own')]
n = 0
for f in sorted(glob.glob(os.path.join(R, '*/index.html'))):
    s = o = open(f, encoding='utf-8').read()
    if END not in s: continue
    assert s.count(END) == 1 and s.count(WEEKS) == 1 and PLAN not in s, f
    extra = re.search(r'<li><b>IELTS course recordings[^<]*</b></li><li><b>Effective Communication and Grammar course[^<]*</b></li>', s).group()
    s = s.replace(END, END[:-5] + extra + '</ul>').replace(WEEKS, WEEKS + PLAN)
    box = re.search(r'<div class="cb">\n(?:<article>.*?</article>\n){3}</div>', s, re.S).group()
    assert re.findall(r'<h3>(.*?)</h3>', box) == [a for a, _ in names], f
    btn = re.findall(r'<a class="btn.*?</a>', box, re.S); px = re.findall(r'<div class="cb-n"><b>(.*?)</b><span>', box); assert len(btn) == len(px) == 3, f
    T = '<table class="cw"><thead><tr><td>Compare the three courses</td>' + ''.join(f'<th scope="col"><span class="nm">{a}</span><span class="sb">{b}</span><span class="pr">{p}</span>{q}</th>' for (a, b), p, q in zip(names, px, btn)) + '</tr></thead>' + body + '</table>'
    s = s.replace(box, box + '\n' + T).replace('</head>', CSS + '</head>', 1)
    for t in (r'<title>.*?</title>', r'<h1.*?</h1>', r'<meta name="description"[^>]*>', r'<form.*?</form>'): assert re.findall(t, s, re.S) == re.findall(t, o, re.S), (f, t)
    open(f, 'w', encoding='utf-8').write(s); n += 1
assert n == 48, n
print(f'course table on {n} pages')

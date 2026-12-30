#!/usr/bin/env python3
"""Homepage: on a computer the three IELTS courses are one table with every cell filled; phones keep the boxes. Exam Booster also gets the IELTS course recordings and the Effective Communication and Grammar course.
Usage: python3 -I home-course-table.py <site>"""
import os, re, sys
F = os.path.join(sys.argv[1], 'index.html'); s = open(F, encoding='utf-8').read()
END = '<li>Speaking mock with feedback</li></ul>'; assert s.count(END) == 1
extra = re.search(r'<li><b>IELTS course recordings[^<]*</b></li><li><b>Effective Communication and Grammar course[^<]*</b></li>', s).group()
s = s.replace(END, END[:-5] + extra + '</ul>')
OLD = '@media(min-width:900px){#courses .cb{grid-template-columns:repeat(3,1fr);gap:24px}#courses .cb article{padding:28px 26px}}'; assert s.count(OLD) == 1
box = re.search(r'<div class="cb">\n(?:<article>.*?</article>\n){3}</div>', s, re.S).group()
btn = re.findall(r'<a class="btn.*?</a>', box, re.S); px = re.findall(r'<span class="px".*?</span>', box); assert len(btn) == len(px) == 3
no = '<span class="n">Not included</span>'; six = '<b>6 months</b>'
names = [('Live Coaching', '1-on-1 with a trainer'), ('Exam Booster', 'Quick revision before your exam'), ('Self-Paced', 'Recorded, learn on your own')]
rows = [('Classes', '22 hours, live 1-on-1', '10 hours, live 1-on-1', '30 recorded video lectures'),
            ('Class time', 'Start any day, any class time', 'Pick any class time', 'Learn on your own'),
            ('Length', 'Any number of weeks, up to 2\u00a0months', 'Before your exam', '6 months, one-time payment'),
            ('Study plan', 'Custom study plan built for you', 'Classes customized for you', 'Study notes'),
            ('What you study', 'More on your weaknesses, less on your strengths', 'Your 1 or 2 weakest modules', 'All 4 IELTS modules'),
            ('Essays marked', 'Unlimited', 'In your mock tests', no), ('Mock tests', '15+', '15+, marked', '2 full tests'), ('Speaking mock', '1-on-1', 'With feedback', no),
            ('Extra classes', 'Up to 3 free if you need them', no, no), ('Questions on WhatsApp', 'Yes', 'Yes', 'Yes'),
            ('IELTS course recordings', six, six, six), ('Effective Communication and Grammar course', six, six, no)]
T = '<table class="cw"><thead><tr><td>Compare the three courses</td>' + ''.join(f'<th scope="col"><span class="nm">{a}</span><span class="sb">{b}</span><span class="pr">{p}</span>{q}</th>' for (a, b), p, q in zip(names, px, btn)) \
        + '</tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table>'
CSS = '''#courses .cw{display:none}@media(min-width:1000px){#courses .cb{display:none}#courses .cw{display:table;width:100%;border-collapse:separate;border-spacing:0;background:#fff;border:1px solid var(--line-2);border-radius:20px;overflow:hidden;font-size:1rem;color:var(--ink-2);table-layout:fixed}
#courses .cw th,#courses .cw td{text-align:left;vertical-align:middle;padding:11px 22px;border-top:1px solid var(--line);line-height:1.4;font-weight:400}
#courses .cw thead td{width:20.5%;border:0;vertical-align:bottom;padding:0 22px 26px 28px;font:800 1.15rem/1.3 var(--f-head);color:var(--ink)}#courses .cw thead th{border:0;padding:26px 22px 22px;vertical-align:top}#courses .cw thead th:nth-child(2){width:28.5%}
#courses .cw tbody th{color:var(--muted);font-weight:500;font-size:.95rem;padding-left:28px}#courses .cw tbody tr:last-child>*{padding-bottom:16px}
#courses .cw .nm{display:block;font:800 1.3rem/1.25 var(--f-head);color:var(--ink)}#courses .cw .sb{display:block;color:var(--muted);font-size:.94rem;margin:3px 0 12px}
#courses .cw .pr{display:block;font:800 1.85rem/1.1 var(--f-head);color:var(--blue);letter-spacing:-.02em;margin:0 0 16px}#courses .cw .pr .px{font:inherit;color:inherit;margin:0}
#courses .cw .btn{display:flex;width:100%;min-width:0;min-height:48px;padding:0 10px;margin:0;font-size:.98rem;border-radius:12px;box-shadow:none}#courses .cw .c-wa{background:#128C4A;color:#fff}#courses .cw .c-sp{background:#fff;color:var(--blue);border:1.5px solid var(--blue)}#courses .cw .btn svg{flex:0 0 20px}
#courses .cw th:nth-child(2),#courses .cw td:nth-child(2){background:#F3F7FF}#courses .cw tbody td:nth-child(2){font-weight:500;color:var(--ink)}#courses .cw td b{color:#0B5F31;font-weight:600}#courses .cw .n{color:#64748B;font-weight:400}}'''
s = s.replace(OLD, CSS).replace(box, box + '\n' + T)
new = s; o = open(F, encoding='utf-8').read()
for t in (r'<title>.*?</title>', r'<h1.*?</h1>', r'<meta name="description"[^>]*>', r'<form.*?</form>'): assert re.findall(t, new, re.S) == re.findall(t, o, re.S), t
open(F, 'w', encoding='utf-8').write(s); print('homepage: course table on computers')

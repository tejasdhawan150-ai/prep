#!/usr/bin/env python3
"""Adds the student score table to the IELTS coaching page (HELD).
Usage: python3 -I score-table.py <site folder>
Every row must come from a real scorecard or student message that we hold. Add the new 8.5 Speaking row to RES only after its scorecard arrives."""
import os, re, sys
f = os.path.join(sys.argv[1], 'online-ielts-coaching-india/index.html'); s = open(f, encoding='utf-8').read()
if 'id="sct"' in s: sys.exit('already done')
RES = [  # overall, test, L, R, W, S  (source picture)
 ('8.5', 'General Training', '9.0', '8.5', '8.5', '7.0'),  # f10-v2
 ('8.0', 'General Training', '9.0', '8.5', '7.0', '7.5'),  # f09-v2
 ('7.5', 'Academic', '8.5', '7.5', '7.0', '7.5'),          # f11-v2
 ('7.0', 'Academic', '7.5', '6.0', '6.0', '8.0'),          # f13-v2
]
CSS = '''<style id="sct">
.cg-res{width:100%;border-collapse:collapse;margin:6px 0 10px;font-size:1rem}
.cg-res th,.cg-res td{padding:13px 6px;border:0;border-bottom:1px solid var(--line);text-align:center;background:none;color:var(--ink-2);font-weight:400}
.cg-res thead th{font-size:.86rem;color:var(--muted);padding:0 6px 8px}.cg-res th:first-child{text-align:left;padding-left:0}
.cg-res tbody th b{font:800 1.3rem/1 var(--f-head);color:var(--ink);margin-right:8px}.cg-res tbody th span{font-size:.88rem;color:var(--muted);white-space:nowrap}
.cg-k{font-size:.9rem;color:var(--muted);margin:0 0 22px}
</style>
'''
rows = ''.join(f'<tr><th scope="row"><b>{o}</b><span>{t}</span></th><td>{l}</td><td>{r}</td><td>{w}</td><td>{p}</td></tr>' for o, t, l, r, w, p in RES)
T = ('<p>Skill by skill, from official score reports students sent us:</p>\n<table class="cg-res"><thead><tr><th scope="col">Overall</th><th scope="col">L</th><th scope="col">R</th><th scope="col">W</th><th scope="col">S</th></tr></thead><tbody>'
     + rows + '</tbody></table>\n<p class="cg-k">L is Listening, R is Reading, W is Writing and S is Speaking.</p>\n')
m = re.search(r'<h2 id="results">.*?</ul>\n?', s, re.S); s = s[:m.end()] + T + s[m.end():]
s = s.replace('</head>', CSS + '</head>', 1); open(f, 'w', encoding='utf-8').write(s); print('score table added,', len(RES), 'rows')

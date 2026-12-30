#!/usr/bin/env python3
"""IELTS practice mock tests and Exam Booster scope, as the owner described them on 30 Dec 2026 (HELD until the owner says publish): 5 to 7 practice mock tests in Live Coaching and in Exam Booster (was 5 and 2),
and Exam Booster covers only the student's 1 or 2 weakest modules, customized (was all 4 modules). Self-Paced keeps its 2 mock tests. Run live-coaching-box.py first; works before or after ielts-live-price.py.
Titles, H1s and Google descriptions are not touched. Usage: python3 -I ielts-mocks-booster.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; N = '5 to 7'; LIVE = '<li>Unlimited essays marked</li>'
BOOST = ('<li>All 4 IELTS modules revised</li><li>Your weak areas first</li><li>Pick any class time</li><li>2 full mock tests, marked</li>',
         f'<li>Your 1 or 2 weakest modules</li><li>Classes customized for you</li><li>Pick any class time</li><li>{N} practice mocks, marked</li>')
NUM = r'(?<!to )\b(?:5|[Ff]ive)'
TEXT = [
    (r'<b>5 full mocks</b>plus', f'<b>{N} mocks</b>plus'),   # homepage, short so it stays on one line
    (r'(>)5 full-length(</td>)', rf'\g<1>{N} practice mock tests\2'), (r'PrepEve includes 5\.', f'PrepEve includes {N}.'), (r'Five complete tests; a', f'{N} practice mock tests; a'),
    (r'Up to 5 full tests under real timing', f'{N} practice mock tests under real timing'), (r'5 full-length IELTS mock tests', f'{N} IELTS practice mock tests'),
    (NUM + r' (?:full(?:-length)? )?mock tests', f'{N} practice mock tests'), (NUM + r' full(?:-length)? tests', f'{N} practice mock tests'), (NUM + r' full(?:-length)? mocks', f'{N} practice mocks'),
]
KEEP = re.compile(r'<title>.*?</title>|<h1.*?</h1>|<meta[^>]*>|<script(?! type="application/ld\+json").*?</script>', re.S)
FEES = [('10 live one-to-one hours. All 4 modules, your weak areas first, 2 full mock tests marked, a speaking mock with feedback.', f'10 live one-to-one hours on your 1 or 2 weakest modules, customized to you. {N} practice mock tests marked, a speaking mock with feedback.'),
        ('10 hours of live one-to-one revision, all 4 modules</td>', '10 hours of live one-to-one revision, your 1 or 2 weakest modules</td>'), ('Marked in your 2 mock tests</td>', 'Marked in your practice mock tests</td>'),
        ('<td data-l="Live Coaching">5</td><td data-l="Exam Booster">2, marked</td>', f'<td data-l="Live Coaching">{N}</td><td data-l="Exam Booster">{N}, marked</td>'),
        ('<td data-l="Exam Booster">Your weak areas first</td>', '<td data-l="Exam Booster">Customized to your weakest modules</td>')]
live = boost = pages = 0; count = [0] * len(TEXT)
for f in sorted(glob.glob(os.path.join(R, '**/index.html'), recursive=True)):
    p = os.path.relpath(f, R)
    if p.startswith(('docs/', 'node_modules/', 'practice-room')): continue
    s = o = open(f, encoding='utf-8').read(); held = []
    if not re.search(r'Live Coaching|PrepEve', s): continue
    s = KEEP.sub(lambda m: held.append(m.group()) or f'\x00{len(held) - 1}\x00', s)
    if 'class="cb"' in s and BOOST[0] in s:
        assert s.count(LIVE) == s.count(BOOST[0]) == 1, p
        s = s.replace(LIVE, LIVE + f'<li>{N} practice mock tests</li>').replace(*BOOST); live += 1; boost += 1
    if p == 'ielts-coaching-fees-india/index.html':
        for a, b in FEES: assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    for i, (a, b) in enumerate(TEXT): s, k = re.subn(a, b, s); count[i] += k
    s = re.sub(r'\x00(\d+)\x00', lambda m: held[int(m.group(1))], s)
    if s != o: open(f, 'w', encoding='utf-8').write(s); pages += 1
assert live == boost == 48 and all(count), (live, boost, count)
print(f'{N} practice mock tests in Live Coaching and Exam Booster on {live} pages with the boxes; {sum(count) + len(FEES)} other lines; {pages} pages in all')

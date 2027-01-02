#!/usr/bin/env python3
"""PTE pages: PrepEve's own PTE mock tests in place of "2 official PTE scored practice tests" (PUBLISHED 1 January 2027 as PR 391, do not run again).
The facts about Pearson's own free and paid tests on /pte-mock-test stay. Usage: python3 -I pte-own-mocks.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; OWN = '3 PrepEve PTE mock tests with an estimated score'
RULES = [   # (old, new, how many times on the whole site)
    ('+ 2 official scored tests<', '+ 3 PrepEve mock tests<', 10),
    ('Self-Paced course and official PTE scored practice tests.', "Self-Paced course and PrepEve's own PTE mock tests.", 1),
    ('the 22-session one-to-one plan includes 2 official PTE scored practice tests.', f'the 22-session one-to-one plan includes {OWN} in each skill.', 2),
    ('for 22 sessions with 2 official PTE scored practice tests included', f'for 22 sessions with {OWN}', 2),
    ('the 22-session plan includes 2 official PTE scored practice tests.', f'the 22-session plan includes {OWN}.', 2),
    ('and official scored practice tests to check your level.', 'and mock tests with a score to check your level.', 2),
    (' with 2 official PTE scored practice tests.', f' with {OWN}.', 1),
    ('2 official PTE scored practice tests in the 22-session plan', f'{OWN} in the 22-session plan', 2),
    ('<li>2 official PTE scored practice tests included</li>', '<li>3 PrepEve PTE mock tests with an estimated score</li>', 1),
    ('official scored practice tests and class times in your own time zone.', 'mock tests with a score and class times in your own time zone.', 2),
    ('with 2 official practice tests in the 22-session plan.', 'with PrepEve’s own PTE mock tests in the 22-session plan.', 2),
    ('<li>2 official scored practice tests</li>', '<li>3 PrepEve PTE mock tests</li>', 4),
    ('<h3>Will you take an official practice test?</h3><p>Pearson’s scored practice test uses its own scoring engine. It shows where you stand before you pay for the real test.</p><p class="b-us">2 are included in the 22-session plan, plus timed mock tests reviewed with you.</p>',
     '<h3>Will you take mock tests with a score?</h3><p>A mock test with a score shows where you stand before you pay for the real test.</p><p class="b-us">Yes. You take PrepEve’s own PTE mock tests, and timed mock tests are reviewed with you.</p>', 1),
    ('and the 22-session plan includes 2 scored practice tests made by Pearson.', f'and the 22-session plan includes {OWN}.', 2),
    ('The 22-session plan includes 2 scored practice tests made by Pearson.', f'The 22-session plan includes {OWN}.', 1),
    ('The 22-session plan also includes 2 official PTE scored practice tests.', 'In the 22-session plan, timed mock tests are also reviewed with your trainer.', 1),
    # the UAE and New Zealand pages, added on 1 January 2027
    (', with 2 official scored practice tests.', ', with 3 PrepEve PTE mock tests.', 2),
    ('22 sessions and 2 official scored practice tests for', '22 sessions and 3 PrepEve PTE mock tests for', 2),
    ('which includes 2 official scored practice tests,', 'which includes 3 PrepEve PTE mock tests,', 2),
    ('and includes 2 official scored practice tests.', 'and includes 3 PrepEve PTE mock tests.', 2),
    ('The 22-session course includes 2 scored practice tests made by Pearson.', 'The 22-session course includes 3 PrepEve PTE mock tests with an estimated score.', 1),
]
count = [0] * len(RULES); pages = 0
for f in sorted(glob.glob(os.path.join(R, 'pte*/index.html'))):
    s = o = open(f, encoding='utf-8').read()
    for i, (a, b, _) in enumerate(RULES): count[i] += s.count(a); s = s.replace(a, b)
    if s != o: open(f, 'w', encoding='utf-8').write(s); pages += 1
for (a, _, n), k in zip(RULES, count): assert k == n, (k, n, a[:90])
for f in glob.glob(os.path.join(R, 'pte*/index.html')):
    if 'pte-mock-test' not in f: assert not re.search(r'2 official|made by Pearson|official (PTE )?scored', open(f, encoding='utf-8').read()), f
print(f"PrepEve's own PTE mock tests named on {pages} PTE pages")

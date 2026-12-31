#!/usr/bin/env python3
"""Live classes are not recorded for each student (owner, 30 Dec 2026): "Watch every class again" and every other line that says a live class is recorded comes off, except on the French pages.
Classes are one-to-one at times the student picks, so there are no missed classes: the rows, questions and terms about a missed class come off too (owner, 30 Dec 2026). The French pages are not touched. Usage: python3 -I no-class-recordings.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; C = r'(?:live |one-to-one |Live Coaching )?(?:class|session)'
RULES = [
    (r'<li>Watch every class again</li>', ''),
    # a whole question or row about recordings
    (r',\s*\{\s*"@type": "Question",\s*"name": "Are PrepEve\'s live IELTS classes recorded\?",\s*"acceptedAnswer": \{\s*"@type": "Answer",\s*"text": "[^"]*"\s*\}\s*\}', ''),
    (r"<details><summary>Are PrepEve's live IELTS classes recorded\?</summary><div>[^<]*</div></details>", ''),
    (r'\n?<div><dt>(?:Class recordings|Every class recorded)</dt><dd>[^<]*</dd></div>', ''),
    (r'(<b>One-to-one</b>), every class recorded(</span>)', r'\1\2'),
    (r'\n?<tr><th scope="row">(?:Missed class|Missed a class\?|If you miss a class)</th>(?:<td[^>]*>[^<]*</td>){1,2}</tr>', ''),
    (r',\s*\{\s*"@type": "Question",\s*"name": "What if I miss a class in Riyadh because of work\?",\s*"acceptedAnswer": \{\s*"@type": "Answer",\s*"text": "[^"]*"\s*\}\s*\}', ''),
    (r'<details><summary>What if I miss a class in Riyadh because of work\?</summary><div>[^<]*</div></details>', ''),
    (r'Live video class; a recording of every class if a meeting runs late', 'Live video class'),
    # shift workers: one-to-one, at the time you pick
    (r'Recordings of every Live Coaching class let you catch up after a rotation, your writing', 'Classes are one-to-one, so you choose the time around your rotation. Your writing'),
    (r'Recordings of every Live Coaching class mean a long shift never leaves you behind; catch up afterwards, keep submitting', 'Classes are one-to-one, so you choose the time around your shifts. Keep submitting'),
    (r'; any class you cannot attend is available as a recording', ''),
    (r' Every live class is recorded, so a rotation that clashes with a class does not set you back\.', ' Classes are one-to-one, so you choose the time around your rotation.'),
    (r'<strong>Recorded classes for shift workers\.</strong> Live Coaching meets every other day, and every class is recorded\.', '<strong>Class times for shift workers.</strong> You choose the days and the times.'),
    (r' Live sessions are recorded, so if you miss a class you can catch up from the recording; missed classes are not repeated individually\.', ''),
    # part of a sentence
    (r'Live Coaching classes are recorded too, so a missed class is never lost, but trainer-marked writing', 'Trainer-marked writing'),
    (r'(Classes are live on video), every Live Coaching class is recorded, and', r'\1, and'),
    (r'(Every class is live on video) and every Live Coaching class is recorded, so', r'\1, so'),
    (r', with recordings for any class you miss|, and recordings cover any class you miss', ''),
    (r', and missed classes are recorded', ''), (r'; all classes recorded', ''), (r'(at any time you choose), and recorded\.', r'\1.'),
    (r', 5 full mocks, and (?:a recording of each class|recordings for shift weeks)', ' and 5 full mocks'),
    (r'(tests</strong>) and a recording of every class\.', r'\1.'),
    (r'\n?<li><strong>Recordings</strong> of every class for late shifts\.</li>', ''),
    (r', and a recording of each live session is kept', ''),
    (r', and your classes are recorded for you to watch again', ''),
    (rf'; every {C} is recorded', ''),
    (rf',? and (?:every|each) {C} is recorded(?: for you| in case work runs late)?(?=[.<"])', ''),
    (r', and live sessions are recorded(?: for the weeks when work wins)?', ''),
    # a whole sentence
    (r' Miss one for work and the recording is waiting\.', ''), (r' Recordings cover any you miss\.', ''), (r'<td>Anywhere in Oman, with recordings</td>', '<td>Anywhere in Oman</td>'),
    (rf' (?:Every|Each) {C} is (?:also )?recorded(?:, so [^.<"]*)?\.', ''),
    (r' Sessions are recorded,? so a (?:missed )?class [^.<"]*\.', ''),
]
LEFT = re.compile(rf'(?i)(?:every|each|live|one-to-one|coaching|missed) (?:class|classes|session|sessions) (?:is|are) (?:also )?recorded|every class again|recordings? of (?:every|each)|class recordings?|every class recorded|watch the recording|miss(?:ed)? (?:a|any)? ?class|class (?:is|are) never lost|recordings? (?:is waiting|cover)|, with recordings')
count = [0] * len(RULES); pages = []
for f in sorted(glob.glob(os.path.join(R, '**/index.html'), recursive=True)):
    p = os.path.relpath(f, R)
    if re.search(r'^docs/|^node_modules/|^practice-room|french|tef|tcf', p): continue
    s = o = open(f, encoding='utf-8').read()
    for i, (a, b) in enumerate(RULES): s, k = re.subn(a, b, s); count[i] += k
    if s != o: open(f, 'w', encoding='utf-8').write(s); pages.append(p)
    left = LEFT.search(re.sub(r'<[^>]+>', '', s)); assert not left, (p, left.group())
for (a, _), k in zip(RULES, count): assert k, ('rule matched nothing', a[:90])
print(f'"Watch every class again" off {count[0]} boxes; {sum(count[1:])} other recording lines changed; {len(pages)} pages in all')

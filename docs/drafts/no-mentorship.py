#!/usr/bin/env python3
"""HELD preview: 1-on-1 Mentorship leaves the site, Exam Booster takes its place. The homepage is left alone until the 24 January comparison.
Every line is matched exactly; the script stops if any mention is left. Usage: python3 -I no-mentorship.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; S = r'\s+'
BOOST = '10 hours of one-to-one revision classes just before your exam: all 4 modules, your weak areas first, 2 full mock tests marked and a speaking mock with feedback'
RULES = [  # (pattern, new text), most specific first
 # course cards and lists
 (r'<li><strong>1-on-1 Mentorship</strong> \(30 days\):.*?</li>', f'<li><strong>Exam Booster</strong> (quick revision): {BOOST}.</li>'),
 (r'<li><strong>One-to-one personal coaching \(1-on-1 Mentorship\):</strong>.*?</li>', f'<li><strong>Quick revision before the exam (Exam Booster):</strong> {BOOST}.</li>'),
 (r'<li><strong>Priority feedback within 4 hours on 1-on-1 Mentorship\.</strong>.*?</li>', '<li><strong>Exam soon? Exam Booster.</strong> 10 hours of one-to-one revision, with your weak areas first and 2 full mock tests marked.</li>'),
 (r'<li><strong>1-on-1 Mentorship with feedback within 4 hours\.</strong>.*?</li>', '<li><strong>Exam Booster before your test.</strong> 10 hours of one-to-one revision at class times you pick, with your weak areas first.</li>'),
 (r'<li><strong>1-on-1 Mentorship\.</strong> Alternate-day.*?</li>', '<li><strong>Exam Booster.</strong> Exam soon? 10 hours of one-to-one revision, with a speaking mock and feedback.</li>'),
 (r'<li>1-on-1 Mentorship adds a dedicated coach and priority feedback within 4 hours\.</li>', '<li>Exam soon? Exam Booster is 10 hours of one-to-one revision, with your weak areas first.</li>'),
 (r'<strong>WhatsApp access to trainers, and feedback within 4 hours on 1-on-1 Mentorship\.</strong>', '<strong>WhatsApp access to trainers.</strong>'),
 # tables
 (r'<tr><td><strong>1-on-1 Mentorship</strong></td><td>Tight deadlines or a specific gap</td><td>.*?</td>', '<tr><td><strong>Exam Booster</strong></td><td>Your exam is close and you want a quick revision</td><td>10 hours of one-to-one revision classes, all 4 modules, 2 full mock tests marked, speaking mock with feedback</td>'),
 (r'<tr><th scope="row">1-on-1 Mentorship</th><td>On request \(30 days\)</td><td>.*?</td>', f'<tr><th scope="row">Exam Booster</th><td>On request (10 hours)</td><td>{BOOST[0].upper() + BOOST[1:]}.</td>'),
 (r'One-to-one personal coaching <span>1-on-1 Mentorship</span>', 'Quick revision before the exam <span>Exam Booster</span>'),
 (r'<tr><td>IELTS 1-on-1 Mentorship \(30-day program\)</td>', '<tr><td>IELTS Exam Booster (10 hours of revision classes)</td>'),
 (r'<th scope="row">High \(1-on-1 mentorship\)</th>', '<th scope="row">High (one-to-one coaching)</th>'),
 (r'<th scope="col">1-on-1 Mentorship</th>', '<th scope="col">Exam Booster</th>'),
 # sentences
 (r'Yes, for Academic or General Training and any target band\. 1-on-1 Mentorship gives you.*?It includes everything in Live Coaching\.', 'Yes, for Academic or General Training and any target band. Every live class is one student and one trainer. Live Coaching gives you about 22 hours over 30 days, with every essay marked, 1-on-1 speaking mocks and 5 full mock tests. If your exam is close, Exam Booster gives you 10 hours of one-to-one revision.'),
 (r'If you join Live Coaching or 1-on-1 Mentorship, the Self-Paced course is included\.', 'If you join Live Coaching, the Self-Paced course is included.'),
 (r'(For Live Coaching and) 1-on-1 Mentorship(, a counsellor shares the current fees on a call or on WhatsApp\.) Each (?:plan runs for 30 days|is a 30-day program)\.', r'\1 Exam Booster\2 Self-Paced and Live Coaching run for 30 days.'),
 (r'Live Coaching and 1-on-1 Mentorship include 1-on-1 speaking mock interviews with a trainer', 'Live Coaching and Exam Booster both include speaking mocks with a trainer'),
 (r'Live Coaching includes unlimited writing evaluations, and 1-on-1 Mentorship adds priority feedback within 4 hours\.', 'Live Coaching includes unlimited writing evaluations. In Exam Booster, a trainer marks your 2 full mock tests.'),
 (r'(essays are marked by a trainer between your one-to-one sessions); on 1-on-1 Mentorship you get priority feedback within 4 hours\.', r'\1.'),
 (r'1-on-1 Mentorship adds a dedicated coach and feedback within 4 hours\.', 'If your exam is close, Exam Booster is 10 hours of one-to-one revision.'),
 (r'If your schedule is very irregular, 1-on-1 Mentorship adds a dedicated coach and a custom study plan\.', 'If your exam is close, Exam Booster is 10 hours of one-to-one revision at class times you pick.'),
 (r', and 1-on-1 Mentorship is there if you need every session built around your gap\.', '. If your exam is close, Exam Booster is 10 hours of one-to-one revision with your weak areas first.'),
 (r'1-on-1 Mentorship adds priority feedback within 4 hours\.', 'If your exam is close, Exam Booster is 10 hours of one-to-one revision with 2 full mock tests marked.'),
 (r'1-on-1 mentorship with a dedicated coach and recorded classes\.', 'a quick one-to-one revision course before the exam, and recorded classes.'),
 (r'Live one-to-one classes with a trainer, 1-on-1 mentorship with a dedicated coach, or recorded classes', 'Live one-to-one classes with a trainer, a quick one-to-one revision course before the exam, or recorded classes'),
 (r'; 1-on-1 mentorship with a dedicated coach; self-paced recorded course', '; quick one-to-one revision before your exam; self-paced recorded course'),
 (r'also 1-on-1 mentorship with a dedicated coach and a self-paced course', 'also a quick one-to-one revision course before the exam (Exam Booster) and a self-paced course'),
 (r'a dedicated coach with priority feedback within 4 hours \(1-on-1 Mentorship\)', '10 hours of one-to-one revision before the exam, with 2 marked mock tests (Exam Booster)'),
 (r'"name": "IELTS 1-on-1 Mentorship",(\s*)"description": "[^"]*"', lambda m: f'"name": "IELTS Exam Booster",{m.group(1)}"description": "{BOOST[0].upper() + BOOST[1:]}."'),
 (r'1-on-1 mentorship costs(?= (?:the )?most)', 'one-to-one coaching costs'), (r'live group classes cost more, and 1-on-1 mentorship', 'live group classes cost more, and one-to-one coaching'),
 (r'Live Coaching vs 1-on-1 Mentorship', 'Live Coaching vs Exam Booster'),
 (r'\(Self-Paced, Live Coaching and 1-on-1 Mentorship\)', '(Self-Paced, Live Coaching and Exam Booster)'),
 (r'1-on-1 Mentorship are priced separately', 'Exam Booster are priced separately'),
 (r'(Live Coaching(?: \(unlimited trainer-marked writing\))?,? and) (?:1-on-1 )?Mentorship', r'\1 Exam Booster'), (r'"name": "1-on-1 Mentorship"', '"name": "Exam Booster"')]
def cols(s, cap, new):
    """last column of a plan table"""
    m = re.search(rf'<table[^>]*><caption[^>]*>{cap}</caption>.*?</table>', s, re.S); assert m, cap; t = m.group()
    for k, v in new.items():
        t, n = re.subn(rf'(<th scope="row">{k}</th>.*<td>).*?(</td></tr>)', lambda x: x.group(1) + v + x.group(2), t); assert n == 1, (cap, k)
    return s.replace(m.group(), t)
n = 0
for f in sorted(glob.glob(R + '/**/index.html', recursive=True)) + [R + '/llms.txt', R + '/404.html']:
    p = os.path.relpath(f, R)
    if p == 'index.html' or p.startswith(('docs/', '.')): continue
    s = o = open(f, encoding='utf-8').read()
    if not re.search('mentorship', s, re.I): continue
    if p.startswith('online-ielts-coaching-india'): s = cols(s, 'PrepEve online IELTS coaching plans', {'Duration': '10 hours, before your exam', 'Teaching': '1-on-1 revision classes, all 4 modules, weak areas first', 'Writing': 'Marked in your mock tests', 'Speaking': 'Speaking mock with feedback', 'Self-Paced course': '—', 'Mock tests': '2 full-length, marked', 'Support': 'WhatsApp doubt support'})
    if p.startswith('ielts-coaching-fees-india'): s = cols(s, 'What each PrepEve IELTS plan includes', {'Teaching': '10 hours of one-to-one revision classes, all 4 modules', 'Writing': 'Marked in your mock tests', 'Speaking': 'Speaking mock with feedback', 'Full mock tests': '2, marked', 'Study plan': 'Your weak areas first'})
    if p.startswith('ielts-self-paced-course'):
        s = cols(s, 'PrepEve IELTS plans compared', {'Lessons': '10 hours of one-to-one revision classes', 'Writing': 'Marked in your mock tests', 'Speaking': 'Speaking mock with feedback', 'Mock tests': '2 full-length, marked', 'Support': 'Trainer support on WhatsApp'})
        a = 'All three plans are for Academic or General Training and run for 30 days.'; assert a in s; s = s.replace(a, 'All three plans are for Academic or General Training. Self-Paced and Live Coaching run for 30 days, and Exam Booster is 10 hours of revision before your exam.')
    for a, b in RULES: s = re.sub(a, b, s, flags=re.S if '.*?' in a else 0)
    left = re.findall(r'.{50}mentorship.{40}', s, re.I | re.S); assert not re.search('mentorship', s, re.I), (p, left[:3])
    if re.search(r'"dateModified"', s): pass
    open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, 'files: Mentorship replaced by Exam Booster (homepage unchanged)')

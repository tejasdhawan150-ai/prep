#!/usr/bin/env python3
"""IELTS Live Coaching as the owner described it on 30 Dec 2026 (HELD until the owner says publish): 22 hours, start any day, any number of weeks up to 2 months, classes customized to the student's weak areas, up to 3 extra classes without asking,
recordings of the IELTS course and of the Effective Communication and Grammar course, and 6 months of access to the recorded courses in place of 30 days. No prices here (ielts-live-price.py runs after this).
Not touched: titles, H1s, Google descriptions, 1-on-1 Mentorship (still 30 days), PTE, CELPIP and French. Usage: python3 -I live-coaching-box.py <site>"""
import glob, os, re, sys
R = sys.argv[1]
LIST = ('<li>Start any day, any class time</li><li>Any number of weeks, up to 2\u00a0months</li><li>Customized classes: more on your weaknesses, less on your strengths</li><li>Unlimited essays marked</li>'
        '<li>Up to 3 extra classes free if you need them, no need to ask</li><li><b>IELTS course recordings, for 6\u00a0months</b></li><li><b>Effective Communication and Grammar course, for 6\u00a0months</b></li>')
BOX = [(r'(1-on-1|One-to-one) with a trainer, for 30 days', r'\1 with a trainer'),
       (r'<li>Pick any class time</li>(?:<li>Watch every class again</li>)?<li>Unlimited essays marked</li><li>5 full mocks, speaking mocks</li><li><b>Self-Paced course included</b></li>', LIST)]
W = 'over any number of weeks, up to 2 months'; F = 'Any number of weeks, up to 2 months'; SIX = '6 months'
PLANS = f'You can take Live Coaching {W}. Self-Paced is open for {SIX}, and 1-on-1 Mentorship runs for 30 days.'
TEXT = [
    # Live Coaching: up to 2 months
    (r'(Live Coaching(?:</strong>)?) \(30 days\)((?::| gives you)) alternate-day (live sessions of 1\.5 hours|1\.5-hour sessions)', r'\1 (22 hours, within 2 months)\2 \3 on the days you choose'),
    (r'Live Coaching \(30 days\)', 'Live Coaching (22 hours, within 2 months)'),
    (r'Live Coaching and Self-Paced run for 30 days, and Exam Booster is 10 hours', f'Live Coaching is 22 hours within 2 months, Self-Paced is open for {SIX}, and Exam Booster is 10 hours'),
    (r'(about 22 hours of live teaching) in 30 days', r'\1 within 2 months'),
    (r'Live Coaching runs about every other day for 30 days\. That is about 15 classes', 'Live Coaching is about 15 classes'),
    (r'<td data-l="Live Coaching">30 days</td>', f'<td data-l="Live Coaching">{F}</td>'),
    (r'<td data-l="Fee">On WhatsApp \(30 days\)</td>', '<td data-l="Fee">On WhatsApp (22 hours)</td>'),
    (r'All three plans are for Academic or General Training and run for 30 days\.', 'All three plans are for Academic or General Training. ' + PLANS),
    (r'(?:Each plan runs for 30 days|Each is a 30-day program)\.', PLANS),
    (r'(<td>)30-day access(</td><td>)30 days(</td>)', rf'\g<1>6-month access\g<2>{F}\g<3>'),
    (r'What does the 30-day (IELTS )?course cover\?', r'What does the \1course cover?'), (r'What the 30 days cover', 'What the course covers'),
    (r'30-day intensive: alternate-day live one-to-one sessions of 1\.5 hours', '22 hours within 2 months: live one-to-one sessions of 1.5 hours'),
    (r'Alternate-day live one-to-one sessions \(1\.5 hrs\) at times you choose(.{0,120}?) · 30 days', r'Live one-to-one sessions (1.5 hrs) on days and times you choose\1 · up to 2 months'),
    (r'(<th scope="row">Length</th><td>)30 days(</td></tr>\s*<tr><th scope="row">Live teaching)', rf'\g<1>{F}\g<2>'),
    (r'("name": "IELTS Live Coaching",(?:(?!"name": "IELTS).)*?"courseWorkload": ")P30D', r'\1PT22H'),
    (r'(15 (?:one-to-one )?(?:live )?classes[^.<"]{0,12}(?:\.5)? hours|22 hours of (?:live )?(?:classes|teaching)|live classes) (?:over|in) 30 days', rf'\1 {W}'),
    (r'(1\.5 hours at a time) over 30 days', rf'\1 {W}'), (r'(5 full-length mock tests) over 30 days', r'\1'),
    (r'\ba 1\.5-hour live (one-to-one )?(session|class) every other day for 30 days', lambda m: f'1.5-hour live {m.group(1) or ""}{m.group(2)}{"es" if m.group(2) == "class" else "s"} on the days you choose, within 2 months'),
    (r'every other day for 30 days(?!, with a study plan)', 'on the days you choose, within 2 months'),
    (r'30-day live online IELTS course', 'Live online IELTS course'), (r'The 30-day Live Coaching course', 'The Live Coaching course'), (r'30-day live (online )?course', r'live \1course'),
    (r'runs for 30 days (on|in) ([A-Z][A-Za-z ]*?(?:time|Time)(?: \(GST\))?)', r'runs for up to 2 months \1 \2'), (r'(<p>Live Coaching) runs for 30 days', r'\1 runs for up to 2 months'),
    (r'<dd>30 days, live online', f'<dd>{F}, live online'), (r'<dd>30 days of one-to-one live classes', '<dd>22 hours of one-to-one live classes'),
    (r'<p>Over 30 days you get around 15 one-to-one live classes', '<p>You get around 15 one-to-one live classes'), (r'PrepEve, 30 days online', 'PrepEve, online'),
    # Self-Paced: 6 months of access
    (r'(one-time payment, for |recorded, for )30 days', r'\g<1>6 months'), (r'(30 recorded lectures[^<]{0,90} · )30 days', r'\g<1>6 months'),
    (r'(₹4,999(?:</span>)?) \(30 days\)', r'\1 (6 months)'), (r'(<td data-l="Self-Paced">)30 days(</td>)', r'\g<1>6 months\g<2>'),
    (r'30-day access', '6-month access'), (r'30 days of access', '6 months of access'), (r'(?<=[">])30 days from when you start', '6 months from when you start'),
    (r'30 days((?:</[a-z]+>|<[a-z][^>]*>|\s)+of access)', r'6 months\1'),
]
KEEP = re.compile(r'<title>.*?</title>|<h1.*?</h1>|<meta[^>]*>|<script(?! type="application/ld\+json").*?</script>', re.S)
boxes = 0; count = [0] * len(TEXT); pages = 0
def write(p, s): open(os.path.join(R, p), 'w', encoding='utf-8').write(s)
def read(p): return open(os.path.join(R, p), encoding='utf-8').read()
for f in sorted(glob.glob(os.path.join(R, '**/index.html'), recursive=True)):
    p = os.path.relpath(f, R)
    if p in ('index.html', 'refund/index.html', 'terms/index.html') or p.startswith(('docs/', 'node_modules/', 'practice-room')) or re.search(r'pte|celpip|french|tef|tcf', p): continue
    s = o = read(p); held = []
    if 'Live Coaching' not in s and 'Self-Paced' not in s: continue
    s = KEEP.sub(lambda m: held.append(m.group()) or f'\x00{len(held) - 1}\x00', s)
    for a, b in BOX: s, k = re.subn(a, b, s); boxes += k
    if LIST in s: assert s.count('.cb li{white-space:nowrap}') == 1, p; s = s.replace('.cb li{white-space:nowrap}', '')   # longer lines may wrap on a computer
    for i, (a, b) in enumerate(TEXT):
        s, k = re.subn(a, b, s, flags=re.S if 'courseWorkload' in a else 0); count[i] += k
    s = re.sub(r'\x00(\d+)\x00', lambda m: held[int(m.group(1))], s)
    if s != o: write(p, s); pages += 1
# homepage, refund and terms: only the facts that change
def fact(p, rules):
    s = read(p)
    for a, b, n in rules: assert s.count(a) == n, (p, s.count(a), a); s = s.replace(a, b)
    write(p, s)
fact('index.html', [('<b>22 hours</b>of live one-to-one teaching in 30 days', '<b>22 hours</b>of live one-to-one teaching, within 2\u00a0months', 1), ('with 30-day access', 'with 6-month access', 2),
                    ('>30-day access · One-time payment', '>6-month access · One-time payment', 1), ('30-day intensive · Trainer marks all your work', 'Up to 2 months · Trainer marks all your work', 1)])
fact('refund/index.html', [('IELTS Self-Paced (30-day access)', 'IELTS Self-Paced (6-month access)', 1), ('IELTS Live Coaching (30-day intensive)', 'IELTS Live Coaching (22 hours, within 2 months)', 1)])
fact('terms/index.html', [('30-day access for Self-Paced', '6-month access for Self-Paced', 1)])
fact('llms.txt', [('live one-to-one classes with a trainer, 1.5 hours every other day for 30 days (Live Coaching)', f'live one-to-one classes with a trainer, 22 hours {W} (Live Coaching)', 1)])
for (a, _), k in zip(TEXT, count):
    if not k: print('note, no match:', a[:80])
assert boxes == 96, boxes
print(f'new Live Coaching box on {boxes // 2} pages; {sum(count)} other lines; {pages} pages + homepage, refund, terms, llms.txt')

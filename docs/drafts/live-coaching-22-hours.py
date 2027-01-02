#!/usr/bin/env python3
"""IELTS Live Coaching: say "22 hours of live coaching" instead of "15 classes of 1.5 hours" and "alternate-day sessions of 1.5 hours" (owner, 30 Dec 2026; HELD until the owner says publish).
1-on-1 Mentorship lines, blog examples, titles, H1s and Google descriptions are not touched. Run live-coaching-box.py first. Usage: python3 -I live-coaching-22-hours.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; H = '22 hours of live coaching'; O = '22 hours of live one-to-one coaching'; W = 'over any number of weeks, up to 2 months'; C = r'15 (?:live )?(?:one-to-one )?(?:live )?(?:classes|sessions) of 1\.5 hours'
TEXT = [
    (r'22 hours within 2 months: live one-to-one sessions of 1\.5 hours, at times', f'{O} within 2 months, at times'), (r'Live one-to-one sessions \(1\.5 hrs\) on days', f'{O} on days'),
    (r'live sessions of 1\.5 hours on the days you choose', 'live one-to-one classes on the days you choose'), (r'1\.5-hour sessions on the days you choose', 'live one-to-one classes on the days you choose'),
    (r'\b1\.5-hour live classes on the days you choose, within 2 months \(about 15\)', f'{H} on the days you choose, within 2 months'),
    (r'\b1\.5-hour live (?:one-to-one )?(?:sessions|classes) on the days you choose', f'{O} on the days you choose'),
    (r'Alternate-day live sessions of 1\.5 hours, where', f'{H} on the days you choose, where'), (r'Alternate-day live sessions \(1\.5 hrs(?: each)?\)', O), (r'Alternate-day 1\.5-hour live classes you join', '22 hours of live classes you join'),
    (r'Alternate-day 1\.5-hour (</?[a-z]+>)?classes', r'22 hours of live \1classes'), (r'alternate-day 1\.5-hour sessions at times agreed', '22 hours of live classes at times agreed'), (r'Fully online, alternate-day sessions of 1\.5 hours\.', f'Fully online, {H}.'),
    (r'meets on alternate days for 1\.5 hours, in the evening', 'gives you 22 hours of live classes on the days you choose, in the evening'), (r'runs alternate-day sessions of 1\.5 hours, with evening and weekend classes', 'gives you 22 hours of live classes on the days you choose, evenings and weekends too'),
    (r'A 1\.5-hour live session from home', 'A live session from home'), (r', with alternate-day sessions of 1\.5 hours, 1-on-1 speaking mocks and', ', with 1-on-1 speaking mocks and'),
    (r'one-to-one live sessions of 1\.5 hours every other day at times', f'{O} at times'), (r'\ba 1\.5-hour (?:live )?class every other day', f'{H} on the days you choose'),
    (r'\bYou get around 15 one-to-one live classes \(about 22 hours\)', 'You get 22 hours of one-to-one live coaching'), (r'gives you a month of one-to-one live classes at times you choose \(Gulf Standard Time\), about 15 sessions of 90 minutes \(around 22 hours\)', 'gives you 22 hours of one-to-one live coaching at times you choose (Gulf Standard Time)'),
    (r'About 22 hours: 15 or so sessions of 90 minutes', H), (r'About 22 hours: ' + C, H), (r'About 22 \(' + C + r' (over [^)<]*)\)', r'22 hours, \1'), (r'About ' + C + r'(</strong>)? \((?:~|around |roughly )22 hours(?: with a trainer)?\)', lambda m: O + (m.group(1) or '')),
    (r'About 22 hours(, which covers| covering) the whole IELTS syllabus: ' + C, lambda m: f'{O}{m.group(1)} the whole IELTS syllabus,'),
    (r'about (22 hours of live (?:classes|teaching) over any number of weeks, up to 2 months) \(' + C + r'\)(?= at )', r'\1,'), (r'about (22 hours of live (?:classes|teaching) over any number of weeks, up to 2 months) \(' + C + r'\)', r'\1'), (C + r' (over any number of weeks, up to 2 months) \(about 22 hours\)', rf'{H} \1'), (C + r' \(about 22 hours\)', O),
    (C + r', about 22 hours\.', f'{O}.'), (r'Live Coaching is about 15 classes, or roughly 22 hours of live teaching', 'Live Coaching is 22 hours of live classes'), (r'Live Coaching has about ' + C + r' over any number of weeks, up to 2 months, roughly 22 hours with a trainer', f'Live Coaching has 22 hours of live classes with a trainer {W}'),
    (r'1\.5 hours at a time over any number of weeks, up to 2 months \(about 22 hours\) at times', f'22 hours {W}, at times'), (r'live one-to-one teaching: ' + C + ' ', 'live one-to-one teaching '), (r'a live course of about 15 classes', 'a live course of 22 hours'),
    (r'within 2 months \(about 15 sessions of 1\.5 hours\)', f'within 2 months ({H})'), (r'About ' + C + r' across the month\.', f'{H}, within 2 months.'), (r'Live Coaching is ' + C, f'Live Coaching is {O}'), (r'one student per class: ' + C, f'one student per class: {H}'),
    (r'in ' + C, f'in {O}'), (r'[Aa]bout ' + C, H), (C, O),
    (r'(Live Coaching (?:meets|runs)) (?:every other day|on alternate days)( outside)?', lambda m: f'{m.group(1)} on the days you choose' + (', outside' if m.group(2) else '')),
]
KEEP = re.compile(r'<title>.*?</title>|<h1.*?</h1>|<meta[^>]*>|<script(?! type="application/ld\+json").*?</script>', re.S)
count = [0] * len(TEXT); pages = 0
for f in sorted(glob.glob(os.path.join(R, '**/index.html'), recursive=True)):
    p = os.path.relpath(f, R)
    if p.startswith(('docs/', 'node_modules/', 'practice-room')) or re.search(r'pte|celpip|french|tef|tcf', p): continue
    s = o = open(f, encoding='utf-8').read(); held = []
    if 'PrepEve' not in s: continue
    s = KEEP.sub(lambda m: held.append(m.group()) or f'\x00{len(held) - 1}\x00', s)
    for i, (a, b) in enumerate(TEXT): s, k = re.subn(a, b, s); count[i] += k
    s = re.sub(r'\x00(\d+)\x00', lambda m: held[int(m.group(1))], s)
    assert not re.search(r'15 (?:or so )?(?:live )?(?:one-to-one )?(?:live )?(?:classes|sessions)', s), p
    if s != o: open(f, 'w', encoding='utf-8').write(s); pages += 1
for (a, _), k in zip(TEXT, count):
    if not k: print('note, no match:', a[:90])
print(f'"22 hours of live coaching" in {sum(count)} lines on {pages} pages')

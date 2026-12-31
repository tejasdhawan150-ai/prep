#!/usr/bin/env python3
"""HELD preview: on the homepage the Live Coaching course is called 1-on-1 Mentorship. Same course, price and facts; only the name, and the small line under it.
Usage: python3 -I home-mentorship-name.py <site>"""
import os, re, sys
F = os.path.join(sys.argv[1], 'index.html'); s = o = open(F, encoding='utf-8').read()
def one(a, b, n):
    global s
    assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
one('<h3>Live Coaching</h3><p>1-on-1 with a trainer</p>', '<h3>1-on-1 Mentorship</h3><p>Live classes with a trainer</p>', 1)
one('join%20Live%20Coaching%20for%20IELTS', 'join%201-on-1%20Mentorship%20for%20IELTS', 1)
one('What you get with Live Coaching', 'What you get with 1-on-1 Mentorship', 1)
one('Live Coaching', '1-on-1 Mentorship', 6)   # three answers, on the page and in the page data
for t in (r'<title>.*?</title>', r'<h1.*?</h1>', r'<meta name="description"[^>]*>', r'<form.*?</form>'): assert re.findall(t, s, re.S) == re.findall(t, o, re.S), t
open(F, 'w', encoding='utf-8').write(s); print('homepage: course is called 1-on-1 Mentorship')

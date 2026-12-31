#!/usr/bin/env python3
"""City pages: add 'Classes recorded to watch again' to the Live Coaching box. Usage: python3 -I recorded-line.py <site>   (HELD)"""
import glob, os, sys
A = '<li>Class times whenever you want</li>'; B = A + '<li>Classes recorded to watch again</li>'; n = 0
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'ielts-coaching-*/index.html'))):
    s = open(f, encoding='utf-8').read()
    if s.count(A) == 1 and B not in s: open(f, 'w', encoding='utf-8').write(s.replace(A, B)); n += 1
print(n, 'pages')

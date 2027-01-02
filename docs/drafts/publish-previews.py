#!/usr/bin/env python3
"""PUBLISHED 1 January 2027 (PR 388), do not run again. HELD until the owner says yes. Runs the approved drafts of 1 January 2027 together, in the right order.
Edit PARTS to leave one out. Usage: python3 -I publish-previews.py <site>"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); R = sys.argv[1]
PARTS = ['guides', 'crs', 'delf', 'pte-core', 'prices']
FILES = {'guides': ['low-pages-a.py', 'low-pages-b.py', 'low-pages-c.py', 'low-pages-d.py'], 'crs': ['crs-calculator-update.py'], 'delf': ['delf-coaching-page.py'], 'pte-core': ['pte-core-page.py'], 'prices': ['nine-prices.py']}
for p in PARTS:
    for f in FILES[p]:
        f = os.path.join(HERE, f)
        if p == 'prices':                                                   # the homepage and all other pages; the country pages are already live
            s = open(f, encoding='utf-8').read(); assert s.count('PART = "country"\n') == 1
            f = os.path.join(tempfile.mkdtemp(), 'rest.py'); open(f, 'w', encoding='utf-8').write(s.replace('PART = "country"\n', 'PART = "rest"\n'))
        subprocess.run([sys.executable, '-I', f, R], check=True, env={**os.environ, 'TZ': 'Asia/Kolkata'})      # page dates in India time

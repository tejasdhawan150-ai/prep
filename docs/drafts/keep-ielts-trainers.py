#!/usr/bin/env python3
"""Cleaner IELTS coaching page: Jennifer and Ashna keep exactly the words that are live today (owner, 25 Dec)."""
import re, subprocess, sys, os
R = sys.argv[1]; f = os.path.join(R, 'online-ielts-coaching-india/index.html'); s = open(f, encoding='utf-8').read()
live = subprocess.run(['git', '-C', R, 'show', 'HEAD:online-ielts-coaching-india/index.html'], capture_output=True, text=True, check=True).stdout
for n in ('Jennifer', 'Ashna'):
    pat = rf'<b>{n}</b><span>.*?</span><p>.*?</p></div></div>'; old, new = re.search(pat, s, re.S).group(), re.search(pat, live, re.S).group(); assert s.count(old) == 1
    s = s.replace(old, new.replace('1-on-1', '<span class="nw">1-on-1</span>'))
open(f, 'w', encoding='utf-8').write(s); print('IELTS trainers keep the live wording')

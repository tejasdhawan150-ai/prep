"""PUBLISHED on the owner's yes, 31 Dec 2026, do not run again: the fee box on three French pages says "Experienced trainers", no names.
Usage: python3 -I experienced-trainers.py <site folder>   (clean copy of main)"""
import sys, os
R = sys.argv[1]
OLD = '<div><dt>Samuel or Ritika as your trainer</dt><dd>Samuel is a native French speaker with 6 years of experience. Ritika has C1-level French and 7 years of experience.</dd></div>'
NEW = '<div><dt>Experienced trainers</dt><dd>Your trainer has 6 to 7 years of experience teaching French and preparing students for TEF and TCF Canada.</dd></div>'
for p in ('online-french-classes', 'french-online-coaching', 'tef-canada-coaching'):
    f = os.path.join(R, p, 'index.html'); s = open(f, encoding='utf-8').read()
    assert s.count(OLD) == 1, (p, s.count(OLD))
    open(f, 'w', encoding='utf-8').write(s.replace(OLD, NEW)); print(p, 'done')

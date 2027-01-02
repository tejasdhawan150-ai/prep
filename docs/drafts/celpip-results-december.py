"""PUBLISHED 2 January 2027 (PR 396), do not run again. Adds "(updated December 2026)" to the CELPIP results heading, same wording as the scorecards on the other course pages.
Run: python3 -I celpip-results-december.py <site root>. Running it twice changes nothing."""
import sys
R=sys.argv[1].rstrip('/'); n=0
A='<h2 id="results-h">CELPIP results of our students</h2>'; B='<h2 id="results-h">CELPIP results of our students (updated December 2026)</h2>'
for p in ('celpip','celpip-preparation-course'):
    f=f'{R}/{p}/index.html'; h=open(f,encoding='utf8').read()
    if B in h: continue
    assert h.count(A)==1; open(f,'w',encoding='utf8').write(h.replace(A,B)); n+=1
print(f'changed {n} pages')

#!/usr/bin/env python3
"""Remove 'No calls, no spam. We reply only on WhatsApp.' from every form and the four mock-test start pages. Usage: python3 -I no-calls-line.py <site>"""
import glob, os, re, subprocess, sys
R = sys.argv[1]; J = os.path.join(R, 'assets/js/prepeve.js'); s = open(J, encoding='utf-8').read()
s, n = re.subn(r"    var safe = document\.createElement\('p'\);\n    safe\.className = 'lb-safe'; safe\.textContent = '[^']*';\n    hint\.parentNode\.insertBefore\(safe, hint\.nextSibling\);\n", '', s); assert n == 1
a = "Most people who start a form never finish it, often for fear of sales calls. Say plainly that we only\n       message on WhatsApp, and offer WhatsApp in one tap as an equal choice next to the form button."; assert s.count(a) == 1
s = s.replace(a, "Most people who start a form never finish it, so offer WhatsApp in one tap as an equal choice\n       next to the form button."); open(J, 'w', encoding='utf-8').write(s)
pages = 0
for f in glob.glob(os.path.join(R, '*-mock-test/start/index.html')):
    t = open(f, encoding='utf-8').read(); u = t.replace('<p class="ok">&#10003; No calls, no spam. We reply only on WhatsApp.</p>\n', '')
    if u != t: open(f, 'w', encoding='utf-8').write(u); pages += 1
assert pages == 4, pages
subprocess.run(['bash', 'scripts/bump-assets.sh'], cwd=R, check=True, stdout=subprocess.DEVNULL)   # the site's own tool sets the new file version on every page
left = [f for f in glob.glob(os.path.join(R, '**/*.html'), recursive=True) + [J] if 'No calls, no spam' in open(f, encoding='utf-8').read()]; assert not left, left
print('line removed from the shared form and', pages, 'mock-test start pages')

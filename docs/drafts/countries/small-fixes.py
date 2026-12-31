#!/usr/bin/env python3
"""Small live corrections (HELD). Buttons on Gulf and Canadian pages stop sending people abroad to rupee prices; three wording slips. Usage: python3 -I small-fixes.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; rd = lambda p: open(p, encoding='utf-8').read()
def wr(p, t): open(p, 'w', encoding='utf-8').write(t)
P = lambda x: os.path.join(R, x, 'index.html'); n1 = n2 = n3 = 0
for c in ['uae', 'qatar', 'kuwait', 'oman', 'bahrain', 'saudi-arabia', 'canada']:
    f = P('ielts-coaching-' + c); s = rd(f); assert 'id="enquiry"' in s
    t = re.sub(r'<a href="/online-ielts-coaching-india(?:\?cc=\d+)?"( class="btn btn-primary[^"]*" data-cta="(?:nav|mnav|[a-z-]*end-lead)")', lambda m: f'<a href="{"/book-demo" if chr(34) + "mnav" in m.group(1) else "#enquiry"}"' + m.group(1), s)
    n1 += t != s; wr(f, t)
for c in ['toronto', 'calgary', 'edmonton', 'surrey', 'winnipeg']:
    f = P('ielts-coaching-' + c); s = rd(f); a = '<a href="/online-ielts-coaching-india">How our online IELTS coaching works</a>'; assert s.count(a) == 1 or '/ielts-coaching-canada">Online IELTS classes in Canada' in s, c
    t = s.replace(a, '<a href="/ielts-coaching-canada">Online IELTS classes in Canada</a>'); n2 += t != s; wr(f, t)
for f in glob.glob(os.path.join(R, '*/index.html')):
    s = rd(f); t = s.replace('%20and%20My%20IELTS%20exam', '%20and%20my%20IELTS%20exam')
    if t != s: n3 += 1; wr(f, t)
for p, a, b in [('refund', 'Shared on WhatsApp, based on your level and batch', 'Shared on WhatsApp, based on your level'), ('online-ielts-coaching-india', 'in live classes or one-to-one.', 'in live one-to-one classes.')]:
    f = P(p); s = rd(f); assert s.count(a) == 1 or b in s, p; wr(f, s.replace(a, b))
print('buttons fixed on', n1, 'pages; city links', n2, '; message wording', n3)

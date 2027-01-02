#!/usr/bin/env python3
"""PTE Australia page: prices in the three plan boxes, same layout as the UAE page. Usage: pte-australia-prices.py <site>"""
import sys, pathlib, json, re
f = pathlib.Path(sys.argv[1]) / 'pte-coaching-australia' / 'index.html'
t = f.read_text()
if '<b>AUD\u00a0420</b>' in t:
    print('0 pages changed'); sys.exit()
S = '%20Please%20share%20'
R = [
 ('<div class="cb-n"><b>22 sessions</b><span>live, just you and your trainer</span></div>',
  '<div class="cb-n"><b>AUD\u00a0420</b><span><strong>22 sessions</strong>, live and one-to-one</span></div>', 1),
 ('<div class="cb-n"><b>10 sessions</b><span>live, just you and your trainer</span></div>',
  '<div class="cb-n"><b>AUD\u00a0200</b><span><strong>10 sessions</strong>, live and one-to-one</span></div>', 1),
 ('<div class="cb-n"><b>Every task type</b><span>in recorded lessons, any time</span></div><ul><li>Strategies for all four skills</li><li>WhatsApp for questions</li><li>One-time payment</li>',
  '<div class="cb-n"><b>AUD\u00a0110</b><span><strong>One-time payment</strong></span></div><ul><li>Recorded lessons on every task type</li><li>Strategies for all four skills</li><li>WhatsApp for questions</li>', 1),
 (S + 'the%20fee%20and%20class%20times.', S + 'the%20class%20times.', 2),
 ('I%20want%20the%20PTE%20Self-Paced%20course.' + S + 'the%20price.', 'I%20want%20to%20start%20the%20PTE%20Self-Paced%20course.', 1),
 # the cost answer, on the page and in its data
 ('It depends on the plan you pick: 22 sessions, 10 sessions or the recorded Self-Paced course. We tell you on WhatsApp, usually in 5 to 15 minutes. The first class is free.',
  'At PrepEve, 22 one-to-one sessions cost AUD\u00a0420 and 10 sessions cost AUD\u00a0200. Both include the recorded Self-Paced course, which costs AUD\u00a0110 on its own. The first class is free.', 2),
 ('"dateModified": "2026-12-26"', '"dateModified": "2027-01-02"', 1),
]
for a, b, n in R:
    assert t.count(a) == n, (t.count(a), n, a[:80]); t = t.replace(a, b)
U = 'https://www.prepeve.com/pte-coaching-australia'
offers = ',\n'.join('    {\n     "@type": "Offer",\n     "name": "%s",\n     "price": "%s",\n     "priceCurrency": "AUD",\n     "url": "%s#courses"\n    }' % (n, p, U)
    for n, p in (('PTE Complete: 22 one-to-one sessions', 420), ('PTE Starter: 10 one-to-one sessions', 200), ('PTE Self-Paced course', 110)))
a = '"serviceType": "Online PTE Academic coaching",\n'
assert t.count(a) == 1; t = t.replace(a, a + '   "offers": [\n' + offers + '\n   ],\n')
for j in re.findall(r'(?s)<script type="application/ld\+json">(.*?)</script>', t): json.loads(j)
f.write_text(t); print('1 page changed')

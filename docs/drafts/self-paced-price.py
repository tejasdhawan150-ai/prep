#!/usr/bin/env python3
"""The Self-Paced price in the IELTS course boxes back to its full size and colour (it shrank on 26 December when prices for visitors abroad were added). Only the look changes, no words and no prices.
Works before or after ielts-live-price.py. Usage: python3 -I self-paced-price.py <site>"""
import glob, os, re, sys
R = sys.argv[1]; n = 0
CSS = '<style id="cb-price">.cb-n b .px{display:inline;margin:0;font:inherit;color:inherit}</style>'
for f in sorted(glob.glob(os.path.join(R, '*ielts-coaching-*/index.html'))):
    s = open(f, encoding='utf-8').read()
    if not re.search(r'<div class="cb-n"><b><span class="px"', s) or 'id="cb-price"' in s: continue
    assert s.count('</head>') == 1, f
    open(f, 'w', encoding='utf-8').write(s.replace('</head>', CSS + '\n</head>', 1)); n += 1
print(f'Self-Paced price back to full size on {n} pages')

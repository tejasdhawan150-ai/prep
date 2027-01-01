#!/usr/bin/env python3
"""The Self-Paced price in the course boxes back to its full size (it shrank when local prices were added on 26 Dec). Usage: python3 -I price-size.py <site>"""
import os, subprocess, sys
R = sys.argv[1]; f = os.path.join(R, 'assets/css/prepeve.css'); s = open(f, encoding='utf-8').read(); rule = '/* local prices inside the course boxes keep the size of the big number */\n.cb-n b .px{display:inline;margin:0;font:inherit;color:inherit}\n'
if rule not in s: open(f, 'w', encoding='utf-8').write(s.rstrip('\n') + '\n' + rule); subprocess.run(['bash', 'scripts/bump-assets.sh'], cwd=R, check=True, stdout=subprocess.DEVNULL)
print('price size restored')

#!/usr/bin/env python3
"""HELD, NOT LIVE until the owner says yes. Owner, 30 Dec 2026: "increase all indian prices by 10% also round off except self paced courses".
Every published Indian coaching price except the three Self-Paced courses goes up 10%, rounded to the nearest 500 rupees.
Visitors abroad keep the owner's rule (round figures 10 to 15% above the Indian price), so their figures move too.
Official exam fees are not touched. Usage: python3 -I price-up.py <site>
After it is live: python3 -I price-up.py --table   (writes the new table into prices-abroad.py, so later runs keep these prices)"""
import glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TABLE = os.path.join(HERE, 'prices-abroad.py')
NEW = {9500: 10500, 19999: 22000, 10900: 12000, 22999: 25500, 89999: 99000, 49999: 55000, 26499: 29000,
       99998: 110000, 105996: 116000, 15997: 17000, 5998: 6000}            # last four: totals and savings shown on the French boxes
ROUND = {10500: (130, 185, 470, 100, 200), 22000: (270, 390, 1000, 210, 420),                # PTE       usd, cad, aed, gbp, aud
         12000: (145, 210, 540, 115, 225), 25500: (310, 450, 1150, 240, 480),                # CELPIP
         99000: (1200, 1750, 4500, 950, 1850), 55000: (675, 975, 2500, 525, 1050), 29000: (350, 500, 1300, 275, 550)}   # French
LLMS = '''    for slug, plans in (('pte-coaching', (5999, 10500, 22000)), ('celpip', (6899, 12000, 25500))):
        tri = lambda c: ' / '.join(f'{P[b_][c]:,}' for b_ in plans)
        s, k = re.subn(r'(\\(https://www\\.prepeve\\.com/' + slug + r'\\):[^\\n]*?)Canada: CAD [^\\n]*?other countries: USD [\\d,]+ / [\\d,]+ / [\\d,]+',
                       lambda m: m.group(1) + f"Canada: CAD {tri('cad')}; UK: GBP {tri('gbp')}; Australia: AUD {tri('aud')}; UAE: AED {tri('aed')}; other countries: USD {tri('usd')}", s); assert k == 1, slug
    open(f, 'w', encoding='utf-8').write(s)
'''
def once(s, a, b): assert s.count(a) == 1, a; return s.replace(a, b)
def table():
    s = open(TABLE, encoding='utf-8').read()
    if '10500: (130' in s: return s
    s = once(s, 'BASE = [4999, 5999, 9500, 19999, 6899, 10900, 22999, 89999, 49999, 26499]', 'BASE = [4999, 5999, 10500, 22000, 6899, 12000, 25500, 99000, 55000, 29000]')
    s, n = re.subn(r'ROUND = \{.*?\n         89999:.*?\}\n', lambda m: 'ROUND = {4999: (60, 90, 225, 50, 95), 5999: (75, 105, 270, 60, 110), 6899: (85, 120, 310, 65, 130),\n         '
                   + ',\n         '.join(f'{k}: {v}' for k, v in ROUND.items()) + '}\n', s, flags=re.S); assert n == 1
    s, n = re.subn(r'P\[99998\] = .*?\nP\[15997\] = [^\n]*\n', lambda m: "P[110000] = {c: 2 * P[55000][c] for c in RATE}; P[116000] = {c: 4 * P[29000][c] for c in RATE}     # two instalments, four levels\n"
                   "P[17000] = {c: P[116000][c] - P[99000][c] for c in RATE}; P[6000] = {c: P[116000][c] - P[110000][c] for c in RATE}  # savings shown on the French boxes\n", s, flags=re.S); assert n == 1
    s = once(s, '[[5999, 9500, 19999][', '[[5999, 10500, 22000][')
    s, n = re.subn(r"    tri = lambda c: .*?open\(f, 'w', encoding='utf-8'\)\.write\(s\)\n", lambda m: LLMS, s, flags=re.S); assert n == 1     # PTE and CELPIP each get their own figures
    return s
def inr(n):
    s = str(n); h, t = s[:-3], s[-3:]; g = []
    while len(h) > 2: g.insert(0, h[-2:]); h = h[:-2]
    return ','.join([h] + g + [t])
if __name__ == '__main__' and sys.argv[1] == '--table':
    s = table(); open(TABLE, 'w', encoding='utf-8').write(s); print('prices-abroad.py now holds the new table')
elif __name__ == '__main__':
    R = sys.argv[1]; T = table(); total = 0; pages = []
    show = {inr(a): inr(b) for a, b in NEW.items()}; pat = re.compile(r'₹(' + '|'.join(map(re.escape, sorted(show, key=len, reverse=True))) + r')(?![\d,]*\d)')
    files = glob.glob(os.path.join(R, '*/index.html')) + [os.path.join(R, 'index.html'), os.path.join(R, 'llms.txt')]
    for f in files:
        s = o = open(f, encoding='utf-8').read()
        s, a = pat.subn(lambda m: '₹' + show[m.group(1)], s)
        s, b = re.subn(r'("price": ?"?)(\d+)("?,?\s*"priceCurrency": ?"INR")', lambda m: m.group(1) + str(NEW.get(int(m.group(2)), int(m.group(2)))) + m.group(3), s)
        if s != o: open(f, 'w', encoding='utf-8').write(s); total += a; pages.append(os.path.relpath(f, R).replace('/index.html', ''))
    print(f'{total} rupee prices changed in {len(pages)} files:', ', '.join(sorted(pages)))
    ns = {'__name__': '__main__', '__file__': TABLE}; exec(compile(T, TABLE, 'exec'), ns); P, RATE = ns['P'], ns['RATE']     # figures for visitors abroad
    C = (6899, 12000, 25500)
    for p in ('celpip', 'celpip-preparation-course'):                       # CELPIP offers in other currencies: three plans, in this order
        f = os.path.join(R, p, 'index.html'); s = open(f, encoding='utf-8').read(); seen = {}
        def offer(x):
            c = x.group(3).lower()
            if c not in RATE: return x.group()
            k = seen[c] = seen.get(c, 0) + 1; return x.group(1) + str(P[C[(k - 1) % 3]][c]) + x.group(2) + x.group(3)
        s = re.sub(r'("price": ?"?)\d+("?,?\s*"priceCurrency": ?")([A-Z]{3})', offer, s); assert seen and all(v == 3 for v in seen.values()), seen
        open(f, 'w', encoding='utf-8').write(s)

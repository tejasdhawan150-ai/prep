#!/usr/bin/env python3
"""Prices outside India: round figures about 10 to 15% above the Indian price, in the visitor's own currency (HELD). Indian visitors see the same rupee prices as today.
Rates in rupees, December 2026 (used only to show the percentage). Usage: python3 -I prices.py <site>"""
import glob, html, os, re, sys
from urllib.parse import quote
R = sys.argv[1]
RATE = {'usd': 92.35, 'cad': 63.86, 'aed': 25.15, 'gbp': 118.61, 'aud': 60.21}
NAME = {'usd': 'USD\u00a0', 'cad': 'CAD\u00a0', 'aed': 'AED\u00a0', 'gbp': '£', 'aud': 'AUD\u00a0'}   # the space never breaks across two lines
BASE = [4999, 5999, 10500, 22000, 6899, 12000, 25500, 99000, 55000, 29000, 19999, 9999]                     # every price PrepEve publishes
# round figures chosen by hand, 10 to 15% above the Indian price wherever a round figure fits
ROUND = {4999: (59, 89, 219, 49, 95), 5999: (75, 105, 270, 60, 110), 6899: (85, 120, 310, 65, 130),
         10500: (130, 185, 470, 100, 200),
         22000: (270, 390, 1000, 210, 420),
         12000: (145, 210, 540, 115, 225),
         25500: (310, 450, 1150, 240, 480),
         99000: (1200, 1750, 4500, 950, 1850),
         55000: (675, 975, 2500, 525, 1050),
         29000: (350, 500, 1300, 275, 550),
         19999: (239, 349, 899, 189, 369), 9999: (119, 179, 449, 95, 189)}                   # IELTS: prices end in 9 (owner, 1 January 2027)
P = {b: dict(zip(('usd', 'cad', 'aed', 'gbp', 'aud'), v)) for b, v in ROUND.items()}
P[110000] = {c: 2 * P[55000][c] for c in RATE}; P[116000] = {c: 4 * P[29000][c] for c in RATE}     # two instalments, four levels
P[17000] = {c: P[116000][c] - P[99000][c] for c in RATE}; P[6000] = {c: P[116000][c] - P[110000][c] for c in RATE}  # savings shown on the French boxes
def inr(n):
    s = str(n)
    if len(s) <= 3: return s
    h, t = s[:-3], s[-3:]; g = []
    while len(h) > 2: g.insert(0, h[-2:]); h = h[:-2]
    return ','.join([h] + g + [t])
def span(n): return '<span class="px"' + ''.join(f' data-{c}="{NAME[c]}{P[n][c]:,}"' for c in RATE) + f'>₹{inr(n)}</span>'
if __name__ == '__main__':
    pte = open(os.path.join(R, 'pte-coaching/index.html'), encoding='utf-8').read()
    S1 = re.search(r"<script>\(function\(\)\{var d=document\.documentElement,u=navigator\.userAgent\|\|'';if\(.*?</script>", pte, re.S).group()
    ST = '<style>.px-wait .px,.px-wait [data-inr-only]{visibility:hidden}</style>'; assert ST in pte
    S2 = re.search(r"<script>\(function\(\)\{var d=document\.documentElement,u=navigator\.userAgent\|\|'';function done\(\).*?</script>", pte, re.S).group()
    a = "var cur=cc==='CA'?'cad':cc==='AE'?'aed':'usd';"; b = "var cur={CA:'cad',AE:'aed',GB:'gbp',AU:'aud'}[cc]||'usd';"
    N2 = S2.replace(a, b).replace("var v=e[i].getAttribute('data-'+cur);", "var v=e[i].getAttribute('data-'+cur)||e[i].getAttribute('data-usd');")
    if 'Rs' not in N2:   # the ready-made WhatsApp message must not say the rupee price either
        k = "var h=document.querySelectorAll('[data-inr-only]');"; assert k in N2
        sp = {c: NAME[c].replace('\u00a0', ' ') + str(P[4999][c]) for c in RATE}
        N2 = N2.replace(k, "var w={" + ','.join(f"{c}:'{quote(v)}'" for c, v in sp.items()) + "}[cur],l=document.querySelectorAll('a[href*=\"wa.me\"][href*=\"Rs\"]');for(var q=0;q<l.length;q++)l[q].href=l[q].getAttribute('href').replace(/Rs\\.?(%20)?4(%2C|,)?999/,w);" + k)
    assert b in N2 and "'data-usd')" in N2
    n = w = 0
    for f in glob.glob(os.path.join(R, '*/index.html')) + [os.path.join(R, 'index.html')]:
        s = o = open(f, encoding='utf-8').read(); m = re.search(r'<main.*?</main>', s, re.S)
        if not m: continue
        t = m.group()
        t = re.sub(r'<span class="px"[^>]*>₹([\d,]+)</span>', lambda x: span(int(x.group(1).replace(',', ''))), t)
        bits = re.split(r'(<span class="px".*?</span>|<script.*?</script>|<style.*?</style>|<[^>]+>)', t, flags=re.S)
        for i in range(0, len(bits), 2): bits[i], k = re.subn(r'₹\s?4,999(?!\d)', lambda x: span(4999), bits[i]); w += k
        t = ''.join(bits); s = s.replace(m.group(), t)
        if 'class="px"' in s:
            if S2 in s: s = s.replace(S2, N2)
            elif N2 not in s:
                if S1 not in s: s = s.replace('</head>', S1 + '\n' + ST + '\n</head>', 1)
                s = s.replace('</main>', '</main>\n' + N2, 1)
        # offers in other currencies in the page data (PTE coaching: three plans, in this order) follow the same table
        if f.endswith('pte-coaching/index.html'):
            seen = {}
            def offer(x):
                c = x.group(3).lower()
                if c not in RATE: return x.group()
                k_ = seen[c] = seen.get(c, 0) + 1; return x.group(1) + str(P[[5999, 10500, 22000][(k_ - 1) % 3]][c]) + x.group(2) + x.group(3)
            s = re.sub(r'("price": ?"?)\d+("?,?\s*"priceCurrency": ?")([A-Z]{3})', offer, s)
        if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
    f = os.path.join(R, 'llms.txt'); s = open(f, encoding='utf-8').read()
    for slug, plans in (('pte-coaching', (5999, 10500, 22000)), ('celpip', (6899, 12000, 25500))):
        tri = lambda c: ' / '.join(f'{P[b_][c]:,}' for b_ in plans)
        s, k = re.subn(r'(\(https://www\.prepeve\.com/' + slug + r'\):[^\n]*?)Canada: CAD [^\n]*?other countries: USD [\d,]+ / [\d,]+ / [\d,]+',
                       lambda m: m.group(1) + f"Canada: CAD {tri('cad')}; UK: GBP {tri('gbp')}; Australia: AUD {tri('aud')}; UAE: AED {tri('aed')}; other countries: USD {tri('usd')}", s); assert k == 1, slug
    open(f, 'w', encoding='utf-8').write(s)
    print(f'prices abroad set on {n} pages; {w} rupee prices got a local price')
    for b_ in BASE: print('  ₹' + inr(b_), {c: NAME[c] + f'{P[b_][c]:,}' for c in RATE}, {c: f'{(P[b_][c] * RATE[c] / b_ - 1) * 100:+.1f}%' for c in RATE})

#!/usr/bin/env python3
"""PUBLISHED 1 January 2027 (PR 388), do not run again. PART "country" is PUBLISHED (PR 387); PART "rest" is PUBLISHED (PR 388). IELTS prices abroad end in 9 (owner, 1 January 2027: "Make it like 899, 349, not exact 00 at last").
Changes the three IELTS courses only: the prices visitors abroad see on every page, and the 16 country pages. Rupee prices do not change.
PART = "country" does the 16 country pages only; "rest" does the prices visitors abroad see on the homepage and all other pages.
Usage: python3 -I nine-prices.py <site>"""
PART = "country"
import glob, os, re, sys
R = sys.argv[1]; NB = '\u00a0'
#            rupees : old (as published) and new, per currency
VIS = {'19,999': {'usd': (240, 239), 'cad': (350, 349), 'aed': (900, 899), 'gbp': (190, 189), 'aud': (370, 369)},
       '9,999': {'usd': (120, 119), 'cad': (175, 179), 'aed': (450, 449), 'gbp': (95, 95), 'aud': (190, 189)},
       '4,999': {'usd': (60, 59), 'cad': (90, 89), 'aed': (225, 219), 'gbp': (50, 49), 'aud': (95, 95)}}
CTRY = {'CAD': ('canada calgary edmonton surrey toronto winnipeg', {350: 349, 175: 179, 90: 89}), 'AED': ('uae', {900: 899, 450: 449, 225: 219}), 'QAR': ('qatar', {900: 899, 450: 449, 225: 219}),
        'SAR': ('saudi-arabia riyadh jeddah dammam', {900: 899, 450: 449, 225: 229}), 'GBP': ('for-uk', {190: 189, 50: 49}), 'BHD': ('bahrain', {90: 89})}
RATE = {'usd': 92.35, 'cad': 63.86, 'aed': 25.15, 'gbp': 118.61, 'aud': 60.21, 'qar': 92.35 / 3.64, 'sar': 92.35 / 3.75, 'bhd': 92.35 / .376}
def show(c, n): return f'£{n}' if c == 'gbp' else f'{c.upper()}{NB}{n}'
def attrs(inr, k): return ''.join(f' data-{c}="{show(c, v[k])}"' for c, v in VIS[inr].items())
W = lambda k: '{' + ','.join(f"{c}:'" + (f'%C2%A3{v[k]}' if c == 'gbp' else f'{c.upper()}%20{v[k]}') + "'" for c, v in VIS['4,999'].items()) + '}'
CPAGES = {'ielts-coaching-' + x for v, _ in CTRY.values() for x in v.split()} | {'ielts-coaching-kuwait', 'ielts-coaching-oman'}
spans = msgs = 0
for f in glob.glob(os.path.join(R, '**/*.html'), recursive=True):
    if '/docs/' in f or (os.path.basename(os.path.dirname(f)) in CPAGES) != (PART == 'country'): continue
    s = o = open(f, encoding='utf-8').read()
    for inr in VIS:
        s, _ = s.replace(f'<span class="px"{attrs(inr, 0)}>₹{inr}</span>', f'<span class="px"{attrs(inr, 1)}>₹{inr}</span>'), None
        spans += s.count(f'<span class="px"{attrs(inr, 1)}>₹{inr}</span>'); assert f'{attrs(inr, 0)}>' not in s, f
        assert len(re.findall(rf'<span class="px"[^>]*>₹{inr}</span>', s)) == s.count(f'{attrs(inr, 1)}>₹{inr}</span>'), f
    msgs += s.count('var w=' + W(0)); s = s.replace('var w=' + W(0), 'var w=' + W(1))
    if s != o: open(f, 'w', encoding='utf-8').write(s)
n = 0
for c, (slugs, m) in (CTRY.items() if PART == 'country' else ()):
    for slug in slugs.split():
        f = os.path.join(R, f'ielts-coaching-{slug}', 'index.html'); s = open(f, encoding='utf-8').read(); assert s.count('"cb-n"') == 3, slug
        for a, b in m.items():
            if c == 'GBP': pat = [(f'£{a}', f'£{b}'), (f'%C2%A3{a}.', f'%C2%A3{b}.')]
            else: pat = [(f'{c}{NB}{a}', f'{c}{NB}{b}'), (f'{c} {a}', f'{c} {b}'), (f'{c}%20{a}.', f'{c}%20{b}.')]
            k = 0
            for x, y in pat: s, j = re.subn(re.escape(x) + r'(?!\d|,\d)', y, s); k += j
            assert k >= 2, (slug, a, k); s = s.replace(f'"price": "{a}", "priceCurrency": "{c}"', f'"price": "{b}", "priceCurrency": "{c}"'); n += k
        left = [x for x in m if x not in m.values() and re.search((f'£{x}' if c == 'GBP' else rf'{c}(?:{NB}| |%20){x}') + r'(?!\d|,\d)', s)]; assert not left, (slug, left)
        open(f, 'w', encoding='utf-8').write(s)
print(f'{spans} prices for visitors abroad, {msgs} ready-made messages, {n} prices on country pages')
if __name__ == '__main__' and len(sys.argv) > 2:
    for inr, v in VIS.items(): print('₹' + inr, {c: f'{x[1]} ({(x[1] * RATE[c] / int(inr.replace(",", "")) - 1) * 100:+.1f}%)' for c, x in v.items()})

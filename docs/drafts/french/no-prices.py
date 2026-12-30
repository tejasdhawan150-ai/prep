"""HELD, NOT LIVE. The owner asked for this and then said "Add it back": French prices STAY on the site. Do not run or offer again unless the owner asks.
What it would do: French coaching prices off the site, "ask on WhatsApp" in their place.
Official TEF, TCF and DELF exam fees stay. Usage: python3 -I -B no-prices.py <site>. Safe to run twice."""
import html, json, pathlib, re, sys
from urllib.parse import quote
R = pathlib.Path(sys.argv[1]); PX = r'<span class="px"[^>]*>(?:(?!</span>).)*</span>'
NUM = re.compile(r'89,?999|49,?999|26,?499|99,998|1,05,996|15,997|5,998')
WA = lambda t: 'https://wa.me/919877714284?text=' + quote('Hi PrepEve! ' + t, safe='')
FEE = WA('What is the fee for the one-to-one French classes?')
WAYS = 'You can pay for the full programme from A1 to B2 once, in two instalments, or level by level.'
FAQ = 'Ask us on WhatsApp for the current fee. You can pay for the full one-to-one French programme from A1 to B2 (about 6 months, or customised) once, in two instalments (A1 + A2 first, then B1 + B2), or level by level. Your first class is a free demo.'
CSS = '<style id="fee-wa">#fees .f3-n.f3-t{font-size:1.5rem;line-height:1.25;letter-spacing:-.02em}#fees .f3-wb{display:flex;align-items:center;justify-content:center;width:100%;background:#128C4A;border-color:#128C4A;color:#fff;font-size:1.08rem}#fees .f3-wb:hover{background:#0E733C}#fees .f3-wb{gap:9px}#fees .f3-wb svg{width:21px;height:21px;flex:none;margin:0}#fees .f3-wb+p{margin:12px 0 0;font-size:1rem;line-height:1.45;color:#0B5F31;font-weight:600;text-align:center}</style>\n'
def link(slug, text): return f'<a href="{FEE}" target="_blank" rel="noopener" data-cta="{slug}-fee-ask">{text}</a>'
n = 0
for d in 'book-demo-french french-for-canada-pr french-online-coaching french-tutor-tef-tcf-canada online-french-classes tcf-canada-coaching tcf-canada tef-canada-coaching tef-canada'.split():
    f = R / d / 'index.html'; s = f.read_text(encoding='utf-8')
    if not NUM.search(s): continue
    def sub(pat, new, need=None):
        global s
        s, k = re.subn(pat, new if callable(new) else (lambda m: new), s, flags=re.S); assert need is None or k == need, (d, k, pat[:90]); return k
    # 1. the three fee boxes (five coaching pages)
    if 'id="fee-full"' in s:
        svg = re.search(r'<div class="f3-ask">.*?(<svg.*?</svg>)', s, re.S).group(1)
        for a, new in (('fee-full', 'A1 to B2'), ('fee-two', 'Paid in 2 parts'), ('fee-level', 'One at a time')):
            sub(r'(<a href="#' + a + r'"><span>[^<]*</span><b>)(?:(?!</b>).)*(</b></a>)', lambda m: m.group(1) + new + m.group(2), 1)
        for a, msg, line in (('fee-full', 'What is the fee for the full French programme (A1 to B2)?', 'Costs less than paying level by level'),
                             ('fee-two', 'What is the fee for the French programme in two instalments?', 'Pay the second half later'),
                             ('fee-level', 'What is the fee for one French level? My level now is:', 'Pay only for the levels you take')):
            i = s.index(f'id="{a}"'); j = s.index('</article>', i); b = s[i:j]
            b, k = re.subn(r'<p class="f3-n">.*?</p>', '<p class="f3-n f3-t">Fee on WhatsApp</p>', b, count=1, flags=re.S); assert k == 1
            btn = f'<a class="btn f3-wb" href="{WA(msg)}" target="_blank" rel="noopener" data-cta="{d}-{a}">{svg}Ask the fee</a><p>{line}</p>'
            b, k = re.subn(r'<dl class="f3-sum">.*?</dl><p>.*?</p>', lambda m: btn, b, count=1, flags=re.S); assert k == 1, (d, a)
            s = s[:i] + b + s[j:]
        s = s.replace('</head>', CSS + '</head>', 1)
    # 2. sentences
    sub(r'Fees start from ' + PX + r' per level, or ' + PX + r' for the full A1 to B2 programme\.', 'Ask us on WhatsApp for the fee.')
    sub(PX + r' for A1 to B2 \(one-time\), 2 × ' + PX + r', or ' + PX + r' per level', lambda m: link(d, 'Ask us on WhatsApp') + '. ' + WAYS.rstrip('.'))
    sub(r'One-to-one French classes cost ' + PX + r' for the full programme from A1 to B2 \(one-time\), two instalments of ' + PX + r', or ' + PX + r' per level\.', lambda m: 'For the one-to-one French class fee, ' + link(d, 'ask us on WhatsApp') + '. ' + WAYS)
    sub(r'One-to-one French classes: the full programme from A1 to B2 \(about 6 months, or customised\) is ' + PX + r' one-time, or two instalments of ' + PX + r', or ' + PX + r' per level\.', lambda m: 'You can pay for the full one-to-one programme from A1 to B2 (about 6 months, or customised) once, in two instalments, or level by level.')
    s = s.replace('<strong>Fees:</strong> You can pay', '<strong>Fees:</strong> ' + link(d, 'Ask us on WhatsApp') + '. You can pay').replace('>See French course fees</a>', '>See the ways to pay</a>').replace('>See all French fees</a>', '>See the ways to pay</a>')
    sub(r'The full one-to-one French programme from A1 to B2 \(about 6 months, or customised\) costs ' + PX + r' as a one-time payment\. You can also pay in two instalments of ' + PX + r' each \(A1 \+ A2 first, then B1 \+ B2\), or level by level at ' + PX + r' per level\. Your first class is a free demo\.', FAQ)
    # 3. page data for Google and ChatGPT
    s = s.replace('The full one-to-one French programme from A1 to B2 (about 6 months, or customised) costs ₹89,999 as a one-time payment. You can also pay in two instalments of ₹49,999 each (A1 + A2 first, then B1 + B2), or level by level at ₹26,499 per level. Your first class is a free demo.', FAQ)
    s = s.replace('One-to-one French classes: the full programme from A1 to B2 (about 6 months, or customised) is ₹89,999 one-time, or two instalments of ₹49,999, or ₹26,499 per level. Every class is one-to-one.', 'For the one-to-one French class fee, ask us on WhatsApp. ' + WAYS + ' Every class is one-to-one, and this demo class is free.')
    sub(r'"offers": \[(?:\{"@type": "Offer", "name": "[^"]*", "price": "(?:89999|49999|26499)", "priceCurrency": "INR"\}(?:, )?)+\]', lambda m: '"offers": [{"@type": "Offer", "category": "Paid", "url": "https://www.prepeve.com/' + d + '#fees"}]')
    left = [s[max(0, m.start() - 160):m.end() + 60] for m in NUM.finditer(s)]; assert not left, (d, len(left), left[0])
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(x)
    f.write_text(s, encoding='utf-8'); n += 1
f = R / 'llms.txt'; t = f.read_text(encoding='utf-8')
u = re.sub(r'French fees \(India\): full one-to-one programme.*?Outside India, fees are shown in local currency\.', 'French fees: ask on WhatsApp (+91 98777 14284). The full one-to-one programme from A1 to B2 (about 6 months, or customised) can be paid once, in two instalments (A1+A2, then B1+B2), or level by level.', t); assert not NUM.search(u)
if u != t: f.write_text(u, encoding='utf-8'); n += 1
print(n, 'files: French prices removed')

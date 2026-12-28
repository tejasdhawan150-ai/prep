"""No "incl. GST" / "excl. GST" next to any price (owner, 28 Dec 2026). Amounts stay the same.
Usage: python3 -I -B no-gst.py <site>. Safe to run twice. Kept on purpose, not about a price: GST registration, GST filings, GST Road, Gulf time (GST), "ask IDP for a GST bill"."""
import json, pathlib, re, sys
R = pathlib.Path(sys.argv[1]); IO = r'<span data-inr-only>'
Q = 'Does the IELTS fee include GST?'
SUBS = [
 # course prices
 (r'<small data-inr-only>incl\. GST</small>', ''),
 (r'<span class="ptef-cur">' + IO + r'GST included\.</span></span> ', ''),
 (r'<span class="gst">' + IO + r'Prices include GST\.</span></span> ', ''),
 (IO + r'Indian prices include GST\. </span>', ''),
 (r' ?' + IO + r' ?(?:, GST included|\(GST included\)|including GST|Prices include GST\.|GST included\.)</span>', ''),
 (r' \(GST included\)', ''), (r' Prices include GST\.', ''), (r'(for 10 sessions) including GST', r'\1'),
 # official exam fees
 (r' \(₹22,034 (?:\+|plus) 18% GST\)', ''),
 (r'(₹\d[\d,]*\d(?: in India)?),? including (?:18% )?GST, for ', r'\1 for '),
 (r'(₹\d[\d,]*\d(?: in India)?),? including (?:18% )?GST', r'\1'),
 (r'The fee includes 18% GST and is the same in every city\.', 'The fee is the same in every city.'),
 (r'ETS India says its fees include GST\. ', ''),
 (r'(₹14,400 for IELTS for UKVI), inclusive of taxes', r'\1'),
 (r'says the fee includes all taxes and that you can ask for a GST-compliant bill', 'says you can ask for a GST-compliant bill'),
 (r'<details><summary>' + re.escape(Q) + r'</summary><div>.*?</div></details>', ''),
 (r'\{\s*"@type":\s*"Question",\s*"name":\s*"' + re.escape(Q) + r'",\s*"acceptedAnswer":\s*\{[^{}]*\}\s*\},\s*', ''),
]
OK = re.compile(r'GST registration|GST filings|GST Road|UAE time \(GST\)|GST-compliant bill|GST bill|UTC')
n = 0
for f in sorted(R.glob('**/index.html')) + [R / 'llms.txt']:
    p = str(f.relative_to(R))
    if p.startswith('docs/'): continue
    s = t = f.read_text(encoding='utf-8')
    if not re.search(r'\bGST\b|inclusive of taxes', s): continue
    for a, b in SUBS: t = re.sub(a, b, t, flags=re.S)
    left = [t[max(0, m.start() - 70):m.end() + 40] for m in re.finditer(r'\bGST\b|inclusive of taxes', t) if not OK.search(t[max(0, m.start() - 14):m.end() + 16])]
    assert not left, (p, left[:3])
    assert not re.search(r'₹\d[\d,]*,,|₹\d[\d,]*\d (?:[.,;)])', t) or re.search(r'₹\d[\d,]*,,|₹\d[\d,]*\d (?:[.,;)])', s), p
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S): json.loads(x)
    if t != s: f.write_text(t, encoding='utf-8'); n += 1
print(n, 'files: GST wording removed from prices')

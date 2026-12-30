#!/usr/bin/env python3
"""Clean pages: bigger scorecards on computers (3 in view, bands readable) and at least six FAQ questions visible.
Usage: python3 -I score-faq.py <site>   (HELD)"""
import glob, json, os, re, sys
R = sys.argv[1]
CSS = '''/* bigger scorecards on computers */
@media(min-width:1000px){.art-body .sc-car .sc-item{flex:0 0 calc(33.333% - 14px)!important}.scs .sc-wall{gap:21px}.scs .sc-item img{aspect-ratio:591/640}.scs .sc-item figcaption{padding:16px 20px;font-size:1.05rem}.scs .sc-item b{font-size:1.9rem}.scs .rv-nav{margin-top:14px}}
'''
a = b = c = 0
for f in sorted(glob.glob(os.path.join(R, '*/index.html'))):
    s = open(f, encoding='utf-8').read(); o = s
    if 'class="clean-top"' not in s: continue
    if 'class="scs"' in s and 'bigger scorecards on computers' not in s:
        i = s.index('/* one review */'); s = s[:i] + CSS + s[i:]; a += 1
    m = re.search(r'(<section class="fq".*?<div class="faq">)(.*?)<details class="fq-m"><summary>\d+ more questions?</summary><div class="faq">(.*?)</div></details></div>\s*</section>', s, re.S)
    if m:
        top, rest = [re.findall(r'<details>.*?</details>', x, re.S) for x in (m.group(2), m.group(3))]
        assert ''.join(top) == m.group(2).strip() and ''.join(rest) == m.group(3).strip(), f
        allq = top + rest; keep = 6 if len(allq) > 7 else len(allq)
        if len(top) < keep:
            tail = f'<details class="fq-m"><summary>{len(allq) - keep} more questions</summary><div class="faq">{"".join(allq[keep:])}</div></details>' if allq[keep:] else ''
            s = s[:m.start()] + m.group(1) + ''.join(allq[:keep]) + tail + '</div>\n</section>' + s[m.end():]; b += 1
    # pages with only five questions get a sixth, also in the FAQ data for Google
    Q, A = "Are PrepEve's live IELTS classes recorded?", "Yes. Every one-to-one class is recorded, so you can watch it again or catch up on anything you missed."
    sec = re.search(r'<section class="fq".*?</section>', s, re.S); n = sec.group().count('<details>') if sec else 9
    if n < 6 and Q not in s:
        new = re.sub(r'</div>\s*</section>$', f'<details><summary>{Q}</summary><div>{A}</div></details></div>\n</section>', sec.group()); assert new.count('<details>') == n + 1; s = s.replace(sec.group(), new)
        for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            d = json.loads(ld); items = d.get('@graph', [d]) if isinstance(d, dict) else d
            for x in items:
                if x.get('@type') == 'FAQPage':
                    x['mainEntity'].append({"@type": "Question", "name": Q, "acceptedAnswer": {"@type": "Answer", "text": A}}); s = s.replace(ld, '\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n'); c += 1; print('   sixth question:', os.path.basename(os.path.dirname(f)))
    if s != o: open(f, 'w', encoding='utf-8').write(s)
print(a, 'pages with bigger scorecards;', b, 'pages with six or more questions showing')

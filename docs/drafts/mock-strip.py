#!/usr/bin/env python3
"""Free mock test strip under the course boxes (HELD until the owner says publish). 48 IELTS pages with course boxes, and the 3 French course pages that do not mention the French mock test yet.
PTE, CELPIP and the main French page already have a full mock test section. Homepage not touched. Works before or after ielts-live-price.py. Usage: python3 -I mock-strip.py <site>"""
import glob, os, re, shutil, sys
R = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
CSS = ('<style id="mkl-css">.mkl{display:grid;grid-template-columns:96px 1fr;gap:14px 16px;align-items:center;margin:24px 0 0;padding:16px;border-radius:16px;background:var(--blue-lt)}.mkl.no-pic{grid-template-columns:1fr;background:#fff;border:1.5px solid var(--line-2)}'
       '.mkl-p{position:relative;display:block;width:96px;height:96px;border-radius:12px;overflow:hidden}.mkl-p img{display:block;width:100%;height:100%;object-fit:cover;border-radius:0;margin:0}.mkl-p i{position:absolute;left:0;right:0;bottom:0;padding:3px 0;background:rgba(11,27,51,.82);color:#fff;font:600 .78rem/1.25 var(--f-body,inherit);text-align:center}.mkl p{margin:0;max-width:none;text-align:left;font-size:1rem;line-height:1.45;color:var(--ink-2)}'
       '.mkl p b{display:block;margin:0 0 3px;font:800 1.16rem/1.25 var(--f-head);color:var(--ink);letter-spacing:-.01em}'
       '.mkl a.btn{grid-column:1/-1;display:flex;width:100%;min-width:0;min-height:50px;margin:0;padding:0 18px;font-size:1rem;background:#fff;color:var(--blue)!important;border:1.5px solid var(--blue);text-decoration:none!important}'
       '@media(min-width:760px){.mkl{grid-template-columns:112px 1fr auto;gap:24px;padding:18px 26px 18px 18px;margin-top:28px}.mkl.no-pic{grid-template-columns:1fr auto;padding:22px 26px}.mkl-p{width:112px;height:112px}.mkl p b{font-size:1.32rem}.mkl p{font-size:1.05rem}.mkl a.btn{grid-column:auto;width:auto}}</style>')
PIC = '<span class="mkl-p"><img src="/assets/img/mock/ai-examiner.webp" alt="AI examiner in PrepEve\'s free IELTS mock test" width="360" height="360" loading="lazy" decoding="async"><i>AI examiner</i></span>'
def strip(slug, pic, head, line, href, btn):
    return f'<div class="mkl{"" if pic else " no-pic"}">{pic}<p><b>{head}</b>{line}</p><a class="btn" href="{href}" data-cta="{slug}-mock-strip">{btn}</a></div>'
def put(f, new, spot):
    s = open(f, encoding='utf-8').read(); assert 'class="mkl' not in s and spot in s and s.count('</head>') == 1, f
    open(f, 'w', encoding='utf-8').write(s.replace(spot, new(spot), 1).replace('</head>', CSS + '\n</head>', 1))
n = 0
for f in sorted(glob.glob(os.path.join(R, '*/index.html'))):
    slug = os.path.basename(os.path.dirname(f)); s = open(f, encoding='utf-8').read()
    if '<div class="cb">' not in s or re.search(r'pte|celpip|french|tef|tcf', slug): continue
    i = s.index('<div class="cb">'); spot = s[i:s.index('</section>', i) + 10]      # the box section, up to its end
    x = strip(slug, PIC, 'Check your level first, free', 'Talk to an AI examiner and see your estimated IELTS band.', '/ielts-mock-test', 'Take the free IELTS test')
    put(f, lambda t: t[:-10].rstrip() + '\n' + x + '\n</section>', spot); n += 1
assert n == 48, n
for slug in ('online-french-classes', 'tef-canada-coaching', 'tcf-canada-coaching'):
    f = os.path.join(R, slug, 'index.html'); s = open(f, encoding='utf-8').read(); i = s.index('class="f3-end"'); j = s.index('</section>', i)
    x = strip(slug, '', 'Check your French level first, free', '3 free TEF and TCF Canada tests, with your estimated NCLC level.', '/french-mock-test', 'Take a free French test')
    put(f, lambda t: t[:-10].rstrip() + '\n' + x + '\n</section>', s[i:j + 10])
shutil.copy(os.path.join(HERE, 'ai-examiner.webp'), os.path.join(R, 'assets/img/mock/ai-examiner.webp'))
print(f'free mock test strip on {n} IELTS pages and 3 French pages')

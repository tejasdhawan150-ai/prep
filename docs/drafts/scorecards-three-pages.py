"""PUBLISHED 1 January 2027 (PR 389), do not run again. The city pages' scorecards section on /ielts-coaching-for-australia,
/ielts-coaching-for-canada and /ielts-coaching-for-working-professionals. Same heading, same line and same
pictures as the city pages, placed after the trainers. Australia leaves out the CELPIP card.
Run: python3 -I scorecards-three-pages.py <site root>. Running it twice changes nothing."""
import re, sys
R = sys.argv[1].rstrip('/')
rd = lambda p: open(f'{R}/{p}/index.html', encoding='utf8').read()
src = rd('ielts-coaching-delhi')
i = src.index('<section class="scs"'); SEC = src[i:src.index('</section>', i) + 10]
assert SEC.count('<figure') == 12
CSS = '''<style>
/* scorecards, same as the city pages */
.art-body .scs{margin:0 0 32px}.art-body .scs h2{margin-bottom:10px}.art-body .scs>p{margin:0 0 14px;max-width:44em}
.scs .rv-hint{display:none}
.scs .sc-item{box-shadow:none;border:1px solid var(--line)}
.scs .sc-item figcaption{display:flex;align-items:baseline;gap:8px;padding:12px 14px;font-size:.96rem;color:var(--muted)}
.scs .sc-item b{font:800 1.4rem/1 var(--f-head);color:var(--ink)}
.scs .sc-item img{aspect-ratio:591/545;object-fit:cover;object-position:top}
.scs .rv-nav{margin-top:4px;align-items:center}.scs .rv-nav button{width:48px;height:48px;box-shadow:none}.art-body .rv-count{font-size:.9rem}
.sc-car .sc-item{flex-basis:calc(33.333% - 11px)!important}
@media(min-width:721px){.scs .sc-item figcaption{font-size:.84rem;white-space:nowrap}}
@media(max-width:720px){.sc-car .sc-item{flex:0 0 72%!important;scroll-snap-align:start!important}.scs .rv-wall{margin:0 -20px;padding:4px 20px 12px;scroll-padding-left:20px}}
</style>
'''
for slug in ('for-australia', 'for-canada', 'for-working-professionals'):
    p = 'ielts-coaching-' + slug; h = rd(p)
    if 'class="scs"' in h: continue
    sec = SEC
    if slug == 'for-australia':
        sec, n = re.subn(r'\s*<figure class="sc-item">(?:(?!</figure>).)*CELPIP(?:(?!</figure>).)*</figure>', '', sec, flags=re.S); assert n == 1
    assert '/assets/img/results/' not in h
    a = h.index('<section class="trs"'); a = h.index('</section>', a) + 10
    h = h[:a] + '\n\n' + sec + h[a:]
    assert h.count('</head>') == 1
    h = h.replace('</head>', CSS + '</head>')
    open(f'{R}/{p}/index.html', 'w', encoding='utf8').write(h)
    print(p, sec.count('<figure'), 'scorecards')

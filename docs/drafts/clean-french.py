#!/usr/bin/env python3
"""Cleaner French coaching pages, same design as the IELTS city pages. Long parts are folded, not deleted.
Prices keep their currency switch (span.px). No IELTS reviews here. Usage: python3 -I clean-french.py <site> [page...]   (HELD)"""
import os, re, sys
R = sys.argv[1]; only = sys.argv[2:]
G, F, T = 'glance', 'fees', 'trainers'
P = {  # picture, crop, sentences for the big line, sentences for the paragraph, open sections in order (rest folded)
 'tef-canada-coaching': ('french-online-coaching-prepeve.jpg', '80%', '150%', [0], [1, -1], [T, 'covers', F, 'how']),
 'tcf-canada-coaching': ('french-online-coaching-prepeve.jpg', '80%', '150%', [0], [1, -1], [T, 'covers', F, 'how']),
 'french-online-coaching': ('french-online-coaching-prepeve.jpg', '80%', '150%', [0], [4, -1], [T, F, 'how-it-works', 'mock']),
 'online-french-classes': ('french-online-coaching-prepeve.jpg', '80%', '150%', [0], [2, -1], [T, 'levels', F, 'how']),
 'french-tutor-tef-tcf-canada': ('french-online-coaching-prepeve.jpg', '80%', '150%', [0], [2, -1], [T, F, 'how-it-works']),
 'tef-canada': ('tef-canada-prepeve.jpg', '97%', '118%', [0, 1], [2, 3], ['what-is', 'format', T, 'prepeve']),
 'tcf-canada': ('tcf-canada-prepeve.jpg', '98%', '135%', [0, 1], [2, 3], ['what-is', 'format', T, 'prepeve']),
}
rd = lambda p: open(os.path.join(R, p, 'index.html'), encoding='utf-8').read()
city = rd('ielts-coaching-delhi'); css = re.search(r'(/\* clean city page \*/.*?)</style>', city, re.S).group(1)
opener = re.search(r'<script>\n/\* Links to a folded.*?</script>', city, re.S).group(); WA = re.search(r'data-cta="ielts-coaching-delhi-top-wa">(<svg.*?</svg>)', city, re.S).group(1)
FEES_DD = re.search(r'<dt>Fees</dt><dd>(.*?)</dd>', rd('tef-canada-coaching'), re.S).group(1)
EXTRA = '''
/* French pages */
.nr .cg-l div:last-child{border-bottom:0}.cg-l{margin:0}.cg-l div{padding:14px 0;border-bottom:1px solid var(--line)}.cg-l div:first-child{padding-top:4px}
.cg-l dt{font:700 1.06rem/1.35 var(--f-head);color:var(--ink);margin:0 0 2px}.cg-l dd{margin:0;line-height:1.55;color:var(--ink-2)}.cg-l dd b{font-weight:600;color:var(--ink)}.cg-l dd span.hw{display:block;margin-top:4px}
.nr ol,.nr>ul{margin:0;padding-left:22px}.nr ol li,.nr>ul li{margin:0 0 12px;padding-left:4px;line-height:1.55}
.trs-card .trs-av{border:0;background:#EEF2F8;box-shadow:0 0 0 2px #fff,0 0 0 3.5px var(--line-2)}.trs-card .trs-av img{display:block;width:100%;height:100%;max-width:none;object-fit:cover;object-position:50% 20%;border:0;border-radius:50%;box-shadow:none}.art-body .trs-card span:not(.trs-av){display:block;line-height:1.4}
.cb article{display:flex;flex-direction:column;position:relative}.cb-n{margin:4px 0 14px;font:800 1.75rem/1.1 var(--f-head);color:var(--blue);letter-spacing:-.02em}.cb-n small{font:600 1rem/1 var(--f-body);color:var(--ink-2);letter-spacing:0}.art-body .cb .cb-n{border:0;padding:0;margin:4px 0 14px}.art-body .cb .cb-n span{display:inline;margin:0;font:inherit;color:inherit}
.art-body .cb ul{margin-bottom:18px}.art-body .cb .btn{display:flex;width:100%;min-width:0;min-height:50px;margin:auto 0 0;padding:0 14px;font-size:1rem;border-radius:12px;box-shadow:none}
.art-body .cb .c-sp{background:#fff;color:var(--blue)!important;border:1.5px solid var(--blue);text-decoration:none!important}.cb-t{align-self:flex-start;margin:0 0 8px;padding:4px 10px;border-radius:99px;background:#E8F6EE;color:#0B5F31;font:600 .82rem/1.2 var(--f-body)}
.art-body .co>p.in{margin:-6px 0 20px}.art-body .cb-q{margin:0}
.fd-b .ft2{display:block;margin:0 0 20px}.fd-b .ft2 picture,.fd-b .ft2-b{display:none}.fd-b .ft2,.fd-b .ft2::before{border:0;box-shadow:none;background:none;padding:0}.fd-b .ft2::before{display:none}.fd-b .ft2-n{font:700 1.06rem/1.35 var(--f-head);color:var(--ink);margin:0}.fd-b .ft2-r{margin:0 0 6px;color:var(--muted);font-weight:500}.fd-b .ft2-best{background:none;border:0;padding:0;margin:0 0 8px}
.art-body .fd-b ul,.art-body .fd-b ol{padding-left:20px}.art-body .related .card p{display:none}
.mk{display:grid;gap:18px}.mk .btn{width:100%;min-height:54px;border-radius:12px;box-shadow:none}.art-body .mk .mk-sm{margin:0;font-size:.92rem;color:var(--muted)}
.art-body .srcline{margin:20px 0 0;font-size:.88rem;color:var(--muted)}
@media(max-width:640px){.art-body .fd-b table{table-layout:fixed;width:100%;min-width:0;font-size:.82rem}.art-body .fd-b th,.art-body .fd-b td{padding:9px 6px;overflow-wrap:break-word;hyphens:auto}}
@media(min-width:760px){.cg-l div{display:grid;grid-template-columns:230px 1fr;gap:24px}.cg-l dt{margin:0}.mk .btn{width:auto;justify-self:start;padding:0 28px}}
@media(min-width:1000px){.co .cb{grid-template-columns:repeat(3,minmax(0,1fr))}.art-body .cb li{white-space:normal}.nr{max-width:820px}.trs-list{grid-template-columns:repeat(2,1fr);max-width:820px}.cb article{padding:28px 26px}.art-body .cb-q{text-align:center;max-width:none}}
'''
PRO = {'Samuel': ('Native French speaker · 6 years of experience', 'Switches easily into English, so beginners never feel lost. You speak French from the very first class.'),
       'Ritika': ('TEF and TCF Canada specialist · 7 years of experience', 'C1-level French. Teaches the language and the exam strategy together, task by task, so you know what the examiner wants.')}
def dl(tbl):
    hd = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<th scope="col">(.*?)</th>', tbl, re.S)]; out = ''
    for h, tds in re.findall(r'<tr><th scope="row">(.*?)</th>(.*?)</tr>', tbl, re.S):
        c = [x.strip().rstrip('.') for x in re.findall(r'<td>(.*?)</td>', tds, re.S)]
        out += f'<div><dt>{h}</dt><dd>{c[0]}.' + ''.join(f'<span class="hw"><b>{hd[i + 1].replace("How PrepEve coaches it", "How we coach it")}:</b> {x}.</span>' for i, x in enumerate(c[1:], 1)) + '</dd></div>\n'
    return f'<dl class="cg-l">\n{out}</dl>'
def build(slug):
    img, pos, h, big, para, opened = P[slug]; s = rd(slug)
    if 'class="clean-top"' in s: return False
    main = re.search(r'<main.*?</main>', s, re.S).group(); b = re.search(r'<article[^>]*>(.*)</article>', main, re.S).group(1)
    def take(p, need=True):
        nonlocal b
        m = re.search(p, b, re.S)
        if not m:
            assert not need, (slug, p); return ''
        b = b[:m.start()] + b[m.end():]; return m.group()
    crumbs, h1, meta = take(r'<p class="crumbs">.*?</p>'), take(r'<h1.*?</h1>'), take(r'<p class="meta-line">.*?</p>')
    ans = re.sub(r'^<p class="answer">|</p>$', '', take(r'<p class="answer">.*?</p>')); S = re.split(r'(?<=[.!?])\s+(?=[A-Z])', ans)
    take(r'<p class="fee-note">.*?</p>', False); aside = take(r'<aside class="lead-box".*?</aside>'); ftr = take(r'<section class="ftr".*?</section>'); take(r'<nav class="toc".*?</nav>', False)
    fees, mock, rcic, who = take(r'<section class="fx-fees".*?</section>', False), take(r'<section class="mkb".*?</section>', False), take(r'<aside class="rcic-profile".*?</aside>', False), take(r'<section class="trs".*?</section>', False)
    take(r'<section class="fx-band".*?</section>', False); take(r'<p class="city-banner">.*?</p>', False)
    offres, src, endcta, related = take(r'<aside class="offres".*?</aside>', False), take(r'<p class="srcline">.*?</p>', False), take(r'<section class="endcta".*?</section>'), take(r'<section class="related".*?</section>')
    faqh, faq = re.match(r'(<h2 id="faq">.*?</h2>)\s*<div class="faq">(.*)</div>$', take(r'<h2 id="faq">.*?</h2>\s*<div class="faq">(?:<details>.*?</details>\s*)+</div>'), re.S).groups()
    bits = re.split(r'(?=<h2 id=)', b); lead = bits[0].strip(); sec = {}
    for x in bits[1:]: m = re.match(r'(<h2 id="([^"]+)">.*?</h2>)(.*)$', x, re.S); sec[m.group(2)] = (m.group(1), m.group(3).strip())
    name = {'tef': 'TEF Canada', 'tcf': 'TCF Canada'}.get(slug[:3], 'French') ; guide = slug in ('tef-canada', 'tcf-canada')
    fix = lambda x: x.replace('Depend on your level and course; ask on WhatsApp', FEES_DD)
    # form: fields untouched, small lines around it shortened
    aside = re.sub(r'<br><span class="lb-star">.*?(?=</p>)', '', aside, flags=re.S).replace('id="enquiry"', 'id="enquiry" style="scroll-margin-top:84px"')
    wa = re.search(r'<div class="mcta-row"><a href="([^"]+)"', s).group(1)
    pics = dict(re.findall(r'<div class="ft2">(<picture>.*?</picture>)<div><p class="ft2-n">(.*?)</p>', ftr, re.S)); pics = {v: k for k, v in pics.items()}
    fh = re.search(r'<h2 id="ftr-h">.*?</h2>', ftr, re.S).group()
    cards = ''.join(f'<div class="trs-card">{pics[n].replace("<picture>", chr(60) + "picture class=" + chr(34) + "trs-av" + chr(34) + ">")}<div><b>{n}</b><span>{PRO[n][0]}</span><p>{PRO[n][1]}</p></div></div>\n' for n in ('Samuel', 'Ritika'))
    trainers = f'<section class="trs" aria-labelledby="ftr-h">\n{fh}\n<div class="trs-list">\n{cards}</div>\n</section>'
    prof = '\n'.join(re.findall(r'<p>Every .*?</p>|<p>You learn .*?</p>', ftr, re.S)[:1] + re.findall(r'<div class="ft2">.*?</a></div></div>', ftr, re.S)); assert prof.count('ft2-cta') == 2, slug; prof = re.sub(r'<picture>.*?</picture>', '', prof, flags=re.S)
    def feebox():
        if not fees: return ''
        out = ''
        for i, x in enumerate(re.findall(r'<div class="fx-fee(?: best)?">.*?</a></div>', fees, re.S)):
            t = re.search(r'<span class="tag">(.*?)</span>', x); g = lambda p: re.search(p, x, re.S).group(1)
            out += f'<article>{f"<span class={chr(34)}cb-t{chr(34)}>{t.group(1)}</span>" if t else ""}<h3>{g(r"<h3>(.*?)</h3>")}</h3><p>{g(r"<p class=.per.>(.*?)</p>")}</p><div class="cb-n">{g(r"<div class=.amt.>(.*?)</div>")}</div>{g(r"(<ul>.*?</ul>)")}<a class="btn {"btn-primary" if i == 0 else "c-sp"}" href="#enquiry">Book a free class</a></article>\n'
        hd = re.search(r'<h2 id="fees-h">.*?</h2>', fees, re.S).group(); q = re.search(r'<a href="([^"]+)"[^>]*data-cta="([^"]+)"', fees); assert out.count('<article>') == 3
        return f'<section class="co" id="fees" aria-labelledby="fees-h">\n{hd.replace("in 2026", "in 2027")}\n<p class="in">{re.search(r"</h2>.<p>(.*?)</p>", fees, re.S).group(1).replace(" Choose how you pay:", "")}</p>\n<div class="cb">\n{out}</div>\n<p class="cb-q">Not sure? <a href="{q.group(1)}" target="_blank" rel="noopener" data-cta="{q.group(2)}">Ask us on WhatsApp</a>.</p>\n</section>'
    def mocks():
        g = lambda p: re.search(p, mock, re.S).group()
        return f'<section class="nr mk" aria-labelledby="mkb-h">\n<div>{g(r"<h2.*?</h2>")}\n{g(r"</h2>.*?</ul>")[5:]}</div>\n{g(r"<a class=.btn.*?</a>")}\n{g(r"<p class=.mk-sm.>.*?</p>")}\n</section>' if mock else ''
    done = []
    def opn(k):
        if k == T: return trainers
        if k == F: return feebox()
        if k == 'mock': return mocks()
        done.append(k); h2, body = sec[k]
        t = re.search(r'<div class="tbl-wrap">.*?</table></div>', body, re.S)
        if t and k in ('covers', 'levels'): body = body.replace(t.group(), dl(t.group()))
        return f'<section class="nr" aria-labelledby="{k}">\n{h2}\n{fix(body)}\n</section>'
    openhtml = '\n\n'.join(filter(None, map(opn, opened)))
    fold = lambda h2, body: f'<details class="fd"><summary>{h2}</summary><div class="fd-b">{fix(body)}</div></details>'
    kf = re.search(r'<dl class="keyfacts">.*?</dl>', lead, re.S)
    folds = [fold(f'<h2 id="glance">{name + (" at a glance" if guide else " coaching at a glance")}</h2>', f'<p>{ans}</p>\n{lead}')]
    folds += [fold(h2, body) for k, (h2, body) in sec.items() if k not in done]
    folds.append(fold('<h2 id="profiles">More about Samuel and Ritika</h2>', prof))
    if who: folds.append(fold(re.search(r'<h2.*?</h2>', who, re.S).group(), f'<p><b>Sanjita</b>, {re.search(r"<b>Sanjita</b><span>(.*?)</span>", who, re.S).group(1)}. {re.search(r"</span><p>(.*?)</p>", who, re.S).group(1)}</p>'))
    if rcic: folds.append(fold('<h2 id="rcic">Canada PR help from a licensed consultant</h2>', re.search(r'<p>.*?</p>', rcic, re.S).group() + '\n<p>' + re.sub(r' class="btn btn-wa"', '', re.search(r'<a .*?</a>', rcic, re.S).group()) + '</p>'))
    if offres: folds.append(fold(re.search(r'<h2.*?</h2>', offres, re.S).group(), re.sub(r'^<aside[^>]*>\s*<h2.*?</h2>|</aside>$', '', offres, flags=re.S)))
    fq = re.findall(r'<details>.*?</details>', faq, re.S); nfq = len(fq); rest = f'<details class="fq-m"><summary>{nfq - 4} more questions</summary><div class="faq">{"".join(fq[4:])}</div></details>' if nfq > 5 else ''.join(fq[4:])
    bl = ' '.join(S[i] for i in big) + ('' if guide else ' <b>Start with a free class.</b>')
    meta = re.sub(r'Last updated: \d+ \w+ \d{4}', 'Last updated: 25 December 2026', meta)
    alt = re.search(r'<p class="city-banner"><img[^>]*alt="([^"]*)"', main); alt = alt.group(1) if alt else 'Online French coaching for TEF and TCF Canada - PrepEve'
    new = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">
<div class="clean-top">
<div class="ct-l">
{crumbs}
<div class="tp-h">
{h1}
<p class="city-banner" style="--pos:{pos};--h:{h}"><img src="/assets/img/{img}" alt="{alt}" width="1500" height="844" fetchpriority="high" decoding="async"></p>
</div>
<p class="city-ans">{bl}</p>
<div class="tp-c"><a class="btn c-wa" href="{wa}" target="_blank" rel="noopener" data-cta="{slug}-top-wa">{WA}WhatsApp a trainer now</a><a class="btn btn-primary" href="#enquiry" data-cta="{slug}-top-book">Book my free class</a></div>
<p class="answer">{' '.join(S[i] for i in para)}</p>
</div>
{aside}
</div>

{openhtml}

<section class="lc" aria-labelledby="lc-h">
<h2 id="lc-h">{f"More about {name}" if guide else "More about our French coaching"}</h2>
{chr(10).join(folds)}
</section>

<section class="fq" aria-labelledby="faq">
{faqh}
<div class="faq">{"".join(fq[:4])}{rest}</div>
</section>

{endcta}

{related}
{src}
{meta}
</article>
</div>
{opener}
</main>'''
    o = s.replace(main, new); o = re.sub(r'("dateModified": ?")[^"]*', r'\g<1>2026-12-25', o)
    i = o.rindex('</style>', 0, o.index('<body')) + 8; o = o[:i] + '\n<style id="cln">\n' + css + EXTRA + '</style>' + o[i:]
    open(os.path.join(R, slug, 'index.html'), 'w', encoding='utf-8').write(o); print('  ', slug, 'faq', nfq, 'folds', len(folds)); return True
print(sum(build(x) for x in P if not only or x in only), 'French pages cleaned')

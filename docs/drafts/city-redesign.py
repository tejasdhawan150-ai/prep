"""Rebuild the IELTS city pages: city photo on top, form after two short paragraphs, three
trainers, courses in plain words, scorecards, one review, folded local text. Usage: city-redesign.py <site folder> [slug ...]"""
import re, sys, os, glob, html
from urllib.parse import quote
ROOT = sys.argv[1].rstrip('/'); ONLY = sys.argv[2:]
CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'city-redesign.css'), encoding='utf-8').read()
SKIP = ('fees-india', 'for-', 'online'); CANADA = ('canada', 'toronto', 'calgary', 'edmonton', 'surrey', 'winnipeg')
KEEP = re.compile(r'Doha|crossing the city for a batch|across Chennai traffic')
WA='<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.8 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1-.4-.1-1-.3-1.7-.6-3-1.3-5-4.3-5.1-4.5-.2-.2-1.2-1.6-1.2-3.1s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.1.1.3 0 .5l-.3.5-.5.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2.1 1.4 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.6.3.1.2.1.8-.1 1.5Z"/></svg>'

OPENER = '''<script>
/* Links to a folded part open it */
(function(){function o(h){var e=h.length>1&&document.getElementById(h.slice(1)),d=e&&e.closest('details');for(;d;d=d.parentElement.closest('details'))d.open=true}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a)o(a.hash)});addEventListener('hashchange',function(){o(location.hash)});o(location.hash)})();
</script>'''
HINT = {}
def cls(m):
    t = m.group(0)
    if KEEP.search(t): return t
    return re.sub(r'\bBatches\b', 'Classes', re.sub(r'\bbatches\b', 'classes', re.sub(r'\bBatch\b', 'Class', re.sub(r'\bbatch\b', 'class', t))))
def nobatch(x):
    return re.sub(r'(?<=[.>"!?])[^.<>"]*\bbatch(?:es)?\b[^.<>"]*', cls, x).replace('%20batch%20timings', '%20class%20timings')
def balance(x):
    out, depth = [], 0
    for t in re.split(r'(<div\b[^>]*>|</div>)', x):
        if t.startswith('<div'): depth += 1
        elif t == '</div>':
            if not depth: continue
            depth -= 1
        out.append(t)
    return ''.join(out)

def build(path):
    src = open(path, encoding='utf-8').read()
    if 'class="clean-top"' in src: return None
    slug = os.path.basename(os.path.dirname(path)); key = slug[15:]
    main = re.search(r'<main id="main" class="art">.*?</main>', src, re.S).group(0)
    inner = main[main.index('<article class="art-body">') + 26:main.rindex('</article>')]
    rest = inner
    def take(p, need=True):
        nonlocal rest
        m = re.search(p, rest, re.S)
        if not m:
            if need: raise SystemExit(slug + ': not found ' + p[:60])
            return ''
        rest = rest[:m.start()] + rest[m.end():]
        return m.group(0)
    comment = take(r'^\s*<!--.*?-->', False); crumbs = take(r'<p class="crumbs">.*?</p>'); h1 = take(r'<h1>.*?</h1>')
    ans = re.sub(r' style="[^"]*"', '', take(r'<p class="city-ans".*?</p>', False))
    aside = take(r'<aside class="lead-box".*?</aside>'); meta = take(r'<p class="meta-line">.*?</p>'); answer = take(r'<p class="answer">.*?</p>')
    tc = re.sub(r' style="[^"]*"', '', take(r'<p class="tc-near".*?</p>', False)); banner = take(r'<p class="city-banner">.*?</p>')
    take(r'<section class="trs".*?</section>'); scs = take(r'<section class="scs".*?</section>'); gst = take(r'<section class="gstrip".*?</section>')
    take(r'<nav class="toc".*?</nav>', False); endcta = take(r'<section class="endcta".*?</section>'); related = take(r'<section class="related".*?</section>', False)
    rest = balance(re.sub(r'<div class="(?:cb-wrap|fd-wrap)">', '', rest, count=1)) if 'cb-wrap' in rest else balance(rest)
    parts = re.split(r'(?=<h2\b)', rest); lead = parts[0].strip(); secs = [p.strip() for p in parts[1:]]
    faq = next(p for p in secs if '<h2 id="faq"' in p[:40]); secs.remove(faq)
    place = html.unescape(re.search(r'data-intro="[^"]*?I(?:&#x27;|\')m in (.*?) and I', aside).group(1)) if re.search(r'data-intro="[^"]*?I(?:&#x27;|\')m in (.*?) and I', aside) else {'canada': 'Canada', 'uae': 'the UAE'}.get(key, key.replace('-', ' ').title())
    m = re.search(r'Join live classes from home in (.*?)\. A trainer', ans); C = m.group(1) if m else html.escape(place, quote=False)
    if not ans: ans = '<p class="city-ans">Join live classes from home in ' + C + '. A trainer marks every essay and runs your speaking mocks. <b>Start with a free class.</b></p>'
    def wa(extra, name, label, c='btn c-wa'):
        u = 'https://wa.me/919877714284?text=' + quote(f"Hi PrepEve! I'm in {place}. {extra} Please share the details.", safe="")
        return f'<a class="{c}" href="{u}" target="_blank" rel="noopener" data-cta="{slug}-{name}">{WA}{label}</a>'
    t = re.search(r'<a class="btn btn-wa"[^>]*data-cta="[^"]*-top-wa"[^>]*>.*?</a>\n?', aside, re.S)
    if t: aside = aside.replace(t.group(0), '')
    u = re.search(r'href="(https://wa\.me/[^"]+)"', t.group(0) if t else aside).group(1)
    top = f'<div class="tp-c"><a class="btn c-wa" href="{u}" target="_blank" rel="noopener" data-cta="{slug}-top-wa">{WA}WhatsApp a trainer now</a><a class="btn btn-primary" href="#enquiry" data-cta="{slug}-top-book">Book my free class</a></div>'
    # the existing answer, split into two short paragraphs
    a = re.match(r'<p class="answer">(.*)</p>$', answer, re.S).group(1); S = re.split(r'(?<=[.!?])\s+(?=[A-Z])', a); k = 1
    while k < len(S) - 1 and len(re.sub('<[^>]+>', '', ' '.join(S[:k]))) < len(re.sub('<[^>]+>', '', a)) * .45: k += 1
    para = f'<p class="answer">{" ".join(S[:k])}</p>'; more = f'<p>{" ".join(S[k:])}</p>' if len(S) > 1 else ''
    tight = '' if key in ('delhi', 'mumbai', 'uae') else ' style="--pos:100%;--h:' + ('144%' if key in ('kolkata', 'bahrain', 'calgary', 'edmonton', 'canada') else '130%') + '"'
    banner = banner.replace('<p class="city-banner">', f'<p class="city-banner"{tight}>').replace(' loading="lazy"', '').replace(' decoding="async"', ' fetchpriority="high" decoding="async"')

    # 3. trainers
    T=[('sanjita','Sanjita','Founder and trainer · Regulated Canadian Immigration Consultant','Sanjita, founder and trainer at PrepEve','Plans your prep around the band your visa or PR needs, so your practice fits your goal.'),
    ('jennifer','Jennifer','IELTS trainer · 14 years of experience','Jennifer, IELTS trainer at PrepEve','Marks your essays, runs <span class="nw">1-on-1</span> speaking mocks and explains every doubt clearly.'),
    ('ashna','Ashna','IELTS trainer, Reading and Speaking specialist · 10 years of experience','Ashna, IELTS trainer at PrepEve','Teaches exam strategies, gives personalised feedback, and builds your fluency and confidence.')]
    trs='''<section class="trs" aria-labelledby="trs-h">
<h2 id="trs-h">Who will teach you?</h2>
<div class="trs-list">
'''+'\n'.join(f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{k}-240.webp" type="image/webp"><img src="/assets/img/{k}-240.jpg" alt="{alt}" width="84" height="84" loading="lazy"></picture><div><b>{n}</b><span>{r}</span><p>{d}</p></div></div>' for k,n,r,alt,d in T)+'\n</div>\n</section>'

    # 4. scorecards: caption from the alt text, best scores first
    figs=re.findall(r'<figure class="sc-item">.*?</figure>',scs,re.S)
    def cap(f):
        a=html.unescape(re.search(r'alt="([^"]*)"',f).group(1))
        m=re.match(r'(IELTS [\w ]+?) Test Report Form, overall ([\d.]+)',a)
        if m: return m.group(2),m.group(1)
        m=re.match(r'(CELPIP-General) score report, average ([\d.]+)',a)
        if m: return m.group(2),m.group(1)+' average'
        m=re.search(r'Overall ([\d.]+) \((.*?)\)',a)
        if m: return m.group(1),m.group(2)
        m=re.search(r'overall ([\d.]+) in (IELTS \w+)',a)
        if m: return m.group(1),m.group(2)
        m=re.search(r': (L [\d.]+, R [\d.]+), (.*?), with',a)
        return ('',m.group(1)+', '+m.group(2)) if m else ('','')
    first=['f10-v2','f09-v2','f04-v2']
    key=lambda f:next((i for i,n in enumerate(first) if n+'.' in f),9)
    figs=sorted(figs,key=key)
    def fig(f):
        b,t=cap(f); c=(f'<b>{b}</b>' if b else '')+f'<span>{t}</span>'
        return f.replace('<figure class="sc-item">','<figure class="sc-item"><figcaption>'+c+'</figcaption>')
    i0=scs.index(re.search(r'<figure class="sc-item">',scs).group(0)); i1=scs.rindex('</figure>')+9
    scs=scs[:i0]+'\n      '.join(map(fig,figs))+scs[i1:]
    scs=scs.replace('<p>Personal details are hidden.</p>','<p>Personal details are hidden. Tap to open.</p>')

    scs = scs.replace('</h2>\n<p>Personal details are hidden. Tap to open.</p>', '</h2>\n<p>Personal details are hidden. Tap to open.</p>')
    # the local text, folded
    if tc:
        tc = tc.replace('IDP, Nehru Place and Netaji Subhash Place.', 'IDP, at Nehru Place, Netaji Subhash Place and Rajouri Garden.')
        k = next((i for i, x in enumerate(secs) if 'id="test"' in x[:40]), 0); h = secs[k].index('</h2>') + 5; secs[k] = secs[k][:h] + '\n' + tc + secs[k][h:]
    def fold(s, i):
        m = re.match(r'(<h2\b[^>]*>.*?</h2>)(.*)$', s, re.S); d = re.search(r'id="([^"]+)"', m.group(1)[:80]); hint = HINT.get(d.group(1) if d else '', '')
        return f'<details class="fd"><summary>{m.group(1)}</summary><div class="fd-b">{m.group(2).strip()}</div></details>'
    folds = '\n'.join(fold(s, i) for i, s in enumerate(secs)).replace('class="btn btn-wa"', 'class="btn c-wa"')
    if 'keyfacts' in lead: lead = re.sub(r'<dl class="keyfacts">.*?</dl>', lambda m: f'<details class="fd"><summary><h2>Quick facts</h2></summary><div class="fd-b">{m.group(0)}</div></details>', lead, flags=re.S)
    local = f'<section class="lc" aria-labelledby="lc-h">\n<h2 id="lc-h">IELTS in {C}: what to know</h2>\n{more}\n{lead}\n{folds}\n</section>'
    # 7. FAQ: first four open to view, the rest one tap away
    qs=re.findall(r'<details>.*?</details>',faq,re.S)
    order=[q for q in qs if re.search(r'best IELTS coaching|better than a classroom|working full time',q)]
    rest=[q for q in qs if q not in order]
    if len(order)<2: order,rest=qs[:4],qs[4:]
    faqh=re.match(r'<h2.*?</h2>',faq,re.S).group(0)
    faqs=f'''<section class="fq" aria-labelledby="faq">
{faqh}
<div class="faq">{''.join(order)}<details class="fq-m"><summary>{len(rest)} more questions</summary><div class="faq">{''.join(rest)}</div></details></div>
</section>'''

    aside = re.sub(r'<br><span class="lb-star">.*?(?=</p>)', '', aside, flags=re.S); aside = re.sub(r'<p class="lb-res".*?</p>\n?', '', aside, flags=re.S)
    scs = scs.replace('<p>Personal details are hidden. Tap to open.</p>', '<p>Taranjeet went from 6.5 to 8.5, Pratishtha from 6.0 to 8.0 and Deepanshu from 6.5 to 7.5. Every student starts from a different place, so we never promise a band.</p>')
    courses = f'''<section class="co" aria-labelledby="courses">
<h2 id="courses">What you can join</h2>
<dl><div><dt>Live Coaching</dt><dd>15 one-to-one classes of 1.5 hours in 30 days, at times you choose. Every essay marked, 1-on-1 speaking mocks and 5 full mock tests.</dd></div>
<div><dt>1-on-1 Mentorship</dt><dd>Everything in Live Coaching, plus your own coach, a personal study plan and feedback within 4 hours.</dd></div>
<div><dt>Self-Paced</dt><dd>30 recorded lectures, 2 mock tests and notes, with 30 days of access.</dd></div></dl>
{wa('Which course fits me?', 'course-wa', 'Ask which course fits you')}
</section>'''
    one_review = '<section class="qu" aria-label="Google review"><blockquote>“After just one month of classes, I achieved the high band score I was aiming for.”</blockquote><p>Abhishek Pandey · <a href="/#google-reviews">Google reviews</a></p></section>'
    new = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">
{comment.strip()}
<div class="clean-top">
<div class="ct-l">
{crumbs}
<div class="tp-h">
{h1}
{banner}
</div>
{ans}
{top}
{para}
</div>
{aside}
</div>

{trs}

{courses}

{scs}

{one_review}

{local}

{faqs}

{endcta}

{related}
{meta}
</article>
</div>
{OPENER}
</main>'''
    o = src.replace(main, new); i = o.index('</style>\n</head>') if '</style>\n</head>' in o else None
    o = o[:i] + CSS + o[i:] if i else o.replace('</head>', '<style>' + CSS + '</style>\n</head>', 1)
    b = o.index('<body'); o = nobatch(o[:b]) + nobatch(o[b:])
    open(path, 'w', encoding='utf-8').write(o)
    return main, new, slug, place, C, len(secs), len(lead)

if __name__ == '__main__':
    n = 0
    for f in sorted(glob.glob(ROOT + '/ielts-coaching-*/index.html')):
        d = os.path.basename(os.path.dirname(f))[15:]
        if d.startswith(SKIP) or (ONLY and d not in ONLY): continue
        r = build(f)
        if r: n += 1; print('  ', *r[2:])
    print(n, 'pages rebuilt')

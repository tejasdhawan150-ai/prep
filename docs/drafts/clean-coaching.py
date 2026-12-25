#!/usr/bin/env python3
"""Cleaner IELTS coaching page, in the same design as the city pages. Every word of the old page is kept (long parts folded).
Usage: python3 -I clean-coaching.py <site folder>   (HELD: publish only on the owner's yes)"""
import os, re, sys
R = sys.argv[1]; f = os.path.join(R, 'online-ielts-coaching-india/index.html'); s = open(f, encoding='utf-8').read()
if 'class="clean-top"' in s: sys.exit('already done')
city = open(os.path.join(R, 'ielts-coaching-delhi/index.html'), encoding='utf-8').read()
main = re.search(r'<main.*?</main>', s, re.S).group(); cmain = re.search(r'<main.*?</main>', city, re.S).group()
def one(p, t=main): m = re.findall(p, t, re.S); assert len(m) == 1, (p, len(m)); return m[0]
SL = 'online-ielts-coaching-india'
comment = one(r'<!-- \[VERIFY.*?-->'); crumbs = one(r'<p class="crumbs">.*?</p>'); h1 = one(r'<h1.*?</h1>'); answer = one(r'<p class="answer">(.*?)</p>')
glance = one(r'<section class="glance".*?</h2>(<ul>.*?</ul>)</section>'); meta = one(r'<p class="meta-line">.*?</p>'); logo = one(r'<p class="art-logo">(<img.*?>)</p>'); keyf = one(r'<dl class="keyfacts">.*?</dl>')
aside = one(r'<aside class="lead-box".*?</aside>'); rcic_p = one(r'<h3>Sanjita, RCIC</h3>\s*(<p>.*?</p>)'); rcic_wa = one(r'<a href="([^"]+)" class="btn btn-wa"[^>]*data-cta="online-ielts-coaching-india-rcic-wa"')
endcta = one(r'<section class="endcta".*?</section>'); related = one(r'<section class="related".*?</section>'); trs_sub = one(r'<p class="trs-sub">(.*?)</p>')
S = {k: (h, b.strip()) for h, k, b in re.findall(r'(<h2 id="([a-z-]+)">.*?</h2>)(.*?)(?=<h2|<section|$)', main, re.S)}
# from the city pages: design, trainers, course boxes, captioned scorecards, link-opens-fold script
css = one(r'(/\* clean city page \*/.*?)</style>', city); trs = one(r'<section class="trs".*?</section>', cmain); boxes = one(r'<div class="cb">.*?\n</div>', cmain); scs = one(r'<section class="scs".*?</section>', cmain); opener = one(r'<script>\n/\* Links to a folded.*?</script>', cmain)
WA = one(r'data-cta="ielts-coaching-delhi-top-wa">(<svg.*?</svg>)', cmain); wa_top = one(r'<div class="mcta-row"><a href="([^"]+)"', s)
aside = re.sub(r'<br><span class="lb-star">.*?(?=</p>)', '', aside, flags=re.S); aside = re.sub(r'<p class="lb-res".*?</p>\n?', '', aside, flags=re.S).replace('id="enquiry"', 'id="enquiry" style="scroll-margin-top:84px"')
trs = trs.replace('Who will teach you?', 'Who will teach you IELTS?').replace('</section>', f'<p class="tr-n">Taking IELTS for Canada PR? <a href="{rcic_wa}" target="_blank" rel="noopener" data-cta="{SL}-rcic-wa">Ask Sanjita</a> which band you need for your CRS score.</p>\n</section>')
ask = 'https://wa.me/919877714284?text=Hi%20PrepEve%21%20Which%20IELTS%20course%20fits%20me%3F%20Please%20share%20the%20details%20and%20fees.'
def fold(k, title=None, body=None):
    h, b = S[k] if body is None else (f'<h2 id="{k}">{title}</h2>', body)
    return f'<details class="fd"><summary>{h}</summary><div class="fd-b">{b}</div></details>'
def sec(k): h, b = S[k]; return f'<section class="nr" aria-labelledby="{k}">\n{h}\n{b}\n</section>'
glance = glance.replace('</b>', ':</b> ')
S['plans'] = (S['plans'][0], S['plans'][1].replace('<table class="cmp"', '<table id="plans-t" class="cmp"', 1))
meta = re.sub(r'Last updated: \d+ \w+ \d{4}', 'Last updated: 25 December 2026', meta)
facts = f'<p>{answer}</p>\n{glance}\n{keyf}\n<p>{trs_sub}</p>\n{rcic_p}'
folds = '\n'.join([fold('facts', 'PrepEve online IELTS coaching at a glance', facts), fold('plans'), fold('how'), fold('options'), fold('who'), fold('why-online'), fold('results'), fold('ielts-facts'), fold('start'), fold('how-to-choose')])
fq = re.findall(r'<details>.*?</details>', S['faq'][1], re.S); assert len(fq) >= 15 and ''.join(fq) == re.search(r'<div class="faq">(.*)</div>$', S['faq'][1], re.S).group(1)
faqs = f'<section class="fq" aria-labelledby="faq">\n{S["faq"][0]}\n<div class="faq">{"".join(fq[:4])}<details class="fq-m"><summary>{len(fq)-4} more questions</summary><div class="faq">{"".join(fq[4:])}</div></details></div>\n</section>'
quote = one(r'<section class="qu".*?</section>', cmain)
new = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">
{comment}
<div class="clean-top">
<div class="ct-l">
{crumbs}
<div class="tp-h">
{h1}
<p class="city-banner">{logo.replace('decoding="async"', 'fetchpriority="high" decoding="async"')}</p>
</div>
<p class="city-ans">Live 1-on-1 classes from anywhere in India. A trainer marks every essay and runs your speaking mocks. <b>Start with a free class.</b></p>
<div class="tp-c"><a class="btn c-wa" href="{wa_top}" target="_blank" rel="noopener" data-cta="{SL}-top-wa">{WA}WhatsApp a trainer now</a><a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="answer">PrepEve offers live online IELTS coaching for Academic and General Training, for any target band from 6 to 8+. Live Coaching is one student per class: 15 classes of 1.5 hours over 30 days, at any time you choose, plus 5 full mock tests. Plans start at ₹4,999, and your first class is free.</p>
</div>
{aside}
</div>

{trs}

<section class="co" aria-labelledby="courses">
<h2 id="courses">What you can join</h2>
{boxes}
<p class="co-f">Self-Paced is ₹4,999 on its own, and comes with both live courses. Ask us for the Live Coaching and Mentorship fees.</p>
<a class="btn c-wa" href="{ask}" target="_blank" rel="noopener" data-cta="{SL}-course-wa">{WA}Ask which course fits you</a>
</section>

{scs}

{sec('syllabus')}

{sec('feedback')}

{sec('six-five')}

{sec('which-format')}

{quote}

<section class="lc" aria-labelledby="lc-h">
<h2 id="lc-h">More about our IELTS coaching</h2>
{folds}
</section>

{faqs}

{endcta}

{related}
{meta}
</article>
</div>
{opener}
</main>'''
EXTRA = '''
/* coaching page */
.tp-h .city-banner{--pos:81%;--h:112%}
@media(max-width:640px){.art-body .fd-b #plans-t{table-layout:fixed;width:100%;min-width:0;font-size:.8rem}.art-body .fd-b #plans-t th,.art-body .fd-b #plans-t td{padding:9px 5px;overflow-wrap:break-word;hyphens:auto}}
.art-body .tr-n{margin:28px 0 0}.art-body .co-f{margin:0 0 18px}
.nr .cg-l div:last-child{border-bottom:0}
.art-body .fd-b ul,.art-body .fd-b ol{padding-left:20px}.art-body .fd-b .glance ul{padding:0}
.art-body .related .card p{display:none}
@media(min-width:1000px){.tp-h .city-banner{--pos:90%}.art-body .co-f{text-align:center;max-width:none}.nr{max-width:820px}}
</style>'''
new, k = re.subn(r'(<tr><th scope="row">Mock tests</th>)', r'<tr><th scope="row">Self-Paced course</th><td>Yes</td><td>Included</td><td>Included</td></tr>\n\1', new); assert k == 1, k
o = s.replace(main, new)
A = 'and WhatsApp support for queries, with 30-day access. Live Coaching classes are recorded too'; assert o.count(A) == 2, o.count(A)
o = o.replace(A, 'and WhatsApp support for queries, with 30-day access. If you join Live Coaching or 1-on-1 Mentorship, the Self-Paced course is included. Live Coaching classes are recorded too'); o = re.sub(r'("dateModified": ?")[^"]*', r'\g<1>2026-12-25', o)
o = o.replace('<style id="cgc">', '<style id="cln">\n' + css.replace('</style>', '') + '</style>\n<style id="cgc">', 1); i = o.index('<style id="cgc">'); j = o.index('</style>', i); o = o[:j] + EXTRA + o[j + 8:]
open(f, 'w', encoding='utf-8').write(o); print('clean coaching page built; FAQ', len(fq))

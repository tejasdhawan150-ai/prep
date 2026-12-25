#!/usr/bin/env python3
"""New page /our-trainers (HELD): five full trainer profiles, which trainer fits which goal, how they work, questions.
Only facts already published on the site. Usage: python3 -I trainer-page.py <site>"""
import html, json, os, re, sys
R = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); SL = 'our-trainers'; URL = f'https://www.prepeve.com/{SL}'
src = open(os.path.join(HERE, 'trainer-detail.py'), encoding='utf-8').read().split('done = 0')[0]; ns = {'__file__': __file__}; exec(src, ns); card, TCSS = ns['card'], ns['CSS']
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
s = rd('online-ielts-coaching-india/index.html'); fr = rd('tef-canada-coaching/index.html')
FIX = re.search(r'<style id="fr-fix">.*?</style>', fr, re.S).group()
T = 'Our IELTS, PTE, CELPIP & French Trainers | PrepEve'
D = 'Meet the PrepEve trainers: Jennifer (14 years), Ashna (10 years) and Sanjita for IELTS, PTE and CELPIP, Samuel and Ritika for French. Try a free class.'
assert len(T) <= 60 and len(D) <= 155, (len(T), len(D))
WA = lambda t: 'https://wa.me/919877714284?text=' + __import__('urllib.parse').parse.quote(t, safe='')
svg = re.search(r'data-cta="online-ielts-coaching-india-top-wa">(<svg.*?</svg>)', s, re.S).group(1)
def pic(n):
    lo = n.lower(); two = f'/assets/img/{lo}-240.webp 1x, /assets/img/{lo}-480.webp 2x' if os.path.exists(os.path.join(R, f'assets/img/{lo}-480.webp')) else f'/assets/img/{lo}-240.webp'
    return f'<picture><source srcset="{two}" type="image/webp"><img src="/assets/img/{lo}-240.jpg" alt="{n}, {ROLE[n][1]} at PrepEve" width="120" height="120" loading="lazy"></picture>'
ROLE = {'Sanjita': ('Founder and Trainer, Regulated Canadian Immigration Consultant', 'founder and trainer', 'IELTS, PTE and CELPIP. Regulated Canadian Immigration Consultant, licence R710792.', ['IELTS', 'PTE', 'CELPIP', 'TOEFL', 'Duolingo English Test', 'Canada PR']),
        'Jennifer': ('IELTS, PTE and CELPIP Trainer', 'IELTS, PTE and CELPIP trainer', 'Trainer with 14 years of experience. Marks essays, runs 1-on-1 speaking mocks and explains every doubt clearly.', ['IELTS', 'PTE', 'CELPIP', 'TOEFL', 'Duolingo English Test']),
        'Ashna': ('IELTS, PTE and CELPIP Trainer', 'IELTS, PTE and CELPIP trainer', 'English test trainer with 10 years of experience, specialising in Reading and Speaking.', ['IELTS', 'PTE', 'CELPIP']),
        'Samuel': ('French Trainer (native speaker)', 'native French-speaking trainer', 'Native French speaker, fluent in English, with 6 years of teaching A1 to C1 and preparing students for DELF, TEF Canada and TCF Canada.', ['French', 'DELF', 'TEF Canada', 'TCF Canada']),
        'Ritika': ('French Trainer, TEF and TCF Canada', 'TEF and TCF Canada trainer', 'French educator with C1-level French and 7 years of experience, specialising in TEF Canada and TCF Canada.', ['French', 'TEF Canada', 'TCF Canada'])}
EN, FR = ['Sanjita', 'Jennifer', 'Ashna'], ['Samuel', 'Ritika']
en = ''.join(card(n, pic(n)) for n in EN).replace('<p>IELTS trainer</p>', '<p>IELTS, PTE and CELPIP trainer</p>'); assert 'CELPIP trainer</p>' in en; fc = ''.join(card(n, pic(n)) for n in FR).replace('href="#enquiry"', 'href="/book-demo-french"')
GOAL = [('IELTS for Canada PR or a visa', 'Sanjita', 'Plans your prep around the band your route needs.'), ('Your Writing score is stuck', 'Jennifer', 'Marks your essays and explains every mistake.'), ('Reading or Speaking is holding you back', 'Ashna', 'Teaches reading strategies and builds your speaking.'),
        ('You are starting French from zero', 'Samuel', 'Native speaker who switches into English when you need it.'), ('You need NCLC 7 for Canada PR', 'Ritika', 'Teaches the TEF and TCF Canada exam, task by task.')]
goal = ''.join(f'<div><dt>{a}</dt><dd><b>{b}</b><span>{c}</span></dd></div>\n' for a, b, c in GOAL)
STEP = [('Assess', 'Your trainer finds where you are losing marks now.'), ('Diagnose', 'Together you see the few weaknesses behind your score.'), ('Train', 'You practise those weaknesses, not general lessons.'), ('Correct', 'Your trainer goes through your work and tells you exactly what to change.'), ('Repeat', 'You practise again under real exam conditions until the mistake is gone.')]
GET = [('One-to-one classes', 'Just you and your trainer. The whole class is spent on your mistakes.'), ('Class times you choose', 'Morning, evening, late night or weekend.'), ('Every class recorded', 'Watch it again, or catch up on anything you missed.'), ('Your work marked by a person', 'Essays and speaking are checked by a named trainer.'), ('Help between classes', 'Ask your question on WhatsApp.'), ('A free first class', 'Meet a trainer and check your level before you pay anything.')]
FAQ = [("Who are PrepEve's trainers?", 'Sanjita, Jennifer and Ashna teach IELTS, PTE and CELPIP. Samuel and Ritika teach French for TEF Canada, TCF Canada and DELF. Every live class is one-to-one with one of them.'),
 ('How experienced are the trainers?', 'Jennifer has 14 years of experience and Ashna has 10. In French, Samuel has 6 years of teaching experience and Ritika has 7. Sanjita is the founder of PrepEve and a Regulated Canadian Immigration Consultant (licence R710792).'),
 ('Who marks my IELTS essays?', 'A PrepEve trainer, not an anonymous grader. You see what is wrong, why it costs you marks and what to change. In Live Coaching there is no limit on the essays you can send.'),
 ('Do you have a native French teacher?', 'Yes. Samuel is a native French speaker who is also fluent in English, so beginners can ask questions in English while hearing natural French from the first class.'),
 ('Can I message my trainer between classes?', 'Yes. You can send your questions on WhatsApp between classes.'),
 ('Are the classes one-to-one or in a group?', 'One-to-one. Every live class is one student and one trainer, at a time you choose, and every class is recorded for you.'),
 ('Can I meet a trainer before I pay?', 'Yes. Your first class is free. A trainer checks your level and tells you what to work on first.')]
form = re.search(r'<aside class="lead-box".*?</aside>', s, re.S).group().replace('online-ielts-coaching-india', SL)
faq = ''.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in FAQ)
REL = [('/online-ielts-coaching-india', 'Online IELTS coaching'), ('/pte-coaching', 'Online PTE coaching'), ('/celpip', 'CELPIP coaching'), ('/french-online-coaching', 'French online coaching'), ('/french-tutor-tef-tcf-canada', 'One-to-one French tutor'), ('/about', 'About PrepEve')]
CSS = '''<style id="our-tr">
.ot-g{margin:0}.ot-g div{padding:16px 0;border-top:1px solid var(--line)}.ot-g div:last-child{border-bottom:1px solid var(--line)}
.art-body .ot-g dt{margin:0 0 3px;font:600 1.04rem/1.4 var(--f-body);color:var(--ink)}.art-body .ot-g dd{margin:0;line-height:1.5;color:var(--ink-2)}.art-body .ot-g dd b{display:block;font:700 1.06rem/1.4 var(--f-head);color:var(--blue)}
.ot-t{display:grid;gap:18px;margin:0}.ot-t div{position:relative;padding:0 0 0 30px}.art-body .ot-t dt{margin:0 0 2px;font:700 1.05rem/1.4 var(--f-head);color:var(--ink)}.art-body .ot-t dd{margin:0;line-height:1.55;color:var(--ink-2)}
.ot-t div::before{content:"";position:absolute;left:4px;top:.3em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
.art-body .ot-q{margin:56px 0 0}.art-body .ot-q blockquote{margin:0;padding:0;border:0;background:none;font:700 1.3rem/1.45 var(--f-head);color:var(--ink);letter-spacing:-.01em}.art-body .ot-q figcaption{margin:12px 0 0;font-size:1rem;color:var(--muted)}
.art-body .ot-n{margin:20px 0 0}
@media(min-width:760px){.ot-t{grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 32px}.ot-g div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:24px}}
@media(min-width:1000px){.art-body .ot-q{margin-top:80px}.clean-top h1{max-width:15em}.ot-g div{grid-template-columns:minmax(0,1fr) minmax(0,1.4fr)}.ot-q{padding:44px 48px;border-radius:20px;background:var(--blue-lt)}.art-body .ot-q blockquote{font-size:1.6rem;max-width:30em}}
@media(max-width:999px){.ot-q{padding:24px 20px;border-radius:16px;background:var(--blue-lt)}}
</style>
'''
body = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">
<div class="clean-top">
<div class="ct-l">
<p class="crumbs"><a href="/">Home</a> › Our trainers</p>
<h1>Meet your IELTS, PTE, CELPIP and French trainers</h1>
<p class="city-ans">Five trainers you know by name. Every live class is just you and one of them. <b>Start with a free class.</b></p>
<div class="tp-c"><a class="btn c-wa" href="{WA("Hi PrepEve! I'd like to talk to a trainer.")}" target="_blank" rel="noopener" data-cta="{SL}-top-wa">{svg}WhatsApp a trainer now</a><a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="tp-tr"><span><b>4.7★</b> on Google from 300+ reviews</span><span><b>One-to-one</b>, every class recorded</span></p>
<p class="answer">Sanjita, Jennifer (14 years of experience) and Ashna (10 years) teach IELTS, PTE and CELPIP. Samuel, a native French speaker, and Ritika, a TEF and TCF Canada specialist, teach French.</p>
</div>
{form}
</div>

<section class="trs" aria-labelledby="english">
<h2 id="english">Who teaches IELTS, PTE and CELPIP?</h2>
<p class="td-in">Every live class is one-to-one with Sanjita, Jennifer or Ashna. The same trainers mark your essays and run your speaking mocks.</p>
<div class="td td-3">
{en}</div>
</section>

<section class="trs" aria-labelledby="french">
<h2 id="french">Who teaches French for TEF and TCF Canada?</h2>
<p class="td-in">Every French class is one-to-one with Samuel or Ritika, and your free demo class is with one of them.</p>
<div class="td td-2">
{fc}</div>
</section>

<section class="nr" aria-labelledby="which">
<h2 id="which">Which trainer fits your goal?</h2>
<dl class="ot-g">
{goal}</dl>
<p class="ot-n">Not sure? <a href="{WA("Hi PrepEve! Which trainer fits my goal? My goal is: ")}" target="_blank" rel="noopener" data-cta="{SL}-goal-wa">Tell us your goal on WhatsApp</a> and we will suggest one.</p>
</section>

<section class="nr" aria-labelledby="how">
<h2 id="how">How do your trainers work with you?</h2>
<ol>
{"".join(f"<li><strong>{a}.</strong> {b}</li>" + chr(10) for a, b in STEP)}</ol>
</section>

<section class="nr" aria-labelledby="get">
<h2 id="get">What do you get with every trainer?</h2>
<dl class="ot-t">
{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" + chr(10) for a, b in GET)}</dl>
</section>

<figure class="ot-q"><blockquote>“The teachers were amazing… Highly recommend them to anyone who's serious about their IELTS journey.”</blockquote><figcaption>Anooj Motghare, Band 8.5 · <a href="/#google-reviews">Google reviews</a></figcaption></figure>

<section class="fq" aria-labelledby="faq">
<h2 id="faq">Frequently asked questions</h2>
<div class="faq">{faq}</div>
</section>

<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">Meet your trainer in a free class</h2>
<p>A trainer checks your level, shows you where you lose marks and tells you what to fix first.</p>
<div class="btn-row"><a href="#enquiry" class="btn btn-primary" data-cta="{SL}-end-form">Book my free class</a><a href="{WA("Hi PrepEve! I'd like to talk to a trainer.")}" class="btn btn-ghost" data-cta="{SL}-end-whatsapp" target="_blank" rel="noopener">Ask us on WhatsApp</a></div>
</section>
<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">Related pages</h2><div class="grid g3">{"".join(f'<a href="{u}" class="card card-hover"><h3>{t}</h3></a>' for u, t in REL)}</div></section>
<p class="meta-line">Last updated: 25 December 2026 · Written by the <a href="/about">PrepEve team</a></p>
</article>
</div>
</main>'''
org = {"@type": "EducationalOrganization", "@id": "https://www.prepeve.com/#org", "name": "PrepEve", "url": "https://www.prepeve.com/"}
def person(n):
    d = {"@type": "Person", "name": n, "jobTitle": ROLE[n][0], "description": ROLE[n][2], "image": f"https://www.prepeve.com/assets/img/{n.lower()}-240.jpg", "knowsAbout": ROLE[n][3], "worksFor": {"@id": org["@id"]}}
    if n == 'Sanjita': d["@id"] = "https://www.prepeve.com/about#sanjita"
    if n in FR: d["knowsLanguage"] = ["fr", "en"]
    return d
ld = {"@context": "https://schema.org", "@graph": [org, {"@type": "CollectionPage", "@id": URL + "#webpage", "url": URL, "name": T, "description": D, "inLanguage": "en", "dateModified": "2026-12-25", "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "item": person(n)} for i, n in enumerate(EN + FR, 1)]}},
  {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.prepeve.com/"}, {"@type": "ListItem", "position": 2, "name": "Our trainers", "item": URL}]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
e = lambda x: html.escape(x, quote=True).replace('&#x27;', "'")
o = s
o = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(T)}</title>', o, count=1)
for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'): o, n = re.subn(rf'<meta {k} content="[^"]*"', lambda m: f'<meta {k} content="{e(D)}"', o); assert n == 1, k
for k in ('property="og:title"', 'name="twitter:title"'): o, n = re.subn(rf'<meta {k} content="[^"]*"', lambda m: f'<meta {k} content="{e(T)}"', o); assert n == 1, k
o = o.replace('content="article"', 'content="website"').replace('<link rel="canonical" href="https://www.prepeve.com/online-ielts-coaching-india"', f'<link rel="canonical" href="{URL}"').replace('<meta property="og:url" content="https://www.prepeve.com/online-ielts-coaching-india"', f'<meta property="og:url" content="{URL}"')
lds = re.findall(r'<script type="application/ld\+json">.*?</script>', o, re.S)
for i, x in enumerate(lds): o = o.replace(x, '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n</script>' if i == 0 else '')
o = re.sub(r'<main id="main".*?</main>', lambda m: body, o, count=1, flags=re.S)
o = o.replace('</head>', FIX + '\n' + TCSS + CSS + '</head>', 1)
o = re.sub(r'(<div class="mcta mcta-wa".*?<a href=")[^"]*(".*?data-cta=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + WA("Hi PrepEve! I'd like to talk to a trainer.") + m.group(2) + 'sticky-wa-trainers' + m.group(3) + 'WhatsApp a trainer<small>IELTS, PTE, CELPIP and French</small>' + m.group(4), o, count=1, flags=re.S)
left = [x for x in re.findall(r'online-ielts-coaching-india[^"<]*', re.sub(r'<(footer|header).*?</\1>', '', o, flags=re.S))]; assert left == ['online-ielts-coaching-india'], left  # only the related link
os.makedirs(os.path.join(R, SL), exist_ok=True); open(os.path.join(R, SL, 'index.html'), 'w', encoding='utf-8').write(o)
# links to it: about page and the French trainer sections; sitemap and llms.txt
f = os.path.join(R, 'about/index.html'); a = open(f, encoding='utf-8').read()
if SL not in a:
    i = a.index('<h2>The trainers</h2>'); j = a.index('</ul>', i) + 5; a = a[:j] + f'\n    <p><a href="/{SL}">See full trainer profiles</a></p>' + a[j:]; open(f, 'w', encoding='utf-8').write(a)
f = os.path.join(R, 'sitemap.xml'); a = open(f, encoding='utf-8').read()
if SL not in a: a = a.replace('  <url><loc>https://www.prepeve.com/about</loc>', f'  <url><loc>{URL}</loc><lastmod>2026-12-25</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n  <url><loc>https://www.prepeve.com/about</loc>', 1); assert SL in a; open(f, 'w', encoding='utf-8').write(a)
f = os.path.join(R, 'llms.txt'); a = open(f, encoding='utf-8').read()
if SL not in a: a = re.sub(r'(- \[About PrepEve[^\n]*\n)', lambda m: m.group(1) + f"- [Our trainers]({URL}): Sanjita (founder, RCIC licence R710792), Jennifer (14 years) and Ashna (10 years) for IELTS, PTE and CELPIP; Samuel (native French speaker, 6 years) and Ritika (C1-level French, 7 years) for TEF Canada, TCF Canada and DELF\n", a, count=1); assert SL in a; open(f, 'w', encoding='utf-8').write(a)
print('trainer page built;', len(FAQ), 'questions')

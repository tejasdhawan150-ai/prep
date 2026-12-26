#!/usr/bin/env python3
"""Country pages become the 'best online IELTS coaching in X' page (HELD). Title, H1 and description stay as they are until the 20 January title test review.
Only facts already on the site. Usage: python3 -I country-best.py <site>"""
import json, os, re, sys
R = sys.argv[1]
CSS = '''<style id="best-css">
/* how to choose, and side-by-side comparison */
.bw{margin:0}.art-body .bw>h2{margin-bottom:10px}.art-body .bw>.b-in{margin:0 0 22px;max-width:44em;font-size:1.06rem;line-height:1.6}
.bw ol{list-style:none;margin:0;padding:0;counter-reset:b;border-top:1px solid var(--line)}
.art-body .bw ol>li{counter-increment:b;position:relative;margin:0;padding:20px 0 20px 50px;border-bottom:1px solid var(--line);line-height:1.55}
.art-body .bw ol>li::before{content:counter(b);position:absolute;left:0;top:18px;width:34px;height:34px;border-radius:50%;background:var(--blue-lt);color:var(--blue);font:800 1rem/34px var(--f-head);text-align:center}
.art-body .bw li h3{margin:0 0 4px;font:700 1.12rem/1.35 var(--f-head);color:var(--ink)}.art-body .bw li p{margin:0;color:var(--ink-2)}
.art-body .bw li .b-us{position:relative;margin:8px 0 0;padding:0 0 0 26px;color:#0B5F31;font-weight:500}.bw li .b-us::before{content:"";position:absolute;left:4px;top:.3em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
.bw table{margin:18px 0 0;width:100%;border-collapse:separate;border-spacing:0;border:1px solid var(--line-2);border-radius:16px;overflow:hidden;table-layout:fixed;font-size:1rem}
.art-body .bw th,.art-body .bw td{padding:14px 16px;text-align:left;vertical-align:top;border:0;border-top:1px solid var(--line);line-height:1.45;background:#fff;color:var(--ink-2);font-weight:400}
.art-body .bw thead th{border-top:0;background:#F6F8FC;color:var(--ink);font:700 1rem/1.35 var(--f-head)}.art-body .bw tbody th{color:var(--ink);font-weight:600}.art-body .bw td.b-y{background:#F3FAF6;color:var(--ink)}.art-body .bw thead th.b-y{background:#E8F6EE;color:#0B5F31}
.b-tz{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:0}.art-body .b-tz div{margin:0;padding:16px;border:1px solid var(--line-2);border-radius:14px;background:#fff}.art-body .b-tz dt{margin:0;font:700 1.08rem/1.3 var(--f-head);color:var(--blue)}.art-body .b-tz dd{margin:4px 0 0;font-size:.98rem;line-height:1.45;color:var(--ink-2)}
.art-body .b-f{margin:18px 0 0}
.b-go{display:grid;gap:10px;margin:24px 0 0}.art-body .b-go .btn{display:flex;width:100%;min-width:0;min-height:54px;margin:0;border-radius:12px;box-shadow:none}
@media(max-width:560px){.art-body .bw th,.art-body .bw td{padding:12px 10px;font-size:.95rem}.bw table{border-radius:12px}}
@media(min-width:760px){.b-tz{grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.b-go{grid-template-columns:auto auto;justify-content:start;gap:14px}.art-body .b-go .btn{width:auto;padding:0 28px}}
@media(min-width:1000px){.art-body .bw ol>li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:44px;padding:24px 0 24px 58px}.art-body .bw ol>li::before{top:23px}.art-body .bw li h3{grid-column:1}.art-body .bw li p{grid-column:1}.art-body .bw li .b-us{grid-column:2;grid-row:1/span 2;margin:0;align-self:center}}
</style>
'''
P = {
 'ielts-coaching-canada': {
  'ans': 'Looking for the best online IELTS coaching in Canada? Learn one-to-one in your own time zone, with a trainer who marks every letter and essay. <b>Start with a free class.</b>',
  'h': 'How do you choose the best online IELTS coaching in Canada?',
  'in': 'No course is best for everyone. Check these six things before you pay anyone, including us.',
  'c': [('Does it teach General Training?', 'For Express Entry and provincial nominee programs, IRCC accepts IELTS General Training, not Academic.', 'We teach General Training for PR, and Academic for study.'),
        ('Are the class times in your time zone?', 'If you work shifts, a fixed evening class is the first thing you miss.', 'You pick the time, from Pacific to Eastern. Every class is recorded.'),
        ('Who marks your letters and essays?', 'Each skill has its own CLB, so one weak Writing score can hold back the whole application.', 'A trainer you know by name marks every one, with no limit in Live Coaching.'),
        ('Do you practise Speaking with a person?', 'The IELTS Speaking test is a live talk with an examiner, so an app is not enough.', 'One-to-one speaking mocks with your trainer, with feedback.'),
        ('How many full mock tests do you get?', 'Full tests show if your score holds up under real timing.', '5 full mock tests in Live Coaching.'),
        ('Can you try it before you pay?', 'One class tells you more than any website.', 'Your first class is free. You keep the study plan even if you never join.')],
  'drop': 'Class times across Canada', 'cmp_h': 'Online or classroom IELTS coaching in Canada: which suits you?', 'cmp_c': 'Live one-to-one online IELTS coaching compared with a classroom course',
  'cmp': [('Travel', 'A trip to the centre for every class', 'None. Join from home'), ('Class times', 'Set by the centre', 'Set by you, in your time zone'), ('Speaking time', 'Shared with the group', 'All yours, one-to-one'), ('Essays marked', 'Depends on the centre', 'Every one, in Live Coaching'), ('Missed class', 'Often lost', 'Recorded, so you can watch it')],
  'cmp_f': 'A classroom suits you if you study best with other people in the room.',
  'extra': '''<section class="bw" aria-labelledby="tz">
<h2 id="tz">What time are the classes in Canada?</h2>
<p class="b-in">Any time you choose: morning, evening, late night or weekend. We book it in your local time.</p>
<dl class="b-tz"><div><dt>Pacific</dt><dd>Vancouver, Surrey, Abbotsford</dd></div><div><dt>Mountain</dt><dd>Calgary, Edmonton</dd></div><div><dt>Central</dt><dd>Winnipeg</dd></div><div><dt>Eastern</dt><dd>Toronto, Brampton, Mississauga, Ottawa</dd></div></dl>
</section>

<section class="bw" aria-labelledby="which-test">
<h2 id="which-test">IELTS, CELPIP or PTE Core for Canada PR?</h2>
<p class="b-in">IRCC accepts all three for Express Entry. Pick the one that suits how you speak and write. The same trainers teach all three, so your free class can help you decide.</p>
<table><caption class="sr-only">English tests IRCC accepts for Express Entry</caption><thead><tr><th scope="col">Test</th><th scope="col">Good to know</th></tr></thead><tbody><tr><th scope="row">IELTS General Training</th><td>Speaking is with an examiner. CLB 9 is <a href="/ielts-8777-canada-pr">8777</a>.</td></tr><tr><th scope="row">CELPIP-General</th><td>All on a computer, with Canadian English. See <a href="/celpip-vs-ielts">CELPIP or IELTS</a>.</td></tr><tr><th scope="row">PTE Core</th><td>All on a computer, scored by software. See <a href="/pte-core-vs-ielts-general">PTE Core or IELTS</a>.</td></tr></tbody></table>
</section>''',
  'faq': [('Which is the best IELTS coaching in Canada?', 'Which is the best online IELTS coaching in Canada?', 'Look for four things: General Training teaching, a trainer who marks every letter and essay, one-to-one speaking practice, and class times in your time zone. PrepEve offers all four: live one-to-one classes from Pacific to Eastern time, unlimited essay marking, speaking mocks and 5 full mock tests in Live Coaching. It is rated 4.7 on Google from 300+ reviews, and your first class is free.')]},
 'ielts-coaching-uae': {
  'ans': 'Looking for the best online IELTS coaching in Dubai? Learn one-to-one in UAE time, with a trainer who marks every essay. <b>Start with a free class.</b>',
  'h': 'How do you choose the best online IELTS coaching in Dubai and the UAE?',
  'in': 'No course is best for everyone. Check these six things before you pay anyone, including us.',
  'c': [('Are the classes in UAE time?', 'After a long work day, a class at the wrong hour is a class you skip.', 'You pick the time: morning, evening or night, Gulf Standard Time. Every class is recorded.'),
        ('Do you have to travel?', 'A centre means a drive after work, several times a week.', 'Join from home or the office, in any emirate.'),
        ('Who marks your essays?', 'You cannot fix a Writing score if nobody shows you the mistake.', 'A trainer you know by name marks every one, with no limit in Live Coaching.'),
        ('Do you practise Speaking with a person?', 'The IELTS Speaking test is a live talk with an examiner, so an app is not enough.', 'One-to-one speaking mocks with your trainer, with feedback.'),
        ('Is it the right IELTS for your plan?', 'Canada PR needs General Training. Universities and nursing boards usually ask for Academic.', 'We teach both, and check which one you need in the free class.'),
        ('Can you try it before you pay?', 'One class tells you more than any website.', 'Your first class is free. You keep the study plan even if you never join.')],
  'cmp_h': 'Classroom course in Dubai or live online: which suits you?', 'cmp_c': 'Typical classroom course in Dubai compared with PrepEve Live Coaching',
  'cmp': [('Getting there', 'Drive or metro to one branch', 'Join from home or office'), ('Class times', 'Fixed block, often 30 to 45 hours', 'Set by you, in UAE time'), ('Speaking time', 'Often in a group', 'All yours, one-to-one'), ('Essays marked', 'A set number', 'Unlimited'), ('Missed class', 'Usually lost', 'Recorded, so you can watch it')],
  'cmp_f': 'A classroom suits you if you study best with other people in the room. Some institutes in Dubai are also test venues.',
  'drop': 'Classroom course in Dubai or live online: which suits you?',
  'extra': '''<section class="bw" aria-labelledby="uae-fee">
<h2 id="uae-fee">What does IELTS cost in Dubai?</h2>
<p class="b-in">There are two separate costs: the course, and the test you book yourself.</p>
<table><caption class="sr-only">IELTS costs in the UAE</caption><thead><tr><th scope="col">Cost</th><th scope="col">Amount</th></tr></thead><tbody><tr><th scope="row">IELTS test on computer</th><td>AED 1,590, paid to the British Council or IDP (checked 9 December 2026)</td></tr><tr><th scope="row">Classroom courses in Dubai</th><td>Commonly advertised from about AED 1,200 to AED 3,500</td></tr><tr><th scope="row">PrepEve online coaching</th><td>We tell you on WhatsApp, usually in 5 to 15 minutes. The first class is free.</td></tr></tbody></table>
</section>''',
  'faq': [('Which is the best online IELTS coaching for people in the UAE?', 'Which is the best online IELTS coaching in Dubai and the UAE?', None)]}}
H = lambda x: x.replace('&', '&amp;')
done = 0
for p, d in P.items():
    f = os.path.join(R, p, 'index.html'); s = open(f, encoding='utf-8').read(); head0 = re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>|<h1.*?</h1>', s, re.S)
    if 'best-css' in s: continue
    s, n = re.subn(r'<p class="city-ans">.*?</p>', lambda m: f'<p class="city-ans">{d["ans"]}</p>', s, count=1, flags=re.S); assert n == 1
    wa = re.search(rf'<a class="btn c-wa" href="([^"]+)"[^>]*data-cta="{p}-top-wa">(<svg.*?</svg>)', s, re.S); assert wa
    lis = ''.join(f'<li><h3>{a}</h3><p>{b}</p><p class="b-us">{c}</p></li>\n' for a, b, c in d['c'])
    rows = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="b-y">{c}</td></tr>' for a, b, c in d['cmp'])
    new = f'''<section class="bw" aria-labelledby="best">
<h2 id="best">{d['h']}</h2>
<p class="b-in">{d['in']}</p>
<ol>
{lis}</ol>
<div class="b-go"><a class="btn c-wa" href="{wa.group(1)}" target="_blank" rel="noopener" data-cta="{p}-best-wa">{wa.group(2)}Ask a trainer on WhatsApp</a><a class="btn btn-primary" href="#enquiry" data-cta="{p}-best-book">Book my free class</a></div>
</section>

<section class="bw" aria-labelledby="compare">
<h2 id="compare">{d['cmp_h']}</h2>
<table><caption class="sr-only">{d['cmp_c']}</caption><thead><tr><th scope="col"></th><th scope="col">Classroom</th><th scope="col" class="b-y">PrepEve online</th></tr></thead><tbody>{rows}</tbody></table>
<p class="b-f">{d['cmp_f']}</p>
</section>

{d['extra']}

'''
    if d.get('drop'):  # now open above, so not said twice
        s, n = re.subn(r'<details class="fd"[^>]*><summary><h2[^>]*>' + re.escape(d['drop']) + r'</h2></summary>.*?</div></details>\s*(?=<details|</section>|<p|<div)', '', s, count=1, flags=re.S); assert n == 1, 'fold'
    i = s.index('<section class="scs"'); s = s[:i] + new + s[i:]
    for old, q, a in d['faq']:
        m = re.search(r'<details><summary>' + re.escape(old) + r'</summary><div>(.*?)</div></details>', s, re.S); assert m, old; ans = a or m.group(1)
        s = s.replace(m.group(), f'<details><summary>{q}</summary><div>{ans}</div></details>'); hit = 0
        for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            if old not in ld: continue
            j = json.loads(ld)
            for x in j.get('@graph', [j]):
                for e in x.get('mainEntity', []) if x.get('@type') == 'FAQPage' else []:
                    if e['name'] == old: e['name'] = q; hit += 1; e['acceptedAnswer']['text'] = re.sub(r'<[^>]+>', '', ans)
            s = s.replace(ld, '\n' + json.dumps(j, ensure_ascii=False, indent=2) + '\n')
        assert hit == 1, (old, hit)
    s = re.sub(r'(Last updated: )[^·<]*?( ·)', r'\g<1>26 December 2026\2', s, count=1); s = re.sub(r'("dateModified": ")[^"]*', r'\g<1>2026-12-26', s)
    s = s.replace('</head>', CSS + '</head>', 1); assert re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>|<h1.*?</h1>', s, re.S) == head0
    ids = re.findall(r'\bid="([^"]+)"', s); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
    open(f, 'w', encoding='utf-8').write(s); done += 1
print(done, 'country pages upgraded; titles, H1 and descriptions unchanged')

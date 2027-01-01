#!/usr/bin/env python3
"""CELPIP plans and prices (HELD): 15% above the PTE price in India; official CELPIP mock tests in every plan (owner, 27 Dec 2026). Runs prices.py at the end.
Usage: python3 -I celpip-prices.py <site>"""
import html, importlib.util, json, os, re, subprocess, sys
R = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__))
PX = next(p for p in (os.path.join(H, '../px/prices.py'), os.path.join(H, 'prices-abroad.py')) if os.path.exists(p))
argv = sys.argv; sp = importlib.util.spec_from_file_location('prices', PX); px = importlib.util.module_from_spec(sp); sp.loader.exec_module(px)
SPD, TEN, FULL = 6899, 10900, 22999; S = px.span
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, t): open(os.path.join(R, p), 'w', encoding='utf-8').write(t)
strip = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
def once(s, a, b):
    assert s.count(a) == 1, (a[:90], s.count(a)); return s.replace(a, b)
def rx(s, a, b, n=1):
    s, c = re.subn(a, lambda m: b, s, flags=re.S); assert c == n, (a[:90], c); return s
def faq(s, q, a):   # same answer on the page and in the page data
    s = rx(s, r'<details><summary>' + re.escape(q) + r'</summary><div>.*?</div></details>', f'<details><summary>{q}</summary><div>{a}</div></details>')
    for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        if '"FAQPage"' not in ld: continue
        j = json.loads(ld); hit = 0
        for g in j.get('@graph', [j]):
            for x in g.get('mainEntity', []) if g.get('@type') == 'FAQPage' else []:
                if html.unescape(x['name']) == html.unescape(q): x['acceptedAnswer']['text'] = strip(a); hit += 1
        assert hit == 1, (q, hit); s = s.replace(ld, '\n' + json.dumps(j, ensure_ascii=False, indent=1) + '\n')
    return s
def offers(s):
    names = [('CELPIP Self-Paced course', SPD), ('CELPIP 1-on-1 coaching, 10 sessions', TEN), ('CELPIP 1-on-1 coaching, 22 sessions', FULL)]
    regions = [('INR', 'India', None), ('CAD', 'Canada', 'cad'), ('AED', 'United Arab Emirates', 'aed'), ('GBP', 'United Kingdom', 'gbp'), ('AUD', 'Australia', 'aud')]
    of = [{"@type": "Offer", "name": n, "category": "Paid", "price": str(b if k is None else px.P[b][k]), "priceCurrency": c, "eligibleRegion": {"@type": "Country", "name": r}} for c, r, k in regions for n, b in names]
    done = 0
    for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        j = json.loads(ld)
        for g in j.get('@graph', [j]):
            if g.get('@type') == 'Course': g['offers'] = of; done += 1
        if '"Course"' in ld: s = s.replace(ld, '\n' + json.dumps(j, ensure_ascii=False, indent=1) + '\n')
    assert done == 1; return s
wa = lambda t: 'https://wa.me/919877714284?text=' + px.quote(t, safe='')

# ---------- /celpip-preparation-course: three plan boxes ----------
p = 'celpip-preparation-course/index.html'; s = rd(p); SL = 'celpip-preparation-course'
if 'id="plans-note"' in s: sys.exit(print('already there'))
SVG = re.search(r'data-cta="celpip-preparation-course-join">(<svg.*?</svg>)', s, re.S).group(1)
C = [('Complete', 'The full course with your own trainer', FULL, '22 one-to-one sessions', ['<b>Official CELPIP mock tests</b>', 'Every Speaking answer checked', 'Every Writing task marked', 'Pick any class time', 'Self-Paced course included'], 'join', "Hi PrepEve! I'm in Canada and I want to join the CELPIP Complete plan (22 sessions). My target CLB and test date are: ", 'Join on WhatsApp', 'c-wa'),
     ('Starter', 'Shorter, for your weakest parts', TEN, '10 one-to-one sessions', ['<b>Official CELPIP mock tests</b>', 'Your weakest parts first', 'Speaking and Writing checked', 'Pick any class time', 'Self-Paced course included'], 'join-starter', "Hi PrepEve! I'm in Canada and I want to join the CELPIP Starter plan (10 sessions). My target CLB and test date are: ", 'Join on WhatsApp', 'c-wa'),
     ('Self-Paced', 'Recorded, learn on your own', SPD, 'one-time payment', ['<b>Official CELPIP mock tests</b>', 'Lessons on every task type', 'Strategies for all four parts', 'WhatsApp for questions'], 'join-selfpaced', "Hi PrepEve! I'm in Canada and I want the CELPIP Self-Paced course.", 'Start Self-Paced', 'c-sp')]
cards = ''.join(f'<article><h3>{n}</h3><p>{t}</p><div class="cb-n"><b>{S(b)}</b><span>{u}</span></div><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul><a class="btn {k}" href="{wa(m)}" target="_blank" rel="noopener" data-cta="{SL}-{c}">{SVG}{lab}</a></article>\n' for n, t, b, u, li, c, m, lab, k in C)
s = rx(s, r'<div class="cb cel2">.*?</div>\n<p class="cb-q">Not sure\? (?=<a)', f'<div class="cb">\n{cards}</div>\n<p class="cb-q" id="plans-note"><span data-inr-only>Indian prices include GST. </span>Not ready to join? Take one of our <a href="/celpip-mock-test" data-cta="{SL}-mock">three free practice tests</a>. Not sure about the test? ')
c = lambda b: 'CAD ' + f'{px.P[b]["cad"]:,}'
s = faq(s, 'How much are online CELPIP classes in Canada?', f'In Canada, the recorded Self-Paced course is {c(SPD)}, 10 one-to-one sessions are {c(TEN)} and 22 one-to-one sessions are {c(FULL)}. Every plan includes official CELPIP mock tests, and your first class is free. The test fee is separate, and you pay it to CELPIP. See <a href="/celpip-exam-fee">CELPIP exam fee</a>.')
s = faq(s, 'How long is the CELPIP preparation course?', 'You choose 10 or 22 one-to-one sessions, or the recorded Self-Paced course. In your free class, your trainer checks your English and tells you which one fits the CLB you need.')
s = faq(s, 'Does the course include CELPIP practice tests?', 'Yes. Every plan includes official CELPIP mock tests. In the one-to-one plans you also take timed, computer-based practice on Listening, Reading, Writing and Speaking, and your trainer reviews it with you. You can also take <a href="/celpip-mock-test">three free PrepEve practice tests</a> without joining.')
s = once(s, "'Your first class is free, and so are three practice tests online.'", '') if False else s
s = once(s, '</head>', '<style id="cel-px">.cb-n b .px{display:inline;margin:0;font:inherit;color:inherit}</style>\n</head>')
s = offers(s); wr(p, s)

# ---------- /celpip: plans, fees and the lines that said "ask on WhatsApp" ----------
p = 'celpip/index.html'; s = rd(p)
s = re.sub(r'<!-- \[VERIFY: CELPIP facts.*?-->\n?', '', s, flags=re.S)
s = rx(s, r'<p class="fee-note"><strong>Fees:</strong>.*?</p>', f'<p class="fee-note"><strong>Fees:</strong> Self-Paced course {S(SPD)}, one-to-one coaching from {S(TEN)}. Official CELPIP mock tests are included in every plan. <a href="#fees">See the plans</a>.</p>')
s = rx(s, r'<dt>Course length</dt><dd>.*?</dd>', '<dt>Course length</dt><dd>10 or 22 one-to-one sessions, or the recorded Self-Paced course</dd>')
s = rx(s, r'<dt>Practice tests</dt><dd>.*?</dd>', '<dt>Practice tests</dt><dd>Official CELPIP mock tests in every plan, plus timed computer practice reviewed by your trainer</dd>')
s = rx(s, r'<dt>Fees</dt><dd>.*?</dd>', f'<dt>Fees</dt><dd>Self-Paced {S(SPD)}, 10 sessions {S(TEN)}, 22 sessions {S(FULL)}</dd>')
s = rx(s, r'<p>Every CELPIP class is one-to-one; course length and fees depend on your level.*?</p>', '<p>Every live CELPIP class is one-to-one, and every plan includes official CELPIP mock tests. See the <a href="#fees">CELPIP plans and fees</a>.</p>')
def card(cls, tag, h, b, per, li, m, cta, lab, btn):
    return f'<div class="card price{cls}">{tag}<h3>{h}</h3><div class="amt">{S(b)}<small data-inr-only>incl. GST</small></div><span class="per">{per}</span><ul class="ticks">{"".join(f"<li>{x}</li>" for x in li)}</ul><a href="{wa(m)}" class="btn {btn} btn-block" target="_blank" rel="noopener" data-cta="{cta}">{lab}</a></div>'
fees = f'''<section aria-labelledby="fees">
<h2 id="fees">CELPIP coaching fees: how much does PrepEve charge?</h2>
<p>Learn on your own with the Self-Paced course, or take one-to-one classes at times that fit your work. Official CELPIP mock tests are included in every plan.</p>
<div class="grid g3 fee-cards">''' + card(' sp', '', 'Self-Paced', SPD, 'Recorded course · One-time payment', ['<strong>Official CELPIP mock tests</strong>', 'Recorded lessons on every CELPIP task type', 'Strategies for Listening, Reading, Writing and Speaking', 'Questions answered on WhatsApp'], "Hi PrepEve! I'd like the CELPIP Self-Paced course.", 'celpip-fees-sp', 'Start Self-Paced', 'btn-ghost') \
 + card('', '', '1-on-1 Starter', TEN, '10 one-to-one sessions + Self-Paced course', ['<strong>Official CELPIP mock tests</strong>', '10 one-to-one sessions with your trainer', 'Speaking answers and Writing tasks checked', 'WhatsApp help between classes'], "Hi PrepEve! I'd like the CELPIP 1-on-1 Starter plan (10 sessions).", 'celpip-fees-10', 'Join the Starter plan', 'btn-ghost') \
 + card(' pop', '<span class="badge tag" style="background:var(--blue);color:#fff">Full course</span>', '1-on-1 Complete', FULL, '22 one-to-one sessions + Self-Paced course', ['<strong>Official CELPIP mock tests</strong>, reviewed with your trainer', '22 one-to-one sessions with your trainer', 'Everything in Starter', 'A plan built around your CLB target'], "Hi PrepEve! I'd like the CELPIP 1-on-1 Complete plan (22 sessions).", 'celpip-fees-22', 'Join the Complete plan', 'btn-wa') + '''</div>
<p class="fee-foot">Not sure which plan fits? <a href="#enquiry">Book a free assessment class</a> and a trainer will tell you.</p>
</section>
'''
s = once(s, '<h2 id="one-to-one">One-to-one CELPIP coaching vs group batches</h2>', fees + '<h2 id="one-to-one">One-to-one CELPIP coaching vs group batches</h2>')
s = once(s, '<li><a href="#one-to-one">', '<li><a href="#fees">CELPIP coaching fees</a></li><li><a href="#one-to-one">')
s = faq(s, "Are PrepEve's CELPIP classes live online classes or recorded?", 'You can choose. The Starter and Complete plans are live, online and one-to-one with a PrepEve trainer, at a time you pick. The Self-Paced course is recorded, so you learn on your own and ask questions on WhatsApp.')
s = faq(s, "Do PrepEve's CELPIP classes include mock tests?", 'Yes. Official CELPIP mock tests are included in every plan. In the one-to-one plans, your trainer also reviews your timed practice on all four parts, so you know which habit is costing you a CLB level.')
s = faq(s, 'Does PrepEve offer CELPIP coaching?', f'Yes. The CELPIP Self-Paced course is {S(SPD)}. One-to-one coaching is {S(TEN)} for 10 sessions or {S(FULL)} for 22 sessions<span data-inr-only> (GST included)</span>. Official CELPIP mock tests are included in every plan, and your first class is free.')
s = rx(s, r'<p>Ask us on WhatsApp for current CELPIP fees, or book a free demo class to get your level assessed\.</p>', f'<p>Plans start at {S(SPD)}, with official CELPIP mock tests included. Book a free demo class to get your level assessed.</p>')
s = once(s, '</head>', '''<style id="cel-px">
/* plan boxes */
.art-body .fee-cards{gap:18px;margin:26px 0 18px;align-items:stretch}.art-body .fee-cards .card{padding:26px 20px 22px;border-radius:16px}
.art-body .fee-cards h3{margin:0;font-size:1.2rem}.fee-cards .amt{margin:10px 0 6px;font-size:2rem;line-height:1.1;white-space:nowrap}.fee-cards .amt small{display:block;margin:6px 0 0;font:500 .95rem/1.3 var(--f-body);letter-spacing:0;color:var(--muted)}
.fee-cards .per{display:block;font-size:.98rem;line-height:1.45;color:var(--ink-2)}.art-body .fee-cards .ticks{margin:16px 0 20px;padding:0;font-size:1rem;line-height:1.45}.art-body .fee-cards .ticks li{margin:0 0 10px}
.fee-cards .btn{padding-left:10px;padding-right:10px;font-size:1rem}.fee-cards .btn-wa{background:#128C4A;border-color:#128C4A;color:#fff}.art-body .fee-foot{margin:0 0 2em}
</style>
</head>''')
s = offers(s); wr(p, s)

# ---------- llms.txt ----------
a = rd('llms.txt'); t = lambda k: ' / '.join(f'{px.P[b][k]:,}' for b in (SPD, TEN, FULL))
a = rx(a, r'- \[CELPIP General: Format, CLB Levels and CELPIP Coaching\]\(https://www\.prepeve\.com/celpip\)[^\n]*', f'- [CELPIP General: Format, CLB Levels and CELPIP Coaching](https://www.prepeve.com/celpip): one-to-one CELPIP-General coaching; official CELPIP mock tests in every plan; India: Self-Paced ₹6,899, 10 sessions ₹10,900, 22 sessions ₹22,999; Canada: CAD {t("cad")}; UK: GBP {t("gbp")}; Australia: AUD {t("aud")}; UAE: AED {t("aed")}; other countries: USD {t("usd")}'); wr('llms.txt', a)
print('CELPIP plans added to 2 pages'); subprocess.run([sys.executable, '-I', PX, R], check=True)

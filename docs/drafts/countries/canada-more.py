#!/usr/bin/env python3
"""More content for /ielts-coaching-canada (HELD), run after country-best.py canada. Facts from the site's own IRCC-sourced pages. Usage: python3 -I canada-more.py <site>"""
import os, re, sys
R = sys.argv[1]; f = os.path.join(R, 'ielts-coaching-canada/index.html'); s = open(f, encoding='utf-8').read(); assert 'best-css' in s, 'run country-best.py first'
if 'id="score"' in s: sys.exit(print('already there'))
CSS = '''/* Canada: score table, big number, month plan */
.bw .b-s{table-layout:auto}.art-body .bw .b-s td{text-align:center;white-space:nowrap}.art-body .bw .b-s thead th:not(:first-child){text-align:center}.art-body .bw .b-s td:nth-child(2){font-weight:700;color:var(--blue)}
.b-n{display:grid;gap:6px;margin:20px 0 0;padding:22px 20px;border-radius:16px;background:var(--blue-lt)}.art-body .b-n b{font:800 2rem/1.1 var(--f-head);color:var(--blue);letter-spacing:-.02em}.art-body .b-n p{margin:0;line-height:1.55;color:var(--ink-2)}
.art-body .bw .b-w{display:grid;gap:14px;margin:0;padding:0;list-style:none;border:0}.art-body .bw .b-w>li{margin:0;padding:18px 18px 16px;border:1px solid var(--line-2);border-radius:14px;background:#fff;line-height:1.55;color:var(--ink-2)}.art-body .bw .b-w>li::before{content:none}.art-body .b-w b{display:block;margin:0 0 3px;font:700 1.06rem/1.35 var(--f-head);color:var(--ink)}.art-body .b-w span{display:block;margin:0 0 4px;color:var(--blue);font-weight:600;font-size:.98rem}
@media(max-width:560px){.art-body .bw .b-s th,.art-body .bw .b-s td{padding:11px 5px;font-size:.95rem}.art-body .bw .b-s tbody th{padding-left:10px;line-height:1.35}.bw .b-s thead th span{display:none}}
@media(min-width:760px){.art-body .bw .b-w{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}.b-n{grid-template-columns:auto minmax(0,1fr);gap:28px;align-items:center;padding:24px 28px}}
@media(min-width:1000px){.art-body .bw .b-w.b-4{grid-template-columns:repeat(4,minmax(0,1fr))}}
'''
rows = [('Express Entry, strong target', '9', '8.0', '7.0', '7.0', '7.0'), ('Federal Skilled Worker, minimum', '7', '6.0', '6.0', '6.0', '6.0'), ('Canadian Experience Class, TEER 0 or 1 job', '7', '6.0', '6.0', '6.0', '6.0'), ('Canadian Experience Class, TEER 2 or 3 job', '5', '5.0', '4.0', '5.0', '5.0'),
        ('PGWP after a university program', '7', '6.0', '6.0', '6.0', '6.0'), ('PGWP after a college program', '5', '5.0', '4.0', '5.0', '5.0'), ('Citizenship, age 18 to 54', '4', '4.5', '–', '–', '4.0')]
tr = ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>\n' for r in rows)
score = f'''<section class="bw" aria-labelledby="score">
<h2 id="score">What IELTS score do you need in Canada?</h2>
<p class="b-in">It depends on what you are applying for. These are the IELTS General Training bands for each goal. Every skill must reach its own number.</p>
<table class="b-s"><caption class="sr-only">IELTS General Training bands needed in Canada by goal</caption><thead><tr><th scope="col">Your goal</th><th scope="col">CLB</th><th scope="col">L<span>istening</span></th><th scope="col">R<span>eading</span></th><th scope="col">W<span>riting</span></th><th scope="col">S<span>peaking</span></th></tr></thead><tbody>
{tr}</tbody></table>
<div class="b-n"><b>+56 points</b><p>That is what moving from CLB 7 to CLB 9 in all four skills adds to your CRS score for first language alone: 124 instead of 68 for a single applicant. CLB 9 can also add skill-transferability points.</p></div>
<p class="b-f">Provincial nominee streams set their own minimum. Sources: IRCC rules, explained in our guides to <a href="/canada-pr-language-requirements">Canada PR language requirements</a>, <a href="/ielts-8777-canada-pr">8777 and CLB 9</a> and the <a href="/pgwp-canada">PGWP</a>. Rules change, so check IRCC before you apply.</p>
</section>

'''
stuck = '''<section class="bw" aria-labelledby="stuck">
<h2 id="stuck">You speak English at work every day. Why is IELTS stuck at 6.5?</h2>
<p class="b-in">Because the test marks things nobody corrects at work. These are the four places we look first.</p>
<ul class="b-w">
<li><b>Listening</b>CLB 9 needs 8.0 here, a full band more than the other skills. Small slips cost the marks: spelling, plurals and missed signpost words.</li>
<li><b>Reading</b>You run out of time, or choose an answer that is only partly true. You practise the question types that cost you most, under time.</li>
<li><b>Writing</b>The letter needs the right tone and all three bullet points. The essay needs a clear position with reasons. A work email teaches neither.</li>
<li><b>Speaking</b>Short, friendly answers work with colleagues. The examiner needs longer answers with reasons and examples, so that is what you rehearse.</li>
</ul>
</section>

'''
month = '''<section class="bw" aria-labelledby="month">
<h2 id="month">What does a month of classes look like if you work shifts?</h2>
<p class="b-in">Live Coaching is 15 one-to-one classes of 1.5 hours in 30 days. This is an example. Your trainer sets yours after the free class.</p>
<ol class="b-w b-4">
<li><span>Before you start</span><b>Free class</b>A trainer finds the skill that keeps your CLB down and gives you a study plan to keep.</li>
<li><span>First half</span><b>Weakest skill first</b>Classes go around your roster: after a late shift, on days off or at the weekend. You send essays and letters in between.</li>
<li><span>Second half</span><b>All four skills</b>Speaking mocks one-to-one, timed Listening and Reading, and every mistake explained.</li>
<li><span>Before the test</span><b>Full mock tests</b>Up to 5 full tests under real timing. A day off is a good time for one.</li>
</ol>
<p class="b-f">Shift changed? Tell us and we move the class. Every class is recorded, so you can watch it again.</p>
</section>

'''
cities = re.search(r'<details class="fd"><summary><h2 id="cities">.*?</div></details>', s, re.S).group()
tb = re.search(r'<table class="cmp">.*?</table>', cities, re.S).group()
crow = re.findall(r'<tr><th scope="row">(.*?)</th><td>(.*?)</td><td>(.*?)</td></tr>', tb, re.S); assert len(crow) == 5
where = '''<section class="bw" aria-labelledby="cities">
<h2 id="cities">Where can you take the IELTS test in Canada?</h2>
<p class="b-in">You learn online with us and book the test with IDP. These are the venues we found, city by city.</p>
<table><caption class="sr-only">IELTS test venues in Canada by city, from IDP's list, checked 10 November 2026</caption><thead><tr><th scope="col">City</th><th scope="col">IELTS test venues</th></tr></thead><tbody>
''' + ''.join(f'<tr><th scope="row">{a.replace("IELTS coaching in ", "")}</th><td>{c}</td></tr>\n' for a, b, c in crow) + '''</tbody></table>
<p class="b-f">From IDP's list, checked 10 November 2026. Venues change, so choose yours on <a href="https://ielts.idp.com/canada/test-dates" target="_blank" rel="noopener">IDP's test finder</a>. Tap a city for class times and PR routes there.</p>
</section>

'''
s = s.replace(cities, '')
for h in ('clb',):
    s, n = re.subn(rf'<details class="fd"><summary><h2 id="{h}">.*?</div></details>\s*', '', s, count=1, flags=re.S); assert n == 1, h
cover = '''<details class="fd"><summary><h2 id="covers">What does the 30-day course cover?</h2></summary><div class="fd-b"><ul>
<li><strong>Listening:</strong> timed sections, then a review of every wrong answer.</li>
<li><strong>Reading:</strong> General Training texts and the question types that cost you most, under time.</li>
<li><strong>Writing Task 1:</strong> formal, semi-formal and informal letters, each one corrected and returned.</li>
<li><strong>Writing Task 2:</strong> essays marked on the four official criteria, with the exact sentences that hold your band down.</li>
<li><strong>Speaking:</strong> Parts 1, 2 and 3 with your trainer, with feedback on fluency, vocabulary, grammar and pronunciation.</li>
<li><strong>Mock tests:</strong> 5 full tests, plus one-to-one speaking mocks.</li>
</ul></div></details>
'''
i = s.index('<details class="fd"><summary><h2 id="who">'); s = s[:i] + cover + s[i:]
a = s.index('<section class="bw" aria-labelledby="compare">'); s = s[:a] + score + stuck + month + s[a:]
a = s.index('<section class="scs"'); s = s[:a] + where + s[a:]
s = s.replace('/* how to choose, and side-by-side comparison */', '/* how to choose, and side-by-side comparison */\n' + CSS, 1)
s = s.replace('.bw ol{list-style:none;margin:0;padding:0;counter-reset:b;border-top:1px solid var(--line)}', '.bw ol:not(.b-w){list-style:none;margin:0;padding:0;counter-reset:b;border-top:1px solid var(--line)}').replace('.art-body .bw ol>li', '.art-body .bw ol:not(.b-w)>li')
ids = re.findall(r'\bid="([^"]+)"', s); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
open(f, 'w', encoding='utf-8').write(s); print('Canada page: five more parts')

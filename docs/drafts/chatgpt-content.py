#!/usr/bin/env python3
"""Adds the facts ChatGPT quotes to the main IELTS coaching page and the homepage.
Usage: python3 -I chatgpt-content.py <site folder> [coaching] [home]   (HELD: publish only on the owner's yes)"""
import re, sys, os
R = sys.argv[1]; WHICH = sys.argv[2:] or ['coaching', 'home']
CSS = '''<style id="cgc">
.cg-res{width:100%;border-collapse:collapse;margin:6px 0 10px;font-size:1rem}
.cg-res caption{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.cg-res th,.cg-res td{padding:13px 6px;border:0;border-bottom:1px solid var(--line);text-align:center;background:none;color:var(--ink-2);font-weight:400}
.cg-res thead th{font-size:.86rem;color:var(--muted);padding:0 6px 8px}
.cg-res th:first-child{text-align:left;padding-left:0}
.cg-res tbody th b{font:800 1.3rem/1 var(--f-head);color:var(--ink);margin-right:8px}.cg-res tbody th span{font-size:.88rem;color:var(--muted);white-space:nowrap}
.cg-fb{margin:18px 0 0;border:1px solid var(--line-2);border-radius:18px;padding:22px 20px;background:#fff;color:var(--ink-2)}
.cg-fb small{display:block;font-size:.88rem;color:var(--muted);margin:0 0 4px}
.cg-fb .cg-s{margin:0 0 20px!important;font-size:1.12rem;line-height:1.6;color:var(--ink);max-width:none}
.cg-fb .cg-s mark{background:#FDE7E7;color:inherit;border-radius:4px;padding:1px 3px;text-decoration:underline;text-decoration-color:#DC2626;text-underline-offset:4px}
.cg-fb .cg-g mark{background:#E3F5EA;text-decoration:none}
.cg-fb ul{list-style:none;margin:0;padding:16px 0 0;border-top:1px solid var(--line);display:grid;gap:12px}
.cg-fb li{margin:0;padding:0;line-height:1.5}.cg-fb li::before{content:none}.cg-fb li b{color:var(--ink)}
.cg-l{margin:0}.cg-l div{padding:14px 0;border-bottom:1px solid var(--line)}.cg-l div:first-child{padding-top:4px}
.cg-l dt{font:700 1.06rem/1.35 var(--f-head);color:var(--ink);margin:0 0 2px}.cg-l dd{margin:0;line-height:1.55;color:var(--ink-2)}
.cg-k{font-size:.9rem;color:var(--muted);margin:0 0 22px}.cg-a{color:var(--blue);font-weight:600;text-decoration:underline;text-underline-offset:3px}#feedback h2{margin-bottom:12px}
@media(min-width:760px){.cg-l div{display:grid;grid-template-columns:230px 1fr;gap:24px}.cg-l dt{margin:0}.cg-fb{padding:28px 30px}}
</style>
'''
RES = [('8.5', 'General Training', '9.0', '8.5', '8.5', '7.0'), ('8.0', 'General Training', '9.0', '8.5', '7.0', '7.5'), ('7.5', 'Academic', '8.5', '7.5', '7.0', '7.5'),
       ('7.5', 'General Training', '7.5', '9.0', '7.0', '7.0'), ('7.5', 'Academic', '7.5', '7.5', '7.0', '7.0'), ('7.0', 'Academic', '7.0', '7.0', '6.5', '7.5'), ('7.0', 'Academic', '7.5', '6.0', '6.0', '8.0')]
def results(n, cap='IELTS scores from PrepEve students’ official Test Report Forms, by skill'):
    rows = ''.join(f'<tr><th scope="row"><b>{o}</b><span>{t}</span></th><td>{l}</td><td>{r}</td><td>{w}</td><td>{s}</td></tr>' for o, t, l, r, w, s in RES[:n])
    return f'<table class="cg-res"><caption>{cap}</caption><thead><tr><th scope="col">Overall</th><th scope="col"><abbr title="Listening">L</abbr></th><th scope="col"><abbr title="Reading">R</abbr></th><th scope="col"><abbr title="Writing">W</abbr></th><th scope="col"><abbr title="Speaking">S</abbr></th></tr></thead><tbody>{rows}</tbody></table>\n<p class="cg-k">L is Listening, R is Reading, W is Writing and S is Speaking.</p>'
FB = '''<div class="cg-fb">
<small>A sentence from an essay</small>
<p class="cg-s"><mark>Now a days</mark> many <mark>peoples prefers</mark> online shopping because it is <mark>easy</mark>.</p>
<small>After the correction</small>
<p class="cg-s cg-g">Many <mark>people now prefer</mark> online shopping because it <mark>saves them a trip after work</mark>.</p>
<ul><li><b>Grammar:</b> “people” is already plural, so the verb is “prefer”.</li>
<li><b>Vocabulary:</b> “nowadays” is one word, and “now” is simpler here.</li>
<li><b>Task Response:</b> “easy” gives no reason. Say what it saves, and for whom.</li></ul>
</div>
<p style="font-size:.92rem;color:var(--muted);margin:12px 0 0">An example we wrote to show the method. It is not a student’s essay.</p>'''
def once(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
def coaching():
    f = os.path.join(R, 'online-ielts-coaching-india/index.html'); s = open(f, encoding='utf-8').read()
    if 'id="cgc"' in s: return print('coaching: already done')
    s = s.replace('</head>', CSS + '</head>', 1)
    old = re.search(r'<h2 id="results">.*?(?=<h2 id="ielts-facts">)', s, re.S).group(); s = once(s, old, '')
    names = re.search(r'<ul>.*?</ul>', old, re.S).group()
    sc = re.search(r'<section class="scs".*?</section>', s, re.S).group()
    s = once(s, sc, sc + f'''
<h2 id="results">What bands do PrepEve students get?</h2>
<p>These seven scores are read straight from the official score reports above. The first two reach CLB 9 or higher in every skill, the level many Canada PR applicants aim for.</p>
{results(7)}
<p>Four students who moved up, by name:</p>
{names}
<p>Results depend on where you start and how much you practise, so we never promise a band.</p>
''')
    how = re.search(r'<h2 id="how">.*?</ol>', s, re.S).group()
    s = once(s, how, how + f'''
<h2 id="syllabus">What does the 30-day IELTS course cover?</h2>
<p>All four skills, in 15 one-to-one classes of 1.5 hours. Your free class decides where the time goes first.</p>
<dl class="cg-l">
<div><dt>Listening</dt><dd>Timed sections, then a review of every wrong answer: spelling, plurals and missed signpost words.</dd></div>
<div><dt>Reading</dt><dd>Academic or General Training, with the question types that cost you most, practised under time.</dd></div>
<div><dt>Writing Task 1</dt><dd>Letters for General Training. Graphs and processes for Academic. Each one corrected and returned.</dd></div>
<div><dt>Writing Task 2</dt><dd>Essays marked on the four official criteria, with the exact sentences that hold your band down.</dd></div>
<div><dt>Speaking</dt><dd>Parts 1, 2 and 3 with your trainer, with feedback on fluency, vocabulary, grammar and pronunciation.</dd></div>
<div><dt>Mock tests</dt><dd>Five full tests, so exam day feels familiar.</dd></div>
</dl>
<h2 id="feedback">What does a trainer’s essay correction look like?</h2>
<p>You see what is wrong, why it costs marks and how to write it better. Here is one sentence.</p>
{FB}
''')
    w = s.index('<h2 id="why-online">')
    s = s[:w] + '''<h2 id="six-five">Stuck at 6.5 and need 7? What has to change</h2>
<p>Your overall band is the average of your four scores, rounded to the nearest half. If your average is exactly 6.5, you need one more band in total to reach 7.0: for example, half a band more in two skills.</p>
<p>So you rarely need to fix everything. You need to find the two skills that are closest to moving, and in Writing and Speaking that takes a person who can show you the mistake. See <a href="/best-ielts-coaching-for-band-7">how we coach students to Band 7</a>.</p>
<h2 id="which-format">Recorded course, group batch or one-to-one: which suits you?</h2>
<dl class="cg-l">
<div><dt>Recorded course</dt><dd>Good if you mainly need the rules and practice for Listening and Reading, and you study well alone. Nobody corrects your essays or speaking.</dd></div>
<div><dt>Group batch</dt><dd>Good if you like a fixed timetable and learning with others. Your speaking time is shared with the whole class.</dd></div>
<div><dt>One-to-one</dt><dd>Good if you are stuck in Writing or Speaking, work full time or have a test date soon. The whole class is about your mistakes. This is how PrepEve teaches live.</dd></div>
</dl>
''' + s[w:]
    # CLB 10 earns slightly more than CLB 9 (34 v 31 per skill), so CLB 9 is not 'the most'
    s = s.replace('CLB 9 (8777) earns the most language points in Express Entry', 'CLB 9 (8777) is the target for many Express Entry applicants').replace('CLB 9 is 8777, which earns the most language points', 'CLB 9 is 8777, the target for many Express Entry applicants')
    assert 'most language points' not in s
    open(f, 'w', encoding='utf-8').write(s); print('coaching: done')
def home():
    f = os.path.join(R, 'index.html'); s = open(f, encoding='utf-8').read()
    if 'id="cgc"' in s: return print('home: already done')
    s = s.replace('</head>', CSS + '</head>', 1)
    m = s.index('<section class="sec method" id="method">')
    s = s[:m] + f'''<section class="sec" id="feedback" aria-labelledby="fb-h"><div class="wrap" style="max-width:820px">
<h2 id="fb-h">What does an IELTS essay correction look like?</h2>
<p>You see what is wrong, why it costs marks and how to write it better.</p>
{FB}
<h2 id="res-h" style="margin-top:64px">What IELTS bands do our students get?</h2>
<p>Read from official score reports that students sent us.</p>
{results(5)}
<p style="margin-top:14px"><a class="cg-a" href="/online-ielts-coaching-india#results">See more results and how the 30-day course works</a></p>
</div></section>
''' + s[m:]
    open(f, 'w', encoding='utf-8').write(s); print('home: done')
for w in WHICH: {'coaching': coaching, 'home': home}[w]()

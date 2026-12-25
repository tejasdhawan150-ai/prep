#!/usr/bin/env python3
"""French pages: fixes from the student review (HELD). Run after clean-french.py and french-courses.py, before score-faq.py.
1. Every French page: the top button, menu button and footer link opened the IELTS booking page; now they open the French one.
2. The seven clean French pages: wider layout on computers, bigger pictures and faces, numbered steps, six useful questions showing.
Usage: python3 -I review-fixes.py <site>"""
import os, re, sys
R = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); css = open(os.path.join(HERE, 'french-fixes.css'), encoding='utf-8').read()
SEE = {  # questions a deciding student asks, moved up so six are visible
 'tef-canada-coaching': ['How much does TEF Canada coaching cost', 'Can I try a TEF Canada class before paying'],
 'tcf-canada-coaching': ['How much does TCF Canada coaching cost', 'Can I try a TCF Canada class before paying'],
 'french-online-coaching': ['How much does the French course cost', 'I have never studied French'],
 'online-french-classes': ["How much do PrepEve's online French classes cost", 'Can I try an online French class for free'],
 'french-tutor-tef-tcf-canada': ['How long does it take to reach NCLC 7 in French with a tutor', 'Can I try a French class before paying'],
 'tef-canada': ['What TEF Canada score do I need for NCLC 7', 'How much does the TEF Canada exam cost in India'],
 'tcf-canada': ['What TCF Canada score do I need for NCLC 7', 'Is TCF Canada accepted for Express Entry']}
OTHER = ['crs-french-points-calculator', 'express-entry-french-draws', 'francophone-mobility-program', 'french-for-canada-pr', 'french-for-working-professionals', 'french-mock-test', 'french-nclc', 'tcf-canada-exam-centres-india', 'tcf-canada-nclc-calculator', 'tef-canada-nclc-calculator', 'tef-canada-score-chart', 'tef-tcf-canada-exam-fee', 'tef-vs-tcf']
n = 0
for p in list(SEE) + OTHER:
    f = os.path.join(R, p, 'index.html'); s = o = open(f, encoding='utf-8').read(); clean = p in SEE
    if '<style id="fr-fix">' in s: continue
    s = re.sub(r'<a href="[^"]*" class="btn btn-primary nav-cta" data-cta="nav">[^<]*', f'<a href="{"#enquiry" if clean else "/book-demo-french"}" class="btn btn-primary nav-cta" data-cta="nav">Book a free class', s)
    s = re.sub(r'<a href="[^"]*" class="btn btn-primary btn-block" data-cta="mnav">[^<]*', '<a href="/book-demo-french" class="btn btn-primary btn-block" data-cta="mnav">Book my free French class', s)
    s = s.replace('<a href="/book-demo">Free Assessment Class', '<a href="/book-demo-french">Free French class')
    assert 'href="/book-demo"' not in s.replace('<a href="/book-demo" class="btn btn-ghost"', ''), p
    if clean:
        i = s.index('<details class="fq-m"><summary>'); m = re.match(r'<details class="fq-m"><summary>(\d+) more questions</summary>', s[i:]); head, tail, up = s[:i], s[i:], ''
        for q in SEE[p]:
            k = tail.index('<details><summary>' + q); e = tail.index('</details>', k) + 10; up += tail[k:e]; tail = tail[:k] + tail[e:]
        left = int(m.group(1)) - len(SEE[p]); assert left > 1, p
        s = head + up + tail.replace(m.group(0), f'<details class="fq-m"><summary>{left} more questions</summary>', 1)
        s = re.sub(r'<h1>.*?</h1>', lambda x: re.sub(r'One-to-One|1-on-1', lambda y: f'<span class="nb">{y.group()}</span>', x.group()), s, count=1)
        k = s.index('</div>', s.index('<div class="tp-c">')) + 6
        s = s[:k] + '\n<p class="tp-tr"><span><b>4.7★</b> on Google from 300+ reviews</span><span><b>One-to-one</b>, every class recorded</span></p>' + s[k:]
        s = s.replace('--pos:80%;--h:150%', '--pos:71%;--h:205%'); assert s.count('</head>') == 1
        s = s.replace('</head>', '<style id="fr-fix">' + css + '</style>\n</head>')
    if s != o: open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, 'French pages: buttons now open the French booking form;', len(SEE), 'with the wider computer layout')

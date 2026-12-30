#!/usr/bin/env python3
"""Last step for /ielts-coaching-canada (HELD): test fee by city, two more questions, top buttons stay on this page. Run after improve.py. Usage: python3 -I canada-final.py <site>"""
import json, os, re, sys
R = sys.argv[1]; f = os.path.join(R, 'ielts-coaching-canada/index.html'); s = open(f, encoding='utf-8').read()
if 'id="where"' in s: sys.exit(print('already there'))
def r(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
# top and menu buttons sent Canadian visitors to the India page
s, n = re.subn(r'<a href="/online-ielts-coaching-india\?cc=1" class="btn btn-primary nav-cta" data-cta="nav">[^<]*', '<a href="#enquiry" class="btn btn-primary nav-cta" data-cta="nav">Book a free class', s); assert n == 1
s, n = re.subn(r'<a href="/online-ielts-coaching-india\?cc=1" class="btn btn-primary btn-block" data-cta="mnav">[^<]*', '<a href="/book-demo" class="btn btn-primary btn-block" data-cta="mnav">Book my free class', s); assert n == 1
s, n = re.subn(r'<p class="answer">.*?</p>', '<p class="answer">PrepEve teaches IELTS General Training for Canada PR live, online and one-to-one. Live Coaching is about 22 hours of classes over 30 days, with unlimited letters and essays marked, speaking mocks and 5 full mock tests. You pick the class times, from Pacific to Atlantic, and every class is recorded.</p>', s, count=1, flags=re.S); assert n == 1
r('For Express Entry and provincial nominee programs, IRCC accepts IELTS General Training, not Academic.', 'For Express Entry, IRCC accepts IELTS General Training, not Academic.')
r('Your first class is free. You keep the study plan even if you never join.</p></li>', 'Your first class is free, and you keep the study plan. If you join and change your mind within 3 days, after no more than one class, you get a <a href="/refund">full refund</a>.</p></li>')
FEE = [('Vancouver', '/ielts-coaching-surrey', 'Richards Street, Seymour Street, Granville Street', '345 to 379'), ('Surrey', '/ielts-coaching-surrey', '152 Street, King George Boulevard', '345 to 379'), ('Calgary', '/ielts-coaching-calgary', 'Downtown, Brentwood, northeast', '346.50 to 359'), ('Edmonton', '/ielts-coaching-edmonton', '112 Street, 109 Street', '346.50 to 359'),
       ('Winnipeg', '/ielts-coaching-winnipeg', 'William Avenue, Regent Avenue West', '379 to 389'), ('Toronto', '/ielts-coaching-toronto', 'Yonge Street, University Avenue, Spadina Avenue', '359 to 379'), ('Brampton', '/ielts-coaching-toronto', 'Bovaird Drive East, Peel Centre Drive', '359 to 379'), ('Mississauga', '/ielts-coaching-toronto', 'City Centre Drive, Dundas Street West', '359 to 379'), ('Ottawa', '', "O'Connor Street", '361.50'), ('Halifax', '', 'Argyle Street, Spring Garden Road', '358 to 379')]
rows = ''.join(f'<tr><th scope="row">{f"<a href={chr(34)}{u}{chr(34)}>{c}</a>" if u else c}</th><td>{w}</td><td>{p}</td></tr>\n' for c, u, w, p in FEE)
new = f'''<section class="bw" aria-labelledby="where">
<h2 id="where">What does the IELTS test cost in Canada, and where can you take it?</h2>
<p class="b-in">IELTS General Training on computer costs about CAD 340 to 390 before tax at most centres. You pay the test centre, not us. Prices differ even inside one city, so compare before you book.</p>
<table class="b-c"><caption class="sr-only">IELTS General Training test fee and centres by city in Canada, ielts.org, checked 26 December 2026</caption><thead><tr><th scope="col">City</th><th scope="col">Some of the centres</th><th scope="col">Test fee (CAD)</th></tr></thead><tbody>
{rows}</tbody></table>
<p class="b-f">From <a href="https://ielts.org/test-centres" target="_blank" rel="noopener">ielts.org</a>, checked 26 December 2026. Fees are before tax and can change. Computer results come 1 to 5 days after the test. Tap a city for class times and PR routes there.</p>
</section>

'''
s, n = re.subn(r'<section class="bw" aria-labelledby="cities">.*?</section>\s*', lambda m: new, s, count=1, flags=re.S); assert n == 1
r('/* Canada: score table, big number, month plan */', '/* Canada: score table, big number, month plan */\n.art-body .bw .b-c td:last-child{white-space:nowrap;font-weight:600;color:var(--ink)}@media(max-width:560px){.bw .b-c{table-layout:auto}.art-body .bw .b-c td:last-child{white-space:normal}}')
r('<li><strong>Anyone retaking IELTS</strong> because one skill came in below target.</li>', '<li><strong>Anyone retaking IELTS</strong> because one skill came in below target.</li>\n<li><strong>Nurses.</strong> PR and nursing registration can ask for different scores, so check both. See <a href="/ielts-for-nurses">IELTS for nurses</a>.</li>')
Q = [('I studied and work in English in Canada. Do I still need an IELTS test for PR?', 'Yes, for Express Entry. IRCC asks every applicant to prove their language skills with an approved test, even if you studied or work in English. For citizenship it is different: a diploma from studies in English can count.'),
     ('How soon do I get my IELTS result in Canada?', 'IELTS on computer results come 1 to 5 days after the test, according to IELTS. Your result must be under 2 years old when you create your Express Entry profile and when you apply for PR.')]
r('See <a href="/celpip-vs-ielts">CELPIP or IELTS</a>.', 'See our <a href="/celpip-preparation-course">CELPIP classes</a> or <a href="/celpip-vs-ielts">compare the two</a>.')
FR = '/french-classes-canada' if os.path.exists(os.path.join(R, 'french-classes-canada/index.html')) else '/french-online-coaching'
s, n = re.subn(r'(<section class="bw" aria-labelledby="(?:tests|which)[^"]*">(?:(?!</section>).)*?</table>)', lambda m: m.group(1) + f'\n<p class="b-f">Already have a strong English score? French can add up to 62 more points. See <a href="{FR}">online French classes in Canada</a>.</p>', s, count=1, flags=re.S); assert n == 1, 'french line'
m = re.search(r'<details class="fq-m"><summary>(\d+) more questions</summary><div class="faq">', s); k = int(m.group(1)) + len(Q)
s = s.replace(m.group(), f'<details class="fq-m"><summary>{k} more questions</summary><div class="faq">' + ''.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in Q))
hit = 0
for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
    j = json.loads(ld)
    for x in j.get('@graph', [j]):
        if x.get('@type') == 'FAQPage': x['mainEntity'] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in Q]; hit += 1
    if hit == 1 and 'FAQPage' in ld: s = s.replace(ld, '\n' + json.dumps(j, ensure_ascii=False, indent=2) + '\n')
assert hit == 1
main = re.search(r'<main.*?</main>', s, re.S).group(); assert '₹' not in main and 'INR' not in main; assert not re.search(r'href="/online-ielts-coaching-india', main)
ids = re.findall(r'\bid="([^"]+)"', s); assert len(ids) == len(set(ids)); vis = len(re.findall(r'<details><summary>', main)); print('Canada page final; questions:', vis)
open(f, 'w', encoding='utf-8').write(s)

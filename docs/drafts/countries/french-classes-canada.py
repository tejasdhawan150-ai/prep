#!/usr/bin/env python3
"""New page /french-classes-canada (HELD): one-to-one online French classes for people who already live in Canada.
Trainer cards, fee boxes, form and page frame come from /tef-canada-coaching, so prices stay in step with the site.
Every price on this page shows CAD by default. Safe to run twice. Usage: python3 -I page.py <site>"""
import html, json, os, re, sys
from urllib.parse import quote
R = sys.argv[1]; SL = 'french-classes-canada'; OLD = 'tef-canada-coaching'; URL = f'https://www.prepeve.com/{SL}'
DAY, DAYTXT = '2026-12-26', '26 December 2026'
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, t):
    f = os.path.join(R, p); os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'w', encoding='utf-8').write(t)
s = rd(f'{OLD}/index.html')
T = 'Online French Classes in Canada for PR: TEF, TCF, NCLC 7'
D = 'Looking for the best online French classes in Canada for PR? One-to-one, in your time zone, fees in CAD, TEF and TCF Canada prep. First class free.'
assert len(T) <= 60 and len(D) <= 155, (len(T), len(D))
WA = lambda t: 'https://wa.me/919877714284?text=' + quote(t, safe='')
W_TOP = WA('Hi PrepEve! I live in Canada and I want to know about your French classes for PR.')
svg = re.search(rf'data-cta="{OLD}-top-wa">(<svg.*?</svg>)', s, re.S).group(1)

# ---------- prices: the CAD amount is the text inside the span, the data attributes stay ----------
def cad(x): return re.sub(r'(<span class="px"[^>]*data-cad="([^"]+)"[^>]*>)[^<]*(</span>)', r'\1\2\3', x)
def px(name):  # one price span, read from the live fee boxes
    m = re.search(rf'<a href="#fee-{name}">.*?(<span class="px".*?</span>)', s, re.S); return cad(m.group(1))
FULL, TWO, LEVEL = px('full'), px('two'), px('level')
num = lambda sp: re.search(r'data-cad="CAD ([\d,]+)"', sp).group(1).replace(',', '')
plain = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x))

# ---------- trainer cards ----------
trainers = re.search(r'<div class="td td-2">.*?</article>\s*</div>(?=\s*</section>)', s, re.S).group()
fees = re.search(r'<section class="co" id="fees".*?</section>', s, re.S).group()
def swap(x, pairs):
    for a, b in pairs:
        assert x.count(a) == 1, (x.count(a), a); x = x.replace(a, b)
    return x
trainers = swap(trainers, [
 ('You learn French the way it is really spoken. Lessons are carefully planned and interactive: you speak from the very first class, while your listening, reading and writing grow alongside. If you get stuck, Samuel switches easily into English, so beginners never feel lost.',
  'You speak in the very first class. Samuel plans each lesson carefully and gets you talking, so you hear natural French and use it straight away. When you are stuck, Samuel switches into English, which helps if you have never studied French before.'),
 ('You learn the language and the exam strategy together, task by task, in all four skills. You walk into the exam knowing what the examiner wants, and feeling confident in your French.',
  'Ritika teaches the language and the test side by side. You work through each TEF or TCF Canada task in listening, reading, writing and speaking, so you know what the examiner is looking for.'),
 ('<li>A clear road to NCLC 7</li>', '<li>Your weakest skill first</li>'),
 ('you are starting from zero, or you want to sound natural when you speak.', 'you are new to French, or you freeze when you have to speak.'),
 ('your goal is NCLC 7 for Canada PR.', 'you know some French and need NCLC 7 for your PR profile.'),
 ('href="#enquiry">Book a free class with Samuel', f'href="#enquiry" data-cta="{SL}-samuel">Book a free class with Samuel'),
 ('href="#enquiry">Book a free class with Ritika', f'href="#enquiry" data-cta="{SL}-ritika">Book a free class with Ritika')])

# ---------- fee boxes ----------
fees = re.sub(r'<h2 id="fees-h">.*?</h2>', '<h2 id="fees-h">How much do online French classes cost in Canada?</h2>', fees, flags=re.S)
fees = re.sub(r'<p class="in">.*?</p>', '<p class="in">Pick one of three ways to pay. The classes are the same in all three: live, one-to-one and recorded.</p>', fees, count=1, flags=re.S)
fees = swap(fees, [
 ('Best if you are starting from zero and want one clear route to NCLC 7 for Canada PR.', 'Best if you are new to French and want one plan, from hello to test day.'),
 ('All four levels, taught in order. Then TEF Canada practice on the real task types and timing.', 'All four levels in order. Then you practise the real TEF or TCF Canada tasks, with a timer.'),
 ('<li>TEF Canada preparation</li><li>A pace customised to you</li>', '<li>TEF or TCF Canada preparation</li><li>A pace set around your job</li>'),
 ('Your free class comes first. Your trainer checks your level and plans your route to NCLC 7.', 'First a free class. Your trainer checks your level and plans back from the date you need your result.'),
 ('Best if you want the full programme but would like to split the cost.', 'Best if you want all four levels but not one big payment.'),
 ('A1 and A2 first, for everyday French. Then B1 and B2, for opinions and longer texts.', 'A1 and A2 give you everyday French. B1 and B2 take you to opinions, work and longer texts.'),
 ('<li>Same TEF Canada preparation</li><li>Same customised pace</li>', '<li>Same test preparation</li><li>Same trainers</li>'),
 ('The same: about 6 months from zero, or customised to you.', 'The same as the full programme. Only the payment is split.'),
 ('Your free class comes first. Then you start A1 and A2, and pay for the second half when you reach it.', 'First a free class. Then you start A1 and A2, and pay the second half when you reach B1.'),
 ('Best if you already know some French, or want to try one level first.', 'Best if you studied French before, or want to try one level first.'),
 ('One level at a time, with grammar, vocabulary, listening and reading taught in order.', 'One full level: grammar, words, listening, reading, writing and speaking.'),
 ('It depends on your level. Your trainer gives you your own estimate in the free class.', 'It depends where you start. You get your own estimate in the free class.'),
 ('Your free class comes first. Your trainer checks your level, and you join at that level.', 'First a free class. Your trainer finds your level, and you start there.'),
 ('<h3>What you can do at the end of each level</h3>', '<h3>What can you say and do after each level?</h3>'),
 ('Introduce yourself, ask and answer simple questions, and use everyday phrases when people speak slowly.', 'Say who you are, order a coffee, ask simple questions and follow slow, clear French.'),
 ('Talk about your family, work and routine. Shop, order and handle simple everyday exchanges.', 'Talk about your job and family. Shop, book an appointment and write a short message.'),
 ('Deal with most travel situations, describe experiences and plans, and give short reasons for your opinions.', 'Explain a problem to a landlord, tell a story, share your plans and say why you think so.'),
 ('Follow the main ideas of complex texts, talk fluently with native speakers and write clear, detailed texts.', 'Follow the news and work meetings, argue your point and write a clear, detailed text.'),
 ('<b>Then you practise for TEF&nbsp;Canada</b>', '<b>Then you train for the test</b>'),
 ('Once your French is strong enough, you practise all four modules task by task under real timing. Your writing is marked, and both speaking tasks are rehearsed live with your trainer.', 'You pick TEF Canada or TCF Canada and practise each part with real timing. Your trainer marks your writing and plays the examiner for your speaking.')])
i = fees.index('<div class="f3-all">'); j = fees.index('</div>\n<div class="f3-lv">', i) + 7; fees = fees[:i] + fees[j:]  # said already in the six checks
n = 0
def cta(m):
    global n; n += 1; return f'href="#enquiry" data-cta="{SL}-fee-{["full", "two", "level"][n - 1]}">'
fees = re.sub(r'href="#enquiry">', cta, fees); assert n == 3, n
fees = re.sub(r'href="https://wa\.me/[^"]+"', f'href="{WA("Hi PrepEve! I live in Canada. Which French course fits me, and how do I pay in CAD?")}"', fees).replace(OLD, SL)
trainers, fees = cad(trainers), cad(fees)

# ---------- form: same as the French model page, new data-src, and Canada as the starting country ----------
form = re.search(r'<aside class="lead-box".*?</aside>', s, re.S).group().replace(OLD, SL)
form = form.replace(f'data-src="{SL}"', f'data-src="{SL}" data-cc="CA"', 1)

# ---------- official sources ----------
IR = 'https://www.canada.ca/en/immigration-refugees-citizenship/'
SRC = {'crs': IR + 'services/immigrate-canada/express-entry/check-score/crs-criteria.html',
 'cat': IR + 'services/immigrate-canada/express-entry/rounds-invitations/category-based-selection.html',
 'test': IR + 'services/immigrate-canada/express-entry/documents/language-test.html',
 'cec': IR + 'services/immigrate-canada/express-entry/who-can-apply/canadian-experience-class.html',
 'fsw': IR + 'services/immigrate-canada/express-entry/who-can-apply/federal-skilled-workers.html',
 'pgwp': IR + 'services/study-canada/work/after-graduation/eligibility.html',
 'clic': IR + 'services/settle-canada/language-skills/classes.html',
 'elig': IR + 'services/settle-canada/newcomer-services/eligibility.html',
 'levels': IR + 'corporate/immigration-system/levels/supplementary-immigration-levels-2027-2029.html',
 'pilot': IR + 'services/immigrate-canada/rural-franco-pilots.html',
 'wfc': 'https://www.canada.ca/en/canadian-heritage/services/official-languages-bilingualism/official-languages-action-plan/official-languages-overview-impacts-progress.html',
 'on': 'https://www.ontario.ca/page/adult-learning-french-second-language', 'mauril': 'https://mauril.ca/en/',
 'a_van': 'https://www.alliancefrancaise.ca/en/language/exams/tef-canada/', 'a_win': 'https://www.afmanitoba.ca/en/exams/tef/', 'a_hal': 'https://afhalifax.ca/test-your-french/tef/tef-canada-residence/',
 'a_tor': 'https://www.alliance-francaise.ca/en/exams/tests/informations-about-the-tef-canada-4-modules', 'a_ott': 'https://af.ca/ottawa/en/tests_et_examens/tef-canada/', 'a_cal': 'https://www.afcalgary.ca/exams/tef/',
 'tcf': 'https://www.france-education-international.fr/centres-d-examen/liste?pays=112&amp;type-centre=tcf', 'tcfi': 'https://www.france-education-international.fr/en/test/tcf-canada',
 'tef': 'https://www.lefrancaisdesaffaires.fr/en/candidate/find-a-center/', 'tefi': 'https://www.lefrancaisdesaffaires.fr/en/tef-canada/',
 'teft': 'https://www.lefrancaisdesaffaires.fr/candidat/conditions-dinscription-et-de-passation/'}
L = lambda k, t: f'<a href="{SRC[k]}" target="_blank" rel="noopener">{t}</a>'

SIX = [('Is the goal NCLC 7 in all four skills?', 'IRCC gives the extra French points only when listening, reading, writing and speaking are all at NCLC 7.', 'Your plan starts with your weakest skill, not chapter one.'),
 ('Does it prepare you for the right test?', 'For Express Entry, IRCC takes two French tests: TEF Canada and TCF Canada.', 'We teach both, and help you pick one in the free class.'),
 ('How long do you speak in each class?', 'In a group of ten, your turn comes round slowly. In the test you sit alone with an examiner.', 'One student, one trainer. You speak from the first class.'),
 ('Who corrects your writing?', 'An app can miss why a sentence sounds wrong. You need a person who can tell you.', 'Samuel or Ritika marks it and shows you what to change. Between classes, ask on WhatsApp.'),
 ('Do the class times fit your work schedule?', 'Night shifts and changing hours do not mix with a fixed timetable.', 'You choose each time, in your own time zone. Every class is recorded.'),
 ('Can you see the price and try a class first?', 'Ask for the full price, not only the first month.', f'{FULL} for A1 to B2, or {LEVEL} for one level. Your first class is free.')]
CMP = [('Getting there', 'A trip each time, in winter too', 'None. Learn from home'), ('Class times', 'Set for the whole term', 'Set by you, and moved when work changes'), ('Your speaking time', 'Shared with the class', 'The whole class'),
 ('Missed class', 'The group moves on', 'Watch the recording, book another time')]
WHO = [('On a work permit or PGWP', 'French can lift your Express Entry score while your Canadian work experience builds up.', 'Start from the end date on your permit and plan backwards.'),
 ('An international student', f'NCLC 7 in French meets the {L("pgwp", "PGWP language rule")} for university graduates. For college graduates it is NCLC 5.', f'Jobs you do while studying full-time {L("cec", "do not count")} for the Canadian Experience Class, so study time is a good time to learn French.'),
 ('A spouse or partner', 'Your French can add points too, up to 20, even if your partner is the main applicant.', 'Work out the score both ways. See <a href="/spouse-ielts-score-canada-pr">spouse language points</a>.'),
 ('Already a permanent resident', 'You may be able to learn French for free.', 'See the <a href="#free">free classes</a>. Come to us if you want one-to-one help.')]
TZ = [('Pacific', 'Vancouver, Surrey, Victoria'), ('Mountain', 'Calgary, Edmonton'), ('Central', 'Winnipeg, Regina, Saskatoon'), ('Eastern', 'Toronto, Ottawa, Windsor'), ('Atlantic', 'Halifax, Moncton'), ('Newfoundland', "St. John's")]
PLAN = [('Learn', 'About 6 months', 'From zero, at 4 to 5 hours a week, in our experience. Some people need longer.'),
 ('Book your test', 'As early as you can', 'Seats sell out. In December 2026, every February TEF date in Vancouver was already full. See <a href="#centres">test cities</a>.'),
 ('Get your result', '2 to 6 weeks', 'TEF says about 2 weeks, but some centres say up to 6. TCF takes 15 working days once your papers arrive.'),
 ('Keep spare time', '20 days or more', 'If one skill falls short, you wait at least 20 days before you can take TEF again.')]
FREE = [('CLIC, federal classes', 'Permanent residents and protected persons. Most people on a work or study permit are not on the list.', 'You have PR and want a steady class at no cost.'),
 ("Ontario's adult French classes", 'People who live in Ontario with a listed status, such as permanent residents, refugee claimants and Ontario nominees. A work permit alone is not on the list.', 'You live in Ontario and your status is listed.'),
 ('Mauril, a free app', 'Anyone. It is free, with no ads, and uses real CBC and Radio-Canada shows.', 'You want extra listening practice on the bus.')]
CEN = [('Ontario', 'Toronto, Mississauga, Oakville, Ottawa, Windsor'), ('British Columbia', 'Vancouver, New Westminster, Victoria, Kelowna'), ('Alberta', 'Calgary, Edmonton, Lethbridge'), ('Manitoba and Saskatchewan', 'Winnipeg, Regina, Saskatoon'),
 ('Atlantic Canada', "Halifax, Moncton, Bathurst, Edmundston, St. John's"), ('Quebec', 'Montreal, Quebec City, Laval, Sherbrooke and more')]
FAQ = [('Which are the best online French classes in Canada for PR?', 'The best class for you aims at NCLC 7 in all four skills, prepares you for TEF Canada or TCF Canada, gives you plenty of time to speak, and fits your work hours. PrepEve teaches this way: live and one-to-one with Samuel, a native French speaker, or Ritika, a TEF and TCF Canada specialist. The first class is free, so you can judge for yourself.'),
 ('How much do French classes for Canada PR cost?', f'At PrepEve the full one-to-one programme from A1 to B2 costs {FULL}. You can pay in two parts of {TWO} each, or take one level at a time for {LEVEL}. The test is separate, and you pay the test centre for it.'),
 ('Can I take French classes in Canada on a work permit or study permit?', 'Yes. Our classes are open to everyone, whatever your status. Free government classes are different: the federal CLIC classes are for permanent residents and protected persons, so most people on a work or study permit cannot join them.'),
 ('How many PR points does NCLC 7 in French give?', 'In Express Entry, NCLC 7 in all four French skills gives 50 extra points if your English is CLB 5 or higher in all four skills, or 25 if it is lower or you have no English test. French as your second language adds 12 more at NCLC 7. That makes up to 62 points.'),
 ('How long does it take to reach NCLC 7 from zero?', 'In our experience, about 6 months at 4 to 5 hours a week. It is shorter if you already know some French, and some people need longer. We cannot promise a level or a date, but your trainer gives you an honest estimate in the free class.'),
 ('Should I take TEF Canada or TCF Canada in Canada?', 'IRCC accepts both for Express Entry, so start with the centre and date that work for you. Then compare the tasks. Our <a href="/tef-vs-tcf">TEF and TCF Canada comparison</a> shows the differences.'),
 ('How much does the TEF Canada test cost in Canada?', 'Each test centre sets its own fee. On 26 December 2026, the Alliance Française centres in Toronto, Ottawa, Vancouver, Calgary, Winnipeg and Halifax all listed CAD 390 for the full TEF Canada test. Check the price with your centre before you book.'),
 ('Do I need French to get PR in Canada?', 'No. You can apply through Express Entry with English only. French is a way to add points and to be considered in rounds held only for French speakers. IRCC decides every invitation, so no class can promise you one.'),
 ('Is your French teacher a native speaker?', 'Samuel is a native French speaker and speaks fluent English. Ritika has C1-level French and 7 years of teaching experience, and specialises in TEF Canada and TCF Canada. Your free class is with one of them.')]
REL = [('/tef-canada-coaching', 'TEF Canada coaching'), ('/tcf-canada-coaching', 'TCF Canada coaching'), ('/crs-french-points-calculator', 'French points calculator'), ('/express-entry-french-draws', 'Express Entry French draws'), ('/ielts-coaching-canada', 'IELTS classes in Canada')]

q1 = lambda q, a: f'<details><summary>{q}</summary><div>{a}</div></details>'
faq = ''.join(q1(*x) for x in FAQ[:6]) + '<details class="fq-m"><summary>3 more questions</summary><div class="faq">' + ''.join(q1(*x) for x in FAQ[6:]) + '</div></details>'
SRCL = lambda t: f'<p class="srcline">{t} <span class="nb">Checked {DAYTXT}.</span></p>'

CSS = '''<style id="best-css">
/* how to choose, and side-by-side comparison: same as the other country pages */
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
@media(min-width:760px){.b-tz{grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.b-go{grid-template-columns:auto auto;justify-content:start;gap:14px}.art-body .b-go .btn{width:auto;padding:0 28px}}
@media(min-width:1000px){.art-body .bw ol>li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:44px;padding:24px 0 24px 58px}.art-body .bw ol>li::before{top:23px}.art-body .bw li h3{grid-column:1}.art-body .bw li p{grid-column:1}.art-body .bw li .b-us{grid-column:2;grid-row:1/span 2;margin:0;align-self:center}}
</style>
<style id="fc-ca">
/* French classes in Canada */
.tp-h h1{text-wrap:balance}
.art-body .srcline{margin:16px 0 0;max-width:60em;line-height:1.5;color:var(--muted)}
/* points: 50 + 12 = 62 */
.fc-pt{display:grid;margin:0;border:1px solid var(--line-2);border-radius:18px;background:#fff;overflow:hidden}
.art-body .fc-pt div{margin:0;padding:18px 20px;border-top:1px solid var(--line)}.art-body .fc-pt div:first-child{border-top:0}
.art-body .fc-pt dt{margin:0;font:800 2.1rem/1.1 var(--f-head);letter-spacing:-.02em;color:var(--blue)}.art-body .fc-pt dt small{margin-left:7px;font:600 1rem/1 var(--f-body);letter-spacing:0;color:var(--muted)}
.art-body .fc-pt dd{margin:8px 0 0;line-height:1.5;color:var(--ink-2)}
.art-body .fc-pt .sum{background:#F3FAF6}.art-body .fc-pt .sum dt{color:#0B5F31}
.art-body .fc-n{margin:18px 0 0;max-width:46em}
/* who it is for */
.fc-w{margin:0 0 16px}.art-body .fc-w div{margin:0 0 14px}.art-body .fc-w dt{margin:0 0 2px;font:700 1.05rem/1.4 var(--f-head);color:var(--ink)}.art-body .fc-w dd{margin:0;line-height:1.55;color:var(--ink-2)}
/* phone: fee boxes two and three only say what is different */
@media(max-width:640px){#fees :is(#fee-two,#fee-level) .f3-more>div:not(:nth-child(2)),#fees #fee-full .f3-more>div:nth-child(4){display:none}.art-body>section{margin-top:56px}}
.art-body .lead-box .lb-hint{font-size:.95rem;line-height:1.45}
/* folded parts with tables */
.fc-b{padding:0 0 22px}.art-body .fc-b>*{margin:0 0 14px}.art-body .fc-b>.fc-fr{margin:20px 0 14px}.art-body .fc-b>:last-child{margin-bottom:0}
/* plan backwards */
.art-body .fc-pl{display:grid;gap:0;border:0}.art-body .bw .fc-pl>li{display:block;margin:0;padding:0 0 22px 50px;border:0}.art-body .bw .fc-pl>li::before{top:-3px}
.art-body .bw .fc-pl>li:not(:last-child)::after{content:"";position:absolute;left:16px;top:39px;bottom:11px;width:2px;background:var(--line)}
.art-body .fc-pl b{display:block;margin:2px 0 4px;font:700 1.05rem/1.4 var(--f-head);color:var(--blue)}
/* tables that become cards on a phone */
@media(max-width:640px){.fc-t thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.art-body .bw .fc-t,.fc-t tbody,.fc-t tr{display:block}.art-body .bw .fc-t :is(th,td){display:block;border-top:0;padding:0 16px 10px;font-size:1rem}
.fc-t tr{padding:16px 0 6px;border-top:1px solid var(--line)}.fc-t tr:first-child{border-top:0}.art-body .bw .fc-t tbody th{font:700 1.08rem/1.35 var(--f-head)}
.fc-t td[data-l]::before{content:attr(data-l);display:block;font-weight:600;color:var(--ink)}}
@media(min-width:641px){.art-body .bw thead th:first-child{width:28%}}@media(max-width:640px){.art-body .bw .two thead th:first-child{width:36%}.art-body .bw .fc-t tbody th{width:auto}}
.art-body .fc-fr{margin:20px 0 0;padding:18px 20px;border-radius:14px;background:#E8F6EE;color:#0B5F31;line-height:1.55;max-width:none}
@media(min-width:760px){.fc-pt{grid-template-columns:repeat(3,minmax(0,1fr))}.art-body .fc-pt div{padding:26px 28px;border-top:0;border-left:1px solid var(--line)}.art-body .fc-pt div:first-child{border-left:0}.art-body .fc-pt dt{font-size:2.6rem}}
@media(min-width:900px){.art-body .fc-pl{grid-template-columns:repeat(4,minmax(0,1fr));gap:28px}.art-body .bw .fc-pl>li{padding:50px 0 0}.art-body .bw .fc-pl>li::before{top:0}.art-body .bw .fc-pl>li:not(:last-child)::after{left:46px;right:-16px;top:16px;bottom:auto;width:auto;height:2px}}
</style>
'''
FOLD = lambda i, h, b: f'<details class="fd"><summary><h2 id="{i}">{h}</h2></summary><div class="fd-b">{b}</div></details>\n'
FO2 = lambda i, h, b: f'<details class="fd"><summary><h2 id="{i}">{h}</h2></summary><div class="fc-b bw">{b}</div></details>\n'
tbl = lambda cap, head, rows, cls='': f'<table class="{cls}"><caption class="sr-only">{cap}</caption><thead><tr>' + ''.join(f'<th scope="col"{" class=" + chr(34) + "b-y" + chr(34) if h.startswith("PrepEve") else ""}>{h}</th>' for h in head) + '</tr></thead><tbody>' + rows + '</tbody></table>'

TEFC = f'{L("a_tor", "Toronto, North York, Mississauga and Oakville")}, {L("a_ott", "Ottawa")}, {L("a_van", "Vancouver and New Westminster")}, {L("a_cal", "Calgary")}, {L("a_win", "Winnipeg")} and {L("a_hal", "Halifax")}'
FR = f'Sources: {L("clic", "CLIC classes")}, {L("elig", "who can use newcomer services")}, {L("on", "Ontario French classes")} and {L("mauril", "Mauril")}. Since April 2026, permanent residents who came through an economic program can use federal services for up to 6 years after they get PR. The limit drops to 5 years in April 2027. Ontario schools may charge a little for materials.'
MORE = (FO2('free', 'Can you take free French classes in Canada?', '<p class="b-in">Yes, some people can. It depends on your status.</p>\n' + tbl('Free ways to learn French in Canada', ['Free option', 'Who can use it', 'Good for you if'], ''.join(f'<tr><th scope="row">{a}</th><td data-l="Who can use it">{b}</td><td data-l="Good for you if">{c}</td></tr>' for a, b, c in FREE), 'fc-t')
 + '\n<p class="fc-fr">Free classes suit permanent residents who have time to learn step by step. <span class="nb">One-to-one</span> classes suit you better if you are working to a permit date or a test date.</p>\n' + SRCL(FR))
 + FO2('centres', 'Where can you take TEF Canada or TCF Canada in Canada?', '<p class="b-in">You book and pay the test centre yourself.</p>\n<p><b>TEF Canada:</b> Alliance Française schools run it in ' + TEFC + '. For more places and dates, use the ' + L('tef', 'official TEF centre search') + '.</p>\n<p><b>TCF Canada:</b> these cities are on the official list of TCF centres. Ask the centre for its TCF Canada dates.</p>\n'
 + tbl('Cities in Canada with a TCF test centre', ['Where you live', 'Cities with a TCF centre'], ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in CEN), 'two') + SRCL(f'Source for TCF: {L("tcf", "France Éducation international")}. For TEF: the school pages linked above.'))
 + FO2('tz', 'What time are the French classes in Canada?', '<p class="b-in">Before work, after a shift, late at night or on weekends. Tell us the time on your own clock, and that is when we meet.</p>\n<dl class="b-tz">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in TZ) + '</dl>')
 + FO2('compare', 'Online or in-person French classes: which suits you?', tbl('A group class at a school compared with live one-to-one online classes', ['', 'Group class at a school', 'PrepEve online'], ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="b-y">{c}</td></tr>' for a, b, c in CMP)) + '\n<p class="b-f">Go in person if you learn best with classmates around you. Some French schools in Canada are also test centres, which is handy.</p>'))
WHOF = FOLD('who', 'Who are French classes for in Canada?', '<dl class="fc-w">' + ''.join(f'<div><dt>{a}</dt><dd>{b} {c}</dd></div>' for a, b, c in WHO) + '</dl>\n' + SRCL(f'Sources: IRCC, {L("pgwp", "PGWP rules")}, {L("cec", "Canadian Experience Class")} and {L("crs", "points table")}.'))
body = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">
<div class="clean-top">
<div class="ct-l">
<p class="crumbs"><a href="/">Home</a> › <a href="/french-for-canada-pr">French for Canada PR</a> › French classes in Canada</p>
<div class="tp-h">
<h1>Online French classes in Canada for PR</h1>
<p class="city-banner" style="--pos:88%;--h:118%"><img src="/assets/img/french-for-canada-pr-prepeve.jpg" alt="Student with a French book in front of the Toronto skyline - PrepEve" width="1500" height="844" fetchpriority="high" decoding="async"></p>
</div>
<p class="city-ans">The best online French classes in Canada for PR do three things: aim at NCLC 7 in all four skills, correct your speaking and writing, and fit your work hours. We do that one-to-one. <b>Start with a free class.</b></p>
<div class="tp-c"><a class="btn c-wa" href="{W_TOP}" target="_blank" rel="noopener" data-cta="{SL}-top-wa">{svg}WhatsApp a trainer now</a><a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="tp-tr"><span><b>4.7★</b> on Google from 300+ reviews</span><span><b>One-to-one</b>, every class recorded</span></p>
<p class="answer">You learn with Samuel, a native French speaker, or Ritika, a TEF and TCF Canada specialist, at times you pick in your own time zone. One level costs {LEVEL}. The full A1 to B2 programme costs {FULL}.</p>
</div>
{form}
</div>

<section class="trs" aria-labelledby="ftr-h">
<h2 id="ftr-h">Who will teach you French?</h2>
<p class="td-in">Two trainers, and only you in the class. You meet one of them in your free class.</p>
{trainers}
</section>

<section class="bw" aria-labelledby="points">
<h2 id="points">How many PR points does French add?</h2>
<p class="b-in">In Express Entry, NCLC 7 in all four French skills can add up to 62 points to your score.</p>
<dl class="fc-pt">
<div><dt>+50<small>points</small></dt><dd>The extra French points, if your English is CLB 5 or higher in all four skills. If it is lower, or you have no English test, you get 25.</dd></div>
<div><dt>+12<small>points</small></dt><dd>For French as your second language: 3 points for each of the four skills at NCLC 7.</dd></div>
<div class="sum"><dt>French rounds</dt><dd>IRCC also holds invitation rounds only for people with strong French. NCLC 7 in all four skills puts you in that group, if you meet the other rules.</dd></div>
</dl>
<p class="fc-n">One skill at NCLC 6 and you lose the extra 50. See <a href="/crs-french-points-calculator">what French adds to your own score</a>.</p>
{SRCL(f'Source: IRCC, {L("crs", "points table")} and {L("cat", "French category rules")}. IRCC decides every invitation.')}
</section>

<section class="bw" aria-labelledby="best">
<h2 id="best">How do you choose the best online French classes in Canada?</h2>
<p class="b-in">No class is best for everyone. Ask these six questions before you pay anyone, including us.</p>
<ol>
{"".join(f'<li><h3>{a}</h3><p>{b}</p><p class="b-us">{c}</p></li>' + chr(10) for a, b, c in SIX)}</ol>
<div class="b-go"><a class="btn c-wa" href="{WA('Hi PrepEve! I live in Canada and I am comparing French classes for PR. Can I ask you a few questions?')}" target="_blank" rel="noopener" data-cta="{SL}-best-wa">{svg}Ask a trainer on WhatsApp</a><a class="btn btn-primary" href="#enquiry" data-cta="{SL}-best-book">Book my free class</a></div>
</section>

{fees}

<section class="bw" aria-labelledby="plan">
<h2 id="plan">How long before your permit ends should you start?</h2>
<p class="b-in">Plan backwards from the day you need your result. Starting from zero? Give yourself at least 9 months, so there is room for a second try.</p>
<ol class="fc-pl">
{"".join(f'<li><h3>{a}</h3><b>{b}</b><p>{c}</p></li>' + chr(10) for a, b, c in PLAN)}</ol>
{SRCL(f'Sources: {L("tefi", "TEF Canada")}, {L("teft", "TEF test rules")}, {L("a_van", "Vancouver")} and {L("a_cal", "Calgary")} centres, and {L("tcfi", "TCF Canada")}.')}
</section>

<section class="lc" aria-labelledby="lc-h">
<h2 id="lc-h">French in Canada: more to know</h2>
{MORE}{WHOF}{FOLD('nclc', 'What TEF or TCF Canada score is NCLC 7?', f"""<p>IRCC turns each of your four scores into its own NCLC level. These are the ranges for NCLC 7. Your result must be less than 2 years old when you make your Express Entry profile, and again when you apply for PR.</p>
<div class="tbl-wrap"><table class="cmp"><caption class="sr-only">TEF Canada and TCF Canada scores for NCLC 7</caption><thead><tr><th scope="col">Skill</th><th scope="col">TEF Canada</th><th scope="col">TCF Canada</th></tr></thead><tbody><tr><th scope="row">Listening</th><td>249 to 279</td><td>458 to 502</td></tr><tr><th scope="row">Reading</th><td>207 to 232</td><td>453 to 498</td></tr><tr><th scope="row">Writing</th><td>310 to 348</td><td>10 to 11</td></tr><tr><th scope="row">Speaking</th><td>310 to 348</td><td>10 to 11</td></tr></tbody></table></div>
<p>On a TEF Canada result, use the column called “Équivalence ancien score”. Then check yours with the <a href="/tef-canada-nclc-calculator">TEF calculator</a> or the <a href="/tcf-canada-nclc-calculator">TCF calculator</a>. Not sure of your level today? Try a <a href="/french-mock-test">free French mock test</a>.</p>
{SRCL("Source: " + L("test", "IRCC, language test results") + ".")}""")}{FOLD('outside-quebec', 'Where is French spoken outside Quebec?', f"""<p>In more places than you may think. The government supports 24 Welcoming Francophone Communities that help French-speaking newcomers settle. They include Calgary, Hamilton, London, Sudbury, Nanaimo, Prince Albert, Whitehorse and Yellowknife.</p>
<p>Six communities also take part in the Francophone Community Immigration Pilot, a separate route to PR for French speakers with a local job offer: Acadian Peninsula (New Brunswick), Sudbury, Timmins and Superior East Region (Ontario), St. Pierre Jolys (Manitoba) and Kelowna (British Columbia). It asks for NCLC 5 in all four skills.</p>
<p>Canada plans for 9.5% of new permanent residents outside Quebec to be French speakers in 2027, rising to 12% in 2029.</p>
{SRCL("Sources: " + L("wfc", "Canadian Heritage") + ", " + L("pilot", "IRCC pilots") + " and " + L("levels", "IRCC levels plan") + ".")}""")}{FOLD('quebec', 'What if you live in Quebec?', f"""<p>For Express Entry you must plan to live outside Quebec. Quebec chooses its own skilled workers under its own rules, so check with the province first if you want to stay there.</p>
{SRCL("Source: " + L("fsw", "IRCC, Federal Skilled Worker Program") + ".")}""")}</section>

<section class="fq" aria-labelledby="faq">
<h2 id="faq">Frequently asked questions</h2>
<div class="faq">{faq}</div>
</section>

<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">Find out how far you are from NCLC 7</h2>
<p>Take one free class from home. Your trainer checks your French, tells you what to work on first and gives you an honest timeline.</p>
<div class="btn-row"><a href="#enquiry" class="btn btn-primary" data-cta="{SL}-end-book">Book my free class</a><a href="{W_TOP}" class="btn btn-ghost" data-cta="{SL}-end-whatsapp" target="_blank" rel="noopener">Ask us on WhatsApp</a></div>
</section>

<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">Related pages</h2><div class="grid g3">{"".join(f'<a href="{u}" class="card card-hover"><h3>{t}</h3></a>' for u, t in REL)}</div></section>

<p class="meta-line">General information, not immigration advice. Last updated: {DAYTXT} · Written by the <a href="/about">PrepEve team</a></p>
</article>
</div>
'''
tail = re.search(r'<script>\s*/\* Links to a folded part open it \*/.*?</main>', s, re.S).group(); body += tail

# ---------- structured data ----------
P0 = 'https://www.prepeve.com/'
offer = lambda name, sp: {"@type": "Offer", "name": name, "price": num(sp), "priceCurrency": "CAD", "category": "Paid", "url": URL + "#fees", "areaServed": {"@type": "Country", "name": "Canada"}}
ld = {"@context": "https://schema.org", "@graph": [
 {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": T, "description": D, "inLanguage": "en", "isPartOf": {"@id": P0 + "#website"}, "dateModified": DAY, "breadcrumb": {"@id": URL + "#breadcrumb"}},
 {"@type": "BreadcrumbList", "@id": URL + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": P0}, {"@type": "ListItem", "position": 2, "name": "French for Canada PR", "item": P0 + "french-for-canada-pr"}, {"@type": "ListItem", "position": 3, "name": "French classes in Canada", "item": URL}]},
 {"@type": "Course", "@id": URL + "#course", "name": "Online French classes in Canada for PR (one-to-one)", "description": "Live one-to-one online French classes for people living in Canada, from beginner towards NCLC 7, with TEF Canada and TCF Canada preparation by Samuel or Ritika.", "url": URL, "inLanguage": "en",
  "teaches": "French listening, reading, writing and speaking, with TEF Canada and TCF Canada preparation", "educationalLevel": "Beginner to NCLC 7 (A1 to B2)", "provider": {"@type": "EducationalOrganization", "name": "PrepEve", "url": P0},
  "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "instructor": [{"@type": "Person", "name": "Samuel"}, {"@type": "Person", "name": "Ritika"}]},
  "offers": [offer('Full programme A1 to B2 (one-to-one)', FULL), offer('Two instalments: A1+A2, then B1+B2 (each)', TWO), offer('One level (A1, A2, B1 or B2)', LEVEL)]},
 {"@type": "FAQPage", "@id": URL + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in FAQ]}]}

# ---------- page frame ----------
e = lambda x: html.escape(x, quote=True).replace('&#x27;', "'")
o = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(T)}</title>', s, count=1)
for k, v in (('name="description"', D), ('property="og:description"', D), ('name="twitter:description"', D), ('property="og:title"', T), ('name="twitter:title"', T), ('property="og:url"', URL),
             ('property="og:image"', P0 + 'assets/img/french-for-canada-pr-prepeve.jpg'), ('name="twitter:image"', P0 + 'assets/img/french-for-canada-pr-prepeve.jpg')):
    o, c = re.subn(rf'<meta {k} content="[^"]*"', lambda m: f'<meta {k} content="{e(v)}"', o); assert c == 1, k
o, c = re.subn(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{URL}"', o); assert c == 1
lds = re.findall(r'<script type="application/ld\+json">.*?</script>', o, re.S); assert len(lds) == 1
o = o.replace(lds[0], '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n</script>')
o = re.sub(r'<main id="main".*?</main>', lambda m: body, o, count=1, flags=re.S)
# the CAD price is already right for Canada, so prices are never hidden while the country is looked up
o, c = re.subn(r"<script>\(function\(\)\{var d=document\.documentElement,u=navigator\.userAgent\|\|'';if\(/bot.*?px-wait.*?</script>\n?", '', o, count=1, flags=re.S); assert c == 1
o = o.replace('</head>', CSS + '</head>', 1)
o, c = re.subn(r'(<div class="mcta mcta-wa".*?<a href=")[^"]*(".*?data-cta=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + W_TOP + m.group(2) + f'{SL}-sticky-wa' + m.group(3) + 'WhatsApp for French classes<small>In your time zone in Canada</small>' + m.group(4), o, count=1, flags=re.S); assert c == 1

# ---------- checks ----------
assert '₹' not in o and 'INR' not in json.dumps(ld) and '₹' not in json.dumps(ld, ensure_ascii=False)
main = re.search(r'<main.*?</main>', o, re.S).group(); txt = plain(re.sub(r'<(script|style).*?</\1>', '', main, flags=re.S))
for bad in ('—', 'INR', 'practice-room', 'batch', 'rupee', 'IELTS review'): assert bad not in main, bad
for sp in re.findall(r'<span class="px"[^>]*>[^<]*</span>', main): assert re.search(r'data-cad="([^"]+)"[^>]*>([^<]*)<', sp).group(1) == re.search(r'>([^<]*)<', sp).group(1), sp
assert OLD not in re.sub(r'href="/tef-canada-coaching"', '', main), 'old name left'
ids = re.findall(r'\bid="([^"]+)"', o); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
for h in set(re.findall(r'href="(/[^"#?]*)', main)): assert h == '/' or os.path.exists(os.path.join(R, h[1:], 'index.html')), h
for h in set(re.findall(r'href="#([^"]+)"', main)): assert h in ids, h
im = re.findall(r'<img[^>]*src="([^"]+)"', main); assert len(im) == len(set(im)); assert all(os.path.exists(os.path.join(R, x[1:])) for x in im), im
assert len(re.findall(r'<h1', o)) == 1
wr(f'{SL}/index.html', o)

# ---------- sitemap, llms.txt, one link from the page that already shows for this search ----------
a = rd('sitemap.xml')
if f'/{SL}<' not in a:
    a, c = re.subn(rf'(  <url><loc>{P0}{OLD}</loc>.*?</url>\n)', lambda m: m.group(1) + f'  <url><loc>{URL}</loc><lastmod>{DAY}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n', a, count=1); assert c == 1; wr('sitemap.xml', a)
a = rd('llms.txt')
if f'/{SL})' not in a:
    a, c = re.subn(rf'(- \[[^\]]*\]\({P0}{OLD}\)[^\n]*\n)', lambda m: m.group(1) + f'- [Online French Classes in Canada for PR]({URL}): live one-to-one classes for people living in Canada, in their own time zone, with Samuel (native French speaker) or Ritika (TEF and TCF Canada). CAD {int(num(FULL)):,} for A1 to B2, 2 x CAD {num(TWO)}, or CAD {num(LEVEL)} per level; first class free. Also covers free French classes, test cities and PR points\n', a, count=1); assert c == 1; wr('llms.txt', a)
f = 'french-online-coaching/index.html'; a = rd(f)
if f'href="/{SL}"' not in a:
    i = a.index('How does the online French course work?</h2>'); j = a.index('</ol>', i) + 5
    a = a[:j] + f'\n<p>Already living in Canada? See <a href="/{SL}">online French classes in Canada</a>, with fees in CAD, class times by time zone and test cities.</p>' + a[j:]; wr(f, a)
print('built', SL, '| title', len(T), '| description', len(D), '| words', len(txt.split()), '| questions', len(FAQ))

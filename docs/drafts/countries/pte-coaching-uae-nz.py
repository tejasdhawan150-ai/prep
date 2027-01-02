#!/usr/bin/env python3
"""PUBLISHED 1 January 2027, PR 390 (do not run again): new pages /pte-coaching-uae and /pte-coaching-new-zealand.
Same design, form and footer as the live /pte-coaching-uk page. PrepEve facts: only what /pte-coaching, /our-trainers and /pte-mock-test already say.
Prices: 10 to 15% above the Indian price (owner's rule). Also adds links from three PTE pages, sitemap and llms.txt.
Usage: python3 -I pte-coaching-uae-nz.py <site>   (safe to run twice)"""
import html, json, os, re, sys, urllib.parse
R = sys.argv[1].rstrip('/'); DAY, ISO = '1 January 2027', '2027-01-01'; U = 'https://www.prepeve.com'
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, t): os.makedirs(os.path.dirname(os.path.join(R, p)) or '.', exist_ok=True); open(os.path.join(R, p), 'w', encoding='utf-8').write(t)
SRC = 'pte-coaching-uk'; s = rd(f'{SRC}/index.html')
WA = lambda t: 'https://wa.me/919877714284?text=' + urllib.parse.quote(t, safe='')
SVG = re.search(r'data-cta="pte-coaching-uk-top-wa">(<svg.*?</svg>)', s, re.S).group(1)
ext = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
strip = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x))
e = lambda x: html.escape(x, quote=True).replace('&#x27;', "'")
# 50 rupees to the NZ dollar (late December 2026), 25.15 to the dirham as on the IELTS pages
RATE = {'AED': 25.15, 'NZD': 50.0}; INR = (22000, 10500, 5999); PRICE = {'AED': (999, 469, 269), 'NZD': (499, 239, 135)}
for c, v in PRICE.items():
    up = [(n * RATE[c] / i - 1) * 100 for n, i in zip(v, INR)]; print(c, v, [f'+{x:.1f}%' for x in up]); assert all(9.9 < x < 15.1 for x in up), up
PF, PD = 'https://www.pearsonpte.com/test-centers-and-fees/', 'https://www.pearsonpte.com/on-test-day/'
INZ = 'https://www.immigration.govt.nz/process-to-apply/applying-for-a-visa/providing-evidence-and-documents-to-support-your-visa-application/english-language-requirements/'
AK = 'https://www.auckland.ac.nz/assets/study/applications-and-admissions/entry-requirements/'

P = {
'uae': dict(
  slug='pte-coaching-uae', cur='AED', place='the UAE', crumb='UAE', nav='PTE coaching in the UAE', country='United Arab Emirates', cities=['Dubai', 'Abu Dhabi', 'Sharjah', 'Al Ain'],
  title='Online PTE Coaching in Dubai & UAE: 1-on-1 Classes', h1='Online PTE coaching in Dubai, Abu Dhabi and the UAE',
  desc='Online PTE coaching in Dubai, Abu Dhabi and across the UAE: live 1-on-1 classes in Gulf time, a trainer who corrects your speaking. First class free.',
  img='ielts-coaching-uae-prepeve.jpg', alt='Burj Khalifa and the Dubai skyline', size='width="1500" height="750"', pos='--pos:100%;--h:112%', obj='',
  ans='Taking PTE in the UAE and not sure where you lose marks? Learn live with your own trainer, at a time you choose in Gulf time. The full course is AED 999. <b>Your first class is free.</b>',
  lead='PrepEve teaches PTE Academic and PTE Core online to people in Dubai, Abu Dhabi, Sharjah, Al Ain and the other emirates. Every class has one student and one trainer. The full course is 22 live sessions for AED 999, with 2 official scored practice tests. A shorter plan has 10 sessions for AED 469.',
  tr=('Sets a target for each skill from the score you need, then plans your classes around it.', 'Goes through your summaries and essays line by line, then practises Speaking with you.', 'Builds your reading speed and helps you speak without long gaps.'),
  secs=[
   ('which', 'Which PTE test should you book from the UAE?', '<p class="b-in">It depends on where you are going next. Book the wrong version and you pay the fee again.</p>', 'pl', [
     ('AUS', 'Australia', '<b>PTE Academic.</b> Each skill has its own minimum since 7 August 2025. Proficient English needs Listening 58, Reading 59, Writing 69 and Speaking 76. See <a href="/pte-score-australia-pr">PTE score for Australia</a>.'),
     ('UK', 'United Kingdom', '<b>PTE Academic UKVI</b> for a Skilled Worker visa. The questions are the same as PTE Academic. See <a href="/pte-coaching-uk">PTE coaching in the UK</a>.'),
     ('CAN', 'Canada', '<b>PTE Core</b> for permanent residence. PTE Academic is not accepted for Express Entry. See <a href="/pte-core-coaching">PTE Core coaching</a>.'),
     ('NZ', 'New Zealand', '<b>PTE Academic.</b> Skilled residence needs 58 overall. See <a href="/pte-coaching-new-zealand">PTE coaching in New Zealand</a>.'),
     ('UNI', 'A university place', '<b>PTE Academic</b> for most universities that accept PTE. Each course sets its own score, so read the course page first.')], ''),
   ('exam', 'PTE exam in the UAE: fee, centres and results', '<p class="b-in">You book the exam with Pearson and pay Pearson. Our course price does not include it.</p>', 'tb', [
     ('PTE exam fee', 'AED 1,520 for PTE Academic, PTE Academic UKVI or PTE Core'), ('Where you can take it', 'Dubai has 3 centres. Abu Dhabi, Sharjah and Al Ain have 1 each'),
     ('What to bring', 'Your original, valid passport. A copy is not accepted'), ('Results', 'Usually within 48 hours, sometimes up to 5 days')],
     f'<p class="au-src">Fee and centre list as of October 2026. Both can change, so check {ext(PF, "Pearson’s test centres and fees page")} before you pay. Passport rule: {ext(PD, "Pearson, test day")}. IELTS on computer costs AED 1,590 in the UAE.</p>'),
   ('best', 'How do you choose the best online PTE coaching in the UAE?', '<p class="b-in">Put these six questions to every course on your list, ours too.</p>', 'six', [
     ('Is it really one-to-one?', 'Ask how many students join the same call. In a group, you may speak for only a few minutes.', 'Every PrepEve class is you and your trainer. Nobody else joins.'),
     ('Which PTE will you practise?', 'PTE Academic asks for an essay. PTE Core asks for an email. Preparing for the wrong one costs you weeks.', 'We ask where you are going first, then teach that test.'),
     ('Can classes follow your roster?', 'Airline, hospital, hotel and site rosters change all the time.', 'Send us your roster. You choose each class, and you can move it.'),
     ('Who explains your speaking mistakes?', 'An app can score you again and again without telling you what to change.', 'Your trainer listens with you and stops at the place where you paused or rushed.'),
     ('Do you know the full price now?', 'Ask for the price, and what it covers, before you book a call.', 'Ours is on this page: AED 999, AED 469 or AED 269.'),
     ('Can you check your level for free?', 'You should know your weak tasks before you spend money.', 'You get a free class with a trainer and 3 free mock tests.')], ''),
   ('week', 'How do you fit PTE around a UAE work week?', '<p class="b-in">This sample is for office hours from Monday to Friday. Your trainer plans your own week after the free class.</p>', 'tb', [
     ('Monday, 8:00 pm', 'Live class: speaking tasks'), ('Tuesday', '30 minutes: record Read Aloud and Repeat Sentence'), ('Wednesday, 8:00 pm', 'Live class: summaries and essay or email'),
     ('Thursday', '30 minutes: reading blanks and Write from Dictation'), ('Saturday', 'A timed mock test at home'), ('Sunday, 11:00 am', 'Live class: go through the mock with your trainer')],
     '<p class="b-f">At three classes a week, 22 sessions take about seven to eight weeks. Night shift, or Friday off? We move the days.</p>')],
  mock=('Find your PTE level tonight, free', 'No booking and no drive across town. Use a laptop and a headset.'),
  faq=[
   ('Which is the best online PTE coaching in Dubai?', 'Look for one-to-one classes, a trainer who corrects your speaking, class times that follow your roster and a price you can see before you call. PrepEve offers all four online for people in Dubai and the other emirates. The full course has 22 sessions and 2 official scored practice tests for AED 999. It is rated 4.7 on Google from 300+ reviews.'),
   ('How much does PTE coaching cost in the UAE?', 'At PrepEve, 22 one-to-one sessions cost AED 999 and 10 sessions cost AED 469. Both include the recorded Self-Paced course, which costs AED 269 on its own. The first class is free. You pay the exam fee separately to Pearson.'),
   ('What is the PTE exam fee in Dubai and Abu Dhabi?', 'AED 1,520 as of October 2026, and it is the same in every emirate. It covers PTE Academic, PTE Academic UKVI or PTE Core. Check Pearson’s website before you pay, as fees can change.'),
   ('Do you have PTE classes in Abu Dhabi and Sharjah?', 'We have no classroom in the UAE. Classes are live on video, so you can join from Abu Dhabi, Sharjah, Al Ain, Ajman, Ras Al Khaimah or anywhere else in the country.'),
   ('What time are the PTE classes?', 'You pick the time, in Gulf time: before work, in the evening, late at night or at the weekend. The UAE is 1 hour 30 minutes behind India, so 8:00 pm in Dubai is 9:30 pm in India.'),
   ('Can I use a PTE score from Dubai for Australia or Canada?', 'Yes. The exam is the same in every country, so your score counts wherever you sat it. Take PTE Academic for Australia and PTE Core for Canada PR, and take it at a test centre.'),
   ('Should I take PTE or IELTS in the UAE?', 'Both cost about the same here: AED 1,520 for PTE and AED 1,590 for IELTS on computer. PTE is marked by software and has no face-to-face speaking test. We teach both, so the free class can help you decide. See <a href="/pte-vs-ielts">PTE vs IELTS</a>.')],
  end=('Which PTE score do you need, and by when?', 'Tell us on WhatsApp. A trainer checks your level in a free class and shows you which tasks to work on first.'),
  rel=[('/pte-coaching', 'PTE coaching: plans and method'), ('/pte-core-coaching', 'PTE Core coaching for Canada'), ('/pte-score-australia-pr', 'PTE score for Australia PR'), ('/pte-question-types', 'All 22 PTE question types'), ('/ielts-coaching-uae', 'IELTS coaching in the UAE'), ('/our-trainers', 'Our trainers')],
  sticky='Live 1-on-1 classes, Gulf time',
  llms='PTE Coaching in Dubai and the UAE: Online 1-on-1 Classes', llmd='live one-to-one PTE Academic and PTE Core classes in Gulf time, AED 999 for 22 sessions, AED 469 for 10 sessions, AED 269 self-paced, PTE exam fee and centres in the UAE, first class free'),
'nz': dict(
  slug='pte-coaching-new-zealand', cur='NZD', place='New Zealand', crumb='New Zealand', nav='PTE coaching in New Zealand', country='New Zealand', cities=['Auckland', 'Hamilton', 'Wellington', 'Christchurch', 'Dunedin'],
  title='PTE Coaching in New Zealand: Online 1-on-1 Classes', h1='PTE coaching in New Zealand, online and one-to-one',
  desc='PTE coaching in New Zealand, live online and 1-on-1: classes in New Zealand time, the score your visa or course asks for, clear prices. First class free.',
  img='ielts-for-new-zealand-prepeve.jpg', alt='Auckland’s Sky Tower and a snowy New Zealand mountain', size='width="1500" height="844"', pos='--pos:100%;--h:300%', obj=' style="object-position:100% 0"',
  ans='Need a PTE score for New Zealand residence, a work visa or university? Learn live with your own trainer, in New Zealand time. The full course is NZD 499. <b>Your first class is free.</b>',
  lead='PrepEve teaches PTE Academic online to people in Auckland, Hamilton, Wellington, Christchurch, Dunedin and smaller towns. Only you and your trainer are in the class. You can take 22 live sessions for NZD 499, which includes 2 official scored practice tests, or 10 sessions for NZD 239.',
  tr=('Reads what your visa or course asks for, then sets a score to aim at in each skill.', 'Corrects your written summaries and essays, and clears your doubts in class.', 'Works on clear, steady speaking and on finishing the Reading part in time.'),
  secs=[
   ('score', 'What PTE score do you need in New Zealand?', '<p class="b-in">Less than many people think. Skilled residence needs 58 overall, not 79. Check your goal first, so you study for the right score.</p>', 'tb', [
     ('Skilled residence, main applicant', '<b>58</b> overall'), ('Partner, or child aged 16 or over, on that application', '<b>36</b> overall, or English lessons paid for in advance'),
     ('Accredited Employer Work Visa, job at skill level 3 to 5', '<b>29</b> overall'), ('University of Auckland, undergraduate', '<b>50</b> overall, and nothing below 42. Some degrees ask for more'),
     ('University of Auckland, postgraduate', '<b>58</b> overall, and nothing below 50. Some courses ask for more'), ('Teacher registration', '<b>69</b> overall, with Listening 61, Reading 62, Writing 73 and Speaking 79'),
     ('Nurse registration', 'PTE is not on the list. Take IELTS Academic or OET. See <a href="/ielts-for-nurses">IELTS for nurses</a>')],
     f'<p class="au-src">Checked {DAY}: Immigration New Zealand for {ext(INZ + "english-language-requirements-for-skilled-residence-visas/", "skilled residence")} and the {ext(INZ + "english-language-requirements-for-an-accredited-employer-work-visa/", "Accredited Employer Work Visa")}; University of Auckland {ext(AK + "undergraduate-entry-requirements/undergraduate-english-language-requirements/2027-Undergraduate-English-language-requirements01.pdf", "undergraduate")} and {ext(AK + "postgraduate-entry-requirements/postgraduate-english-language-requirements/2026%20PG%20English%20Language%20Requirements.pdf", "postgraduate")}; {ext("https://teachingcouncil.nz/en/become-a-teacher/overseas-trained-teacher-coming-to-Aotearoa/language-competency-requirements", "Teaching Council")}; {ext("https://www.nursingcouncil.org.nz/IQN/H5.aspx", "Nursing Council")}. General information, not immigration advice.</p>'),
   ('exam', 'Where can you take PTE in New Zealand, and what does it cost?', '<p class="b-in">Immigration New Zealand accepts a test taken at a centre, not one taken at home.</p>', 'tb', [
     ('PTE exam fee', 'NZD 505, the same in every city. You pay it to Pearson'), ('Cities with a centre', 'Auckland, Hamilton, Wellington, Christchurch and Invercargill'),
     ('No centre at the moment', 'Dunedin, Tauranga, Queenstown, Nelson and Palmerston North'), ('Results', 'Usually within 48 hours, sometimes up to 5 days'), ('How long it counts', 'No more than 2 years old when you apply for the visa')],
     f'<p class="au-src">Fee and cities as of October 2026. Look up seats and the current fee on {ext(PF, "Pearson’s test centres and fees page")} before you pay.</p>'),
   ('best', 'How do you choose online PTE coaching in New Zealand?', '<p class="b-in">Six quick checks before you pay for any course.</p>', 'six', [
     ('Do they start with your score?', 'A plan for 58 and a plan for 79 are very different. You should not pay for weeks you do not need.', 'We set your plan from the score your visa or course asks for.'),
     ('Are classes at a sensible hour here?', 'An evening class in India starts after 2:00 am in Auckland in summer.', 'You choose a New Zealand time that suits you, any day of the week.'),
     ('How much will you speak?', 'Speaking is the hardest skill to practise alone.', 'You speak in the whole class, because you are the only student.'),
     ('Do they teach the newer tasks?', 'PTE added two speaking tasks in August 2025, and older courses may miss them.', 'You practise all 22 task types, with those two included. See <a href="/pte-question-types">the full list</a>.'),
     ('Is there help between classes?', 'Most questions come up when you practise on your own.', 'Ask your trainer on WhatsApp, and send speaking recordings for review.'),
     ('Will you know when you are ready?', 'The exam costs NZD 505 each time, so test yourself first.', 'The 22-session course includes 2 scored practice tests made by Pearson.')], ''),
   ('compare', 'PTE classes in Auckland or online: which suits you?', '', 'cmp', [
     ('Where you study', 'At the school', 'At home, in any town'), ('Class time', 'Set by the school', 'Set by you, in New Zealand time'), ('Who hears you speak', 'A tutor with several students', 'Your own trainer, all class'),
     ('If work runs late', 'You may miss the class', 'You can move the class'), ('Price', 'Ask each school', 'NZD 499 for 22 sessions')],
     '<p class="b-f">If you like learning in a room with other people, choose a local school. Not sure about PTE? See <a href="/ielts-for-new-zealand">IELTS for New Zealand</a>, which is also accepted.</p>')],
  mock=('Are you already at 58?', 'Take a free PrepEve mock test and see. You may need less study than you think.'),
  faq=[
   ('Which is the best online PTE coaching in New Zealand?', 'The one that plans for your score, teaches in New Zealand time and corrects your speaking one-to-one. PrepEve does this live online from NZD 239 for 10 sessions. The 22-session course costs NZD 499 and includes 2 official scored practice tests. PrepEve is rated 4.7 on Google from 300+ reviews, and the first class is free.'),
   ('How much does PTE coaching cost in New Zealand?', 'PrepEve charges NZD 499 for 22 one-to-one sessions and NZD 239 for 10 sessions. Both include the recorded Self-Paced course, which is NZD 135 on its own. The PTE exam fee is separate.'),
   ('What PTE score do I need for New Zealand residence?', 'The main applicant needs PTE Academic 58 overall for a skilled residence visa. A partner, or a child aged 16 or over, needs 36 overall or can pay for English lessons in advance. Results must be no more than 2 years old when you apply (checked 1 January 2027).'),
   ('How much is the PTE exam in New Zealand?', 'NZD 505 as of October 2026, in every city. You pay Pearson when you book. Check Pearson’s website first, as fees can change.'),
   ('Can I take PTE at home for a New Zealand visa?', 'No. Immigration New Zealand does not accept tests taken at home. Book PTE Academic at a test centre. Your coaching can still be online.'),
   ('Is there a PrepEve class in Auckland or Christchurch?', 'We do not have a classroom in New Zealand. You join live on video from Auckland, Christchurch or any other town.'),
   ('Is PTE or IELTS easier for New Zealand?', 'Neither is easier for everyone. Skilled residence accepts PTE 58 or IELTS 6.5 overall. PTE is done fully on a computer. IELTS has a speaking interview with an examiner. Your trainer can help you pick after a free class.'),
   ('Does PrepEve give New Zealand visa advice?', 'No, we teach the English test. For your visa, check the Immigration New Zealand website or speak to a licensed immigration adviser.')],
  end=('Tell us the score you need', 'Message us your visa or course and your test date. A trainer checks your level in a free class and tells you how much work is left.'),
  rel=[('/pte-coaching', 'PTE coaching: plans and method'), ('/ielts-for-new-zealand', 'IELTS for New Zealand'), ('/pte-question-types', 'All 22 PTE question types'), ('/pte-vs-ielts', 'PTE vs IELTS'), ('/pte-coaching-australia', 'PTE coaching in Australia'), ('/our-trainers', 'Our trainers')],
  sticky='Live 1-on-1 classes, New Zealand time',
  llms='PTE Coaching in New Zealand: Online 1-on-1 Classes', llmd='live one-to-one PTE Academic classes in New Zealand time, NZD 499 for 22 sessions, NZD 239 for 10 sessions, NZD 135 self-paced, PTE scores for New Zealand visas and universities (checked 1 January 2027), first class free'),
}

CSS = '''<style id="pte-nx-css">
.art-body .bw.t2 th:first-child{width:42%}.art-body .bw.t2 tbody td{color:var(--ink)}.art-body .bw.t2 table{margin-top:0}
.art-body .bw ol.pl.no>li{grid-template-columns:64px minmax(0,1fr)}
@media(min-width:760px){.art-body .bw ol.pl.no>li{grid-template-columns:104px minmax(0,1fr)}}
.art-body .cb .cb-n b{white-space:nowrap}
</style>
'''

def build(k):
    c = P[k]; SL = c['slug']; URL = f'{U}/{SL}'; cur = c['cur']; a, b_, d = (f'{cur} {n}' for n in PRICE[cur]); T, D, H1 = c['title'], c['desc'], c['h1']
    assert len(T) <= 60 and 120 <= len(D) <= 155, (SL, len(T), len(D))
    def wab(cta, msg, label, cls='btn c-wa'): return f'<a class="{cls}" href="{WA(msg)}" target="_blank" rel="noopener" data-cta="{SL}-{cta}">{SVG if "c-" in cls else ""}{label}</a>'
    ASK = f"Hi PrepEve! I live in {c['place']} and want to know about online PTE coaching."
    form = re.search(r'<aside class="lead-box".*?</aside>', s, re.S).group().replace(f'data-src="{SRC}"', f'data-src="{SL}"').replace(f'data-cta="{SRC}-mid-wa"', f'data-cta="{SL}-mid-wa"')
    form = re.sub(r'(<p class="lb-alt">.*?<a href=")[^"]*', lambda m: m.group(1) + WA(ASK), form, flags=re.S); assert form.count(SL) == 2 and SRC not in form and 'data-kind="pte"' in form
    def trainer(n, role, txt, alt):
        lo = n.lower(); return f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{lo}-240.webp" type="image/webp"><img src="/assets/img/{lo}-240.jpg" alt="{alt}" width="84" height="84" loading="lazy"></picture><div><b>{n}</b><span>{role}</span><p>{txt}</p></div></div>\n'
    TR = trainer('Sanjita', 'Founder and PTE trainer', c['tr'][0], 'Sanjita, founder and PTE trainer at PrepEve') + trainer('Jennifer', 'PTE trainer · 14 years of experience', c['tr'][1], 'Jennifer, PTE trainer at PrepEve') + trainer('Ashna', 'PTE trainer, Reading and Speaking specialist · 10 years of experience', c['tr'][2], 'Ashna, PTE trainer at PrepEve')
    I = f"Hi PrepEve! I'm in {c['place']} and "
    CARDS = [('Complete', 'The full course with your own trainer', a, '<strong>22 sessions</strong>, live and one-to-one', ['Pick any class time', 'Timed mock tests, reviewed with you', '2 official scored practice tests', 'Speaking recordings reviewed', 'WhatsApp help after class', '<b>Self-Paced course included</b>'], 'join-complete', I + f'I want to join the PTE Complete plan (22 sessions) at {a}. Please share the class times.', 'Join on WhatsApp', 'btn c-wa'),
             ('Starter', 'Shorter, for your weakest tasks', b_, '<strong>10 sessions</strong>, live and one-to-one', ['Pick any class time', 'Speaking recordings reviewed', 'WhatsApp help after class', '<b>Self-Paced course included</b>'], 'join-starter', I + f'I want to join the PTE Starter plan (10 sessions) at {b_}. Please share the class times.', 'Join on WhatsApp', 'btn c-wa'),
             ('Self-Paced', 'Recorded, learn on your own', d, '<strong>One-time payment</strong>', ['Recorded lessons on every task type', 'Strategies for all four skills', 'WhatsApp for questions', 'Included in both live plans'], 'join-selfpaced', I + f'I want the PTE Self-Paced course at {d}.', 'Start Self-Paced', 'btn c-sp')]
    cards = ''.join(f'<article><h3>{x}</h3><p>{y}</p><div class="cb-n"><b>{z}</b><span>{w}</span></div><ul>{"".join(f"<li>{i}</li>" for i in li)}</ul>{wab(cta, msg, lab, cls)}</article>\n' for x, y, z, w, li, cta, msg, lab, cls in CARDS)
    secs = ''
    for sid, h2, intro, kind, rows, foot in c['secs']:
        if kind == 'pl': inner = '<ol class="pl no">\n' + ''.join(f'<li><span class="lv">{x}</span><div><h3>{y}</h3><p>{z}</p></div></li>\n' for x, y, z in rows) + '</ol>\n'
        elif kind == 'tb': inner = f'<table><caption class="sr-only">{h2}</caption><thead class="sr-only"><tr><th scope="col">Item</th><th scope="col">Details</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{x}</th><td>{y}</td></tr>' for x, y in rows) + '</tbody></table>\n'
        elif kind == 'cmp': inner = '<table><caption class="sr-only">A PTE course at a local school compared with PrepEve online classes</caption><thead><tr><th scope="col"></th><th scope="col">Local school</th><th scope="col" class="b-y">PrepEve online</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{x}</th><td>{y}</td><td class="b-y">{z}</td></tr>' for x, y, z in rows) + '</tbody></table>\n'
        else: inner = '<ol>\n' + ''.join(f'<li><h3>{x}</h3><p>{y}</p><p class="b-us">{z}</p></li>\n' for x, y, z in rows) + f'</ol>\n<div class="b-go">{wab("best-wa", ASK, "Ask a trainer on WhatsApp")}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-best-book">Book my free class</a></div>\n'
        secs += f'<section class="bw{" t2" if kind == "tb" else ""}" aria-labelledby="{sid}">\n<h2 id="{sid}">{h2}</h2>\n{intro}\n{inner}{foot}\n</section>\n\n'
    faq = ''.join(f'<details><summary>{q}</summary><div>{x}</div></details>' for q, x in c['faq'])
    for u, _ in c['rel']: assert u[1:] in [x['slug'] for x in P.values()] or os.path.exists(os.path.join(R, u[1:], 'index.html')), u
    body = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">
<div class="clean-top">
<div class="ct-l">
<p class="crumbs"><a href="/">Home</a> › <a href="/pte">PTE</a> › <a href="/pte-coaching">PTE coaching</a> › {c['crumb']}</p>
<div class="tp-h">
<h1>{H1}</h1>
<p class="city-banner" style="{c['pos']}"><img src="/assets/img/{c['img']}" alt="{c['alt']}"{c['obj']} {c['size']} fetchpriority="high" decoding="async"></p>
</div>
<p class="city-ans">{c['ans']}</p>
<div class="tp-c">{wab('top-wa', ASK, 'WhatsApp a trainer now')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="answer">{c['lead']}</p>
</div>
{form}
</div>

<section class="trs" aria-labelledby="trs-h">
<h2 id="trs-h">Who will teach you PTE?</h2>
<div class="trs-list">
{TR}</div>
</section>

<section class="co" aria-labelledby="courses">
<h2 id="courses">PTE courses and prices in {c['place']}</h2>
<div class="cb">
{cards}</div>
<p class="cb-q">Not sure? {wab('course-wa', I + 'I need help choosing a PTE plan. My target score and test date are: ', 'Ask us which plan fits you', '').replace('class="" ', '')}.</p>
</section>

{secs}<section class="au-m" aria-labelledby="mock">
<div><h2 id="mock">{c['mock'][0]}</h2>
<p>{c['mock'][1]}</p>
<ul><li>3 free PTE Academic mock tests</li><li>An estimated score out of 90 in each skill</li><li>Answers explained for Reading and Listening</li></ul>
<a class="btn btn-primary" href="/pte-mock-test" data-cta="{SL}-mock">Take a free PTE mock test</a>
<p class="au-n">Made by PrepEve and shorter than the real exam. It gives an estimate, not a Pearson score.</p></div>
<figure><img src="/assets/img/mock/pte-mock-test.webp" alt="PrepEve PTE mock test on a phone: a Describe Image task with a line graph" width="750" height="1180" loading="lazy" decoding="async"></figure>
</section>

<section class="qu" aria-label="Google review"><blockquote>“They truly make it quite easy to understand the gist that you need to know to achieve your desired scores.”</blockquote><p>Shvi Pruthi · <a href="/#google-reviews">Google reviews</a></p>
<p class="au-q">PrepEve is rated 4.7★ from 300+ Google reviews. Many reviewers took IELTS with the same trainers.</p></section>

<section class="fq" aria-labelledby="faq">
<h2 id="faq">Frequently asked questions</h2>
<div class="faq">{faq}</div>
</section>

<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">{c['end'][0]}</h2>
<p>{c['end'][1]}</p>
<div class="btn-row"><a href="#enquiry" class="btn btn-primary" data-cta="{SL}-end-form">Book my free class</a>{wab('end-whatsapp', ASK, 'Ask us on WhatsApp', 'btn btn-ghost')}</div>
</section>
<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">Related pages</h2><div class="grid g3">{"".join(f'<a href="{u}" class="card card-hover"><h3>{t}</h3></a>' for u, t in c['rel'])}</div></section>
<p class="meta-line">Last updated: {DAY} · Written by the <a href="/about">PrepEve team</a></p>
</article>
</div>
</main>'''
    for bad in ('₹', 'INR', '—', 'batch', 'practice-room', 'number one', 'guarantee', 'watch every class'): assert bad.lower() not in body.lower(), bad
    # page data for search engines
    base = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S).group(1)); org = [x for x in base['@graph'] if x.get('@id') == U + '/#org' and x.get('name')][0]
    IMG = U + '/assets/img/pte-coaching-prepeve.jpg'; offer = lambda n, x: {"@type": "Offer", "name": n, "price": x.split()[1], "priceCurrency": cur, "url": URL + "#courses"}
    ld = {"@context": "https://schema.org", "@graph": [
      {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": T, "headline": H1, "description": D, "datePublished": ISO, "dateModified": ISO, "author": {"@id": org["@id"]}, "publisher": {"@id": org["@id"]}, "image": IMG, "inLanguage": "en"},
      {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": U + u} for i, (n, u) in enumerate([("Home", "/"), ("PTE", "/pte"), ("PTE coaching", "/pte-coaching"), (c['nav'], "/" + SL)], 1)]},
      {"@type": "Service", "name": f"Online {c['nav']}", "serviceType": "Online PTE coaching", "description": strip(c['lead']), "url": URL, "provider": {"@id": org["@id"]}, "areaServed": [{"@type": "Country", "name": c['country']}] + [{"@type": "City", "name": x} for x in c['cities']],
       "offers": [offer("PTE Complete: 22 one-to-one sessions", a), offer("PTE Starter: 10 one-to-one sessions", b_), offer("PTE Self-Paced recorded course", d)]},
      {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(x)}} for q, x in c['faq']]}, org]}
    # page shell
    o = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(T)}</title>', s, count=1)
    for key, v in (('description', D), ('title', T), ('image', IMG)):
        for kk in ([f'property="og:{key}"', f'name="twitter:{key}"'] + (['name="description"'] if key == 'description' else [])): o, n = re.subn(rf'<meta {kk} content="[^"]*"', lambda m: f'<meta {kk} content="{e(v)}"', o); assert n == 1, kk
    o, n = re.subn(r'(<link rel="canonical" href="|<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + URL, o); assert n == 2, n
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>\s*', o, re.S)
    for i, x in enumerate(lds): o = o.replace(x, '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n</script>\n' if i == 0 else '')
    o, n = re.subn(r'<main id="main".*?</main>', lambda m: body, o, count=1, flags=re.S); assert n == 1
    o = o.replace('</head>', CSS + '</head>', 1)
    o, n = re.subn(r'(<div class="mcta mcta-wa".*?<a href=")[^"]*(".*?data-cta=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + WA(f"Hi PrepEve! I'm in {c['place']} and looking for online PTE coaching. Please share the details.") + m.group(2) + SL + '-sticky-wa' + m.group(3) + f'WhatsApp for PTE coaching<small>{c["sticky"]}</small>' + m.group(4), o, count=1, flags=re.S); assert n == 1
    o = o.replace('%28from%3A%20PTE%20Coaching%20UK%20page%29', urllib.parse.quote(f'(from: PTE Coaching {c["crumb"]} page)', safe=''))
    rest = re.sub(r'<footer.*?</footer>|<header.*?</header>|<nav class="mnav".*?</nav>|<main.*?</main>', '', o, flags=re.S); assert SRC not in rest and 'UK page' not in rest and 'UK time' not in rest, [rest[m.start()-80:m.start()+60] for m in re.finditer('coaching-uk|UK page|UK time', rest)]
    ids = re.findall(r'\bid="([^"]+)"', o); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
    ctas = re.findall(r'data-cta="([^"]+)"', body); assert all(x.startswith(SL) for x in ctas) and len(ctas) == len(set(ctas)), ctas
    new = {x['slug'] for x in P.values()}
    for u in set(re.findall(r'href="(/[a-z0-9/-]*)["#?]', body)): assert u == '/' or u[1:] in new or os.path.exists(os.path.join(R, u[1:], 'index.html')), u
    for u in set(re.findall(r'(?:src|srcset)="(/assets/[^" ]+)', body)): assert os.path.exists(os.path.join(R, u[1:])), u
    wr(f'{SL}/index.html', o)
    a_ = rd('sitemap.xml')
    if f'{URL}<' not in a_:
        a_, n = re.subn(r'([ \t]*<url><loc>https://www\.prepeve\.com/pte-coaching</loc>.*?</url>\n)', lambda m: m.group(1) + f'  <url><loc>{URL}</loc><lastmod>{ISO}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n', a_, count=1); assert n == 1; wr('sitemap.xml', a_)
    a_ = rd('llms.txt')
    if f'({URL})' not in a_:
        a_, n = re.subn(r'(- \[PTE Coaching Online[^\n]*\n)', lambda m: m.group(1) + f'- [{c["llms"]}]({URL}): {c["llmd"]}\n', a_, count=1); assert n == 1; wr('llms.txt', a_)
    print('built', SL, '| title', len(T), '| description', len(D), '| questions', len(c['faq']), '| words', len(strip(re.sub(r'<svg.*?</svg>', '', body, flags=re.S)).split()))

for k in P: build(k)
# links from the other PTE coaching pages: two new cards at the end of "Related pages", nothing else changes
for f, ps in (('pte-coaching', True), ('pte-coaching-uk', False), ('pte-coaching-australia', False)):
    t = rd(f'{f}/index.html')
    for k, h, p in (('uae', 'PTE coaching in the UAE', 'Classes in Gulf time, prices in AED.'), ('nz', 'PTE coaching in New Zealand', 'Scores, test centres and classes.')):
        u = '/' + P[k]['slug']
        if f'href="{u}" class="card' in t: continue
        t, n = re.subn(r'(<section class="related".*?)(</div></section>)', lambda m: m.group(1) + f'<a href="{u}" class="card card-hover"><h3>{h}</h3>{f"<p>{p}</p>" if ps else ""}</a>' + m.group(2), t, count=1, flags=re.S); assert n == 1, f
    wr(f'{f}/index.html', t)

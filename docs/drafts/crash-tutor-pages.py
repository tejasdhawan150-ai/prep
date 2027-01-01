#!/usr/bin/env python3
"""HELD, not live: two new pages, /ielts-crash-course and /online-ielts-tutor (owner asked for previews, 1 January 2027).
Same design, course boxes, prices, form and footer as the live IELTS pages. PrepEve facts: only what the live pages already say.
Also adds links from six pages, sitemap and llms.txt. Usage: python3 -I crash-tutor-pages.py <site>   (safe to run twice)"""
import html, json, os, re, shutil, sys, urllib.parse
R = sys.argv[1].rstrip('/'); HERE = os.path.dirname(os.path.abspath(__file__)); DAY, ISO = '1 January 2027', '2027-01-01'; U = 'https://www.prepeve.com'
rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
def wr(p, t): os.makedirs(os.path.dirname(os.path.join(R, p)) or '.', exist_ok=True); open(os.path.join(R, p), 'w', encoding='utf-8').write(t)
SRC = 'ielts-coaching-bangalore'; s = rd(f'{SRC}/index.html')
WA = lambda t: 'https://wa.me/919877714284?text=' + urllib.parse.quote(t, safe='')
SVG = re.search(r'(<svg viewBox="0 0 24 24" width="20".*?</svg>)', s, re.S).group(1)
strip = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x))
e = lambda x: html.escape(x, quote=True).replace('&#x27;', "'")
CO = re.search(r'<section class="co" aria-labelledby="courses">.*?</section>', s, re.S).group()
SP = {k: re.search(rf'<span class="px"[^>]*>₹{k}</span>', CO).group() for k in ('19,999', '9,999', '4,999')}   # live prices, with the switch for visitors abroad
L, B, S = SP['19,999'], SP['9,999'], SP['4,999']

P = {
'crash': dict(
  slug='ielts-crash-course', crumb='IELTS crash course', img='ielts-crash-course-prepeve.jpg', alt='An IELTS exam date circled on a calendar beside an alarm clock and a study plan', pos='--pos:100%;--h:128%', form='ielts-exam-dates',
  title='IELTS Crash Course Online: 10 Hours, 1-on-1 | PrepEve', h1='IELTS crash course online, one-to-one',
  desc='Online IELTS crash course for a test that is close: 10 hours of live 1-on-1 classes on your 1 or 2 weakest modules, with marked mocks. First class free.',
  ans='Test date close? Spend 10 hours one-to-one with a trainer, on the 1 or 2 modules that hold your score back. <b>Your first class is free.</b>',
  tr2='<b>Any class time</b>, evenings and weekends too',
  lead=f'PrepEve’s IELTS crash course is called <b>Exam Booster</b>. You get 10 hours of live one-to-one classes for {B}, with 15+ marked practice mocks and a Speaking mock with feedback. It works for Academic and General Training, from any city.',
  formhead=('Test coming up? See what to fix first', 'Book a free IELTS assessment class. A trainer checks your level and tells you what to work on before test day.'),
  trh='Who teaches the crash course?', trsub='',
  tr=('Looks at the band you need and your test date, then sets the order of your classes.', 'Marks your mock tests and explains each mistake, so you do not repeat it on test day.', 'Works on Reading speed and on speaking clearly when you are nervous.'),
  coh='What you get, and what it costs', booster_first=True,
  ask="Hi PrepEve! My IELTS test is close and I want to know about the crash course (Exam Booster).",
  secs=[
   ('fit', 'Is an IELTS crash course enough for you?', '<p class="b-in">It depends on what is missing. Ten hours can help with timing, test format and one or two weak modules. It cannot replace months of English practice.</p>', 'tb', [
     ('One or two modules are low, the rest are fine', '<b>Crash course.</b> All 10 hours go to those modules'),
     ('You studied alone and nobody checked your Writing or Speaking', '<b>Crash course.</b> Your mocks are marked and you get a Speaking mock with feedback'),
     ('You need a full band more, or all four modules are low', '<b>Live Coaching</b>, 22 hours. One full band usually takes 2 to 4 months of study'),
     ('You only want lessons to watch', '<b>Self-Paced</b>, 30 recorded lectures')],
     '<p class="b-f">Not sure which row is you? That is what the free class is for. See also <a href="/how-long-to-prepare-for-ielts">how long IELTS preparation takes</a>.</p>'),
   ('plan', 'What does a 15-day IELTS crash course look like?', '<p class="b-in">This is a sample. Your trainer plans your own 10 hours after the free class.</p>', 'pl', [
     ('<small>Day</small>1–2', 'Find what costs you marks', '<b>First, on your own:</b> one full mock test, with a timer.<br><b>2 hours in class:</b> go through it with your trainer and choose the modules to work on.'),
     ('<small>Day</small>3–6', 'Work on your weakest module', '<b>3 hours in class:</b> one question type at a time.<br><b>On your own:</b> one timed section a day.'),
     ('<small>Day</small>7–10', 'Work on the second one', '<b>3 hours in class:</b> your second module, or more of the first.<br><b>On your own:</b> two more mocks, sent to your trainer for marking.'),
     ('<small>Day</small>11–13', 'Practise Speaking like the real test', '<b>1 hour in class:</b> a Speaking mock with feedback.<br><b>On your own:</b> record a 2-minute answer every day and listen to it.'),
     ('<small>Day</small>14–15', 'Get ready for the test', '<b>1 hour in class:</b> your last mistakes and your timing for each section.<br><b>On your own:</b> light revision, then a good night’s sleep.')],
     '<p class="b-f"><b>Only 10 days left?</b> That is one hour of class a day. <b>More time?</b> Spread the same 10 hours over more days.</p>'),
   ('first', 'Which IELTS module should you fix first?', '<p class="b-in">Look at where you lose marks, not at what you like to study. These four checks help.</p>', 'six', [
     ('Writing: is your Task 2 complete?', 'Task 2 counts twice as much as Task 1. An essay that misses part of the question loses marks even with good English.', 'Your trainer marks the essays in your mocks and shows you which sentences to change.'),
     ('Speaking: can you talk for two minutes?', 'In Part 2 you get one minute to prepare and then speak alone for up to two minutes.', 'You practise it live with a trainer, then hear what to improve.'),
     ('Reading: do you reach question 40?', 'You have 60 minutes for 40 questions and no extra time at the end.', 'We find the question types that slow you down and practise those with a timer.'),
     ('Listening: did you hear it but write it wrong?', 'The recording plays once. A spelling mistake or a missing “s” makes a correct answer wrong.', 'We go through your wrong answers and find the habit behind them.')], ''),
   ('best', 'How do you choose the best online IELTS crash course?', '<p class="b-in">You have no time to change course halfway. Ask these five things first.</p>', 'six', [
     ('How many live hours are there?', 'Some crash courses are mostly videos. Ask for the number of live hours.', '10 hours, all live and one-to-one.'),
     ('Is it about your weak modules?', 'A fixed syllabus spends your last days on things you already know.', 'You study only the 1 or 2 modules that need work.'),
     ('Who marks your mock tests?', 'A score alone does not tell you what to change.', '15+ practice mocks are included, and they are marked.'),
     ('Can you pick the class time?', 'If you work or study, a fixed time can mean missed classes.', 'You choose each class time: morning, evening, late night or weekend.'),
     ('Does it promise a band?', 'Nobody can promise a score in two weeks.', 'We don’t. The free class shows you where you stand before you pay.')], 'cta')],
  sch='IELTS scorecards from our students', scp='Scores shared by PrepEve students. Where you finish depends on where you start, so we never promise a band.',
  qu=('“After just one month of classes, I achieved the high band score I was aiming for.”', 'Abhishek Pandey'),
  faq=[
   ('Which is the best online IELTS crash course?', f'Choose one that works on your weak modules, gives you live hours and marks your mock tests. PrepEve’s Exam Booster does all three: 10 hours of live one-to-one classes on your 1 or 2 weakest modules, 15+ marked practice mocks and a Speaking mock with feedback. It costs {B}, and the first class is free. PrepEve is rated 4.7 on Google from 300+ reviews.'),
   ('How much does an IELTS crash course cost?', f'At PrepEve it is {B} for 10 hours of live one-to-one classes. The price includes our IELTS course recordings and our Effective Communication and Grammar course, both for 6 months. The IELTS exam fee is separate, and you pay it when you book the test (₹20,900 in India).'),
   ('Can I prepare for IELTS in 15 days?', 'Yes, if you already use English comfortably and need the test format, better timing or one stronger module. Most people need 3 to 8 weeks to reach 6.5 to 7, and a full band more usually takes 2 to 4 months. In the free class, a trainer tells you if 15 days is enough for your target.'),
   ('Can I finish the crash course in 10 days?', 'Yes. It is 10 hours in total, so one hour a day takes 10 days. You can also spread the hours out until your test.'),
   ('Is the crash course for IELTS Academic or General Training?', 'Both. Listening and Speaking are the same in the two tests. The Reading texts and Writing Task 1 are different, so tell us which test you booked.'),
   ('Is there an IELTS crash course near me?', 'You do not need one nearby. Classes are live on video, so you can join from any city or country on a phone or laptop.'),
   ('What is the difference between the crash course and Live Coaching?', f'The crash course is 10 hours on your 1 or 2 weakest modules, just before the exam. Live Coaching is 22 hours on the whole syllabus, with unlimited essays marked, over any number of weeks up to 2 months. It costs {L}. See <a href="/online-ielts-coaching-india">online IELTS coaching</a>.'),
   ('Should I move my IELTS date if I am not ready?', 'Take a full mock test first. If you are far below your target, moving the date can cost less than taking the test twice. In India, IDP lists ₹4,750 to move an IELTS on computer test, and a new test costs ₹20,900. There is a deadline for changes, so check IDP’s terms first. See <a href="/how-to-book-ielts-exam">IELTS exam fee and booking</a>.')],
  end=('How many days do you have left?', 'Tell us your test date and the band you need. A trainer checks your level in a free class and shows you what to fix first.'),
  rel=[('/online-ielts-coaching-india', 'Online IELTS coaching'), ('/online-ielts-tutor', 'Online IELTS tutor'), ('/ielts-mock-test', 'Free IELTS mock test'), ('/how-long-to-prepare-for-ielts', 'How long to prepare for IELTS'), ('/ielts-exam-dates', 'IELTS exam dates 2027'), ('/ielts-coaching-fees-india', 'IELTS coaching fees')],
  sticky=('WhatsApp for the crash course', '10 hours, live 1-on-1'), service='IELTS crash course', priority='0.8',
  llms='IELTS Crash Course Online: 10 Hours, 1-on-1 (Exam Booster)', llmd='10 hours of live one-to-one classes on your 1 or 2 weakest IELTS modules, ₹9,999, 15+ marked practice mocks, Speaking mock with feedback, any class time, Academic or General Training, a sample 15-day plan, first class free'),
'tutor': dict(
  slug='online-ielts-tutor', crumb='Online IELTS tutor', img='online-ielts-tutor-prepeve.jpg', alt='An essay marked in red pen beside headphones, notes and a cup of tea', pos='--pos:100%;--h:128%', form='online-ielts-coaching-india',
  title='Online IELTS Tutor: Private 1-on-1 Classes | PrepEve', h1='Online IELTS tutor for private <span class="n1">1-on-1</span> classes',
  desc='Learn with a private online IELTS tutor: one student and one trainer in every class, essays marked, class times you choose, clear fees. First class free.',
  ans='Want an IELTS tutor who works only with you? At PrepEve, every live class is one student and one trainer, at a time you choose. <b>Your first class is free.</b>',
  tr2='<b>Academic</b> and <b>General Training</b>',
  lead=f'PrepEve gives private IELTS tuition online. Take 22 hours on all four modules for {L}, or 10 hours on your 1 or 2 weakest modules for {B}. Your tutor marks your writing, practises Speaking with you and answers your questions on WhatsApp.',
  formhead=None,
  trh='Meet your IELTS tutors', trsub='',
  tr=('Plans your classes around the band your visa or PR needs. <b>Best for you</b> if you are taking IELTS for Canada PR.', 'Marks essays, runs Speaking mocks and clears your doubts. <b>Best for you</b> if you want every mistake explained.', 'Teaches exam strategies and builds your fluency. <b>Best for you</b> if Reading or Speaking is your low score.'),
  trfoot='Would you like a certain tutor? Tell us when you book your free class. Read more about <a href="/our-trainers">our trainers</a>.',
  coh='IELTS tutor fees and plans', booster_first=False,
  ask="Hi PrepEve! I'm looking for a private online IELTS tutor. Please share the details.",
  secs=[
   ('class', 'What happens in a private IELTS class?', '<p class="b-in">There is no fixed script. Each class starts from your own work.</p>', 'pl3', [
     ('1', 'Before the class', 'You send an essay, or tell your tutor what went wrong in practice. The class is planned around that.'),
     ('2', 'In the class', 'You do most of the talking and writing. Your tutor stops at the mistake, explains it and asks you to try again.'),
     ('3', 'After the class', 'You practise the same point on your own. If you get stuck, you ask on WhatsApp.')], ''),
   ('fix', 'What does a tutor fix in a Speaking answer?', '<p class="b-in">Here is one Part 1 question: “Do you like your job?”</p>', 'raw',
     '<div class="ex"><div class="bad"><b>First try</b>Yes, I like my job. It is good job. I am working there since three years. My colleagues are also good.</div><div class="good"><b>After feedback</b>Yes, I do. I’ve been working there for three years, and what I like most is my team, because we solve problems together.</div></div>\n'
     '<ul><li><strong>Grammar:</strong> “since three years” becomes “for three years”, with “I’ve been working”.</li><li><strong>Vocabulary:</strong> “good” twice tells the examiner very little. Say what you like and why.</li><li><strong>Fluency:</strong> four short sentences become one clear idea, joined with “and” and “because”.</li></ul>',
     '<p class="b-f">An example we wrote to show the method. It is not a student’s answer. For essays, see <a href="/online-ielts-coaching-india#feedback">how a trainer corrects Writing</a>.</p>'),
   ('need', 'Which IELTS skills need a tutor most?', '<p class="b-in">You may not need help with all four. Pay for the skills you cannot fix alone.</p>', 'tb', [
     ('Writing', '<b>Yes.</b> It is very hard to see your own mistakes. See <a href="/ielts-writing-coaching">IELTS Writing coaching</a>'),
     ('Speaking', '<b>Yes.</b> You need a person who listens and corrects you. See <a href="/ielts-speaking-coaching">IELTS Speaking coaching</a>'),
     ('Reading', '<b>Sometimes.</b> Ask for help if you run out of time or miss the same question type again and again'),
     ('Listening', '<b>Often not.</b> Practise alone first. Ask for help if your score stops moving')],
     '<p class="b-f">Only one or two skills are low and your test is close? See the <a href="/ielts-crash-course">10-hour IELTS crash course</a>.</p>'),
   ('compare', 'Home tutor, listing site or PrepEve: which suits you?', '', 'cmp', [
     ('Who you can choose', 'Tutors who live near you', 'Many tutors. You check each one yourself', 'Three named trainers'),
     ('Study plan', 'Depends on the tutor', 'Depends on the tutor', 'A custom plan, course recordings and 15+ mocks'),
     ('Class time', 'Depends on travel', 'Depends on the tutor’s calendar', 'You choose, late night and weekends too'),
     ('Price', 'By the hour or month', 'By the hour', f'Fixed: {B} for 10 hours, {L} for 22 hours')],
     '<p class="b-f">A home tutor suits you if you like to study with someone in the same room. A listing site suits you if you only want an hour or two.</p>'),
   ('best', 'How do you choose a good online IELTS tutor?', '<p class="b-in">Ask any tutor these six questions before you pay, and ask us too.</p>', 'six', [
     ('Do you teach IELTS or general English?', 'IELTS has its own question types and marking rules. Good English alone is not enough to teach it.', 'We teach IELTS Academic and General Training.'),
     ('Will you mark my writing?', 'A band number alone does not help. You need to see which sentence lost the marks.', 'Yes. Live Coaching has no limit on essays.'),
     ('Will you correct me when I speak?', 'A friendly chat in English feels nice, but it leaves your mistakes where they are.', 'Yes, in one-to-one Speaking practice with feedback.'),
     ('What if I get stuck between classes?', 'A doubt that waits a week is easy to forget.', 'You ask on WhatsApp. It is part of every plan.'),
     ('What is the full price?', 'An hourly rate looks small until you add up the hours, books and mock tests.', 'One fixed price per plan, with recordings and mocks included.'),
     ('Can I try a class first?', 'One class is enough to know if a tutor suits you.', 'Yes. Your first class is free.')], 'cta'),
   ('near', 'Looking for an IELTS tutor near you?', '<p class="b-in">Our tutors teach on video, so you can learn from home in any city. See how classes work where you live:</p>', 'raw',
     '<p class="nr">' + ''.join(f'<a href="/ielts-coaching-{u}">{n}</a>' for u, n in (('mumbai', 'Mumbai'), ('delhi', 'Delhi'), ('bangalore', 'Bangalore'), ('kolkata', 'Kolkata'), ('chennai', 'Chennai'), ('hyderabad', 'Hyderabad'), ('pune', 'Pune'), ('ahmedabad', 'Ahmedabad'), ('canada', 'Canada'), ('for-uk', 'UK'), ('uae', 'UAE'))) + '</p>', '')],
  sch='IELTS results from our students', scp='Scores shared by PrepEve students. Everyone starts from a different level, so we never promise a band.',
  qu=('“The teachers were amazing… Highly recommend them to anyone who\'s serious about their IELTS journey.”', 'Anooj Motghare, Band 8.5'),
  faq=[
   ('Where can I find a good online IELTS tutor?', 'You can look on a tutor listing site, ask a local institute or join an online IELTS school. Check that the tutor teaches IELTS, marks essays, corrects your speaking and offers a trial class. At PrepEve, Sanjita, Jennifer and Ashna teach one-to-one online, and your first class is free. PrepEve is rated 4.7 on Google from 300+ reviews.'),
   ('How much does a private IELTS tutor cost?', f'PrepEve charges {B} for 10 hours and {L} for 22 hours of one-to-one classes. Both include 15+ practice mock tests and course recordings for 6 months. Tutors on listing sites set their own hourly price, so multiply it by the hours you need before you compare.'),
   ('Can I take tuition only for IELTS Writing or Speaking?', 'Yes. The 10-hour Exam Booster works on your 1 or 2 weakest modules. That can be only Writing, only Speaking or both.'),
   ('Is an online IELTS tutor as good as a home tutor?', 'For most people it can be. You talk face to face on video, and your essays are corrected on screen. In India the IELTS test is now on computer too. A home tutor is better if your internet is weak or you cannot focus on a screen.'),
   ('How many hours do I need with an IELTS tutor?', 'Ten hours can be enough for one or two weak modules. For all four modules, plan for 22 hours, over any number of weeks up to 2 months. A tutor checks your level in the free class before you decide.'),
   ('Can I choose my class time?', 'Yes. You pick the day and the time: early morning, evening, late night or weekend. Every class is one-to-one, so the time is set around you.'),
   ('Can I learn with a PrepEve tutor from outside India?', 'Yes. You can join from Canada, the UAE, the UK, Australia or any other country, and choose a class time that suits you there.'),
   ('Do your tutors also teach PTE, CELPIP or French?', 'Yes. We teach PTE, CELPIP and French one-to-one too. See <a href="/pte-coaching">PTE coaching</a>, <a href="/celpip">CELPIP coaching</a> and <a href="/french-tutor-tef-tcf-canada">French tutors</a>.')],
  end=('Meet your tutor in a free class', 'Tell us your target band and test date. You get a level check and a clear first step, even if you never join.'),
  rel=[('/online-ielts-coaching-india', 'Online IELTS coaching'), ('/ielts-crash-course', 'IELTS crash course'), ('/our-trainers', 'Our trainers'), ('/ielts-writing-coaching', 'IELTS Writing coaching'), ('/ielts-speaking-coaching', 'IELTS Speaking coaching'), ('/ielts-coaching-fees-india', 'IELTS coaching fees')],
  sticky=('WhatsApp an IELTS tutor', 'Live 1-on-1 online classes'), service='Online IELTS tutor', priority='0.8',
  llms='Online IELTS Tutor: Private 1-on-1 IELTS Classes', llmd='private one-to-one IELTS tuition online with Sanjita, Jennifer or Ashna, Academic or General Training, 22 hours ₹19,999 or 10 hours ₹9,999, essays marked, class times you choose, first class free'),
}

UKCSS = re.search(r'<style id="uk-css">(.*?)</style>', rd('ielts-coaching-for-uk/index.html'), re.S).group(1)   # the live list and table design from the UK page
CSS = f'''<style id="ct-css">{UKCSS}
.art-body .bw.t2 th:first-child{{width:42%}}.art-body .bw.t2 tbody td{{color:var(--ink)}}.art-body .bw.t2 table{{margin-top:0}}
.art-body .bw ol.pl.no>li{{grid-template-columns:72px minmax(0,1fr)}}.art-body .bw .pl p b{{color:var(--ink)}}.lv small{{display:block;font:600 .9rem/1.3 var(--f-body);letter-spacing:0;color:var(--muted)}}.pl.no .lv{{white-space:nowrap}}
.art-body .bw .px{{display:inline;margin:0;font:inherit;color:inherit}}.art-body .bw .ex{{margin:0 0 18px;border-radius:16px;font-size:1.03rem}}.bw .ex div{{padding:16px 20px;color:var(--ink)}}.bw .ex b{{text-transform:none;letter-spacing:0;font-size:.95rem}}
.art-body .bw>ul{{margin:0;padding-left:1.2em}}.art-body .trs-foot{{margin:20px 0 0}}.art-body .trs-card p b{{display:inline;font-size:inherit;color:var(--ink);font-weight:600}}
.art-body .nr{{margin:0;display:flex;flex-wrap:wrap;gap:10px}}.art-body .nr a{{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border:1px solid var(--line-2);border-radius:99px;color:var(--blue);text-decoration:none;font-weight:600}}
@media(max-width:759px){{.art-body .bw table.st,.st tbody,.st tr,.st td,.art-body .st tbody th{{display:block}}.art-body .bw .st thead{{display:none}}.art-body .bw .st tbody th{{padding:14px 16px 4px;font-family:var(--f-head);font-weight:700}}.art-body .bw .st td{{border:0;padding:4px 16px 8px;font-size:1rem}}.st td::before{{content:attr(data-l);display:block;font-size:.88rem;color:var(--muted)}}.art-body .bw .st td.b-y{{padding:10px 16px 12px}}.st td.b-y::before{{color:#0B5F31;font-weight:600}}}}
@media(min-width:760px){{.art-body .bw ol.pl.no>li{{grid-template-columns:110px minmax(0,1fr)}}}}
.art-body .bw ol.pl.no.n3>li{{grid-template-columns:36px minmax(0,1fr)}}.art-body .bw.t2.nar th:first-child{{width:28%}}h1 .n1{{white-space:nowrap}}@media(min-width:760px){{.art-body .bw.t2.nar th:first-child{{width:22%}}}}
</style>
'''

def courses(c, ask):   # the live course boxes and table; the crash course page shows Exam Booster first
    t = CO.replace(f'data-cta="{SRC}-', f'data-cta="{c["slug"]}-').replace(urllib.parse.quote("I'm in Bangalore and my ", safe=''), 'My%20').replace(urllib.parse.quote("I'm in Bangalore and ", safe=''), '').replace(urllib.parse.quote("I'm in Bangalore. ", safe=''), '')
    t, n = re.subn(r'<h2 id="courses">.*?</h2>', f'<h2 id="courses">{c["coh"]}</h2>', t); assert n == 1
    t = t.replace('Please%20share%20the%20fee%20and%20class%20times.', 'Please%20share%20the%20class%20times.')
    if c['booster_first']:
        a = re.findall(r'<article>.*?</article>', t, re.S); assert len(a) == 3 and '<h3>Exam Booster' in a[1]
        t = t.replace(a[0], '@@0').replace(a[1], a[0]).replace('@@0', a[1])
        tb = re.search(r'<table class="cw">.*?</table>', t, re.S).group(); new = tb
        for row in re.findall(r'<tr>.*?</tr>', tb, re.S):
            cells = re.findall(r'<t[dh][ >].*?</t[dh]>', row, re.S); assert len(cells) == 4, len(cells)
            new = new.replace(row, '<tr>' + ''.join(cells[i] for i in (0, 2, 1, 3)) + '</tr>')
        t = t.replace(tb, new)
    assert 'angalore' not in t, t[t.find('angalore')-80:][:160]
    return t

def build(k):
    c = P[k]; SL = c['slug']; URL = f'{U}/{SL}'; T, D, H1 = c['title'], c['desc'], c['h1']
    assert len(T) <= 60 and 120 <= len(D) <= 155, (SL, len(T), len(D))
    shutil.copy(os.path.join(HERE, 'crash-tutor', c['img']), os.path.join(R, 'assets/img', c['img']))
    def wab(cta, msg, label, cls='btn c-wa'): return f'<a class="{cls}" href="{WA(msg)}" target="_blank" rel="noopener" data-cta="{SL}-{cta}">{SVG if "c-" in cls else ""}{label}</a>'
    ASK = c['ask']
    form = re.search(r'<aside class="lead-box".*?</aside>', rd(f'{c["form"]}/index.html'), re.S).group()
    form = re.sub(r'data-src="[^"]*"', f'data-src="{SL}"', form, count=1); form = re.sub(r'data-cta="[^"]*-mid-wa"', f'data-cta="{SL}-mid-wa"', form, count=1)
    form = re.sub(r'(<p class="lb-alt">.*?<a href=")[^"]*', lambda m: m.group(1) + WA(ASK), form, flags=re.S)
    if c['formhead']:
        form, n = re.subn(r'(<div class="lb-head">.*?<h3>).*?(</h3><p class="lb-sub">).*?(</p>)', lambda m: m.group(1) + c['formhead'][0] + m.group(2) + c['formhead'][1] + m.group(3), form, count=1, flags=re.S); assert n == 1
    assert form.count(SL) == 2 and 'angalore' not in form and 'exam-dates' not in form and 'coaching-india' not in form, form[:600]
    def trainer(n, role, txt, alt):
        lo = n.lower(); return f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{lo}-240.webp" type="image/webp"><img src="/assets/img/{lo}-240.jpg" alt="{alt}" width="84" height="84" loading="lazy"></picture><div><b>{n}</b><span>{role}</span><p>{txt}</p></div></div>\n'
    TR = trainer('Sanjita', 'Founder and trainer · Regulated Canadian Immigration Consultant', c['tr'][0], 'Sanjita, founder and trainer at PrepEve') + trainer('Jennifer', 'IELTS trainer · 14 years of experience', c['tr'][1], 'Jennifer, IELTS trainer at PrepEve') + trainer('Ashna', 'IELTS trainer · Reading and Speaking specialist · 10 years of experience', c['tr'][2], 'Ashna, IELTS trainer at PrepEve')
    TF = f'<p class="trs-foot">{c["trfoot"]}</p>\n' if c.get('trfoot') else ''
    secs = ''
    for sid, h2, intro, kind, rows, foot in c['secs']:
        if kind in ('pl', 'pl3'): inner = f'<ol class="pl no{" n3" if kind == "pl3" else ""}">\n' + ''.join(f'<li><span class="lv">{x}</span><div><h3>{y}</h3><p>{z}</p></div></li>\n' for x, y, z in rows) + '</ol>\n'
        elif kind == 'tb': inner = f'<table><caption class="sr-only">{h2}</caption><thead class="sr-only"><tr><th scope="col">If this is you</th><th scope="col">What to choose</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{x}</th><td>{y}</td></tr>' for x, y in rows) + '</tbody></table>\n'
        elif kind == 'cmp':
            H = ('Home tutor', 'Tutor from a listing site', 'PrepEve tutor')
            inner = f'<table class="st"><caption class="sr-only">{h2}</caption><thead><tr><th scope="col"></th><th scope="col">{H[0]}</th><th scope="col">{H[1]}</th><th scope="col" class="b-y">{H[2]}</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{w}</th><td data-l="{H[0]}">{x}</td><td data-l="{H[1]}">{y}</td><td class="b-y" data-l="{H[2]}">{z}</td></tr>' for w, x, y, z in rows) + '</tbody></table>\n'
        elif kind == 'raw': inner = rows + '\n'
        else: inner = '<ol class="ck">\n' + ''.join(f'<li><h3>{x}</h3><p>{y}</p><p class="b-us">{z}</p></li>\n' for x, y, z in rows) + '</ol>\n'
        if foot == 'cta': foot = f'<div class="b-go">{wab("best-wa", ASK, "Ask a trainer on WhatsApp")}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-best-book">Book my free class</a></div>'
        secs += f'<section class="bw{" t2" if kind == "tb" else ""}{" nar" if sid == "need" else ""}" aria-labelledby="{sid}">\n<h2 id="{sid}">{h2}</h2>\n{intro}\n{inner}{foot}\n</section>\n\n'
    figs = [f for f in re.findall(r'<figure class="sc-item">.*?</figure>', s, re.S) if 'CELPIP' not in f]; assert len(figs) >= 9
    faq = ''.join(f'<details><summary>{q}</summary><div>{x}</div></details>' for q, x in c['faq'])
    body = f'''<main id="main" class="art">
<div class="wrap">
<article class="art-body">
<div class="clean-top">
<div class="ct-l">
<p class="crumbs"><a href="/">Home</a> › <a href="/ielts-preparation">IELTS Preparation</a> › {c['crumb']}</p>
<div class="tp-h">
<h1>{H1}</h1>
<p class="city-banner" style="{c['pos']}"><img src="/assets/img/{c['img']}" alt="{c['alt']}" width="1500" height="844" fetchpriority="high" decoding="async"></p>
</div>
<p class="city-ans">{c['ans']}</p>
<div class="tp-c">{wab('top-wa', ASK, 'WhatsApp a trainer now')}<a class="btn btn-primary" href="#enquiry" data-cta="{SL}-top-book">Book my free class</a></div>
<p class="uk-tr"><span><b>4.7★</b> on Google from 300+ reviews</span><span>{c['tr2']}</span></p>
<p class="answer">{c['lead']}</p>
</div>
{form}
</div>

<section class="trs" aria-labelledby="trs-h">
<h2 id="trs-h">{c['trh']}</h2>
<div class="trs-list">
{TR}</div>
{TF}</section>

{courses(c, ASK)}

{secs}<section class="scs" aria-labelledby="sc-h">
<h2 id="sc-h">{c['sch']}</h2>
<p>{c['scp']}</p>
<span class="rv-hint" aria-hidden="true">Swipe to see more →</span>
    <div class="sc-wall rv-wall sc-car">
      {(chr(10) + '      ').join(figs)}
    </div>
</section>

<section class="qu" aria-label="Google review"><blockquote>{c['qu'][0]}</blockquote><p>{c['qu'][1]} · <a href="/#google-reviews">Google reviews</a></p></section>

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
    for bad in ('INR', '—', 'batch', 'practice-room', 'number one', 'guarantee', 'watch every class', 'mentorship', 'angalore and'): assert bad.lower() not in strip(body).lower(), bad
    # page data for search engines
    org = [x for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', rd('ielts-coaching-for-uk/index.html'), re.S) for x in json.loads(m)['@graph'] if x.get('@id') == U + '/#org' and x.get('name')][0]
    IMG = f'{U}/assets/img/{c["img"]}'; offer = lambda n, x: {"@type": "Offer", "name": n, "category": "Paid", "price": x, "priceCurrency": "INR", "url": URL + "#courses"}
    of = [offer("Exam Booster: 10 hours of one-to-one classes", "9999")]
    if k == 'tutor': of = [offer("Live Coaching: 22 hours of one-to-one classes", "19999")] + of
    graph = [
      {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": T, "headline": strip(H1), "description": D, "datePublished": ISO, "dateModified": ISO, "author": {"@id": org["@id"]}, "publisher": {"@id": org["@id"]}, "image": IMG, "inLanguage": "en"},
      {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": U + u} for i, (n, u) in enumerate([("Home", "/"), ("IELTS Preparation", "/ielts-preparation"), (c['crumb'], "/" + SL)], 1)]},
      {"@type": "Service", "name": c['service'], "serviceType": "Online IELTS coaching", "description": strip(c['lead']), "url": URL, "provider": {"@id": org["@id"]}, "offers": of},
      {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(x)}} for q, x in c['faq']]}, org]
    if k == 'crash': graph.insert(2, {"@type": "Course", "name": "IELTS crash course (Exam Booster)", "description": "Live online IELTS crash course: 10 hours of one-to-one classes on your 1 or 2 weakest modules, 15+ marked practice mocks and a Speaking mock with feedback.", "provider": {"@id": org["@id"]}, "inLanguage": "en", "offers": of[0], "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "location": {"@type": "VirtualLocation", "url": URL}, "courseWorkload": "PT10H"}})
    ld = {"@context": "https://schema.org", "@graph": graph}
    # page shell
    o = re.sub(r'<title>.*?</title>', lambda m: f'<title>{e(T)}</title>', s, count=1)
    for key, v in (('description', D), ('title', T), ('image', IMG)):
        for kk in ([f'property="og:{key}"', f'name="twitter:{key}"'] + (['name="description"'] if key == 'description' else [])): o, n = re.subn(rf'<meta {kk} content="[^"]*"', lambda m: f'<meta {kk} content="{e(v)}"', o); assert n == 1, kk
    o, n = re.subn(r'(<link rel="canonical" href="|<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + URL, o); assert n == 2, n
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>\s*', o, re.S)
    for i, x in enumerate(lds): o = o.replace(x, '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n</script>\n' if i == 0 else '')
    o, n = re.subn(r'<main id="main".*?</main>', lambda m: body, o, count=1, flags=re.S); assert n == 1
    o = o.replace('</head>', CSS + '</head>', 1)
    o, n = re.subn(r'(<div class="mcta mcta-wa".*?<a href=")[^"]*(".*?data-cta=")[^"]*(">).*?(</a>)', lambda m: m.group(1) + WA(ASK) + m.group(2) + SL + '-sticky-wa' + m.group(3) + f'{c["sticky"][0]}<small>{c["sticky"][1]}</small>' + m.group(4), o, count=1, flags=re.S); assert n == 1
    o, n = re.subn(re.escape(urllib.parse.quote('(from: IELTS Coaching Bangalore page)', safe='')), urllib.parse.quote(f'(from: {c["crumb"]} page)', safe=''), o); assert n >= 1
    o, n = re.subn(r'(<a href="/ielts-coaching-bangalore") aria-current="page"', r'\1', o); assert n == 1, n   # the footer no longer marks Bangalore as this page
    rest = re.sub(r'<footer.*?</footer>|<main.*?</main>', '', o, flags=re.S); assert 'angalore' not in rest, rest[rest.find('angalore')-120:][:200]
    ids = re.findall(r'\bid="([^"]+)"', o); assert len(ids) == len(set(ids)), [x for x in ids if ids.count(x) > 1]
    ctas = re.findall(r'data-cta="([^"]+)"', body); assert all(x.startswith(SL) for x in ctas), ctas
    im = re.findall(r'<img[^>]*src="([^"]+)"', body); assert len(im) == len(set(im))
    new = {x['slug'] for x in P.values()}
    for u in set(re.findall(r'href="(/[a-z0-9/-]*)["#?]', body)): assert u == '/' or u[1:] in new or os.path.exists(os.path.join(R, u[1:], 'index.html')), u
    for u in set(re.findall(r'(?:src|srcset)="(/assets/[^" ]+)', body)): assert os.path.exists(os.path.join(R, u[1:])), u
    wr(f'{SL}/index.html', o)
    a_ = rd('sitemap.xml')
    if f'{URL}<' not in a_:
        a_, n = re.subn(r'([ \t]*<url><loc>https://www\.prepeve\.com/online-ielts-coaching-india</loc>.*?</url>\n)', lambda m: m.group(1) + f'  <url><loc>{URL}</loc><lastmod>{ISO}</lastmod><changefreq>monthly</changefreq><priority>{c["priority"]}</priority></url>\n', a_, count=1); assert n == 1; wr('sitemap.xml', a_)
    a_ = rd('llms.txt')
    if f'({URL})' not in a_:
        a_, n = re.subn(r'(- \[Online IELTS Coaching & Classes in India \(Live\)\][^\n]*\n)', lambda m: m.group(1) + f'- [{c["llms"]}]({URL}): {c["llmd"]}\n', a_, count=1); assert n == 1; wr('llms.txt', a_)
    print('built', SL, '| title', len(T), '| description', len(D), '| questions', len(c['faq']), '| words', len(strip(re.sub(r'<svg.*?</svg>', '', body, flags=re.S)).split()))

for k in P: build(k)
# links: new cards at the end of "Related pages" on pages that have that list, nothing else on them changes
CARD = {'crash': ('/ielts-crash-course', 'IELTS crash course', '10 hours, one-to-one, before your exam.'), 'tutor': ('/online-ielts-tutor', 'Online IELTS tutor', 'Private one-to-one classes.')}
for f, ks in (('online-ielts-coaching-india', ('crash', 'tutor')), ('ielts-coaching-fees-india', ('crash', 'tutor')), ('our-trainers', ('tutor',)), ('ielts-writing-coaching', ('tutor',)), ('ielts-speaking-coaching', ('tutor',))):
    t = rd(f'{f}/index.html'); sec = re.search(r'<section class="related".*?</section>', t, re.S).group(); ps = '<p>' in sec; add = ''
    for k in ks:
        u, h, p = CARD[k]
        if f'href="{u}" class="card' not in sec: add += f'<a href="{u}" class="card card-hover"><h3>{h}</h3>{f"<p>{p}</p>" if ps else ""}</a>'
    if add:
        i = sec.rfind('</a>') + 4; t = t.replace(sec, sec[:i] + add + sec[i:], 1); wr(f'{f}/index.html', t)

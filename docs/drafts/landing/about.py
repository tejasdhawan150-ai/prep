#!/usr/bin/env python3
"""Turns the live /about page into the new one:  python3 -I page.py <site>
Writes only <site>/about/index.html. Run again on its own output: prints "already done" and changes nothing.
The head, menu, lead form, price script and footer are taken from the live page; only the parts below are new."""
import html, importlib.util, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('shared', HERE.parent / 'shared.py')
K = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(K)

FILE = pathlib.Path(sys.argv[1]) / 'about' / 'index.html'
s = FILE.read_text(encoding='utf-8')
if 'id="ab-css"' in s:
    print('already done'); sys.exit(0)

NB = '\u00a0'
def one(pattern, text, what):
    m = re.findall(pattern, text, re.S)
    if len(m) != 1: sys.exit(f'STOP: expected one {what}, found {len(m)}. The live page has changed: check page.py.')
    return m[0]
def ext(url, text, cls=''): return f'<a {cls and f"class={chr(34)}{cls}{chr(34)} "}href="{url}" target="_blank" rel="noopener">{text}</a>'
def btn(cls, msg, cta, label): return f'<a class="btn {cls}" href="{K.WA(msg)}" target="_blank" rel="noopener" data-cta="{cta}">{K.SVG}{label}</a>'
NUMBER = lambda cta: f'<a href="{K.WA("I am checking PrepEve before I join. Can I ask a few questions?")}" target="_blank" rel="noopener" data-cta="{cta}">+91{NB}98777{NB}14284</a>'

PRICE = re.findall(r'<script>\(function\(\)\{var d=document\.documentElement,u=navigator.*?</script>', s, re.S)
if len(PRICE) != 2: sys.exit(f'STOP: expected 2 price scripts, found {len(PRICE)}')

# ---------- taken from the live page, word for word ----------
h1 = one(r'<h1>.*?</h1>', s, 'H1')
intro = one(r'<p class="lead">(.*?)</p>', s, 'intro paragraph')
form = one(r'<aside class="lead-box".*?</aside>', s, 'lead form')
form = re.sub(r'(<div class="lb-head">.*?)<h3>.*?</h3><p class="lb-sub">.*?</p>',
              lambda m: m.group(1) + '<h3>Meet a trainer in a free class</h3><p class="lb-sub">After you tap the button, WhatsApp opens with your message ready. Tap Send.</p>', form, count=1, flags=re.S)

# ---------- questions: one list for the page and for the data ----------
FAQ = [
 ('Is PrepEve a genuine institute?', f'Yes. PrepEve is an online coaching company based in India and Canada. Its founder, Sanjita, is a Regulated Canadian Immigration Consultant (licence R710792), which you can check on the {ext(K.REGISTER, "public register of the College of Immigration and Citizenship Consultants")}. PrepEve is rated {ext(K.REVIEWS, "4.7 on Google from 300+ reviews")}. Your first class is free, and you can get a full refund within 3 days of payment if you attended no more than one live class.'),
 ('What is PrepEve?', 'PrepEve is an online coaching company based in India and Canada. It coaches IELTS (Academic and General Training), PTE, TOEFL, GRE and French for Canada PR in live one-to-one sessions, and its founder, a licensed RCIC, helps with Canada PR applications.'),
 ('How much does PrepEve IELTS coaching cost?', f'The recorded Self-Paced course is {K.PX}, one time, for 30 days. For Live Coaching and Exam Booster, we send the current fee on WhatsApp, usually in 5 to 15 minutes. Live Coaching is a 30-day program. Exam Booster is 10 hours of one-to-one revision before the exam.'),
 ('Can I try PrepEve for free?', 'Yes. You can book a free assessment class, where a trainer finds where you are losing marks and gives you a study plan to keep.'),
 ("Who are PrepEve's trainers?", 'Sanjita (founder and trainer, a Regulated Canadian Immigration Consultant), Jennifer (trainer, 14 years of experience) and Ashna (IELTS, PTE and CELPIP trainer, 10 years of experience). Samuel (native speaker, 6 years of experience) and Ritika (C1-level French, 7 years of experience) teach French.'),
 ('What courses does PrepEve offer?', 'IELTS Academic and General Training (about 80% of PrepEve students), PTE, CELPIP, TOEFL and GRE, and French for Canada PR (TEF Canada and TCF Canada). For IELTS there are three courses: Live Coaching, Exam Booster and Self-Paced. The founder, a licensed RCIC, also helps with Canada PR applications.'),
 ('Are PrepEve classes one-to-one?', "Yes. PrepEve's live coaching is one-to-one, and class times are set around each student's schedule. Speaking mocks are always 1-on-1 with a trainer, and every essay is marked by a trainer."),
 ('Does PrepEve have a classroom centre?', 'PrepEve teaches live online, so you join from your phone or laptop anywhere in India or abroad. The team is based in India and Canada.'),
 ('Does PrepEve teach French for Canada PR?', 'Yes. PrepEve coaches French toward NCLC 7, which can add up to 50 CRS points in Express Entry, and has taught French to 6,000+ students.'),
 ('How do I contact PrepEve?', f'On WhatsApp at {NUMBER("about-faq-wa")}. We usually reply in 5 to 15 minutes.'),
]
plain = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x)).replace(NB, ' ')

raw = one(r'<script type="application/ld\+json">(.*?)</script>', s, 'data block')
data = json.loads(raw)
seen = {'faq': 0, 'mentor': 0}
for g in data['@graph']:
    if g['@type'] == 'FAQPage':
        old = {q['name'] for q in g['mainEntity']}
        lost = old - {q for q, _ in FAQ}
        if lost: sys.exit(f'STOP: the live page has questions that page.py does not know: {lost}')
        g['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in FAQ]
        seen['faq'] += 1
    if g['@type'] == 'Course' and 'Mentorship' in g['name']:
        g['name'] = 'IELTS Exam Booster'
        g['description'] = '10 hours of one-to-one revision before the exam: all 4 modules, weak areas first, 2 full mock tests marked and a speaking mock with feedback.'
        g['hasCourseInstance']['courseWorkload'] = 'PT10H'
        seen['mentor'] += 1
if seen != {'faq': 1, 'mentor': 1}: sys.exit(f'STOP: data block has changed: {seen}')

# ---------- 1 and 2: first screen, then "check it yourself" ----------
BOX = [
 ('4.7★ on Google', 'From 300+ reviews. Read them on Google, not on our page.', ext(K.REVIEWS, 'Read our Google reviews', 'gn-l')),
 ('A licensed founder', 'Sanjita is a Regulated Canadian Immigration Consultant, licence R710792.', ext(K.REGISTER, 'Check the public register', 'gn-l')),
 ('Named trainers', 'See the names and faces of all five trainers before you join.', '<a class="gn-l" href="#trainers">See who will teach you</a>'),
 ('A clear refund rule', 'First class free. Full refund within 3 days of payment if you attended no more than one live class.', '<a class="gn-l" href="/refund">Read the refund rule</a>'),
]
top = f'''<div class="clean-top">
<div class="ct-l">
<p class="crumbs"><a href="/">Home</a> › About PrepEve</p>
{h1}
<p class="city-ans">PrepEve is live online coaching for IELTS, PTE, CELPIP and French, from India and Canada. <b>One student and one trainer in every live class.</b></p>
{K.gpt('ChatGPT told you about PrepEve? Check us here, then ask us anything.')}<div class="tp-c">{btn('c-wa', 'I am checking PrepEve before I join. Can I ask a few questions?', 'about-top-wa', 'Ask us on WhatsApp')}<a class="btn c-ol" href="#enquiry" data-cta="about-top-book">Book my free class</a></div>
{K.proof([ext(K.REVIEWS, '<b>4.7★</b> on Google, 300+ reviews'), '<b>15,000+</b> IELTS students', ext(K.REGISTER, "Founder's licence <b>R710792</b>")])}</div>
<section class="gn" aria-labelledby="genuine">
<h2 id="genuine">Is PrepEve genuine? Check it yourself</h2>
<div class="gn-g">
''' + '\n'.join(f'<article><h3>{t}</h3><p>{p}</p>{l}</article>' for t, p, l in BOX) + f'''
</div>
</section>
<p class="answer">{intro}</p>
</div>
'''

# ---------- 3: tap to ask ----------
ask = '<section class="cv-row" aria-label="Ask us a question">\n' + K.chips('about', 'Still not sure? Ask us. Tap your question.', [
 ('Is the first class free?', 'Is the first class free? How do I book it?'),
 ('Who will teach me?', 'Who will be my IELTS trainer?'),
 ('What is the fee?', 'What is the fee for Live Coaching?'),
 ('I live outside India', 'What class times can I get? My country is: '),
]) + '</section>\n'

# ---------- 4: results ----------
results = '''<section class="rs" aria-labelledby="proof">
<h2 id="proof">Three students who trained with us</h2>
<ul class="rs-g">
<li><b>6.5 to 8.5</b><span><strong>Taranjeet</strong> for Canada PR, in 30 days</span></li>
<li><b>6.0 to 8.0</b><span><strong>Pratishtha</strong> now at UCL in the UK</span></li>
<li><b>6.5 to 7.5</b><span><strong>Deepanshu</strong> overall IELTS band</span></li>
</ul>
<p class="rs-n">These are overall IELTS bands. Every student starts from a different place, so we never promise a band. <a href="/#results">Watch their video stories</a> or <a href="/#scorecards">see the scorecards</a>.</p>
<figure class="ab-q"><blockquote>“It’s been almost two years since I took my IELTS classes with them, and they still support me whenever I reach out.”</blockquote><figcaption>Anooj Motghare, Band 8.5 · <a href="/#google-reviews">Google review</a></figcaption></figure>
</section>
'''

# ---------- 5: trainers ----------
TR = [('sanjita', 'Sanjita', 'founder and trainer', 'Founder and trainer. Regulated Canadian Immigration Consultant.'),
      ('jennifer', 'Jennifer', 'IELTS trainer', 'IELTS trainer. 14 years of experience.'),
      ('ashna', 'Ashna', 'IELTS trainer', 'IELTS trainer. Reading and Speaking specialist, 10 years.'),
      ('samuel', 'Samuel', 'French trainer', 'French trainer. Native speaker, 6 years of experience.'),
      ('ritika', 'Ritika', 'French trainer', 'French trainer. C1-level French, 7 years of experience.')]
trainers = '''<section class="trs" aria-labelledby="trainers">
<h2 id="trainers">Who will teach you?</h2>
<div class="trs-list">
''' + '\n'.join(f'<div class="trs-card"><picture class="trs-av"><source srcset="/assets/img/{f}-240.webp" type="image/webp"><img src="/assets/img/{f}-240.jpg" alt="{n}, {r} at PrepEve" width="96" height="96" loading="lazy"></picture><div><b>{n}</b><p>{t}</p></div></div>' for f, n, r, t in TR) + '''
</div>
<p class="ab-more"><a href="/our-trainers">See full trainer profiles</a></p>
</section>
'''

# ---------- 6: courses ----------
FEE = '<p class="cb-f">Fee on WhatsApp, usually in 5\u00a0to\u00a015\u00a0minutes</p>'
li = lambda *x: '<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'
courses = f'''<section class="co" aria-labelledby="courses">
<h2 id="courses">What you can join</h2>
<div class="cb">
<article><h3>Live Coaching</h3><p>If Writing or Speaking is stuck</p><div class="cb-n"><b>22 hours</b><span>of one-to-one classes in 30 days</span></div>{li('Any class time, all recorded', 'Unlimited essays marked', '5 full mocks, speaking mocks')}{FEE}{btn('c-wa', 'I want to join Live Coaching for IELTS. Please share the fee and class times.', 'about-join-live', 'Ask the Live Coaching fee')}</article>
<article><h3>Exam Booster</h3><p>If your exam is soon</p><div class="cb-n"><b>10 hours</b><span>of one-to-one revision</span></div>{li('All 4 modules, weak areas first', '2 full mock tests, marked', 'Speaking mock with feedback')}{FEE}{btn('c-wa', 'My IELTS exam is soon and I want to join the Exam Booster course. Please share the details and fee.', 'about-join-booster', 'Ask the Exam Booster fee')}</article>
<article><h3>Self-Paced</h3><p>If you study well alone</p><div class="cb-n"><b>{K.PX}</b><span>one time, for 30 days</span></div>{li('30 recorded lectures, 4 modules', '2 full mocks, study notes', 'Questions on WhatsApp')}{btn('c-ol', 'I want to join the Self-Paced IELTS course at Rs. 4,999.', 'about-join-selfpaced', 'Start Self-Paced')}</article>
</div>
<p class="cb-o">Learning another test? The plans and fees are on these pages: <a href="/pte-coaching">PTE</a>, <a href="/celpip">CELPIP</a> and <a href="/french-online-coaching">French</a>.</p>
</section>
'''

# ---------- 7: free class and form ----------
book = '''<section class="ab-try" aria-labelledby="try">
<div>
<h2 id="try">Try us before you pay</h2>
''' + K.safe([('Your first class is free', 'A trainer checks your level. You keep the study plan even if you never join.'),
              ('Full refund within 3 days', 'If you join and change your mind after no more than one live class. <a href="/refund">Refund rule</a>'),
              ('Reply in 5 to 15 minutes', 'Usually, on WhatsApp.')]) + '</div>\n' + form + '\n</section>\n'

# ---------- 8: last section ----------
end = f'''<section class="endcta" aria-labelledby="talk">
<h2 id="talk">Talk to us before you decide</h2>
<p>Ask about the fee, the trainers or the refund rule. We usually reply in 5 to 15 minutes.</p>
<div class="tp-c">{btn('c-wa', 'I read about PrepEve. I want to know the fee and how to start.', 'about-whatsapp', 'Ask us on WhatsApp')}<a class="btn c-ol" href="/book-demo" data-cta="about-demo">Book my free class</a></div>
<p class="ab-num">Our WhatsApp number: {NUMBER('about-number-wa')}</p>
</section>
'''

# ---------- 9: folded ----------
fold = lambda i, t, b: f'<details class="fd"><summary><h3 id="{i}">{t}</h3></summary><div class="fd-b">{b}</div></details>\n'
FACTS = [
 ('What PrepEve is', 'An online coaching company. IELTS is our core: about 80% of our students prepare for IELTS Academic or General Training.'),
 ('Courses', '<a href="/online-ielts-coaching-india">IELTS</a> (Academic and General Training), <a href="/pte-coaching">PTE</a>, <a href="/celpip">CELPIP</a>, <a href="/toefl">TOEFL</a>, GRE, <a href="/french-online-coaching">French for Canada PR</a> (TEF Canada, TCF Canada) and <a href="/canada-pr-consultant-india">Canada PR help</a>'),
 ('Based in', 'India and Canada. Live online classes you join from anywhere.'),
 ('How you learn', 'Live one-to-one coaching at times set around your schedule, Exam Booster for one-to-one revision before the exam, or a self-paced recorded course.'),
 ('Founder', f'Sanjita, Regulated Canadian Immigration Consultant, licence R710792 ({ext(K.REGISTER, "check the CICC public register")})'),
 ('Trainers', 'Sanjita, Jennifer and Ashna for IELTS. Samuel and Ritika for French.'),
 ('Students trained', '15,000+ in IELTS and 6,000+ in French'),
 ('Google rating', f'{ext(K.REVIEWS, "4.7★ from 300+ reviews")}, with reviews from Anooj Motghare (Band 8.5), Yashaswini Palakonda (Band 8.0) and Shashikanth Revelly (Band 7.5)'),
 ('Free way to start', 'A free assessment class'),
 ('Refund', 'Full refund within 3 days of payment if you attended no more than one live class (<a href="/refund">refund policy</a>)'),
 ('Contact', f'WhatsApp {NUMBER("about-facts-wa")}. See us on {ext("https://www.youtube.com/@prepeveclasses", "YouTube")} and {ext("https://www.instagram.com/prepeve.classes/", "Instagram")}.'),
]
more = '''<section class="lc" aria-labelledby="more">
<h2 id="more">More about PrepEve</h2>
''' + fold('who', 'Who we are', '<dl class="facts">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in FACTS) + '</dl>') \
 + fold('method', 'The PrepEve Method', '''<ol>
<li><strong>Assess.</strong> Find out where you are losing marks now.</li>
<li><strong>Diagnose.</strong> Pinpoint the specific weaknesses behind your score.</li>
<li><strong>Train.</strong> Targeted practice on those weaknesses, not generic lessons.</li>
<li><strong>Correct.</strong> A trainer reviews your work and tells you exactly what to change. Every essay is marked by a trainer. Speaking is rehearsed in 1-on-1 mocks.</li>
<li><strong>Repeat.</strong> Practise again under real exam conditions, including full mock tests, until the mistake is gone. Then you are exam ready.</li>
</ol>
<p>Between classes, you can ask your trainer on WhatsApp. The same method runs our <a href="/pte-coaching">PTE preparation</a>.</p>''') \
 + fold('trainer-facts', 'Our trainers in detail', '''<ul>
<li><strong>Sanjita</strong> is the founder and a trainer. She is a Regulated Canadian Immigration Consultant, licensed by the College of Immigration and Citizenship Consultants since June 2022 (licence R710792), so she knows which band your visa or PR pathway needs.</li>
<li><strong>Jennifer</strong> is a trainer with 14 years of experience, known for clear explanations for every doubt and for building test-day confidence.</li>
<li><strong>Ashna</strong> is an IELTS, PTE and CELPIP trainer with 10 years of experience. Her speciality is Reading and Speaking, with exam strategies, personalised feedback and confidence building.</li>
<li><strong>Samuel</strong> is a French trainer and native French speaker, bilingual in English, with 6 years teaching A1 to C1 and preparing students for DELF, TEF and TCF.</li>
<li><strong>Ritika</strong> is a French educator and TEF/TCF Canada trainer with C1-level French and 7 years of experience, focused on structured exam preparation in all four skills.</li>
</ul>''') \
 + fold('pr-help', 'Canada PR help from our founder', '''<p>Sanjita also helps with <a href="/canada-pr-consultant-india">Canada PR applications</a>. This is separate from the coaching. An immigration client wrote on Google:</p>
<p>“She is thorough and always keeps the information transparent and honest which is extremely important”</p>
<p>Siddharth Ashta, 5-star Google review</p>''') + '</section>\n'

# ---------- 10: questions ----------
qa = [f'<details{" open" if i == 0 else ""}><summary>{q}</summary><div>{a}</div></details>' for i, (q, a) in enumerate(FAQ)]
SHOW = 4
faq = '<section class="fq" aria-labelledby="faq">\n<h2 id="faq">Common questions</h2>\n<div class="faq">\n' + '\n'.join(qa[:SHOW]) + \
      f'\n<details class="fq-m">\n<summary>{len(qa) - SHOW} more questions</summary>\n<div class="faq">\n' + '\n'.join(qa[SHOW:]) + '\n</div>\n</details>\n</div>\n</section>\n'

MCTA = '<div class="mcta mcta-wa" style="transform:none" role="complementary" aria-label="WhatsApp PrepEve"><p class="mcta-lbl">x</p><div class="mcta-row"><a href="x" class="btn btn-wa" target="_blank" rel="noopener" data-cta="x">x</a></div></div>\n'
bar = K.sticky(MCTA, 'about', 'Checking PrepEve? Ask us anything.', 'Message us on WhatsApp', 'Please tell me about your trainers, fee and refund rule.')

CSS = '''<style id="ab-css">
/* same clean layout as /online-ielts-coaching-india */
.mcta-wa .btn-wa{flex-direction:row}@media(min-width:900px){.mcta-wa .btn-wa{padding:6px 22px}}
.art{padding:16px 0 56px;background:linear-gradient(180deg,var(--bg-3),#fff 320px)}
.art .wrap{max-width:1080px}
.art-body{font-size:1.03rem;line-height:1.6;color:var(--ink-2)}
.art-body p{margin:0 0 1.1em}
.art-body>section{margin:50px 0 0}
.art-body section h2{margin:0 0 18px;font-size:1.5rem;line-height:1.2;letter-spacing:-.02em;color:var(--ink);scroll-margin-top:calc(var(--nav-h) + 20px)}
.art-body .crumbs{margin:0;font-size:.875rem;color:var(--muted)}.crumbs a{color:var(--blue)}
.art h1{margin:12px 0 0;font-size:clamp(1.55rem,7.2vw,1.95rem);line-height:1.16;letter-spacing:-.025em;overflow-wrap:break-word}
.art-body .city-ans{margin:16px 0 20px;font-size:1.08rem;line-height:1.55}
.tp-c{display:grid;gap:12px}
.tp-c .btn{width:100%;min-height:54px;margin:0;font-size:1.06rem;border-radius:12px;box-shadow:none}
.c-wa{background:#128C4A;color:#fff!important;text-decoration:none!important}.c-wa:hover{background:#0E733C}.btn svg{flex:0 0 20px}
.c-ol{background:#fff;color:var(--blue)!important;border:1.5px solid var(--blue);text-decoration:none!important}.c-ol:hover{background:var(--blue-lt)}
.cv-proof a{display:inline-block;padding:7px 0;margin:-7px 0}
.art-body .clean-top .answer{margin:32px 0 0;font-size:1.03rem;line-height:1.65}
/* check it yourself */
.gn{margin:40px 0 0}.gn-g{display:grid;gap:12px}
.gn article{display:flex;flex-direction:column;padding:18px 18px 8px;border:1px solid var(--line-2);border-radius:16px;background:#fff}
.art-body .gn h3{position:relative;margin:0 0 4px;padding:0 0 0 26px;font:800 1.12rem/1.3 var(--f-head);letter-spacing:-.01em;color:var(--ink)}
.gn h3::before{content:"";position:absolute;left:4px;top:.22em;width:6px;height:12px;border:solid #128C4A;border-width:0 2.6px 2.6px 0;transform:rotate(43deg)}
.art-body .gn p{margin:0;font-size:1rem;line-height:1.5}
.gn-l{display:flex;align-items:center;min-height:46px;margin:auto 0 0;color:var(--blue);font-weight:600;text-decoration:underline;text-decoration-color:rgba(26,86,219,.4);text-underline-offset:4px}.gn-l:hover{color:var(--blue-dk)}
/* results */
.rs-g{list-style:none;margin:0 0 16px;padding:0;border-top:1px solid var(--line)}
.rs-g li{display:grid;grid-template-columns:132px minmax(0,1fr);gap:14px;align-items:center;margin:0;padding:13px 0;border-bottom:1px solid var(--line)}
.rs-g b{font:800 1.4rem/1.1 var(--f-head);letter-spacing:-.02em;color:var(--blue);white-space:nowrap}.rs-g span{line-height:1.45}.rs-g strong{display:block;color:var(--ink)}
.art-body .rs-n{margin:0;max-width:46em}
.ab-q{margin:32px 0 0;padding:24px 22px;border-radius:16px;background:var(--bg-3)}
.ab-q blockquote{margin:0 0 10px;font:600 1.2rem/1.45 var(--f-head);letter-spacing:-.01em;color:var(--ink)}.ab-q figcaption{font-size:1rem;color:var(--muted)}.ab-q figcaption a{white-space:nowrap}
/* trainers */
.trs-list{display:grid;gap:16px}.trs-card{display:flex;gap:16px;align-items:center}
.trs-av{flex:0 0 72px;width:72px;height:72px;border-radius:50%;overflow:hidden;background:var(--blue-lt)}.trs-av img[src*=samuel]{mix-blend-mode:multiply}.trs-av img{display:block;width:100%;height:100%;object-fit:cover}
.trs-card b{display:block;font:700 1.12rem/1.3 var(--f-head);color:var(--ink)}.art-body .trs-card p{margin:2px 0 0;font-size:1rem;line-height:1.45}
.art-body .ab-more{margin:18px 0 0}.ab-more a{display:inline-flex;align-items:center;min-height:46px;font-weight:600}
/* courses */
.cb{display:grid;gap:14px;margin:0 0 20px}
.cb article{display:flex;flex-direction:column;padding:20px;border:1px solid var(--line-2);border-radius:16px;background:#fff}
.art-body .cb h3{margin:0;font:800 1.22rem/1.25 var(--f-head);letter-spacing:-.01em;color:var(--ink)}
.art-body .cb p{margin:3px 0 14px;font-size:1rem;line-height:1.45;color:var(--muted)}
.cb-n{margin:0 0 16px;padding:0 0 14px;border-bottom:1px solid var(--line)}
.cb-n b{display:block;font:800 1.75rem/1.1 var(--f-head);letter-spacing:-.02em;color:var(--blue)}.cb-n b .px{font:inherit;color:inherit}.cb-n span{display:block;margin-top:4px;line-height:1.35}.cb-n b .px{margin:0}
.cb ul{display:grid;gap:9px;list-style:none;margin:0 0 18px;padding:0}
.cb li{position:relative;margin:0;padding:0 0 0 26px;line-height:1.45}
.cb li::before{content:"";position:absolute;left:3px;top:.32em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
.art-body .cb .cb-f{margin:auto 0 12px;padding-top:2px;color:var(--ink);font-weight:500}
.cb .btn{width:100%;min-height:52px;margin:0;padding:0 12px;font-size:1rem;border-radius:12px;box-shadow:none}.cb-f+.btn{margin:0}.cb ul+.btn{margin-top:auto}
.art-body .cb-o{margin:0}
/* free class and form: white box, same as the coaching page */
.art-body .lead-box{margin:30px 0 0;border:1px solid var(--line-2);border-radius:18px;box-shadow:none;background:#fff;scroll-margin-top:calc(var(--nav-h) + 16px)}
.art-body .lead-box .lb-head{background:none;padding:22px 20px 0;color:var(--ink)}.art-body .lead-box .lb-eye,.art-body .lead-box .lb-alt{display:none}
.art-body .lead-box .lb-head h3{margin:0 0 6px;font-size:1.3rem;line-height:1.25;color:var(--ink)}.art-body .lead-box .lb-sub{margin:0;font-size:1rem;line-height:1.5;color:var(--ink-2)}
.art-body .lead-box .lb-form{gap:12px;padding:18px 20px 20px}.art-body .lead-box .lb-or,.art-body .lead-box .lb-wa{display:none!important}
.art-body .lead-box .lb-btn{min-height:54px;box-shadow:none}
.art-body .lead-box .lb-trust{margin:2px 0 0;text-align:center;font-weight:400;color:var(--muted)}.art-body .lead-box .lb-trust b{font-weight:500;color:var(--muted)}
/* last section */
.endcta{text-align:center}.art-body .endcta h2{margin:0 0 10px}.art-body .endcta>p{margin:0 auto 20px;max-width:40em}
.art-body .endcta .ab-num{margin:14px auto 0}.ab-num a{display:inline-flex;align-items:center;min-height:46px;font-weight:700;white-space:nowrap}
/* folded text and questions */
.fd{border-top:1px solid var(--line)}.fd:last-of-type{border-bottom:1px solid var(--line)}
.fd summary{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;column-gap:12px;min-height:60px;padding:10px 6px 10px 0;list-style:none;cursor:pointer}.fd summary::-webkit-details-marker{display:none}
.fd summary::after{content:"+";content:"+" / "";font:400 1.5rem/1 var(--f-body);color:var(--muted)}.fd[open] summary::after{content:"−";content:"−" / ""}
.fd summary h3{margin:0;font:600 1.05rem/1.35 var(--f-head);color:var(--ink)}
.fd-b{padding:2px 0 18px}.fd-b>:last-child{margin-bottom:0}.fd-b ol,.fd-b ul{margin:0 0 1.1em;padding-left:20px}.fd-b ol{list-style:decimal}.fd-b ul{list-style:disc}.fd-b li{margin:0 0 .5em}.fd-b strong{color:var(--ink)}
.facts{margin:0}.facts div{padding:12px 0;border-top:1px solid var(--line)}.facts div:first-child{padding-top:0;border:0}.facts dt{font-weight:700;color:var(--ink)}.facts dd{margin:2px 0 0}
.fq .faq{display:block;max-width:none;margin:0;border-top:1px solid var(--line)}
.fq .faq details{border:0;border-bottom:1px solid var(--line);border-radius:0;box-shadow:none;background:none}
.fq .faq summary{min-height:60px;padding:16px 34px 16px 0;font-size:1.05rem;font-weight:600;line-height:1.35}.fq .faq summary::after{right:6px;color:var(--muted)}
.fq .faq details>div:not(.faq){padding:0 0 18px}.fq .fq-m>summary{color:var(--blue)}.fq .fq-m>.faq{padding:0;border:0}.fq .fq-m .faq details:last-child{border:0}
@media(min-width:640px){.gn-g{grid-template-columns:1fr 1fr;grid-auto-rows:1fr}.trs-list{grid-template-columns:1fr 1fr}.tp-c{grid-template-columns:1fr 1fr;max-width:540px}.endcta .tp-c{margin:0 auto}
.facts div{display:grid;grid-template-columns:180px minmax(0,1fr);gap:20px}.facts dd{margin:0}
.rs-g{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;border:0}.rs-g li{display:block;padding:20px;border:1px solid var(--line-2);border-radius:16px}.rs-g b{display:block;margin:0 0 8px;font-size:1.6rem}}
@media(min-width:1000px){.art{padding:36px 0 88px}.art-body>section{margin-top:100px}.art-body section h2{margin-bottom:26px;font-size:1.95rem}
.clean-top{display:grid;grid-template-columns:minmax(0,1fr) 500px;grid-template-rows:auto 1fr;column-gap:60px;align-items:start}
.art h1{margin-top:16px;font-size:2.45rem;line-height:1.12}.art-body .city-ans{margin:22px 0 24px;font-size:1.15rem}
.art-body .gn{grid-column:2;grid-row:1/3;margin:0}.art-body .gn h2{margin:0 0 20px;font-size:1.45rem}.gn-g{gap:14px}
.art-body .clean-top .answer{grid-column:1;margin-top:28px}
.art-body>section.cv-row{margin-top:64px}.art-body .cv-ask{margin:0}
.rs-g{gap:24px}.rs-g li{padding:26px}.rs-g b{font-size:2rem}.ab-q{margin-top:28px;padding:36px 40px;text-align:center}.ab-q blockquote{max-width:32em;margin:0 auto 12px;font-size:1.45rem}
.trs-list{grid-template-columns:repeat(5,1fr);gap:28px}.trs-card{flex-direction:column;align-items:flex-start;gap:14px}.trs-av{flex-basis:96px;width:96px;height:96px}
.cb{grid-template-columns:repeat(3,1fr);gap:24px;margin-bottom:28px}.cb article{padding:26px 24px}
.ab-try{display:grid;grid-template-columns:minmax(0,1fr) 440px;gap:80px;align-items:center}.art-body .ab-try .cv-safe{grid-template-columns:1fr;gap:22px}.art-body .ab-try .lead-box{margin:0}
.lc,.fq{max-width:820px}}
</style>
'''

main = '<main id="main" class="art">\n<div class="wrap">\n<article class="art-body">\n' + top + ask + results + trainers + courses + book + end + more + faq + '</article>\n</div>\n</main>'

# ---------- put it together ----------
def swap(pattern, new, text, what):
    one(pattern, text, what)
    return re.sub(pattern, lambda m: new, text, count=1, flags=re.S)
s = swap(r'<style>\s*\.ab\{.*?</style>\n', CSS, s, 'old page style')
s = swap(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=1) + '\n</script>', s, 'data block')
s = swap(r'<main id="main".*?</main>', main, s, 'main part')
s = swap(r'(?=<footer class="foot">)', bar + '\n', s, 'footer')
s = swap(r'</head>', K.HEAD + '</head>', s, 'end of head')
s = swap(r'</body>', K.FOOT + '</body>', s, 'end of body')
if re.search('mentorship', s, re.I): sys.exit('STOP: Mentorship is still on the page.')
if any(s.count(x) != 1 for x in PRICE): sys.exit('STOP: a price script was changed.')
FILE.write_text(s, encoding='utf-8')
print('done', FILE)

"""PUBLISHED 1 January 2027 (PR 388), do not run again. HELD, not published. New page /pte-core-coaching (PTE Core coaching online for Canada PR). Publish only on the owner's clear yes.
Built from the live /pte-coaching page: same look, same form fields, same course boxes, trainers and PTE prices with the switch for visitors abroad.
Also adds the cover image, the sitemap entry, the llms.txt line and links from five PTE pages (wording there unchanged).
Left out on purpose: the "official PTE scored practice tests" line (owner is deciding that wording) and the free mock test block (PTE Academic, on hold).
Usage: python3 -I pte-core-page.py <site folder>   (clean copy of main), then prices-abroad.py last."""
import sys, os, re, json, html, shutil
R = sys.argv[1].rstrip('/'); HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'pte-core-coaching'; URL = 'https://www.prepeve.com/' + SLUG; IMG = 'pte-core-coaching-prepeve.jpg'
DAY, ISO = '1 January 2027', '2027-01-01'
OUT = os.path.join(R, SLUG); assert not os.path.exists(OUT), 'page is already there'
t = open(os.path.join(R, 'pte-coaching/index.html'), encoding='utf-8').read()
def cut(a, b, s=t): i = s.index(a); return s[i:s.index(b, i) + len(b)]
def swap(s, *pairs):
    for a, b in pairs:
        assert a in s, a[:90]
        s = s.replace(a, b)
    return s
def price(inr):
    m = re.search(r'<span class="px"[^>]*>' + re.escape(inr) + '</span>', t); assert m, inr
    return m.group(0)
SELF, TEN, FULL = (price(x) for x in ('₹5,999', '₹10,500', '₹22,000'))
def ext(url, words): return f'<a href="{url}" target="_blank" rel="noopener">{words}</a>'
def table(cap, head, rows, cls='cmp cmp-fit'):
    h = ''.join(f'<th scope="col">{x}</th>' for x in head)
    b = '\n'.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap"><table class="{cls}"><caption class="sr-only">{cap}</caption><thead><tr>{h}</tr></thead><tbody>\n{b}\n</tbody></table></div>'
count = lambda x: len(re.sub(r'<[^>]+>', ' ', x).split())
CA = 'https://www.canada.ca/en/immigration-refugees-citizenship/services/'
EE = CA + 'immigrate-canada/express-entry/documents/language-test.html'
PGWP = CA + 'study-canada/work/after-graduation/eligibility/language-results.html'
CIT = CA + 'canadian-citizenship/become-canadian-citizen/eligibility/language-proof/step-5.html'
PC = 'https://www.pearsonpte.com/pte-core/'
GUIDE = 'https://www.pearsonpte.com/content/dam/ELL/pte/pearsonpte/pdfs/PTE-Core-Score-Guide-2026.pdf'

TITLE = 'PTE Core Coaching Online for Canada PR: 1-on-1 | PrepEve'; assert len(TITLE) <= 60, len(TITLE)
DESC = '1-on-1 online PTE Core coaching for Canada PR: all 19 question types, feedback from a trainer and a plan for the CLB you need. Free demo class.'; assert len(DESC) <= 155, len(DESC)
H1 = 'PTE Core Coaching Online for Canada PR'
ANSWER = ("PrepEve offers <strong>1-on-1 online PTE Core coaching</strong> for Canada PR. PTE Core is the Pearson English test IRCC accepts for Express Entry. PTE Academic is not accepted. "
          "Your trainer finds which of the 19 question types cost you marks, then plans your practice around the CLB level you need. Your first class is a free demo.")
assert 40 <= count(ANSWER) <= 60, count(ANSWER)
WA = 'https://wa.me/919877714284?text=Hi%20PrepEve%21%20I%27d%20like%20to%20know%20more%20about%20PTE%20Core%20coaching.'

# ---------- our own practice examples (not exam questions) ----------
EMAIL = ('Dear Mr Thompson,', 'I am writing about the heating in my flat, number 12. It stopped working on Monday evening. I have checked the switch and the thermostat, but the radiators are still cold.',
 'This is hard for my family because it is below zero at night. My two children cannot sleep well. I also work from home, so I am in the flat all day.',
 'Could you please send a technician tomorrow? I will be at home until 6 pm. If the repair takes longer, please lend us two electric heaters.', 'Thank you for your help.', 'Kind regards,<br>Neha Verma')
NE = count(' '.join(EMAIL)); assert 90 <= NE <= 115, NE
SAY = ("Hello, my name is Rohan Mehta. I ordered a blue jacket from your website last week, and it arrived this morning. Unfortunately, you sent me a small instead of a large. "
       "I need it for a trip this Saturday. Could you please send the right size by Friday, and tell me how to return this one? I have my order number ready. Thank you for your help.")
NS = count(SAY); assert 55 <= NS <= 85, NS

# ---------- FAQ (the page data is made from the same text) ----------
FAQ = [
 ('What is PTE Core?', "PTE Core is Pearson's computer-based test of general English. It checks speaking, writing, reading and listening with everyday and workplace topics. IRCC accepts it for Express Entry, for the post-graduation work permit and for Canadian citizenship."),
 ('What is the full form of PTE Core?', 'PTE stands for Pearson Test of English. PTE Core is the version for Canada PR. PTE Academic is a different version, used mainly for university admission and Australian visas.'),
 ('PTE Core or PTE Academic for Canada PR?', 'PTE Core. For Express Entry, IRCC asks for the PTE Core option, so a PTE Academic score does not count.'),
 ('PTE Core or PTE Academic for Australia PR?', 'PTE Academic. It is the PTE test the Department of Home Affairs lists for Australian visas. Take PTE Core only if your goal is in Canada.'),
 ('How much does PTE Core coaching cost at PrepEve?', f'The PTE Self-Paced course is {SELF}. 1-on-1 coaching is {TEN} for 10 sessions or {FULL} for 22 sessions. <span data-inr-only>Prices include GST.</span> Outside India, this page shows the price in your own currency.'),
 ('Is there PTE Core coaching near me?', "PrepEve's PTE Core classes are live online, so you join from home in any city in India, or from Canada, the UAE or anywhere else. Every class is one-to-one, and you choose times that suit your time zone and work shifts."),
 ('What PTE Core score do I need for Canada PR?', 'For CLB 7 in every skill you need at least 60 in Listening, 60 in Reading, 69 in Writing and 68 in Speaking. The level you need depends on your program, and a higher CLB adds CRS points.'),
 ('What PTE Core score do I need for a PGWP?', 'After a university program you need CLB 7: Listening 60, Reading 60, Writing 69 and Speaking 68. After a college program you need CLB 5: Listening 39, Reading 42, Writing 51 and Speaking 51.'),
 ('How long is PTE Core, and how many question types does it have?', 'About two hours in one sitting, with 19 question types: 7 in Speaking and Writing, 5 in Reading and 7 in Listening.'),
 ('Is there negative marking in PTE Core?', 'Only in Multiple Choice, Multiple Answers and Highlight Incorrect Words, where each wrong choice loses a mark. The score for a question never goes below zero.'),
 ('How long does the PTE Core result take?', 'Usually within 48 hours, and sometimes up to 5 days. Your score is valid for 2 years from the test date.'),
 ('How long does PTE Core preparation take?', 'It depends on your current English level, your target score, how well you know the task types and your weekly practice time. A trainer can estimate it after assessing your level.'),
 ('Is there a free PTE Core demo class?', 'Yes. Your first PTE class is a free demo with a trainer, who checks which task types are costing you marks before you choose a plan.'),
]
plain = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
faq = '<h2 id="faq">Frequently asked questions</h2>\n<div class="faq">' + ''.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in FAQ) + '</div>'

# ---------- head ----------
top = t[:t.index('<main')]
old_t = 'Online PTE Coaching: 1-on-1 Classes for PTE Academic &amp; Core'; old_d = 'Best online PTE coaching in India: 1-on-1 live classes for PTE Academic and PTE Core, flexible timings and a trainer who fixes your mistakes. Free class.'
data = json.loads(re.search(r'(?s)<script type="application/ld\+json">(.*?)</script>', top).group(1))
for x in data['@graph']:
    if x['@type'] == 'Article': x.update(headline=H1, description=DESC, datePublished=ISO, dateModified=ISO, image=f'https://www.prepeve.com/assets/img/{IMG}', mainEntityOfPage=URL)
    elif x['@type'] == 'BreadcrumbList': assert x['itemListElement'][-1]['name'] == 'PTE Coaching'; x['itemListElement'][-1].update(name='PTE Core Coaching', item=URL)
    elif x['@type'] == 'Course': x.update(name='Online PTE Core coaching (1-on-1)', url=URL, description='1-on-1 online coaching for PTE Core: a trainer finds the task types costing you marks and trains speaking, writing and timing around the CLB level you need, with a Self-Paced course.')
    elif x['@type'] == 'FAQPage': x['mainEntity'] = [{'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in FAQ]
assert {x['@type'] for x in data['@graph']} == {'Article', 'BreadcrumbList', 'Course', 'FAQPage', 'EducationalOrganization'}
top = re.sub(r'(?s)(<script type="application/ld\+json">).*?(</script>)', lambda m: m.group(1) + '\n' + json.dumps(data, ensure_ascii=False, indent=1) + '\n' + m.group(2), top, count=1)
top = swap(top, (old_t, TITLE), (old_d, DESC), ('https://www.prepeve.com/pte-coaching"', URL + '"'), ('assets/img/pte-coaching-prepeve.jpg', 'assets/img/' + IMG))
top = swap(top, ('.px-wait .px,', '.qt small{display:block;font-weight:400;color:var(--muted);font-size:.84rem;line-height:1.35}.qt td:last-child{width:27%}.gt td:nth-child(2){white-space:nowrap}@media(max-width:560px){.gt td:nth-child(2){white-space:normal}.gt th,.gt td,.qt th,.qt td{padding:10px 9px!important}.gt th:first-child{width:29%}.gt th:nth-child(2){width:23%}.qt th:first-child{width:34%}.qt td:last-child{width:25%}}.sq{background:#fff;border:1px solid var(--line);border-radius:var(--r-lg);padding:20px 22px 8px;margin:0 0 1.2em}.sq h3{margin:0 0 .5em}.sq-a{background:var(--bg-3);border-radius:var(--r);padding:14px 16px 4px;margin:0 0 1.1em}.sq-a p{margin:0 0 .8em}@media(max-width:480px){.sq{padding:16px 16px 4px}}.px-wait .px,'))

# ---------- parts copied from /pte-coaching ----------
lead = swap(cut('<aside class="lead-box"', '</aside>'), ('data-src="pte-coaching"', f'data-src="{SLUG}"'), ('free assessment class for PTE."', 'free assessment class for PTE Core."'), ('about%20PTE%20coaching.', 'about%20PTE%20Core%20coaching.'), ('data-cta="pte-coaching-mid-wa"', f'data-cta="{SLUG}-mid-wa"'))
feenote = cut('<p class="fee-note">', '</p>')
trainers = swap(cut('<section class="trs"', '</section>'), ('Who will teach you PTE?', 'Who will teach you PTE Core?'))
method = swap(cut('<section class="fits"', '</section>'), ('How does 1-on-1 PTE coaching at PrepEve work?', 'How does 1-on-1 PTE Core coaching at PrepEve work?'),
 ('For PTE, the method is the same — only the weaknesses change:', 'For PTE Core, the method is the same, only the weaknesses change:'), ('the scoring engine punishes — pauses, restarts', 'the scoring engine punishes: pauses, restarts'))
fees = swap(cut('<section class="fees"', '</section>'), ('PTE coaching fees in 2027: how much does PrepEve charge?', 'PTE Core coaching fees in 2027: how much does PrepEve charge?'), ('PrepEve teaches PTE 1-on-1:', 'PrepEve teaches PTE Core 1-on-1:'),
 ('<li>2 official PTE scored practice tests included</li>', ''), ('the%20PTE%20Self-Paced%20course.', 'the%20PTE%20Self-Paced%20course%20for%20PTE%20Core.'), ('the%20PTE%201-on-1%20', 'the%20PTE%20Core%201-on-1%20'), ('data-cta="pte-coaching-', f'data-cta="{SLUG}-'))
mid = swap(cut('<aside class="pcta pcta-mid"', '</aside>'), ('about%20PTE%20coaching.', 'about%20PTE%20Core%20coaching.'), ('data-cta="pte-coaching-', f'data-cta="{SLUG}-'), ('PTE coaching with PrepEve', 'PTE Core coaching with PrepEve'), ('aria-label="PTE coaching at PrepEve"', 'aria-label="PTE Core coaching at PrepEve"'))
fig = lambda n, w, h, who: f'<picture><source srcset="/assets/img/reviews/{n}.webp" type="image/webp"><img src="/assets/img/reviews/{n}.jpg" alt="5-star Google review of PrepEve by {who}" loading="lazy" width="{w}" height="{h}"></picture>'
from struct import unpack
def size(n):   # width and height out of the JPG itself
    b = open(os.path.join(R, 'assets/img/reviews', n + '.jpg'), 'rb').read(); i = 2
    while not (b[i] == 0xFF and 0xC0 <= b[i + 1] <= 0xC3): i += 2 + unpack('>H', b[i + 2:i + 4])[0]
    h, w = unpack('>HH', b[i + 5:i + 9]); return w, h
reviews = cut('<section class="gstrip"', '</section>'); old = re.search(r'<picture>(?:(?!</picture>).)*reviews/kirni(?:(?!</picture>).)*</picture>', reviews, re.S)
if old: reviews = reviews.replace(old.group(0), fig('shvi', *size('shvi'), 'Shvi Pruthi'))   # another real Google review, already on our site
form = swap(cut('<section class="pform"', '</section>'), ('interested%20in%20PTE%20coaching.', 'interested%20in%20PTE%20Core%20coaching.'), ('data-cta="pte-coaching-', f'data-cta="{SLUG}-'))
end = t[t.index('</main>'):]
end = swap(end, ('preparing%20for%20PTE.%20Please', 'preparing%20for%20PTE%20Core.%20Please'), ('WhatsApp for PTE Coaching<', 'WhatsApp for PTE Core Coaching<'), ('PTE%20Coaching%20page', 'PTE%20Core%20Coaching%20page'), ("'&source=pte-coaching'", f"'&source={SLUG}'"), ("form_id:'pte-coaching-lead'", f"form_id:'{SLUG}-lead'"), ('call about PTE coaching.', 'call about PTE Core coaching.'))

# ---------- new parts ----------
facts = f'''<dl class="keyfacts" id="core-facts"><dt>Test</dt><dd>PTE Core (Pearson Test of English), the PTE test for Canada PR</dd><dt>Classes</dt><dd>1-on-1 live online classes with your own trainer</dd><dt>Test length</dt><dd>About 2 hours, on a computer at a test centre</dd><dt>Test parts</dt><dd>Speaking and Writing, Reading, Listening; 19 question types</dd><dt>Score</dt><dd>10 to 90 in each skill; IRCC turns each score into a CLB level</dd><dt>Result</dt><dd>Usually within 48 hours, sometimes up to 5 days</dd><dt>Valid for</dt><dd>2 years</dd><dt>Course fees</dt><dd>Self-Paced {SELF} · 10 sessions {TEN} · 22 sessions {FULL}<span data-inr-only>, GST included</span></dd><dt>Included</dt><dd>Self-Paced course in every 1-on-1 plan</dd><dt>Timings</dt><dd>Flexible: whenever you want, any time of day, including around rotational shifts</dd><dt>Trainers</dt><dd>Sanjita (founder), Jennifer and Ashna</dd><dt>First class</dt><dd>Free demo class</dd></dl>'''
toc = '<nav class="toc" aria-labelledby="toc-h"><h2 id="toc-h">On this page</h2><ol>' + ''.join(f'<li><a href="#{a}">{b}</a></li>' for a, b in (
 ('what', 'What is PTE Core, and who needs it?'), ('academic', 'PTE Core vs PTE Academic'), ('prepeve', 'How our PTE Core coaching works'), ('fees', 'PTE Core coaching fees'), ('format', 'Test format and question types'), ('speaking', 'Speaking tips and a sample email'), ('marks', 'How marks are given'), ('clb', 'PTE Core score for CLB 7 and CLB 9'), ('result', 'Result time, validity and booking'), ('faq', 'FAQ'))) + '</ol></nav>'
what = f'''<h2 id="what">What is PTE Core, and who needs it?</h2>
<p>PTE Core is a computer-based test of general English from Pearson. PTE stands for Pearson Test of English. It checks speaking, writing, reading and listening with everyday and workplace topics.</p>
<p>Which PTE test you need depends on your goal:</p>
{table('Which PTE test you need for each goal', ('Your goal', 'Take', 'English level asked for'), (
 ('Canada PR (Express Entry)', '<strong>PTE Core</strong>', f'Federal Skilled Worker Program: CLB 7 in every skill. Canadian Experience Class: CLB 7 or CLB 5, depending on your job ({ext(EE, "IRCC")})'),
 ('Post-graduation work permit (PGWP)', '<strong>PTE Core</strong>', f'CLB 7 after a university program, CLB 5 after a college program ({ext(PGWP, "IRCC")}). See <a href="/pgwp-canada">PGWP rules</a>'),
 ('Canadian citizenship, age 18 to 54', '<strong>PTE Core</strong>', f'CLB 4 in two skills: at least 42 in Speaking and 28 in Listening ({ext(CIT, "IRCC")})'),
 ('Study in Canada', 'PTE Academic', 'Set by your college or university'),
 ('Australia PR', 'PTE Academic', 'See <a href="/pte-score-australia-pr">PTE score for Australia PR</a>')), 'cmp cmp-fit gt')}
<p>For Canada PR you can also take IELTS General Training or CELPIP-General. Not sure which one suits you? Compare <a href="/pte-core-vs-ielts-general">PTE Core and IELTS General Training</a>.</p>'''
academic = f'''<h2 id="academic">PTE Core vs PTE Academic: what is the difference?</h2>
<p>They are two different tests, and one cannot replace the other. PTE Core uses everyday topics and asks for an email. PTE Academic uses academic topics and asks for an essay.</p>
{table('PTE Core compared with PTE Academic', ('', 'PTE Core', 'PTE Academic'), (
 ('Used for', 'Canada PR, PGWP and Canadian citizenship', 'University admission and visas, including Australia'), ('Canada PR (Express Entry)', '<strong>Accepted</strong>', 'Not accepted'), ('Topics', 'Everyday and workplace', 'Academic'), ('Question types', '19', '22'),
 ('Summary of a text', '25 to 50 words', 'One sentence'), ('Summary of a recording', '20 to 30 words', '50 to 70 words'), ('Not in the other test', 'Write Email', 'Re-tell Lecture, Summarize Group Discussion, Write Essay, Highlight Correct Summary')))}
<p>Preparing for PTE Academic instead? See our <a href="/pte-coaching">online PTE coaching</a>.</p>'''
def qt(cap, rows): return table(cap, ('Question type', 'What you do', 'Counts for'), [(f'{n}<small>{c} questions</small>', d, k) for n, c, d, k in rows], 'cmp cmp-fit qt')
fmt = f'''<h2 id="format">PTE Core test format: all 19 question types</h2>
<p>PTE Core has three parts, and you take them in one sitting of about two hours. It starts with a short personal introduction that is not scored. The last column shows which skill scores each question type counts for.</p>
<h3>Speaking and Writing: 7 question types, 50 to 65 minutes</h3>
{qt('PTE Core Speaking and Writing question types', (
 ('Read Aloud', '6–7', 'Read a short text aloud', 'Speaking, Reading'), ('Repeat Sentence', '10–12', 'Repeat a sentence you hear', 'Speaking, Listening'), ('Describe Image', '3–4', 'Describe a graph, chart, map or picture', 'Speaking'),
 ('Respond to a Situation', '2–4', 'Reply as if you were in an everyday situation: 20 seconds to think, 40 seconds to speak', 'Speaking'), ('Answer Short Question', '5–6', 'Answer with one word or a few words', 'Speaking, Listening'),
 ('Summarize Written Text', '1–2', 'Write a summary of 25 to 50 words in 10 minutes', 'Writing, Reading'), ('Write Email', '2–3', 'Write an email in 9 minutes; aim for about 100 words', 'Writing')))}
<h3>Reading: 5 question types, 27 to 37 minutes</h3>
{qt('PTE Core Reading question types', (
 ('Reading and Writing: Fill in the Blanks', '5–6', 'Choose the right word for each gap from a drop-down list', 'Reading, Writing'), ('Multiple Choice, Multiple Answers', '1–2', 'Choose all correct answers about a passage', 'Reading'), ('Re-order Paragraphs', '2–3', 'Put text boxes in the right order', 'Reading'),
 ('Fill in the Blanks', '4–5', 'Drag words into the gaps in a passage', 'Reading'), ('Multiple Choice, Single Answer', '1–2', 'Choose one correct answer', 'Reading')))}
<h3>Listening: 7 question types, 22 to 37 minutes</h3>
{qt('PTE Core Listening question types', (
 ('Summarize Spoken Text', '1–2', 'Write a summary of 20 to 30 words', 'Listening, Writing'), ('Multiple Choice, Multiple Answers', '1–2', 'Choose all correct answers about a recording', 'Listening'), ('Fill in the Blanks', '2–3', 'Type the missing words in a transcript', 'Listening, Writing'), ('Multiple Choice, Single Answer', '1–2', 'Choose one correct answer', 'Listening'),
 ('Select Missing Word', '1–2', 'Choose the word or phrase that ends the recording', 'Listening'), ('Highlight Incorrect Words', '1–2', 'Click the words in a transcript that differ from the audio', 'Listening, Reading'), ('Write from Dictation', '3–4', 'Type a sentence exactly as you hear it', 'Listening, Writing')))}
<p class="srcline">Source: Pearson's {ext(PC, 'PTE Core pages')} and {ext(GUIDE, 'PTE Core score guide')}.</p>'''
tips = f'''<h2 id="speaking">PTE Core speaking tips and a sample email</h2>
<ul>
<li><strong>Read Aloud:</strong> keep a steady pace and natural pauses. Do not rush.</li>
<li><strong>Repeat Sentence:</strong> repeat the words in the same order, with the same rhythm.</li>
<li><strong>Describe Image:</strong> cover the main point and the key details, and keep talking.</li>
<li><strong>Respond to a Situation:</strong> answer the actual situation, politely and clearly.</li>
<li><strong>Answer Short Question:</strong> answer straight away. One word is enough.</li>
</ul>
<p>The two examples below are our own practice tasks, not real exam questions. In class you give your own answers, and your trainer corrects them.</p>
<div class="sq"><h3>Respond to a Situation: sample answer</h3>
<p><strong>Situation:</strong> you ordered a jacket online, but the shop sent the wrong size. You call the shop. What do you say?</p>
<div class="sq-a"><p>{SAY}</p></div>
<p><strong>Why it works:</strong> it says who is calling, what went wrong and what the caller wants, in a polite tone. It is {NS} words, so it fits in 40 seconds at a normal pace.</p></div>
<div class="sq"><h3>Write Email: sample answer ({NE} words)</h3>
<p><strong>Task:</strong> the heating in your rented flat has stopped working. Write to the building manager. Say what the problem is, how it affects you, and what you want the manager to do.</p>
<div class="sq-a">{''.join(f'<p>{x}</p>' for x in EMAIL)}</div>
<p><strong>Why it works:</strong> each of the three points in the task gets its own paragraph. The tone is polite, the request is clear, and the length is close to 100 words.</p></div>'''
marks = '''<h2 id="marks">How are marks given in PTE Core?</h2>
<ul>
<li><strong>You get a score from 10 to 90 in each skill.</strong> IRCC looks at each skill on its own, so one weak skill can hold you back.</li>
<li><strong>Many question types count for two skills.</strong> Write from Dictation, for example, adds to both Listening and Writing.</li>
<li><strong>Most question types give part marks.</strong> A partly correct answer can still earn marks, so do not leave a question empty.</li>
<li><strong>Some are right or wrong.</strong> These are Answer Short Question, Select Missing Word and multiple choice with a single answer.</li>
<li><strong>Two types take marks away.</strong> In Multiple Choice, Multiple Answers and in Highlight Incorrect Words, each wrong choice loses a mark. A question never goes below zero.</li>
</ul>'''
clb = '''<h2 id="clb">What PTE Core score is CLB 7 and CLB 9?</h2>
<p><strong>CLB 7</strong> needs at least Listening 60, Reading 60, Writing 69 and Speaking 68. <strong>CLB 9</strong> needs Listening 82, Reading 78, Writing 88 and Speaking 84. For the full CLB chart and your CRS points, use the <a href="/pte-core-clb-calculator">PTE Core to CLB calculator</a>.</p>'''
result = f'''<h2 id="result">PTE Core result time, validity and booking</h2>
<ul>
<li><strong>Result:</strong> usually within 48 hours, sometimes up to 5 days. It comes to your myPTE account.</li>
<li><strong>Validity:</strong> 2 years from the test date. For Express Entry, your result must be less than 2 years old when you create your profile and when you apply for PR.</li>
<li><strong>Exam fee and booking:</strong> see the <a href="/pte-exam-fee">PTE exam fee in India</a> and how to book.</li>
</ul>
<p>Book when your timed practice scores are at your target in every skill, not just overall. Not sure? <a href="#enquiry">Book a free assessment class</a> and a trainer will check your level.</p>
<p class="srcline">Exam details on this page follow Pearson's {ext(PC, 'PTE Core pages')} and {ext(GUIDE, 'score guide')}, and IRCC's pages for {ext(EE, 'Express Entry')}, {ext(PGWP, 'the PGWP')} and {ext(CIT, 'citizenship')}. Rules can change, so confirm on the official page before you book. PrepEve is not connected with Pearson. This page is general information, not immigration advice.</p>'''
related = '<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">Related pages</h2><div class="grid g3">' + ''.join(f'<a href="{u}" class="card card-hover"><h3>{h}</h3><p>{p}</p></a>' for u, h, p in (
 ('/pte-core-clb-calculator', 'PTE Core to CLB calculator', 'Your CLB and CRS points from PTE Core.'), ('/pte-core-vs-ielts-general', 'PTE Core vs IELTS General', 'Which test to take for Canada PR.'), ('/pte-coaching', 'Online PTE coaching', '1-on-1 classes for PTE Academic and PTE Core.'),
 ('/pte', 'PTE Academic and PTE Core', 'Format, scoring and who uses each.'), ('/pte-exam-fee', 'PTE exam fee', 'Price in India and how to book.'), ('/canada-pr-language-requirements', 'Canada PR language rules', 'English and French tests IRCC accepts.'))) + '</div></section>'
first = f'''<p class="crumbs"><a href="/">Home</a> › <a href="/language-tests">Language tests</a> › <a href="/pte">PTE</a> › PTE Core Coaching</p>
<h1>{H1}</h1>
<p class="answer">{ANSWER}</p>
<p class="bestfor"><strong>Best for:</strong> people who need a CLB level for Canada PR, a post-graduation work permit or citizenship, and working professionals or shift workers who need live classes at flexible times. Trainers: Sanjita, Jennifer and Ashna.</p>
{feenote}
<p class="meta-line">Last updated: {DAY} · Written by the <a href="/about">PrepEve team</a></p>'''
banner = f'<p class="city-banner"><img src="/assets/img/{IMG}" alt="PTE Core coaching online for Canada PR with PrepEve" width="1500" height="844" decoding="async"></p>'
page = top + '<main id="main" class="art">\n<div class="wrap">\n<article class="art-body">\n' + '\n\n'.join((first, lead, banner, facts, toc, what, academic, method, trainers, fees, fmt, tips, mid, marks, clb, result, faq, reviews, form, related)) + '\n\n</article>\n</div>\n' + end

# ---------- checks before writing ----------
body = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', page[page.index('<main'):page.index('</main>')])))
bad = re.search(r'.{0,40}(\bbatch|guarantee|official PTE|scored practice|mock-test|—|practice-room).{0,40}', body, re.I); assert not bad, bad.group(0)
assert page.count('<h1') == 1 and 'data-cta="pte-coaching' not in page and 'source=pte-coaching' not in page and 'kirni' not in page
F = lambda s: [re.sub(r'(?s)<p class="lb-alt">.*?</p>|<a [^>]*>', '', x) for x in re.findall(r'(?s)<form\b.*?</form>', s)]
strip = lambda xs: [x.replace(SLUG, 'pte-coaching') for x in xs]; assert strip(F(page)) == F(t), 'form changed'
pics = re.findall(r'<img src="(/assets/img/[^"]+)"', page[page.index('<main'):page.index('</main>')]); assert len(pics) == len(set(pics)), pics
os.makedirs(OUT); open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
shutil.copyfile(os.path.join(HERE, 'pte-core', IMG), os.path.join(R, 'assets/img', IMG))

# ---------- sitemap, llms.txt, links from other pages (their wording stays the same) ----------
def edit(f, *pairs):
    f = os.path.join(R, f); s = open(f, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:80]); s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)
s = open(os.path.join(R, 'sitemap.xml'), encoding='utf-8').read(); line = re.search(r'  <url><loc>https://www\.prepeve\.com/pte-coaching</loc>.*?</url>\n', s).group(0)
edit('sitemap.xml', (line, line + f'  <url><loc>{URL}</loc><lastmod>{ISO}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n'))
s = open(os.path.join(R, 'llms.txt'), encoding='utf-8').read(); line = re.search(r'- \[[^\n]*\(https://www\.prepeve\.com/pte-coaching\)[^\n]*\n', s).group(0)
edit('llms.txt', (line, line + f'- [PTE Core Coaching Online for Canada PR]({URL}): live one-to-one PTE Core classes for Express Entry, PGWP and citizenship applicants, all 19 question types explained, PTE Core vs PTE Academic, same plans and prices as PTE coaching, first class free\n'))
L = f'<a href="/{SLUG}">PTE Core</a>'; own = 'with your own trainer for PTE Academic and PTE Core, at times'; own2 = own.replace('PTE Core', L)
edit('pte-coaching/index.html', ('and PTE Core (Canada PR)</dd>', f'and {L} (Canada PR)</dd>'), ('<div>Yes. PTE Core is the PTE test IRCC accepts', f'<div>Yes. {L} is the PTE test IRCC accepts'))
edit('pte/index.html', ('· PTE Core (Canada Express Entry,', f'· {L} (Canada Express Entry,'), (own, own2))
edit('pte-core-vs-ielts-general/index.html', ('<p>PrepEve coaches both PTE Core and', f'<p>PrepEve coaches both {L} and'), (own, own2))
edit('pte-core-clb-calculator/index.html', (own, own2))
edit('pte-exam-fee/index.html', ('(Express Entry):</strong> PTE Core.', f'(Express Entry):</strong> {L}.'), (own, own2))
print(f'built /{SLUG}: title {len(TITLE)}, description {len(DESC)}, opening {count(ANSWER)} words, email {NE}, spoken answer {NS}, FAQ {len(FAQ)}')

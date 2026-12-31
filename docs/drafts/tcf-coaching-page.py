"""HELD DRAFT (owner asked 31 Dec 2026): a stronger /tcf-canada-coaching page, the page ChatGPT recommends.
Adds: 2027 prices in the first screen, exam numbers, NCLC 7 scores, total cost with the exam fee, sample questions with
answers, how long it takes, a ready-to-book checklist and three more FAQs. Title, H1, description, form and prices stay.
Usage: python3 -I tcf-coaching-page.py <site folder>   (clean copy of main)"""
import sys, os, re, json, html
from datetime import date
R = sys.argv[1].rstrip('/')
F = os.path.join(R, 'tcf-canada-coaching/index.html')
s = open(F, encoding='utf-8').read()
keep = lambda t: (re.findall(r'<title>.*?</title>', t), re.findall(r'<h1.*?</h1>', t), re.findall(r'<meta name="description"[^>]*>', t), re.findall(r'<form\b.*?</form>', t, re.S), re.findall(r'<section class="trs".*?</section>', t, re.S))
before = keep(s)
TODAY = date.today()
DAY, ISO = f'{TODAY.day} {TODAY:%B %Y}', TODAY.isoformat()

def price(inr):
    """price with the switch for visitors abroad, copied from the page"""
    m = re.search(r'<span class="px"[^>]*>' + re.escape(inr) + '</span>', s)
    assert m, inr
    return m.group(0)
FULL, HALF, LEVEL, TWO = (price(x) for x in ('₹99,000', '₹55,000', '₹29,000', '₹1,10,000'))

def once(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:100])
    s = s.replace(a, b)

def table(cap, head, rows, cls='', mark=None, hide=None, note=''):
    """hide = number of a column with rupee totals; it is not shown to visitors outside India"""
    at = lambda i: ' data-inr-only' if i == hide else ''
    h = ''.join(f'<th scope="col"{at(i)}>{x}</th>' for i, x in enumerate(head))
    b = ''.join(f'<tr{" class=on" if i == mark else ""}><th scope="row">{r[0]}</th>' + ''.join(f'<td{at(j + 1)}>{c}</td>' for j, c in enumerate(r[1:])) + '</tr>' for i, r in enumerate(rows))
    k = 'tc-' + re.sub(r'\W+', '-', cap.lower())[:18].strip('-')
    return f'<div><p class="tc-c" id="{k}">{cap}</p><div class="tc-b"><table class="tc {cls}" aria-labelledby="{k}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>' + (f'<p class="tc-e">{note}</p>' if note else '') + '</div>'

CSS = '''<style id="tcf-more">
/* 2027 fees in the first screen */
.tp-f{margin:24px 0 0}
.art-body .tp-f p{margin:0 0 10px;font:700 1.05rem/1.35 var(--f-head);color:var(--ink)}
.tp-f div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.28fr) minmax(0,1fr);border:1px solid var(--line-2);border-radius:14px;background:#fff;overflow:hidden}
.tp-f a{display:block;padding:13px 10px;border:0;border-left:1px solid var(--line);color:var(--ink-2);text-decoration:none}
.tp-f a:first-child{border-left:0}.tp-f a:hover{background:var(--blue-lt)}
.tp-f b{display:block;font:800 1.12rem/1.2 var(--f-head);color:var(--blue);letter-spacing:-.02em}
.tp-f a>span{display:block;margin-top:4px;font-size:.95rem;line-height:1.3}
/* numbers under each test name */
.cg-l dt small{display:block;margin:3px 0 0;font:600 1rem/1.4 var(--f-body);color:var(--blue)}
/* new sections: heading on top, text beside its table on computers */
.tx h3{margin:0 0 6px;font:700 1.15rem/1.35 var(--f-head);color:var(--ink)}
.tx p{max-width:44em}
.tx-t>:last-child{margin-bottom:0}
.tx-g{display:grid;gap:22px}
/* tables that fit a phone without sideways scrolling */
.art-body .tc-c{margin:0 0 10px;font:700 1.05rem/1.35 var(--f-head);color:var(--ink)}

.art-body .tc-e{margin:10px 0 0;font-size:.95rem;color:var(--muted)}
.tc-b{border:1px solid var(--line-2);border-radius:16px;background:#fff;overflow:hidden}
.tc{width:100%;border-collapse:separate;border-spacing:0;font-size:1rem;line-height:1.4}
.tc small{display:block;font:400 .95rem/1.3 var(--f-body);color:var(--muted)}
.tc th,.tc td{padding:12px 8px;text-align:left;vertical-align:top;border-top:1px solid var(--line);color:var(--ink-2)}
.tc th:first-child,.tc td:first-child{padding-left:14px}.tc th:last-child,.tc td:last-child{padding-right:12px}
.tc thead th{border-top:0;background:var(--bg-2);font:700 .97rem/1.3 var(--f-head);color:var(--ink);vertical-align:bottom}
.tc tbody th{font:600 1rem/1.4 var(--f-body);color:var(--ink)}
.tc-n td:nth-child(2),.tc-n thead th:nth-child(2){background:var(--blue-lt);color:var(--ink);font-weight:700}
.tc-n td,.tc-n thead th:not(:first-child){text-align:center}
.tc td b{color:var(--ink);white-space:nowrap}
/* sample answer */
.sq{border:1px solid var(--line-2);border-radius:18px;background:#fff;padding:20px;margin:0 0 18px}
.art-body .sq>p{margin:0 0 14px}
.sq-g{display:grid;gap:14px;margin:0 0 16px}
.sq-g>*{border-radius:12px;padding:16px;background:var(--bg-2)}.sq-g>div{background:var(--blue-lt)}.sq-g summary{cursor:pointer}.sq-g details[open] summary{margin:0 0 10px}
.art-body .sq-g p{margin:0 0 10px;line-height:1.6}.art-body .sq-g p:last-child{margin:0}
.art-body .sq-g .sq-l{font:700 1rem/1.35 var(--f-head);color:var(--ink)}
.art-body .tk2{list-style:none;margin:0;padding:0}
.tk2 li{position:relative;margin:0 0 8px;padding:0 0 0 27px;line-height:1.5}.tk2 li:last-child{margin:0}
.tk2 li::before{content:"";position:absolute;left:4px;top:.34em;width:6px;height:11px;border:solid #128C4A;border-width:0 2.4px 2.4px 0;transform:rotate(43deg)}
.tx .fd summary h3{margin:0;font:600 1.05rem/1.35 var(--f-head)}
.fq2{margin:0}.fq2 div{padding:11px 0;border-top:1px solid var(--line)}.fq2 div:first-child{border-top:0;padding-top:0}.fq2 dt{font-weight:600;color:var(--ink)}.fq2 dd{margin:2px 0 0}
/* ready to book */
.art-body .rd{list-style:none;margin:0 0 18px;padding:0}
.rd li{position:relative;margin:0;padding:12px 0 12px 36px;border-top:1px solid var(--line);line-height:1.5}
.rd li::before{content:"";position:absolute;left:2px;top:14px;width:20px;height:20px;border:2px solid var(--blue);border-radius:6px;background:#fff}
@media(max-width:640px){.tc{font-size:.97rem}.tc th,.tc td{padding:11px 6px}.tc thead th{font-size:.95rem}.tc tbody th{font-size:.97rem}.tc-n tbody th{white-space:nowrap}}
@media(max-width:350px){.tc-n th,.tc-n td{padding:10px 3px}.tc-n th:first-child{padding-left:10px}}
@media(min-width:760px){.tp-f div{grid-template-columns:repeat(3,minmax(0,1fr))}.tp-f a{padding:15px 18px}.tp-f b{font-size:1.32rem}.fq2 div{display:grid;grid-template-columns:1fr 1fr;gap:24px}.fq2 dd{margin:0}}
@media(min-width:1000px){
.tx-g{grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:56px;align-items:start}
.tc th,.tc td{padding:15px 16px}.tc th:first-child,.tc td:first-child{padding-left:22px}.tc th:last-child,.tc td:last-child{padding-right:22px}
.sq{padding:28px}.sq-g{grid-template-columns:1fr 1fr;gap:20px}.sq-g>*{padding:22px}
.art-body .rd{display:grid;grid-template-columns:1fr 1fr;column-gap:56px}
.tx .fd summary h3{font-size:1.12rem}
}
</style>
'''
once('</head>', CSS + '</head>')

# ---------- first screen: the three 2027 prices ----------
once(f' Fees start from {LEVEL} per level, or {FULL} for the full A1 to B2 programme.</p>\n</div>',
     '</p>\n<nav class="tp-f" aria-label="TCF Canada coaching fees"><p>TCF Canada coaching fees in 2027</p><div>'
     f'<a href="#fee-full"><b>{FULL}</b><span>Full programme, A1 to B2</span></a>'
     f'<a href="#fee-two"><b>2&nbsp;×&nbsp;{HALF}</b><span>Two instalments</span></a>'
     f'<a href="#fee-level"><b>{LEVEL}</b><span>For each level</span></a></div></nav>\n</div>')

# ---------- the four tests, now with numbers ----------
for a, num, old, new in (
    ('Compréhension orale (listening)', '39 questions, 35 minutes', 'Multiple-choice questions on recordings, starting simple and getting harder.', 'Multiple-choice questions on recordings, starting simple and getting harder. Each recording plays once.'),
    ('Compréhension écrite (reading)', '39 questions, 60 minutes', 'Multiple-choice questions on texts, also rising in difficulty.', 'Multiple-choice questions on texts, also rising in difficulty.'),
    ('Expression écrite (writing)', '3 tasks, 60 minutes', 'Tasks from a short practical message to a longer text where you compare or argue.', 'A message (60 to 120 words), a text about an experience (120 to 150 words), and a text that compares two opinions and gives yours (120 to 180 words).'),
    ('Expression orale (speaking)', '3 tasks, 12 minutes', 'A recorded interview with an examiner: guided conversation, then an exchange, then your opinion.', 'A recorded interview with an examiner: a guided conversation (2 minutes), an exchange where you ask the questions (5½ minutes, 2 of them to prepare), then your opinion (4½ minutes).')):
    once(f'<dt>{a}</dt><dd>{old}<span class="hw">', f'<dt>{a}<small>{num}</small></dt><dd>{new}<span class="hw">')
once('<p>TCF Canada is run by France Éducation international. Check the current format and timings in our <a href="/tcf-canada">TCF Canada exam guide</a> and on the official page before you book.</p>',
     '<p>All four tests are compulsory and take 2 hours 47 minutes in total. TCF Canada is run by France Éducation international. Read more in our <a href="/tcf-canada">TCF Canada exam guide</a>.</p>')

once('writing and speaking are marked by trained examiners', 'writing and speaking are each marked twice')

# ---------- fees: one plain sentence with the year ----------
once('<p class="in">One French programme in four levels: A1, A2, B1 and B2. Every class is live and one-to-one, whichever way you pay.</p>',
     f'<p class="in">In 2027, PrepEve\'s one-to-one TCF Canada coaching costs {FULL} for the full programme from A1 to B2, two instalments of {HALF}, or {LEVEL} for each level. Every class is live and one-to-one, whichever way you pay.</p>')

TOTAL = f'''<section class="tx" aria-labelledby="total-h">
<h2 id="total-h">What will TCF Canada cost you in total?</h2>
<div class="tx-g">
<div class="tx-t">
<p>You pay for two separate things: your coaching, which you pay to PrepEve, and the exam, which you pay to the Alliance Française centre where you sit it.</p>
<p>The TCF Canada exam costs <b>₹26,000 including GST</b> at the Delhi, Kolkata and Thiruvananthapuram centres. Each centre sets its own fee, and a retake costs the full fee again. That is why we ask you to book only when your practice scores are ready.</p>
<p>Six Alliance Française centres in India run the test: New Delhi, Kolkata, Ahmedabad, Bangalore, Bhopal and Thiruvananthapuram. See <a href="/tcf-canada-exam-centres-india">TCF Canada centres and how to register</a>, or the <a href="/tef-tcf-canada-exam-fee">exam fee in detail</a>.</p>
</div>
{table('What you pay in 2027', ['Your choice', 'Coaching', 'With the ₹26,000 exam'], [
  ['Full programme, A1 to B2', FULL, '<b>₹1,25,000</b>'],
  ['Two instalments', TWO, '<b>₹1,36,000</b>'],
  ['One level only', LEVEL, '<b>₹55,000</b>']], hide=2, note='Exam fee checked in December 2026. Centres can change it.')}
</div>
</section>

'''

SCORE = f'''<section class="tx" aria-labelledby="nclc">
<h2 id="nclc">What TCF Canada score do you need for Canada PR?</h2>
<div class="tx-g">
<div class="tx-t">
<p>Aim for <b>NCLC 7 in all four tests</b>: at least 458 in listening, 453 in reading, 10 out of 20 in writing and 10 out of 20 in speaking. Each test is converted on its own, so a high reading score cannot make up for a low speaking score.</p>
<p>According to IRCC, NCLC 7 in all four skills gives up to 50 additional CRS points in Express Entry: 50 if your English is CLB 5 or higher, and 25 if it is CLB 4 or lower. These points apply today ({DAY}). IRCC is reviewing them and has not announced a decision.</p>
<p>Check your own scores with the <a href="/tcf-canada-nclc-calculator">TCF Canada to NCLC calculator</a>, and your points with the <a href="/crs-french-points-calculator">CRS French points calculator</a>.</p>
</div>
{table('Lowest score you need in each test (IRCC, Express Entry)', ['Test', 'NCLC 7', 'NCLC 8', 'NCLC 9', 'NCLC 10'], [
  ['Listening<small>out of 699</small>', '458', '503', '523', '549'],
  ['Reading<small>out of 699</small>', '453', '499', '524', '549'],
  ['Writing<small>out of 20</small>', '10', '12', '14', '16'],
  ['Speaking<small>out of 20</small>', '10', '12', '14', '16']], cls='tc-n')}
</div>
</section>

'''

W1 = ["Salut Karim,",
      "Ça y est, j'habite à Toronto depuis deux semaines ! Mon quartier est calme et très agréable. Il y a un grand parc en face de mon immeuble, une boulangerie au coin de la rue et une station de métro à cinq minutes à pied. Mes voisins sont sympathiques : ils m'ont même aidé à porter mes cartons.",
      "J'aimerais beaucoup te montrer la ville. Si tu es libre le week-end du 15 mai, je serais ravi que tu viennes. On pourrait visiter les îles de Toronto, puis dîner près du lac. Tu peux dormir chez moi : j'ai un canapé-lit.",
      "Dis-moi vite si ça te convient !",
      "À bientôt,<br>Arjun"]
E1 = ["Hi Karim,",
      "I have finally moved! I have been living in Toronto for two weeks. My area is quiet and very pleasant. There is a big park opposite my building, a bakery on the corner and a metro station five minutes away on foot. My neighbours are friendly: they even helped me carry my boxes.",
      "I would love to show you the city. If you are free on the weekend of 15 May, I would be delighted if you came. We could visit the Toronto Islands, then have dinner near the lake. You can sleep at my place: I have a sofa bed.",
      "Tell me soon if that suits you!",
      "See you soon,<br>Arjun"]
words = len([w for w in re.sub(r'<[^>]+>', ' ', ' '.join(W1)).split() if re.search(r'\w', w)])
assert 60 <= words <= 120, words
P = lambda xs, lang='': ''.join(f'<p>{x}</p>' for x in xs)
SAMPLES = f'''<section class="tx" aria-labelledby="samples">
<h2 id="samples">What do TCF Canada writing and speaking questions look like?</h2>
<p>These are our own practice examples, not real exam questions. In class you give your own answers, and your trainer corrects them with you.</p>
<div class="sq">
<h3>Writing, task 1: a short message (60 to 120 words)</h3>
<p><span lang="fr"><b>Vous venez de déménager à Toronto. Écrivez un message à votre ami Karim : décrivez votre quartier et invitez-le à passer un week-end chez vous.</b></span><br>You have just moved to Toronto. Write a message to your friend Karim: describe your area and invite him to spend a weekend with you.</p>
<div class="sq-g">
<div lang="fr"><p class="sq-l" lang="en">Sample answer in French ({words} words)</p>{P(W1)}</div>
<details open id="sq-en"><summary class="sq-l">In English</summary>{P(E1)}</details>
</div>
<script>if(innerWidth<641)document.getElementById('sq-en').open=false</script>
<h3>Why this answer works</h3>
<ul class="tk2">
<li>It does both parts of the task: the area first, then the invitation.</li>
<li>Karim is a friend, so it uses <i lang="fr">tu</i> and a friendly tone, not <i lang="fr">vous</i>.</li>
<li>It shows a past tense (<i lang="fr">ils m'ont aidé</i>) and B2 forms (<i lang="fr">je serais ravi que tu viennes, on pourrait</i>).</li>
<li>It stays inside the word limit. Outside the limit, the writing test can be marked "A1 not achieved".</li>
</ul>
</div>
<details class="fd"><summary><h3>Writing, task 3: compare two opinions, then give yours</h3></summary><div class="fd-b">
<p>You read two short texts with different opinions. In the official sample paper, the answer has two parts: 40 to 60 words to present both opinions in your own words, then 80 to 120 words for your own view.</p>
<dl class="fq2">
<div><dt lang="fr">Selon le premier document, …</dt><dd>According to the first document, …</dd></div>
<div><dt lang="fr">En revanche, le second document affirme que …</dt><dd>In contrast, the second document says that …</dd></div>
<div><dt lang="fr">Pour ma part, je pense que … parce que …</dt><dd>For my part, I think that … because …</dd></div>
<div><dt lang="fr">C'est pourquoi …</dt><dd>That is why …</dd></div>
</dl></div></details>
<details class="fd"><summary><h3>Speaking, task 2: you ask the questions</h3></summary><div class="fd-b">
<p>In this task, <b>you</b> ask the questions. You get a situation and 2 minutes to prepare, and then you ask the examiner for the information you need. For example: you want to rent a flat, and the examiner is the owner.</p>
<dl class="fq2">
<div><dt lang="fr">Bonjour, je vous appelle au sujet de l'appartement à louer.</dt><dd>Hello, I am calling about the flat for rent.</dd></div>
<div><dt lang="fr">Pourriez-vous me dire quel est le montant du loyer ?</dt><dd>Could you tell me how much the rent is?</dd></div>
<div><dt lang="fr">Est-ce que les charges sont comprises ?</dt><dd>Are the bills included?</dd></div>
<div><dt lang="fr">À partir de quand l'appartement est-il disponible ?</dt><dd>When is the flat available from?</dd></div>
<div><dt lang="fr">Qu'est-ce qu'il y a à proximité ?</dt><dd>What is there nearby?</dd></div>
<div><dt lang="fr">Serait-il possible de le visiter samedi ?</dt><dd>Would it be possible to visit it on Saturday?</dd></div>
</dl></div></details>
<details class="fd"><summary><h3>Speaking, task 3: give your opinion</h3></summary><div class="fd-b">
<p><span lang="fr"><b>À votre avis, le télétravail est-il une bonne chose ?</b></span> In your opinion, is working from home a good thing?</p>
<p>You speak without preparation time, so learn a simple order: your opinion, a reason with an example, the other side, then your conclusion. Do not learn a full answer by heart: reciting one is against the exam rules. A short start could sound like this:</p>
<p lang="fr">À mon avis, le télétravail est une bonne chose, mais pas tous les jours. D'abord, on gagne du temps. Par exemple, dans une grande ville comme Delhi, beaucoup de gens passent deux heures par jour dans les transports. Il est vrai que certains employés se sentent seuls chez eux. C'est pourquoi je pense que deux ou trois jours par semaine, c'est la meilleure solution.</p>
<p>In my opinion, working from home is a good thing, but not every day. First, you save time. For example, in a big city like Delhi, many people spend two hours a day travelling. It is true that some employees feel lonely at home. That is why I think two or three days a week is the best solution.</p></div></details>
</section>

'''

LONG = '''<section class="tx" aria-labelledby="time-h">
<h2 id="time-h">How long does it take to prepare for TCF Canada?</h2>
<div class="tx-g">
<div class="tx-t">
<p>In our experience, about 6 months from zero to NCLC 7, at about 4 to 5 hours a week. Some people need longer. It depends on the French you already know and on how much you practise between classes.</p>
<h3>Can you clear TCF Canada in 3 months?</h3>
<p>From zero, do not plan on it: NCLC 7 needs you to follow longer recordings and to defend an opinion in French. If you already have B1 or B2 French, you need less time, but it depends on your weakest test. Your trainer gives you an estimate in the free class.</p>
</div>
''' + table('Find your starting point', ['Your French now', 'What to choose'], [
    ['Complete beginner', '<b>Full programme</b>, or two instalments: A1 to B2, then TCF practice'],
    ['A1 or A2 done', '<b>Level by level</b>: the next levels up to B2'],
    ['B1 done', '<b>One level</b>: B2. Ask in the free class about TCF practice'],
    ['B2 or above', '<b>Ask in the free class</b>: you mainly need TCF tasks and timing']]) + '''
</div>
</section>

'''

READY = '''<section class="tx" aria-labelledby="ready">
<h2 id="ready">Are you ready to book TCF Canada?</h2>
<p>The exam fee is high, so do not book on hope. We suggest you tick all six first:</p>
<ul class="rd">
<li>Your last two timed practice tests reach NCLC 7 in <b>all four</b> skills, not only on average.</li>
<li>You finish the three writing tasks in 60 minutes, inside the word limits.</li>
<li>You can speak about an opinion question for about 4 minutes without notes.</li>
<li>You understand recordings after hearing them only once.</li>
<li>Your passport is valid, and your name is written the same way on your registration.</li>
<li>You have left time for one retake before you need the result.</li>
</ul>
<p>Not sure? <a href="#enquiry">Book a free class</a> and let a trainer check your level.</p>
</section>

'''

SAMPLES = re.sub(r' ([:;!?])', r'&nbsp;\1', SAMPLES)

# ---------- put the sections in place ----------
i = s.index('<section class="nr" aria-labelledby="how">')
s = s[:i] + TOTAL + SCORE + SAMPLES + s[i:]
i = s.index('<section class="lc" aria-labelledby="lc-h">')
s = s[:i] + LONG + READY + s[i:]
# the 6-month line now has its own section
once('<p>In our experience, students starting from zero reach NCLC 7 in about 6 months at this pace; if you already know French, the trainer gives you your own estimate in the demo class.</p>\n', '')
# the score part was folded; it is open now
a = s.index('<details class="fd"><summary><h2 id="nclc">'); b = s.index('</details>', a) + 10
s = s[:a] + s[b:].lstrip('\n')
once(f'Fees start from {LEVEL} per level, or {FULL} for the full A1 to B2 programme.</p>\n<dl class="keyfacts">', f'In 2027, fees are {FULL} for the full A1 to B2 programme, two instalments of {HALF}, or {LEVEL} for each level.</p>\n<dl class="keyfacts">')
i = s.index('</section>', s.index('<h2 id="one-to-one">'))
s = s[:i] + '''<details class="fd"><summary><h2 id="results">TCF Canada results, validity and retakes</h2></summary><div class="fd-b"><p><b>Validity:</b> your result is valid for 2 years from the date it is issued. For Express Entry it must be less than 2 years old when you create your profile and when you apply.</p>
<p><b>Retakes:</b> you can sit the test again after 20 days. There is no limit on attempts, but each one costs the full fee.</p>
<p><b>Re-marking:</b> for sessions from 1 September 2026, France Éducation international does not accept requests to re-mark writing and speaking, for about a year. So your first attempt matters more.</p></div></details>
<details class="fd"><summary><h2 id="tef">TCF Canada or TEF Canada: which should you take?</h2></summary><div class="fd-b"><p>IRCC accepts both in the same way for Express Entry, and both need NCLC 7 in all four skills for the additional points. Both cost ₹26,000 at the centres in India we checked in December 2026. Choose the one with a seat and a date that suit you, then practise only for that test, because the writing and speaking tasks are different. See <a href="/tef-vs-tcf">TEF Canada vs TCF Canada</a>. We teach both.</p></div></details>
''' + s[i:]

# ---------- questions and answers: on the page and in the page data ----------
NEW = [
 ('What is the TCF Canada exam fee in India?', '₹26,000 including GST at the Alliance Française centres in Delhi, Kolkata and Thiruvananthapuram. You pay it to the centre, and it is not part of the coaching fee. Other centres set their own fee.'),
 ('Can I clear TCF Canada in 3 months?', 'From zero, do not plan on it. In our experience, NCLC 7 takes about 6 months from zero at about 4 to 5 hours a week, and some people need longer. If you already have B1 or B2 French, you need less time, but it depends on your weakest test. Your trainer gives you an estimate in the free class.'),
 ('What should I check before I pay for TCF Canada coaching?', 'Ask six things: who will teach you, how many students are in the class, who marks your writing, what the total price is and not only the first instalment, whether classes are recorded, and whether you can try a class first. At PrepEve the answers are: Samuel or Ritika, one student, your trainer, the prices on this page, yes, and yes, the first class is free.'),
]
row = lambda q, a: f'<details><summary>{q}</summary><div>{a}</div></details>'
once('<summary>4 more questions</summary><div class="faq">', '<summary>7 more questions</summary><div class="faq">' + ''.join(row(q, a) for q, a in NEW))
SCORE_OLD = 'Aim for NCLC 7 or higher in all four tests. According to IRCC, that gives up to 50 additional CRS points: 50 if your English is CLB 5 or higher, and 25 if it is CLB 4 or lower.'
SCORE_NEW = 'Aim for NCLC 7 or higher in all four tests: 458 in listening, 453 in reading, and 10 out of 20 in writing and speaking. According to IRCC, that gives up to 50 additional CRS points: 50 if your English is CLB 5 or higher, and 25 if it is CLB 4 or lower.'
COST = 'The full one-to-one French programme from A1 to B2'
def data(m):
    d = json.loads(m.group(2)); hit = 0
    for x in (d.get('@graph', [d]) if isinstance(d, dict) else d):
        if x.get('@type') == 'FAQPage':
            for q in x['mainEntity']:
                t = q['acceptedAnswer']['text']
                if q['name'] == 'What TCF Canada score do I need for Canada PR?': assert t == SCORE_OLD, t; q['acceptedAnswer']['text'] = SCORE_NEW
                if t.startswith(COST): q['acceptedAnswer']['text'] = 'In 2027, the full' + t[len('The full'):]
            x['mainEntity'] += [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in NEW]
        if 'dateModified' in x: x['dateModified'] = ISO
    return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', data, s, flags=re.S)
once(f'<div>{SCORE_OLD}</div>', f'<div>{SCORE_NEW}</div>')
once(f'<div>{COST}', '<div>In 2027, the full' + COST[len('The full'):])
s, n = re.subn(r'(<p class="meta-line">Last updated: )\d{1,2} \w+ 20\d\d', r'\g<1>' + DAY, s); assert n == 1

# ---------- safety checks ----------
assert keep(s) == before, 'title, H1, description, form or trainers changed'
vis = [html.unescape(re.sub(r'<[^>]+>', '', x)) for x in re.findall(r'<summary>([^<]*)</summary><div>', s[s.index('<h2 id="faq">'):])]
ld = [q['name'] for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S) for x in json.loads(m).get('@graph', []) if x.get('@type') == 'FAQPage' for q in x['mainEntity']]
assert sorted(vis) == sorted(ld), set(vis) ^ set(ld)
ids = re.findall(r'\sid="([^"]+)"', s); assert len(ids) == len(set(ids)), {x for x in ids if ids.count(x) > 1}
assert '—' not in re.sub(r'<(script|style)\b.*?</\1>', '', s[s.index('<main'):s.index('</main>')], flags=re.S)
open(F, 'w', encoding='utf-8').write(s)
sm = os.path.join(R, 'sitemap.xml'); t = open(sm, encoding='utf-8').read()
t, n = re.subn(r'(<loc>https://www\.prepeve\.com/tcf-canada-coaching</loc>\s*<lastmod>)[^<]+', r'\g<1>' + ISO, t); assert n == 1
open(sm, 'w', encoding='utf-8').write(t)
print('tcf-canada-coaching built,', words, 'words in the sample message')

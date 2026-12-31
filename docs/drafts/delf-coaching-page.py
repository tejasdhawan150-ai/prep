"""PUBLISHED 1 January 2027 (PR 388), do not run again. HELD, not published. New page /delf-coaching (one-to-one DELF coaching, A1 to B2). Publish only on the owner's clear yes.
Built from the live /tcf-canada-coaching page: same look, same lead form, same French prices with the switch for visitors abroad.
Also adds the cover image, the sitemap entry, the llms.txt line and three links from /online-french-classes (wording there unchanged).
No exam fees, no trainer name in the fee boxes, Samuel only (Ritika's profile does not list DELF).
Usage: python3 -I delf-coaching-page.py <site folder>   (clean copy of main), then prices-abroad.py last."""
import sys, os, re, json, html, shutil
from datetime import date
R = sys.argv[1].rstrip('/'); HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = 'delf-coaching'; URL = 'https://www.prepeve.com/' + SLUG; IMG = 'delf-coaching-prepeve.jpg'
TODAY = date.today(); DAY, ISO = f'{TODAY.day} {TODAY:%B %Y}', TODAY.isoformat()
OUT = os.path.join(R, SLUG); assert not os.path.exists(OUT), 'page is already there'
t = open(os.path.join(R, 'tcf-canada-coaching/index.html'), encoding='utf-8').read()
cut = lambda a, b, s=t: s[s.index(a):s.index(b, s.index(a)) + len(b)]
def swap(s, *pairs):
    for a, b in pairs:
        assert a in s, a[:90]
        s = s.replace(a, b)
    return s
def price(inr):
    m = re.search(r'<span class="px"[^>]*>' + re.escape(inr) + '</span>', t); assert m, inr
    return m.group(0)
FULL, HALF, LEVEL = (price(x) for x in ('₹99,000', '₹55,000', '₹29,000'))
def table(cap, head, rows, cls=''):
    k = 'tc-' + re.sub(r'\W+', '-', cap.lower())[:22].strip('-')
    h = ''.join(f'<th scope="col">{x}</th>' for x in head)
    b = ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows)
    return f'<div><p class="tc-c" id="{k}">{cap}</p><div class="tc-b"><table class="tc {cls}" aria-labelledby="{k}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div></div>'
def ext(url, words): return f'<a href="{url}" target="_blank" rel="noopener">{words}</a>'
def words(x):   # DELF rule: a word is what stands between two spaces; a lone punctuation mark is not a word
    x = html.unescape(re.sub(r'<br>|</p>', ' ', x)); x = re.sub(r'<[^>]+>', '', x)
    return sum(bool(re.search(r'\w', w)) for w in x.split())
def fr(*paras): return ''.join('<p>' + re.sub(r' ([!?:;»])', '\u00a0\\1', p).replace("'", '’') + '</p>' for p in paras)
FEI = 'https://www.france-education-international.fr/en/diplome/delf-tout-public/niveau-'

TITLE = 'DELF Classes Online: 1-on-1 Coaching for A1 to B2 | PrepEve'; assert len(TITLE) <= 60
DESC = 'One-to-one online DELF coaching for A1, A2, B1 and B2 with a native French trainer: all four papers, marked writing and speaking practice. Free demo.'; assert len(DESC) <= 155, len(DESC)
WA = 'https://wa.me/919877714284?text=Hi%20PrepEve%21%20I%20want%20to%20prepare%20for%20DELF.%20Please%20share%20details%20of%20your%20French%20classes.'
WA_OLD = 'https://wa.me/919877714284?text=Hi%20PrepEve%21%20I%20want%20to%20learn%20French%20for%20Canada%20PR%20and%20reach%20NCLC%207.%20Please%20share%20details%20of%20your%20French%20classes.'

# ---------- the French samples (written by us, not exam questions) ----------
A2 = fr('Salut Lucas,', "Je suis à Nice chez ma cousine depuis samedi. Hier matin, nous sommes allées à la plage, puis nous avons visité le marché du Vieux-Nice. J'ai goûté la socca, une spécialité de la région : c'était délicieux ! Le soir, on a marché au bord de la mer. J'ai adoré, parce qu'il faisait très beau et qu'il n'y avait pas trop de monde.", "Je rentre dimanche. Et toi, qu'est-ce que tu as fait cette semaine ?", 'Bises,<br>Priya')
A2EN = ''.join(f'<p>{x}</p>' for x in ('Hi Lucas,', "I have been in Nice at my cousin's place since Saturday. Yesterday morning we went to the beach, then we visited the market in the old town. I tried socca, a speciality of the region: it was delicious! In the evening we walked by the sea. I loved it, because the weather was lovely and it was not too crowded.", 'I am coming home on Sunday. And you, what did you do this week?', 'Love,<br>Priya'))
B1 = fr('<b>Une journée sans voiture : une bonne idée ?</b>', "Dans ma ville, il y a des embouteillages tous les matins. Beaucoup de gens arrivent au travail en retard et stressés. C'est pourquoi je suis pour une journée sans voiture chaque mois.",
 "D'abord, c'est bon pour la santé. L'année dernière, ma ville a fait un essai un dimanche de septembre. Les enfants faisaient du vélo au milieu de la rue, les voisins discutaient devant les magasins et l'air était plus agréable. J'ai marché pendant deux heures et j'ai découvert des rues que je ne connaissais pas.",
 'Ensuite, cette journée peut changer nos habitudes. Si les gens essaient le bus une fois, ils le prendront peut-être plus souvent.',
 "Bien sûr, ce n'est pas facile pour tout le monde. Ma grand-mère, par exemple, ne peut pas marcher longtemps, et certains commerçants ont peur de perdre des clients. À mon avis, il faut donc garder des bus gratuits et des taxis pour les personnes âgées.",
 "Pour conclure, je pense qu'une journée par mois, ce n'est pas beaucoup, mais c'est un bon début. Et vous, seriez-vous prêts à laisser votre voiture à la maison ?")
B2 = fr('<b>Objet : projet de fermeture de la bibliothèque</b>', 'Madame la Maire,',
 "C'est avec inquiétude que les habitants du quartier des Tilleuls ont appris votre intention de fermer la bibliothèque municipale à la fin de l'année. Je vous écris en leur nom pour vous demander de revenir sur ce projet.",
 "Nous comprenons que la ville doive réduire ses dépenses. Toutefois, cette fermeture pénaliserait surtout ceux qui ont le moins de moyens. Chaque soir, des élèves viennent y faire leurs devoirs parce qu'ils n'ont pas d'endroit calme chez eux. Des demandeurs d'emploi y utilisent les ordinateurs pour rédiger leur CV, et plusieurs personnes âgées n'ont pas d'autre lieu de rencontre près de chez elles.",
 "Par ailleurs, la bibliothèque la plus proche se trouve à quarante minutes en bus. Il est donc peu probable que les enfants s'y rendent seuls après l'école. À long terme, l'économie réalisée aujourd'hui risquerait de coûter cher : moins de lecture, c'est aussi davantage de difficultés scolaires.",
 "Plutôt que de fermer ce lieu, nous vous proposons trois solutions. D'abord, les horaires pourraient être réduits le matin, lorsque la fréquentation est faible. Ensuite, des bénévoles du quartier sont prêts à animer des ateliers, à condition que la mairie leur donne accès aux salles. Enfin, une partie du bâtiment pourrait être louée à des associations, ce qui apporterait de nouvelles recettes.",
 "Nous serions heureux de vous rencontrer afin de discuter de ces propositions. Une réunion publique permettrait également à chacun de s'exprimer avant que la décision ne soit prise.",
 "Dans l'attente de votre réponse, je vous prie d'agréer, Madame la Maire, l'expression de mes salutations respectueuses.", 'Arjun Mehta<br>Au nom des habitants du quartier des Tilleuls')
NA2, NB1, NB2 = words(A2), words(B1), words(B2)
assert NA2 >= 60 and NB1 >= 160 and NB2 >= 250, (NA2, NB1, NB2)
def talk(rows): return '<dl class="fq2">\n' + '\n'.join(f'<div><dt lang="fr">{re.sub(" ([!?:;])", chr(160) + chr(92) + "1", a).replace(chr(39), "’")}</dt><dd>{b}</dd></div>' for a, b in rows) + '\n</dl>'

# ---------- FAQ (the page data is made from the same text) ----------
P = lambda s: s.replace('{F}', FULL).replace('{H}', HALF).replace('{L}', LEVEL)
FAQ = [
 ('What is the best DELF coaching online?', "Choose live classes where a trainer corrects your speaking and writing, practice on the four papers of your DELF level, and a plan built around your exam date. PrepEve's DELF coaching is one-to-one with Samuel, a native French speaker with 6 years of teaching experience. PrepEve is rated 4.7 on Google from 300+ reviews."),
 ("Is PrepEve's DELF coaching one-to-one?", 'Yes. Every class is one-to-one and live online, at times you choose, and every class is recorded so you can revise.'),
 ('Who teaches DELF at PrepEve?', 'Samuel, a native French speaker and bilingual French–English trainer with 6 years of teaching A1 to C1 and preparing students for DELF, TEF and TCF.'),
 ('Is DELF accepted for Canada PR?', 'No. For Express Entry, IRCC accepts only TEF Canada and TCF Canada as French tests. DELF B1 or higher is accepted as proof of French for Canadian citizenship.'),
 ('How much does DELF coaching cost at PrepEve?', 'In 2027, the full one-to-one French programme from A1 to B2 (about 6 months, or customised) costs {F} as a one-time payment. You can also pay in two instalments of {H} each (A1 + A2 first, then B1 + B2), or level by level at {L} per level. Your first class is a free demo.'),
 ('Can I try a DELF class before paying?', 'Yes. Your first class is a free one-to-one demo with a level check, at a time you choose.'),
 ('What is the pass mark for DELF?', 'You need at least 50 points out of 100, and at least 5 out of 25 in each of the four papers. This is the same for A1, A2, B1 and B2.'),
 ('How long does it take to prepare for DELF B2?', 'In our experience, about 6 months from zero at about 4 to 5 hours a week, and some people need longer. If you already have B1 French, you need less time. You get a personal estimate after the free demo class.'),
 ('Is the DELF certificate valid for life?', 'Yes. DELF is a diploma, so it does not expire and you never need to renew it.'),
 ('Can I take DELF B1 or B2 without A1 and A2?', 'Yes. Each level is a separate diploma, so you can register directly for the level you need.'),
 ('Where can I take the DELF exam in India?', 'At Alliance Française centres that hold DELF sessions, in cities such as Mumbai, Chennai, Ahmedabad, Jaipur, Lucknow and Bhopal. Each centre has its own dates and limited seats, so check with your centre early. PrepEve prepares you for the exam but does not run it.'),
 ('Can I join DELF classes from outside India?', 'Yes. Classes are online, so students join from India, Canada and the UAE, at times that suit their time zone.')]
det = lambda q, a: f'<details><summary>{q}</summary><div>{P(a)}</div></details>'
plain = lambda a: html.unescape(re.sub(r'<[^>]+>', '', P(a)))

# ---------- page data ----------
data = {"@context": "https://schema.org", "@graph": [
 {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": "https://www.prepeve.com/#website"}, "primaryImageOfPage": f"https://www.prepeve.com/assets/img/{IMG}", "datePublished": ISO, "dateModified": ISO, "breadcrumb": {"@id": URL + "#breadcrumb"}},
 {"@type": "BreadcrumbList", "@id": URL + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate((("Home", "https://www.prepeve.com/"), ("Online French classes", "https://www.prepeve.com/online-french-classes"), ("DELF coaching", URL)))]},
 {"@type": "Course", "@id": URL + "#course", "name": "DELF coaching online (one-to-one)", "description": "One-to-one live online DELF preparation for A1, A2, B1 and B2: listening, reading, writing and speaking, with a native French trainer.", "url": URL, "inLanguage": "en", "teaches": "DELF preparation: compréhension de l'oral, compréhension des écrits, production écrite and production orale", "educationalLevel": "A1 to B2 (CEFR)", "provider": {"@type": "EducationalOrganization", "name": "PrepEve", "url": "https://www.prepeve.com/"},
  "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "instructor": [{"@type": "Person", "name": "Samuel"}]}, "offers": next(g for g in json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S).group(1))['@graph'] if g['@type'] == 'Course')['offers']},
 {"@type": "FAQPage", "@id": URL + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in FAQ]}]}

# ---------- head, header, footer from the live page ----------
top = t[:t.index('<main')]; end = t[t.index('</main>') + 7:]
top = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>', top, count=1, flags=re.S)
old_t = html.unescape(re.search(r'<title>(.*?)</title>', t).group(1)); old_d = re.search(r'<meta name="description" content="([^"]*)"', t).group(1)
top = swap(top, (old_t, TITLE), (old_d, DESC), ('https://www.prepeve.com/tcf-canada-coaching', URL), ('french-online-coaching-prepeve.jpg', IMG))
CSS = '''<style id="delf">
/* one trainer card: a single wide card on computers */
@media(min-width:900px){.td.td-1{display:block}.td-1 .td-c{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:auto auto auto;grid-auto-flow:column;column-gap:56px;padding:32px 34px}
.td-1 .td-h{grid-area:1/1;margin-bottom:22px}.td-1 .td-h picture{flex-basis:120px;width:120px;height:120px}.art-body .td-1 .td-h h3{font-size:1.6rem}
.art-body .td-1 .td-c dl{grid-area:2/1;align-self:start}.td-1 .td-c>.btn{grid-area:3/1;align-self:end}
.td-1 .td-c>div:not(.td-h){grid-column:2}.art-body .td-1 .td-b{grid-area:3/2;margin:0;align-self:end}}
/* exam table: no column stands out */
.tc-e td:nth-child(2),.tc-e thead th:nth-child(2){background:none;color:var(--ink-2);font-weight:400}.tc-e thead th:nth-child(2){background:var(--bg-2);color:var(--ink);font-weight:700}
.sm{font-size:1rem;color:var(--muted)}
</style>
'''
i = top.rindex('</head>'); top = top[:i] + CSS + top[i:]
end = swap(end, (WA_OLD, WA), ('data-cta="sticky-wa-french-tutor"', 'data-cta="sticky-wa-delf-coaching"'), ('WhatsApp for French Classes<small>For Canada PR</small>', 'WhatsApp for DELF Classes<small>A1 to B2</small>'), ('French%20Online%20Coaching%20page', 'DELF%20Coaching%20page'))

# ---------- first screen ----------
first = cut('<div class="clean-top">', '</aside>\n</div>')
first = swap(first,
 ('<a href="/french-for-canada-pr">French for Canada PR</a> › TCF Canada coaching', '<a href="/online-french-classes">Online French classes</a> › DELF coaching'),
 ('<h1>TCF Canada Coaching Online: <span class="nb">One-to-One</span> Preparation for All Four Tests</h1>', '<h1>DELF Coaching Online: <span class="nb">One-to-One</span> Classes for A1, A2, B1 and B2</h1>'),
 ('style="--pos:71%;--h:205%"', 'style="--pos:100%;--h:100%"'),
 ('/assets/img/french-online-coaching-prepeve.jpg" alt="Online French coaching for TEF and TCF Canada - PrepEve"', f'/assets/img/{IMG}" alt="DELF online classes from A1 to B2 - PrepEve"'),
 ('PrepEve offers one-to-one live online TCF Canada coaching for Canada PR. <b>', 'PrepEve offers one-to-one live online DELF coaching, from A1 to B2. <b>'),
 ('You prepare for all four tests: listening and reading questions that get harder as you go, writing tasks with word limits, and a three-part speaking interview.', 'You prepare for all four papers of your DELF level (listening, reading, writing and speaking) with a native French trainer.'),
 ('aria-label="TCF Canada coaching fees"', 'aria-label="DELF coaching fees"'), ('<p>TCF Canada coaching fees in 2027</p>', '<p>DELF coaching fees in 2027</p>'),
 (WA_OLD, WA), ('tcf-canada-coaching', SLUG),
 ('data-intro="Hi PrepEve! I&#x27;d like to book a free French demo class."', 'data-intro="Hi PrepEve! I&#x27;d like to book a free French demo class for DELF."'),
 ('<h3>Start French for Canada PR</h3><p class="lb-sub">Book a free French demo class. A trainer checks your level and explains the path to NCLC 7.</p>', '<h3>Start preparing for DELF</h3><p class="lb-sub">Book a free French demo class. A trainer checks your level and tells you which DELF level to aim for.</p>'),
 ('I%27d%20like%20to%20know%20more%20about%20French%20classes%20for%20Canada%20PR.', 'I%27d%20like%20to%20know%20more%20about%20DELF%20classes.'))
form = re.search(r'<form\b.*?</form>', t, re.S).group(0); form2 = re.search(r'<form\b.*?</form>', first, re.S).group(0)
strip_alt = lambda f: re.sub(r'<p class="lb-alt">.*?</p>', '', f, flags=re.S); assert strip_alt(form) == strip_alt(form2)

# ---------- trainer: Samuel's card as it is ----------
sam = cut('<article class="td-c">', '</article>'); assert '<h3>Samuel</h3>' in sam and 'Ritika' not in sam
trainer = f'''<section class="trs" aria-labelledby="ftr-h">
<h2 id="ftr-h">Who is your DELF trainer?</h2>
<p class="td-in">Every class is one-to-one with Samuel, a native French speaker who prepares students for DELF.</p>
<div class="td td-1">
{sam}
</div>
</section>'''

covers = '''<section class="nr" aria-labelledby="covers">
<h2 id="covers">What does PrepEve's DELF coaching cover?</h2>
<p>Every DELF exam has the same four papers, whatever the level: listening, reading, writing and speaking. Each paper is marked out of 25. The recordings, texts and tasks get harder from A1 to B2, so you train for the papers of the level you choose.</p>
<dl class="cg-l">
<div><dt>Compréhension de l'oral (listening)<small>About 20 to 30 minutes</small></dt><dd>Questions on recordings: everyday announcements and conversations at the first levels, then interviews, news and talks.<span class="hw"><b>How we coach it:</b> You learn to catch the main point first, then the details, with recordings that get harder as you improve.</span></dd></div>
<div><dt>Compréhension des écrits (reading)<small>30 to 60 minutes</small></dt><dd>Questions on written texts, from signs and short messages at A1 to articles that argue a point of view at B2.<span class="hw"><b>How we coach it:</b> Timed practice, so that you find the answer in the text and do not guess.</span></dd></div>
<div><dt>Production écrite (writing)<small>30 to 60 minutes</small></dt><dd>A form and a short message at A1, two short texts at A2, your opinion in an essay, letter or article at B1, and a text that defends a position at B2.<span class="hw"><b>How we coach it:</b> You write to the length your level asks for, and your trainer marks every piece for task completion, coherence, vocabulary and grammar.</span></dd></div>
<div><dt>Production orale (speaking)<small>5 to 20 minutes, plus time to prepare</small></dt><dd>A guided conversation and a role-play at the first levels, your point of view at B1, and at B2 a short talk that you then defend in a debate.<span class="hw"><b>How we coach it:</b> Every part is rehearsed live with your trainer, including how to use the preparation time.</span></dd></div>
</dl>
<p>DELF is an official French diploma run by France Éducation international. PrepEve prepares you for it, and you take the exam at an approved centre.</p>
</section>'''

# ---------- fees: the same three choices ----------
fees = cut('<section class="co" id="fees"', '</section>')
fees = swap(fees, ("PrepEve's one-to-one TCF Canada coaching costs", "PrepEve's one-to-one DELF coaching costs"),
 ('Best if you are starting from zero and want one clear route to NCLC 7 for Canada PR.', 'Best if you are starting from zero and want one clear route to DELF B2.'),
 ('All four levels, taught in order. Then TCF Canada practice on the real task types and timing.', 'All four levels, taught in order. Then DELF practice on the exam’s task types and timing.'),
 ('<li>TCF Canada preparation</li>', '<li>DELF preparation</li>'), ('<li>Same TCF Canada preparation</li>', '<li>Same DELF preparation</li>'),
 ('Your trainer checks your level and plans your route to NCLC 7.', 'Your trainer checks your level and plans your route to the DELF level you need.'),
 ('Best if you already know some French, or want to try one level first.', 'Best if you already know some French, or need only one DELF level.'),
 ('Your trainer has 6 to 7 years of experience teaching French and preparing students for TEF and TCF Canada.', 'Your trainer is a native French speaker with 6 years of experience teaching French and preparing students for DELF.'),
 ('<b>Then you practise for TCF&nbsp;Canada</b><p>Once your French is strong enough, you practise listening and reading that get harder as you go, writing to word limits, and the three&#8209;part speaking interview under real timing.</p>', '<b>Then you practise for DELF</b><p>Once your French is strong enough for your level, you practise all four papers under real timing: listening, reading, writing to the length the exam asks for, and speaking with preparation time.</p>'),
 ('I%27d%20like%20to%20join%20the%20French%20programme.', 'I%27d%20like%20to%20join%20the%20French%20programme%20for%20DELF.'), ('tcf-canada-coaching', SLUG))
box = re.sub(r'<[^>]+>', ' ', fees); assert not re.search(r'Samuel|Ritika|TCF|TEF|NCLC|batch|exam fee', box)

level = f'''<section class="tx" aria-labelledby="level">
<h2 id="level">Which DELF level do you need?</h2>
<div class="tx-g">
<div class="tx-t">
<p>It depends on who will ask for it. Check the rule of your university, employer or government office first, then prepare for that level and not for a higher one.</p>
<p>Each level is a separate diploma. You can take B1 or B2 without taking A1 and A2 first.</p>
<p>DELF stops at B2. The next levels, C1 and C2, are a different diploma called DALF.</p>
<p>Not sure what your level is today? Your trainer checks it in the <a href="#enquiry">free class</a>.</p>
</div>
{table('DELF level by goal', ('Your goal', 'Level usually asked for'), (
 ('Study in France, in French', f"<b>B2</b> is the usual minimum for a bachelor's or master's. Some programmes ask for C1 ({ext('https://www.southafrica.campusfrance.org/french-requirements-tests', 'Campus France')})"),
 ('Canadian citizenship', f"<b>B1</b> or higher ({ext('https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=572', 'IRCC')})"),
 ('Canada PR (Express Entry)', 'DELF is <b>not accepted</b>. You need <a href="/tef-vs-tcf">TEF Canada or TCF Canada</a>'),
 ('Living in France', f"Since 1 January 2026: <b>A2</b> for a first multi-year card, <b>B1</b> for a first resident card, <b>B2</b> for naturalisation. Check which proofs are accepted ({ext('https://www.service-public.gouv.fr/particuliers/vosdroits/F34501?lang=en', 'cards')}, {ext('https://www.service-public.gouv.fr/particuliers/vosdroits/F11926?lang=en', 'nationality')})"),
 ('A first French certificate', '<b>A1</b> or <b>A2</b>')))}
</div>
</section>

<section class="tx" aria-labelledby="format">
<h2 id="format">DELF exam format and pass marks: A1, A2, B1 and B2</h2>
<div class="tx-g">
<div class="tx-t">
<p>To pass, you need <b>at least 50 points out of 100</b>, and <b>at least 5 out of 25 in each paper</b>. Under 5 in one paper, you do not get the diploma, even with a good total.</p>
<p>Listening, reading and writing are on the same day, in a room with other candidates. Speaking is on your own, in front of examiners.</p>
<p>The table is for DELF Tout public, the version for adults. See the official pages for {ext(FEI + 'a1', 'A1')}, {ext(FEI + 'a2', 'A2')}, {ext(FEI + 'b1', 'B1')} and {ext(FEI + 'b2', 'B2')}.</p>
</div>
{table('Time and length at each DELF level', ('', 'A1', 'A2', 'B1', 'B2'), (
 ('Listening<small>minutes, about</small>', '20', '25', '25', '30'), ('Reading<small>minutes</small>', '30', '30', '45', '60'), ('Writing<small>minutes</small>', '30', '45', '45', '60'),
 ('Words to write<small>at least</small>', '40', '2 × 60', '160', '250'), ('Speaking<small>minutes, about</small>', '5–7', '6–8', '15', '20'), ('Preparation<small>minutes</small>', '10', '10', '10', '30')), 'tc-n tc-e')}
</div>
</section>

<section class="tx" aria-labelledby="canada-pr">
<h2 id="canada-pr">Is DELF accepted for Canada PR?</h2>
<div class="tx-g">
<div class="tx-t">
<p><b>No.</b> For Express Entry, IRCC accepts only two French tests: TEF Canada and TCF Canada ({ext('https://www.canada.ca/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/documents/language-test.html', 'IRCC')}). A DELF diploma gives you no CRS points for French.</p>
<p>DELF can help later: IRCC accepts DELF B1 or higher as proof of French for Canadian citizenship.</p>
<p>If Canada PR is your goal, start with <a href="/tef-canada-coaching">TEF Canada coaching</a> or <a href="/tcf-canada-coaching">TCF Canada coaching</a> instead. If you want both, tell your trainer in the free class, so that you prepare in the right order.</p>
</div>
{table('DELF compared with TEF and TCF Canada', ('', 'DELF', 'TEF or TCF Canada'), (
 ('Canada PR (Express Entry)', 'Not accepted', '<b>Accepted</b>'), ('Canadian citizenship', 'B1 or higher', 'B1 or higher in listening and speaking'), ('Your result', 'Pass or fail at one level', 'A score in each skill'), ('Valid for', '<b>Life</b>', '2 years')))}
</div>
</section>'''

samples = f'''<section class="tx" aria-labelledby="samples">
<h2 id="samples">What do DELF writing and speaking tasks look like?</h2>
<p>These are our own practice examples, not real exam questions. In class you give your own answers, and your trainer corrects them with you.</p>
<div class="sq">
<h3>DELF A2 writing: a message to a friend (at least 60 words)</h3>
<p><span lang="fr"><b>Vous passez une semaine chez votre cousine à Nice. Écrivez un message à votre ami Lucas&nbsp;: racontez ce que vous avez fait et dites ce que vous avez aimé.</b></span><br>You are spending a week at your cousin's place in Nice. Write a message to your friend Lucas: tell him what you did and say what you liked.</p>
<div class="sq-g">
<div lang="fr"><p class="sq-l" lang="en">Sample answer in French ({NA2} words)</p>{A2}</div>
<details open id="sq-en"><summary class="sq-l">In English</summary>{A2EN}</details>
</div>
<script>if(innerWidth<641)document.getElementById('sq-en').open=false</script>
<h3>Why this answer works</h3>
<ul class="tk2">
<li>It does both parts of the task: what Priya did, and what she liked and why.</li>
<li>It uses the <i lang="fr">passé composé</i> for what happened (<i lang="fr">j’ai goûté</i>) and the <i lang="fr">imparfait</i> to describe (<i lang="fr">il faisait très beau</i>).</li>
<li>Time words keep it in order: <i lang="fr">hier matin, puis, le soir</i>.</li>
<li>The agreement is right: <i lang="fr">nous sommes allées</i>, because Priya and her cousin are both women.</li>
</ul>
</div>
<details class="fd"><summary><h3>DELF B1 writing: an article with your opinion (at least 160 words)</h3></summary><div class="fd-b">
<p><span lang="fr"><b>Le journal de votre ville demande&nbsp;: faut-il organiser une journée sans voiture chaque mois&nbsp;? Écrivez un article pour donner votre opinion, avec des exemples.</b></span> Your town's newspaper asks: should there be a car-free day every month? Write an article that gives your opinion, with examples.</p>
<p><b>Sample answer in French ({NB1} words)</b></p>
<div lang="fr">{B1}</div>
<p><b>How it is built:</b> the opinion comes in the first paragraph, then two reasons, one of them with a personal experience, then the other side, then a conclusion with a question for the reader. Link words such as <i lang="fr">d’abord, ensuite, bien sûr</i> and <i lang="fr">pour conclure</i> show the plan.</p></div></details>
<details class="fd"><summary><h3>DELF B2 writing: a formal letter that defends a position (at least 250 words)</h3></summary><div class="fd-b">
<p><span lang="fr"><b>La mairie veut fermer la bibliothèque de votre quartier pour faire des économies. Au nom des habitants, écrivez à la maire pour contester ce projet et proposer des solutions.</b></span> The town hall wants to close your local library to save money. On behalf of the residents, write to the mayor to challenge the plan and suggest solutions.</p>
<p><b>Sample answer in French ({NB2} words)</b></p>
<div lang="fr">{B2}</div>
<p><b>How it is built:</b> the reason for the letter, the other side's point and the answer to it, the long-term effect, three solutions, then a polite request. The tone stays formal from <i lang="fr">Madame la Maire</i> to the closing line. It uses B2 structures: <i lang="fr">pénaliserait</i> (conditional), <i lang="fr">à condition que la mairie leur donne</i> and <i lang="fr">avant que la décision ne soit prise</i> (subjunctive).</p></div></details>
<details class="fd"><summary><h3>DELF B2 speaking: your talk, then the debate</h3></summary><div class="fd-b">
<p>You get 30 minutes to prepare from a short text. You present and defend your point of view for 5 to 7 minutes, and then the examiner debates with you for 10 to 13 minutes. Do not summarise the text: say what question it raises and what you think. These phrases help:</p>
{talk((("Ce document soulève la question suivante : …", 'This document raises the following question: …'), ("J'aborderai d'abord …, puis …", 'I will first look at …, then …'), ('Prenons un exemple concret : …', "Let's take a concrete example: …"), ('Je ne partage pas tout à fait cet avis, car …', 'I do not quite share this view, because …'), ('Vous avez raison sur ce point ; cependant, …', 'You are right on this point; however, …'), ('Pour conclure, je dirais que …', 'To conclude, I would say that …')))}</div></details>
</section>'''

how = '''<section class="nr" aria-labelledby="how">
<h2 id="how">How do PrepEve's online DELF classes work?</h2>
<ol>
<li><strong>Free demo class.</strong> A trainer checks your level in each skill and asks why you need DELF, and by when.</li>
<li><strong>Your DELF level and your plan.</strong> You agree on the level to aim for, and your trainer plans your classes around your weakest paper.</li>
<li><strong>Live one-to-one classes.</strong> About 4–5 hours a week, at any time of day you choose, and every class is recorded.</li>
<li><strong>DELF practice.</strong> Listening and reading under real timing, writing to the length of your level, and the speaking exam rehearsed with preparation time.</li>
<li><strong>Book the exam.</strong> When your practice scores hold, you register at a DELF centre near you.</li>
</ol>
</section>'''

time_ = f'''<section class="tx" aria-labelledby="time-h">
<h2 id="time-h">How long does it take to prepare for DELF?</h2>
<div class="tx-g">
<div class="tx-t">
<p>In our experience, about 6 months from zero to B2, at about 4 to 5 hours a week. Some people need longer. You reach A1, A2 and B1 along the way. It depends on the French you already know and on how much you practise between classes.</p>
<h3>Can you pass DELF B2 in 3 months?</h3>
<p>From zero, do not plan on it: B2 asks you to defend a point of view in writing and in a debate. If you already have good B1 French, you need less time. Your trainer gives you an estimate in the free class.</p>
</div>
{table('Find your starting point', ('Your French now', 'What to choose'), (
 ('Complete beginner', '<b>Full programme</b>, or two instalments: A1 to B2, then DELF practice'), ('You need one or two levels', '<b>Level by level</b>: only the levels you need'),
 ('B1 done', '<b>One level</b>: B2. Ask in the free class about DELF B2 practice'), ('Already at your DELF level', '<b>Ask in the free class</b>: you mainly need DELF tasks and timing')))}
</div>
</section>

<section class="tx" aria-labelledby="ready">
<h2 id="ready">Are you ready to book DELF?</h2>
<p>Do not book on hope. We suggest you tick all six first:</p>
<ul class="rd">
<li>Your last two timed practice exams are above <b>60 out of 100</b>. The pass mark is 50, so leave yourself a margin.</li>
<li>No paper is close to the minimum of 5 out of 25.</li>
<li>You reach the word count of your level with a few minutes left to check your text.</li>
<li>You can use the preparation time to write a short plan, not full sentences.</li>
<li>Your ID is valid, and your name is written the same way on your registration.</li>
<li>The exam date and the time for results fit your deadline.</li>
</ul>
<p>Not sure? <a href="#enquiry">Book a free class</a> and let a trainer check your level.</p>
</section>'''

more = f'''<section class="lc" aria-labelledby="lc-h">
<h2 id="lc-h">More about our DELF coaching</h2>
<details class="fd"><summary><h2 id="glance">DELF coaching at a glance</h2></summary><div class="fd-b"><p>PrepEve offers one-to-one live online DELF coaching for A1, A2, B1 and B2. You prepare for all four papers: listening, reading, writing and speaking. Your trainer is Samuel, a native French speaker with 6 years of teaching experience. Classes run about 4–5 hours a week at times you choose, every class is recorded, and your first class is a free demo. In 2027, fees are {FULL} for the full A1 to B2 programme, two instalments of {HALF}, or {LEVEL} for each level.</p>
<dl class="keyfacts">
<dt>Course</dt><dd>DELF exam preparation, A1 to B2</dd>
<dt>Format</dt><dd>One-to-one live online classes; every class recorded</dd>
<dt>Class size</dt><dd>One student: you and your trainer</dd>
<dt>Trainer</dt><dd>Samuel (native French speaker, 6 years, A1–C1, DELF/TEF/TCF)</dd>
<dt>Papers covered</dt><dd>Compréhension de l'oral, compréhension des écrits, production écrite, production orale</dd>
<dt>Weekly time</dt><dd>About 4–5 hours a week, at any time of day</dd>
<dt>First class</dt><dd>Free demo class with a level check</dd>
<dt>Fees</dt><dd>{FULL} for A1 to B2 (one-time), 2 × {HALF}, or {LEVEL} per level</dd>
</dl></div></details>
<details class="fd"><summary><h2 id="one-to-one">Is one-to-one DELF coaching better than a group class?</h2></summary><div class="fd-b"><p>For most working adults with an exam date, yes. Speaking and writing are half of your DELF marks, and both improve with regular correction of your own work. Every PrepEve class is one-to-one.</p>
<div class="tbl-wrap"><table class="cmp cmp-fit"><caption class="sr-only">One-to-one DELF coaching compared with a group class</caption><thead><tr><th scope="col"></th><th scope="col">One-to-one (PrepEve)</th><th scope="col">Group class</th></tr></thead><tbody>
<tr><th scope="row">Students per class</th><td>1</td><td>Usually several students</td></tr>
<tr><th scope="row">Your speaking time</th><td>Most of the class</td><td>A few minutes, shared</td></tr>
<tr><th scope="row">Pace</th><td>Set by your level and progress</td><td>Set by the group</td></tr>
<tr><th scope="row">Class times</th><td>Any time of day you choose</td><td>Fixed timings</td></tr>
<tr><th scope="row">DELF writing and speaking</th><td>Your own answers corrected in class</td><td>A few answers corrected, shared across the group</td></tr>
<tr><th scope="row">Missed class</th><td>Recorded, and you book another time</td><td>The group moves on</td></tr>
</tbody></table></div></div></details>
<details class="fd"><summary><h2 id="results">DELF validity and retakes</h2></summary><div class="fd-b"><p><b>Validity:</b> a DELF diploma is valid for life.</p>
<p><b>Retakes:</b> if you do not pass, you can register again once you have received your results.</p>
<p><b>Next level:</b> the levels are independent, so you can go on to the next one when you are ready.</p></div></details>
</section>'''

faq = '<section class="fq" aria-labelledby="faq">\n<h2 id="faq">Frequently asked questions</h2>\n<div class="faq">' + ''.join(det(q, a) for q, a in FAQ[:6]) + '<details class="fq-m"><summary>6 more questions</summary><div class="faq">' + ''.join(det(q, a) for q, a in FAQ[6:]) + '</div></details></div>\n</section>'
last = f'''<section class="endcta" aria-labelledby="end-h">
<h2 id="end-h">Start DELF preparation with a free class</h2>
<p>A trainer runs a live one-to-one class, checks your level and gives you a realistic plan for the DELF level you need. We confirm your slot on WhatsApp.</p>
<div class="btn-row"><a href="/book-demo-french" class="btn btn-primary" data-cta="{SLUG}-end">Book My Free French Class</a><a href="https://wa.me/919877714284?text=Hi%20PrepEve%21%20I%20would%20like%20DELF%20coaching." class="btn btn-ghost" data-cta="{SLUG}-end-whatsapp" target="_blank" rel="noopener">Ask Us on WhatsApp</a></div>
</section>

<section class="related" aria-labelledby="rel-h"><h2 id="rel-h">Related pages</h2><div class="grid g3">''' + ''.join(f'<a href="{u}" class="card card-hover"><h3>{h}</h3><p>{p}</p></a>' for u, h, p in (
 ('/online-french-classes', 'Online French classes', 'One-to-one, for any goal, A1 to C1.'), ('/french-online-coaching', 'French classes for Canada PR', 'Beginner to NCLC 7 for TEF and TCF Canada.'), ('/tef-vs-tcf', 'TEF vs TCF Canada', 'Which French test to take for Canada.'),
 ('/tef-canada-coaching', 'TEF Canada coaching', 'One-to-one, all four tests.'), ('/tcf-canada-coaching', 'TCF Canada coaching', 'One-to-one, all four tests.'), ('/french-for-working-professionals', 'French for working professionals', 'Learn around a full-time job.'))) + f'''</div></section>

<p class="meta-line">Last updated: {DAY} · Written by the <a href="/about">PrepEve team</a></p>
</article>
</div>
''' + cut('<script>\n/* Links to a folded part open it */', '</script>') + '\n</main>'
page = top + '<main id="main" class="art">\n<div class="wrap">\n<article class="art-body">\n' + '\n\n'.join((first, trainer, covers, fees, level, samples, how, time_, more, faq, last)) + end
body = re.sub(r'<[^>]+>', ' ', page[page.index('<main'):page.index('</main>')])
assert not re.search(r'\bbatch|guarantee|exam fee|Ritika', body, re.I), re.search(r'.{40}(\bbatch|guarantee|exam fee|Ritika).{40}', body, re.I)
os.makedirs(OUT); open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
shutil.copyfile(os.path.join(HERE, 'delf', IMG), os.path.join(R, 'assets/img', IMG))

# ---------- sitemap, llms.txt, links ----------
def edit(f, *pairs):
    f = os.path.join(R, f); s = open(f, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:80]); s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)
s = open(os.path.join(R, 'sitemap.xml'), encoding='utf-8').read(); line = re.search(r'  <url><loc>https://www\.prepeve\.com/tcf-canada-coaching</loc>.*?</url>\n', s).group(0)
edit('sitemap.xml', (line, line + f'  <url><loc>{URL}</loc><lastmod>{ISO}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n'))
s = open(os.path.join(R, 'llms.txt'), encoding='utf-8').read(); line = re.search(r'- \[[^\n]*\(https://www\.prepeve\.com/tcf-canada-coaching\)\n', s).group(0)
edit('llms.txt', (line, line + f'- [DELF Classes Online: 1-on-1 Coaching for A1 to B2]({URL})\n'))
edit('online-french-classes/index.html', ('<div>Yes. Samuel prepares students for DELF as well', '<div>Yes. Samuel prepares students for <a href="/delf-coaching">DELF</a> as well'),
     ('<li><strong>DELF candidates</strong>', '<li><strong><a href="/delf-coaching">DELF candidates</a></strong>'), ('your trainer plans your classes around it. Taking DELF,', 'your trainer plans your classes around it. Taking <a href="/delf-coaching">DELF</a>,'))
print(f'built /{SLUG}: sample words A2 {NA2}, B1 {NB1}, B2 {NB2}; title {len(TITLE)}, description {len(DESC)}')

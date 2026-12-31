#!/usr/bin/env python3
"""PUBLISHED 1 January 2027 (PR 388), do not run again. Low-view pages, group B: other English tests and country guides (HELD, not published).
Adds, page by page, the answers people search for on Google and the page did not give: one or two new sections, new
questions (visible list and page data together), a link to the official source and links to related PrepEve pages.
Titles, H1, descriptions, existing text, forms, prices and pictures are not touched. Safe to run twice.
Usage: python3 -I low-pages-b.py <site folder>"""
import html, json, os, re, sys
R = sys.argv[1]
DAY, ISO = '1 January 2027', '2027-01-01'          # shown as "Last updated", and used in the page data and the sitemap

HA = 'https://immi.homeaffairs.gov.au/help-support/meeting-our-requirements/english-language'
IRCC_EE = 'https://www.canada.ca/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/documents/language-test.html'
IRCC_PGWP = 'https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/work/after-graduation/eligibility/language-results.html'


def out(url, text): return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'
def src(*links): return '<p><strong>Official source:</strong> ' + ' · '.join(out(*x) for x in links) + '. Checked December 2026.</p>'
def table(caption, head, rows):
    h = ''.join(f'<th scope="col">{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<th scope="row">{c}</th>' if i == 0 else f'<td>{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap"><table class="cmp"><caption>{caption}</caption><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


# page: list of (new section id, short name for "On this page", id of the section it goes in front of, html), list of (question, answer)
P = {}

P['celpip-exam-fee'] = ([
    ('city-fee', None, 'cancel',
     '<h2 id="city-fee">CELPIP fee in Bangalore, Mumbai, Delhi and other cities</h2>'
     '<p>The CELPIP-General fee is the same in every Indian city we checked: ₹15,500. Only the centres and the dates change. These are centres listed on celpip.ca in December 2026:</p>'
     + table('CELPIP centres and fee by city in India', ['City', 'Centres listed by CELPIP', 'CELPIP-General fee'], [
         ['Bangalore (Bengaluru)', 'Prometric in Whitefield, The English Advantage, Pear Academy', '₹15,500'],
         ['Mumbai', 'The English Advantage in Malad West, Prometric in Goregaon West', '₹15,500'],
         ['Pune', 'iConcept Technologies in Pimple Saudagar', '₹15,500'],
         ['New Delhi', 'IGI Infotech in Nehru Place, OSS Education in Wazirpur, CPS Global in Janakpuri', '₹15,500'],
         ['Kolkata, Hyderabad, Ahmedabad', 'See the city page on celpip.ca', '₹15,500']])
     + '<p>To book, sign in to your CELPIP account, choose India and your city, then pick an open date. If your city has no date, look at the next nearest one, since the fee was the same in every city we checked.</p>'
     + src(('https://www.celpip.ca/country/india/', 'CELPIP test centres and dates in India'))),
    ('pay-change', None, 'includes',
     '<h2 id="pay-change">CELPIP payment methods, rescheduling and remark</h2>'
     '<p>You can pay for CELPIP in India by RuPay card, UPI, net banking or wallet, as well as by international card. Here is what CELPIP says about paying, moving your date and asking for a remark:</p>'
     + table('CELPIP payment, rescheduling, remark and score report rules', ['What you want to do', 'What CELPIP says'], [
         ['Pay in India', 'CC Avenue takes RuPay cards, UPI, net banking, wallets and EMI from Indian banks. International cards such as Visa and Mastercard go through Stripe'],
         ['Reschedule to another date', 'CELPIP’s contact page says the first transfer is free and later ones cost CA$50 plus tax. Its India page lists CA$50 plus tax, so ask CELPIP which one applies to you'],
         ['Cancel from India', 'The notice for a 50% refund is not the same at every centre: some centre pages say seven calendar days, others say nine. Cancel at least nine days before to be safe'],
         ['Ask for a score remark (re-evaluation)', 'Apply in your CELPIP account within 6 months of the test. The fee depends on how many skills you choose. For Writing and Speaking you get it back if that level goes up. The answer takes about 1 to 2 weeks'],
         ['Get your score report', 'Download the official PDF from your CELPIP account. CELPIP has stopped sending printed reports'],
         ['Take the test again', 'A retake is a new booking, so you pay the full fee again']])
     + src(('https://www.celpip.ca/about-us/contact-us/', 'CELPIP contact page'), ('https://www.celpip.ca/take-celpip/policies-forms/', 'CELPIP policies and forms'))),
    ('vs-pte', None, 'book',
     '<h2 id="vs-pte">Which costs less: CELPIP, PTE Core or IELTS?</h2>'
     '<p>CELPIP-General has the lowest fee in India of the three English tests IRCC accepts for Express Entry.</p>'
     + table('Fees in India for the English tests accepted for Canada PR', ['Test', 'Fee in India', 'How you take it'], [
         ['CELPIP-General', '₹15,500', 'All four skills on computer'],
         ['PTE Core', '₹18,900 (reported to rise to ₹20,000 from 4 January 2027)', 'All four skills on computer'],
         ['IELTS General Training', '₹20,900', 'On computer, with Speaking face to face']])
     + '<p>See the <a href="/pte-exam-fee">PTE exam fee in India</a> and <a href="/pte-core-vs-ielts-general">PTE Core vs IELTS General</a> before you decide on price alone.</p>')],
    [('What is the CELPIP fee in Bangalore, Mumbai and Delhi?', '₹15,500 for CELPIP-General in all three cities, according to the city pages on celpip.ca in December 2026. The fee is the same; only the centres and dates differ.'),
     ('How can I pay for CELPIP in India?', 'CELPIP uses CC Avenue in India, which takes RuPay cards, UPI, net banking, wallets and EMI from Indian banks. International cards such as Visa and Mastercard are taken through Stripe.'),
     ('Can I reschedule my CELPIP test?', 'Yes. CELPIP’s contact page says the first transfer is free and later ones cost CA$50 plus tax, while its India page lists CA$50 plus tax. Ask CELPIP before you move your date.')])

P['celpip'] = ([], [
    ('Is CELPIP-G the same as CELPIP-General?', 'Yes. CELPIP-G is the short name for CELPIP-General. You may see a 2014 date next to it because Canada’s citizenship rules use a different score for tests taken up to 31 March 2014. If you book today, you take the current CELPIP-General.')])

P['celpip-vs-ielts'] = ([
    ('in-india', 'CELPIP vs IELTS in India', 'mistakes',
     '<h2 id="in-india">CELPIP vs IELTS in India: fee, cities and results</h2>'
     '<p>In India, CELPIP costs less and IELTS runs in more cities. For Express Entry a CLB level earns the same points whichever test you take, so compare the two on what you need:</p>'
     + table('CELPIP-General and IELTS General Training for candidates in India', ['', 'CELPIP-General', 'IELTS General Training'], [
         ['Fee in India', '₹15,500', '₹20,900'],
         ['Cities', 'A smaller list, including Bangalore, Mumbai, Pune, Delhi, Chandigarh, Hyderabad and Chennai', 'More cities, through IDP'],
         ['Results', '3 to 4 business days', 'Usually 1 to 5 days'],
         ['Score for CLB 9', '9 in each skill', 'Listening 8.0; Reading, Writing and Speaking 7.0'],
         ['Score for CLB 10', '10 in each skill', 'Listening 8.5, Reading 8.0, Writing and Speaking 7.5'],
         ['On paper', 'No, computer only', 'Only the Writing answers, if you choose to write by hand'],
         ['Australian visas', 'Accepted for tests from 7 August 2025', 'Accepted']])
     + '<p><strong>Which has the harder CLB 9?</strong> CELPIP asks for the same level, 9, in all four skills. IELTS asks for 8.0 in Listening and 7.0 in the rest. If Listening is your weak skill, compare that score first in a practice test of each. For the full level-by-level match, see the <a href="/celpip-score-chart">CELPIP score chart</a>.</p>'
     + src(('https://www.celpip.ca/country/india/', 'CELPIP centres in India'), (IRCC_EE, 'IRCC language test results')))],
    [('What is CELPIP 9 in IELTS?', 'CELPIP 9 is CLB 9. In IELTS General Training, CLB 9 means 8.0 in Listening and 7.0 in Reading, Writing and Speaking.'),
     ('Is CELPIP cheaper than IELTS in India?', 'Yes. CELPIP-General costs ₹15,500 in India and IELTS General Training costs ₹20,900 (checked December 2026).'),
     ('Can I take CELPIP in Bangalore or Mumbai?', 'Yes. In December 2026, celpip.ca listed centres in both cities, at the same ₹15,500 fee as the rest of India. Check the site for open dates before you plan around it.')])

P['toefl-score-chart'] = ([
    ('out-of-120', None, 'all-tests',
     '<h2 id="out-of-120">TOEFL marks out of 120, read one by one</h2>'
     '<p>On the old TOEFL scale, full marks are 120, with 30 for each of the four sections. Until January 2028, reports still show a comparable total out of 120 beside the new 1 to 6 score. ETS places 95 or more at C1 level and 72 or more at B2, so 95 and above is a strong score. Find the total you have, or the one your university asks for:</p>'
     + table('What common TOEFL totals out of 120 mean', ['Score out of 120', 'New 1–6 score', 'CEFR level', 'IELTS (ETS older table)'], [
         ['120', '6', 'C2', '9.0'], ['118', '6', 'C2', '9.0'], ['115', '6', 'C2', '8.5'], ['110', '5.5', 'C1', '8.0'], ['108', '5.5', 'C1', '7.5'],
         ['102', '5', 'C1', '7.5'], ['100', '5', 'C1', '7.0'], ['95', '5', 'C1', '7.0'], ['90', '4.5', 'B2', '6.5'], ['88', '4.5', 'B2', '6.5'],
         ['80', '4', 'B2', '6.5'], ['78', '4', 'B2', '6.0'], ['72', '4', 'B2', '6.0'], ['60', '3.5', 'B1', '6.0']])
     + '<p>The IELTS column uses ETS’s table for tests before 21 January 2026, so a few totals sit half a band away from the new chart above. Not sure which test to send? Read <a href="/toefl-vs-ielts">TOEFL vs IELTS</a>.</p>'
     + src(('https://www.ets.org/toefl/institutions/ibt/score-scale-update.html', 'ETS, TOEFL iBT score scale 1 to 6')))],
    [('What is a good TOEFL score out of 120?', '95 or more is C1 level on ETS’s scale, which is a strong score. 72 to 94 is B2. Your university’s own minimum is the number that counts.'),
     ('What are the full marks in TOEFL?', '120 on the old scale, with 30 for each of the four sections. On the new scale the top score is 6.'),
     ('What is 90 out of 120 in TOEFL?', 'About 4.5 on the new scale, which is B2 level. ETS’s older table compares 79 to 93 with IELTS 6.5.')])

P['toefl'] = ([
    ('time-marks', 'Time and total marks', 'who',
     '<h2 id="time-marks">How long is the TOEFL iBT, and what is it marked out of?</h2>'
     '<p>The TOEFL iBT takes about two hours. Since 21 January 2026 each section and the overall result are scored from 1 to 6. Until January 2028 your report also shows a comparable total out of 120.</p>'
     + table('TOEFL iBT sections, time and marks (tests from 21 January 2026)', ['Section', 'What you do', 'About how long', 'Marks'], [
         ['Reading', 'Complete words, read everyday texts, read an academic passage', '18 to 27 minutes', '1 to 6'],
         ['Listening', 'Choose a reply; follow conversations, announcements and short talks', '18 to 27 minutes', '1 to 6'],
         ['Writing', 'Build sentences, write an email, join an academic discussion', '23 minutes', '1 to 6'],
         ['Speaking', 'Repeat sentences you hear, answer interview questions', '8 minutes', '1 to 6']])
     + '<p>Reading and Listening adjust to your level, so the number of questions can vary. For each new task, see <a href="/toefl-2026-changes">what changed in the TOEFL in 2026</a>. To read your result, use the <a href="/toefl-score-chart">TOEFL score chart</a>.</p>'
     + src(('https://www.in.ets.org/content/dam/ets-org/pdfs/toefl/toefl-ibt-test-overview.pdf', 'ETS, updated TOEFL iBT test overview')))],
    [('How long is the TOEFL iBT test?', 'About two hours, including setup. ETS suggests planning about two and a half hours once you add check-in.'),
     ('What are the total marks in TOEFL iBT?', 'The top score is 6 on the scale used since 21 January 2026. The older total was 120, with 30 for each section, and reports show a comparable total out of 120 until January 2028.'),
     ('Are TOEFL and TOEFL iBT the same test?', 'Usually, yes. iBT means internet-based test, and it is the version universities normally mean when they ask for a TOEFL score. If your form names a different TOEFL test, ask the university before you book.')])

P['toefl-vs-ielts'] = ([
    ('accepted', 'Which is more accepted?', 'format',
     '<h2 id="accepted">Which is more accepted, TOEFL or IELTS?</h2>'
     '<p>For university admission, both are widely accepted, including in Europe. For visas, IELTS works in more places. Here is how it looks country by country:</p>'
     + table('Where TOEFL and IELTS are accepted', ['Country', 'University admission', 'Visa or PR'], [
         ['USA', 'Many universities take both', 'No separate English test score for the student visa'],
         ['Canada', 'Many universities take both', 'Express Entry and the post-graduation work permit: IELTS General Training counts, TOEFL does not'],
         ['UK', 'Many universities take both', 'TOEFL is not on the approved list for visas; IELTS for UKVI is'],
         ['Europe', 'Each university decides; many take both', 'Check the immigration office of the country'],
         ['Ireland', 'Each college decides', 'Study visa: both listed, with IELTS Academic 5.0 or TOEFL iBT 61 for degree courses'],
         ['Australia', 'Many universities take both', 'Both accepted. For TOEFL you must choose “Taking TOEFL for Australia” when you register'],
         ['New Zealand', 'Each provider decides', 'Skilled Migrant visa: IELTS 6.5 or TOEFL iBT 79, taken at a test centre']])
     + '<p>If one application needs a visa test and another needs only admission, IELTS often covers both. More detail: <a href="/ielts-for-ireland">IELTS for Ireland</a> and <a href="/australia-pr-english-test">English tests for Australia PR</a>.</p>'
     + src(('https://www.gov.uk/guidance/prove-your-english-language-abilities-with-a-secure-english-language-test-selt', 'GOV.UK approved tests'), (HA, 'Australian Home Affairs'), (IRCC_EE, 'IRCC')))],
    [('Is TOEFL or IELTS more accepted in Europe?', 'Universities in Europe commonly accept both. Each university decides, and sometimes each course, so check the programme page before you book.'),
     ('Is IELTS or TOEFL better for Canada?', 'For university admission, many Canadian universities accept both. For the post-graduation work permit and Express Entry you need a test IRCC lists, such as IELTS General Training. TOEFL is not one of them.'),
     ('Do UK universities prefer IELTS or TOEFL?', 'There is no single rule. Each university lists the tests and scores it accepts. If your visa needs an approved test, IELTS for UKVI is on the list and TOEFL is not.')])

P['duolingo-english-test'] = ([
    ('levels', 'What the scores mean', 'prepare',
     '<h2 id="levels">What does your Duolingo English Test score mean?</h2>'
     '<p>The total is 160 and there is no passing score. Duolingo matches its scores to the CEFR, the scale many universities use:</p>'
     + table('Duolingo English Test scores, CEFR levels and IELTS', ['Duolingo score', 'CEFR level', 'About the same as IELTS'], [
         ['155–160', 'C2', '8.0 to 9.0'], ['130–150', 'C1', '7.0 to 8.0'], ['100–125', 'B2', '5.5 to 6.5'], ['60–95', 'B1', '5.5 or lower']])
     + '<p>These are Duolingo’s own comparisons. For each score step and the test fee, see the <a href="/duolingo-english-test-fee-score-chart">Duolingo fee and IELTS score chart</a>.</p>'
     + src(('https://englishtest.duolingo.com/institutions/scores', 'Duolingo English Test scores'))),
    ('canada-det', 'Duolingo for Canada', 'prepare',
     '<h2 id="canada-det">Can you use the Duolingo English Test for Canada?</h2>'
     '<p>Yes for admission, if your university or college lists it. No for immigration. In Canada each school sets the level of English it needs, so the same score can be enough at one school and not at another. Later, for a post-graduation work permit or Canada PR, you will need a test IRCC lists, such as IELTS General Training, CELPIP-General or PTE Core. See <a href="/ielts-score-for-canada-student-visa">English scores for a Canada student visa</a>.</p>'
     + src(('https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/applying-school-international-student.html', 'Canada.ca, applying to schools in Canada')))],
    [('What is the passing score in the Duolingo English Test?', 'There is no passing score. The test is marked from 10 to 160, and each university sets the minimum it wants.'),
     ('Is the Duolingo English Test accepted in Canada?', 'Many Canadian universities and colleges accept it for admission, and each school decides. IRCC does not accept it for the post-graduation work permit or for Express Entry.')])

P['pte'] = ([
    ('duration', 'How long is the PTE exam?', 'scoring',
     '<h2 id="duration">How long is the PTE exam?</h2>'
     '<p>Both versions take about two hours, in one sitting. PTE Core has 19 question types and PTE Academic has 22, so the time in each part is different:</p>'
     + table('PTE Core and PTE Academic: time and question types', ['Part', 'PTE Core', 'PTE Academic'], [
         ['Speaking and Writing', '50 to 65 minutes, 7 question types', '76 to 84 minutes, 9 question types'],
         ['Reading', '27 to 37 minutes, 5 question types', '23 to 30 minutes, 5 question types'],
         ['Listening', '22 to 37 minutes, 7 question types', '31 to 39 minutes, 8 question types']])
     + '<p>In PTE Core, the Speaking and Writing part has Read Aloud, Repeat Sentence, Describe Image, Respond to a Situation, Answer Short Question, Summarize Written Text and Write Email. There is no essay. For PTE Academic, see <a href="/pte-question-types">all 22 PTE question types</a>. To turn a PTE Core score into a CLB level, use the <a href="/pte-core-clb-calculator">PTE Core to CLB calculator</a>.</p>'
     + src(('https://www.pearsonpte.com/pte-core/test-format/', 'Pearson, PTE Core test format')))],
    [('How long is the PTE exam?', 'About two hours for both PTE Academic and PTE Core, taken in one sitting on a computer.'),
     ('What is the full form of PTE Core?', 'Pearson Test of English Core. It tests everyday English and is the PTE version IRCC accepts for Canada PR.'),
     ('Does PTE Core have an essay?', 'No. In PTE Core you write a summary and an email. The essay is in PTE Academic.')])

P['pte-vs-ielts'] = ([
    ('score-match', 'PTE and IELTS scores compared', 'choose',
     '<h2 id="score-match">PTE score vs IELTS band: how do they compare?</h2>'
     '<p>In Pearson’s comparison from July 2025, IELTS 7.0 matches PTE Academic 63 to 70, and IELTS 6.5 matches 55 to 62. These are overall scores:</p>'
     + table('IELTS bands and matching PTE Academic scores (Pearson, July 2025)', ['IELTS', 'PTE Academic', 'IELTS', 'PTE Academic'], [
         ['8.5', '86–89', '6.5', '55–62'], ['8.0', '79–85', '6.0', '47–54'], ['7.5', '71–78', '5.5', '39–46'], ['7.0', '63–70', '5.0', '31–38']])
     + '<p>This chart is for PTE Academic only. PTE Core is compared through CLB levels: see <a href="/pte-core-vs-ielts-general">PTE Core and IELTS General scores side by side</a>.</p>'),
    ('computer', 'Computer IELTS vs PTE', 'rewards',
     '<h2 id="computer">IELTS on computer vs PTE: what is still different?</h2>'
     '<p>Both now happen on a computer at a test centre, so the screen is no longer the main difference. Three things still are:</p>'
     '<ul><li><strong>Who hears you speak.</strong> IELTS Speaking is a talk with an examiner, even when the rest is on computer. In PTE you speak into a microphone and a computer scores you.</li>'
     '<li><strong>Time.</strong> PTE takes about two hours. IELTS takes about 2 hours 45 minutes.</li>'
     '<li><strong>Mixed tasks.</strong> One PTE task can count for two skills. IELTS marks each skill on its own.</li></ul>')],
    [('Are IELTS and PTE the same?', 'No. Both test Listening, Reading, Writing and Speaking, but they are run by different organisations, marked in different ways and scored on different scales: 0 to 9 for IELTS and 10 to 90 for PTE.'),
     ('What is the full form of IELTS and PTE?', 'IELTS is the International English Language Testing System. PTE is the Pearson Test of English.'),
     ('Is PTE or IELTS better for the USA or the UK?', 'For the USA, take the one your universities list; many accept both. For the UK, universities often accept both, but a visa that needs an approved test asks for IELTS for UKVI or PTE Academic UKVI, not the standard versions.')])

P['pte-core-vs-ielts-general'] = ([
    ('side-by-side', 'Scores side by side', 'choose',
     '<h2 id="side-by-side">PTE Core vs IELTS General: score chart by CLB level</h2>'
     '<p>For CLB 9, you need 82 in Listening, 78 in Reading, 88 in Writing and 84 in Speaking in PTE Core. In IELTS General Training the same level is 8.0, 7.0, 7.0 and 7.0. Minimum score in each skill:</p>'
     + table('Minimum PTE Core and IELTS General Training scores for each CLB level (Listening / Reading / Writing / Speaking)', ['CLB level', 'PTE Core (L / R / W / S)', 'IELTS General Training (L / R / W / S)'], [
         ['CLB 10', '89 / 88 / 90 / 89', '8.5 / 8.0 / 7.5 / 7.5'], ['CLB 9', '82 / 78 / 88 / 84', '8.0 / 7.0 / 7.0 / 7.0'],
         ['CLB 8', '71 / 69 / 79 / 76', '7.5 / 6.5 / 6.5 / 6.5'], ['CLB 7', '60 / 60 / 69 / 68', '6.0 / 6.0 / 6.0 / 6.0'],
         ['CLB 6', '50 / 51 / 60 / 59', '5.5 / 5.0 / 5.5 / 5.5'], ['CLB 5', '39 / 42 / 51 / 51', '5.0 / 4.0 / 5.0 / 5.0']])
     + '<p>Look at Writing. PTE Core asks for 88 at CLB 9 and 90, the top of its scale, at CLB 10. In IELTS that step is 7.0 to 7.5. In Listening it is IELTS that jumps, from 7.5 at CLB 8 to 8.0 at CLB 9. So your weaker skill can decide which test suits you. Enter your own scores in the <a href="/pte-core-clb-calculator">PTE Core to CLB calculator</a>.</p>'
     + src((IRCC_EE, 'IRCC, language test results for Express Entry'), (IRCC_PGWP, 'IRCC, language levels by test')))],
    [('What PTE Core score is CLB 9?', 'At least 82 in Listening, 78 in Reading, 88 in Writing and 84 in Speaking.'),
     ('What is IELTS General 7 in PTE Core?', 'It depends on the skill. IELTS 7.0 is CLB 9 in Reading, Writing and Speaking, which is 78, 88 and 84 in PTE Core. In Listening, 7.0 is CLB 7, which starts at 60.')])

P['pte-score-australia-pr'] = ([
    ('celpip-points', None, 'points',
     '<h2 id="celpip-points">CELPIP scores for the same Australia PR points</h2>'
     '<p>Australia has accepted CELPIP-General since 7 August 2025. For Superior English you need 10 in Listening, 10 in Reading, 12 in Writing and 10 in Speaking.</p>'
     + table('CELPIP-General minimums for Australian visas (tests from 7 August 2025)', ['English level', 'Listening', 'Reading', 'Writing', 'Speaking', 'Points'], [
         ['Competent', '7', '7', '7', '7', '0'], ['Proficient', '9', '8', '10', '8', '10'], ['Superior', '10', '10', '12', '10', '20']])
     + '<p>Writing is the hard part here too: 12 is the highest CELPIP level. You must sit the test at a test centre, because Home Affairs does not accept online versions taken at home. To compare all three tests, see <a href="/australia-pr-english-test">English tests for Australia PR</a>.</p>'
     '<p><strong>From 1 July 2027 the points change.</strong> For applications made from that date, Superior English gives 40 points and Proficient gives 20. The <a href="/australia-pr-points-calculator">points calculator page</a> shows the old and new points side by side.</p>'
     + src((HA + '/superior-english', 'Home Affairs, Superior English'), (HA + '/proficient-english', 'Proficient English'), (HA + '/competent-english', 'Competent English')))],
    [('What CELPIP score gives 20 points for Australia PR?', 'For tests from 7 August 2025: at least 10 in Listening, 10 in Reading, 12 in Writing and 10 in Speaking. That is Superior English.'),
     ('Which PTE test is required for Australia PR?', 'PTE Academic, taken at a test centre. PTE Core is not on the Home Affairs list; it is used for Canada.')])

P['australia-pr-english-test'] = ([
    ('scores-table', 'IELTS, PTE and CELPIP scores', 'choose',
     '<h2 id="scores-table">IELTS, PTE and CELPIP scores for Australia PR</h2>'
     '<p>For Proficient English, which gives 10 points, you need 7.0 in each skill in IELTS. In PTE Academic you need 58, 59, 69 and 76, and in CELPIP-General 9, 8, 10 and 8. These are the Home Affairs minimums for tests taken from 7 August 2025:</p>'
     + table('Minimum scores for each English level, in Listening / Reading / Writing / Speaking order', ['English level', 'IELTS (each skill)', 'PTE Academic (L / R / W / S)', 'CELPIP-General (L / R / W / S)', 'Points until 30 June 2027'], [
         ['Competent', '6.0', '47 / 48 / 51 / 54', '7 / 7 / 7 / 7', '0'], ['Proficient', '7.0', '58 / 59 / 69 / 76', '9 / 8 / 10 / 8', '10'], ['Superior', '8.0', '69 / 70 / 85 / 88', '10 / 10 / 12 / 10', '20']])
     + '<p>Home Affairs also lists C1 Advanced, LANGUAGECERT Academic, the Michigan English Test, OET and TOEFL iBT. Tests taken online at home are not accepted. For how one low skill changes your level, see <a href="/pte-score-australia-pr">PTE score for Australia PR</a>.</p>'
     + src((HA, 'Home Affairs, English language visa requirements'))),
    ('easiest', 'Easiest test from India', 'prepeve',
     '<h2 id="easiest">Which is the easiest English test for Australia from India?</h2>'
     '<p>No test is the easiest for everyone, because each one is set to the same English level. The better question is where your weakest skill can reach the score:</p>'
     '<ul><li><strong>You speak well to a person, but freeze with a microphone:</strong> look at IELTS first.</li>'
     '<li><strong>You type fast and speak at a steady pace:</strong> look at PTE Academic first. Note that it asks for 76 in Speaking for Proficient.</li>'
     '<li><strong>You are used to Canadian English, or also plan for Canada:</strong> look at CELPIP-General. Note that it asks for 10 in Writing for Proficient.</li></ul>'
     '<p>Take a timed sample of two of them and compare your lowest skill, not the overall score.</p>'),
    ('one-test', 'One test for Canada and Australia', 'prepeve',
     '<h2 id="one-test">Is there one English test for Canada and Australia?</h2>'
     '<p>Yes. IELTS General Training and CELPIP-General are each accepted for both Canada’s Express Entry and Australian skilled visas. PTE is not one test for both: Canada takes PTE Core and Australia takes PTE Academic. The scores and the age limit on results differ, so check both before you book. For Canada, see <a href="/canada-pr-language-requirements">Canada PR language requirements</a>.</p>')],
    [('Which is the easiest English test for Australia PR?', 'None is easiest for everyone. IELTS, PTE Academic and CELPIP-General are all set to the same English levels, so choose the one where your weakest skill reaches the score.'),
     ('Is CELPIP accepted for Australia PR?', 'Yes. Home Affairs accepts CELPIP-General for tests taken from 7 August 2025. Proficient English needs 9 in Listening, 8 in Reading, 10 in Writing and 8 in Speaking.'),
     ('Can I use one English test for both Canada and Australia?', 'Yes, IELTS General Training or CELPIP-General. PTE needs two different tests: PTE Core for Canada and PTE Academic for Australia.')])

P['australia-pr-from-india'] = ([
    ('draws', None, 'reform',
     '<h2 id="draws">Australia PR draw: how invitation rounds work</h2>'
     '<p>Australia does not hold weekly draws. What people call an Australia PR draw is a SkillSelect invitation round, and there is no fixed date for the next one.</p>'
     '<ul><li><strong>Subclass 189 and family-sponsored 491:</strong> Home Affairs runs rounds from time to time during the program year.</li>'
     '<li><strong>Subclass 190 and state-nominated 491:</strong> each state or territory chooses people itself, on its own dates.</li>'
     '<li><strong>Who is invited first:</strong> the highest points. If two people have the same points, the one who reached that score earlier goes first.</li></ul>'
     '<p>After each round Home Affairs publishes how many people were invited, in which occupations and the lowest points invited. Compare that number with yours, because 65 is only the entry mark.</p>'
     + src(('https://immi.homeaffairs.gov.au/visas/working-in-australia/skillselect/invitation-rounds', 'Home Affairs, invitation rounds'))),
    ('celpip-india', None, 'reform',
     '<h2 id="celpip-india">Can you get Australia PR from India with CELPIP?</h2>'
     '<p>Yes. Home Affairs accepts CELPIP-General for tests taken from 7 August 2025, and you can sit it in Indian cities such as Delhi, Mumbai, Bangalore and Chandigarh. You need 7 in each skill for Competent English. Proficient, worth 10 points, needs 9 in Listening, 8 in Reading, 10 in Writing and 8 in Speaking. See the <a href="/celpip-exam-fee">CELPIP fee and centres in India</a>.</p>')],
    [('When is the next Australia PR draw?', 'There is no fixed date. Home Affairs runs SkillSelect invitation rounds from time to time during the program year and publishes the results on its invitation rounds page. States choose people for the 190 and state-nominated 491 visas on their own dates.'),
     ('Is CELPIP accepted for Australia PR from India?', 'Yes, CELPIP-General taken at a test centre from 7 August 2025. You need at least 7 in each skill for Competent English.')])

P['australia-pr-points-calculator'] = ([
    ('examples', None, 'next',
     '<h2 id="examples">Australia PR points examples</h2>'
     '<p>English is often what takes a profile past 65. These three made-up profiles use the current points table:</p>'
     + table('Example profiles and their points under the current test', ['Profile', 'Before English', 'With Competent', 'With Proficient', 'With Superior'], [
         ['Age 28, bachelor’s degree, 4 years of skilled work in India, single', '60', '60', '70', '80'],
         ['Age 34, master’s degree, 8 years of skilled work in India, partner with competent English, state nomination (190)', '65', '65', '75', '85'],
         ['Age 41, diploma, 6 years of skilled work in India, partner with competent English and a skills assessment, regional nomination (491)', '60', '60', '70', '80']])
     + '<p>How the first one adds up: 30 for age, 15 for the degree, 5 for work and 10 for being single make 60. Competent English adds nothing, so this person is 5 points short until they reach Proficient.</p>'
     '<p><strong>Using CELPIP?</strong> CELPIP-General also counts for tests from 7 August 2025. Proficient needs 9, 8, 10 and 8 in Listening, Reading, Writing and Speaking, and Superior needs 10, 10, 12 and 10. All the scores are in <a href="/australia-pr-english-test">English tests for Australia PR</a>.</p>'
     + src(('https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/skilled-independent-189/points-table', 'Home Affairs points table for subclass 189')))],
    [('How many points does CELPIP give for Australia PR?', 'The same as any accepted test: 10 points for Proficient English and 20 for Superior under the current points test. In CELPIP-General, Superior means 10 in Listening, 10 in Reading, 12 in Writing and 10 in Speaking.')])

P['uk-english-language-requirements'] = ([
    ('ielts-required', 'Is IELTS required for the UK?', 'uni',
     '<h2 id="ielts-required">Is IELTS required for the UK?</h2>'
     '<p>Not always. You must prove your English for a UK student visa, but IELTS is only one way to do it. If you study at degree level, your university can check your English itself, or you may be able to use a degree that was taught in English. India is not on the list of countries whose nationals are exempt.</p>'
     + table('English for a UK student visa', ['Your course', 'Level the visa needs', 'IELTS for UKVI score', 'Who can check your English'], [
         ['Degree level or above', 'B2 in all four skills', '5.5 in each skill', 'Your university, or an approved test'],
         ['Below degree level', 'B1 in all four skills', '4.0 in each skill', 'An approved test such as IELTS for UKVI']])
     + '<p>Pearson’s PTE Academic UKVI is also an approved visa test. Preparing for IELTS? See <a href="/ielts-coaching-for-uk">IELTS coaching for the UK</a>.</p>'
     + src(('https://www.gov.uk/student-visa/knowledge-of-english', 'GOV.UK, student visa: knowledge of English'), ('https://www.gov.uk/guidance/prove-your-english-language-abilities-with-a-secure-english-language-test-selt', 'GOV.UK, approved tests'))),
    ('same-level', 'University level vs UKVI level', 'choose',
     '<h2 id="same-level">Is the English level universities ask for the same as UKVI’s?</h2>'
     '<p>No. If you see this as a true or false question, the answer is false. UKVI sets one minimum for the visa, which is B2 for a degree. Each university sets its own entry score for each course, and it is often higher than the visa minimum. A course can ask for more than 5.5 in every skill, so meet the university’s score first and then check the visa rule.</p>'
     '<p><strong>Applying to the USA as well?</strong> IELTS for UKVI has the same content and marking as normal IELTS, but US universities make their own rules. Ask the admissions office if it takes a UKVI result. See <a href="/ielts-for-usa">IELTS for the USA</a>.</p>')],
    [('Is IELTS mandatory for the UK?', 'No. You need to prove your English, but degree-level universities can assess it themselves, and other approved tests such as PTE Academic UKVI count too. Check your course page and gov.uk.'),
     ('What IELTS score is accepted for a UK student visa?', 'For a degree-level course the visa minimum is B2, which is 5.5 in each skill in IELTS for UKVI. Below degree level it is B1, or 4.0 in each skill. Your university may ask for more.'),
     ('Is the English level required by UK universities the same as UKVI?', 'No. UKVI sets the minimum for the visa. Each university sets its own level for admission, which is often higher.')])

P['ielts-for-ireland'] = ([
    ('visa-table', None, 'college',
     '<h2 id="visa-table">Ireland study visa English scores: IELTS, PTE, Duolingo and TOEFL</h2>'
     '<p>You do not have to take IELTS. ISD lists five tests, and any one of them can prove your English for the visa:</p>'
     + table('Minimum scores for an Irish study visa (ISD)', ['Test', 'Degree and most other courses', 'School, foundation and preparatory courses'], [
         ['IELTS Academic', '5.0', '4.0'], ['PTE Academic', '30', '30'], ['Duolingo English Test', '75', '55'], ['TOEFL iBT', '61', '47'], ['Oxford Test of English', '100', '81']])
     + '<p>These are visa minimums only. A master’s or bachelor’s course normally asks for more, and your college may accept fewer tests than the visa office does. If you are choosing between two of them, read <a href="/pte-vs-ielts">PTE vs IELTS</a>. ISD can update this table, so look at the live page before you book.</p>'
     + src(('https://www.irishimmigration.ie/coming-to-study-in-ireland/english-language-requirements-for-study-visas/', 'ISD, English language requirements for study visas')))],
    [('Is IELTS required for an Ireland student visa?', 'You need proof of English, but it does not have to be IELTS. ISD also lists PTE Academic, TOEFL iBT, the Duolingo English Test and the Oxford Test of English. Your college must accept the test too.'),
     ('What PTE score do I need for Ireland?', 'The visa minimum is 30 in PTE Academic. Your college sets its own score for admission, which is usually higher.')])

P['ielts-for-usa'] = ([
    ('bands', None, 'read',
     '<h2 id="bands">How many bands do you need for the USA?</h2>'
     '<p>There is no national number, but most US universities we checked on ielts.org list 6.5 or 7.0 overall. Here are five of them:</p>'
     + table('Examples of IELTS scores listed for US universities on ielts.org', ['University', 'Undergraduate', 'Graduate'], [
         ['Boston University', '7.0', 'Check your course'], ['Washington University in St. Louis', '7.0', '6.5'],
         ['University of California, Irvine', '6.5', 'Check your course'], ['University of Illinois Urbana-Champaign', '6.5', 'Check your course'],
         ['University of Southern California', 'Check your course', '6.5 for MA and 7.0 for PhD programmes, with no band below 6.0']])
     + '<p>Law schools and some business courses also list 7.0. Treat these as examples: some listings are more than a year old, so use the number on your course page. With 5.5, ask the admissions office about pathway courses before you apply.</p>'
     + src(('https://ielts.org/receiving-organisations/boston-university', 'Boston'), ('https://ielts.org/receiving-organisations/washington-university-in-st-louis', 'Washington University'), ('https://ielts.org/receiving-organisations/university-of-california-irvine', 'UC Irvine'), ('https://ielts.org/receiving-organisations/university-of-illinois-at-urbana-champaign', 'Illinois'), ('https://ielts.org/receiving-organisations/university-of-southern-california', 'USC'))),
    ('who-accepts', None, 'ielts-or-toefl',
     '<h2 id="who-accepts">Which US universities accept IELTS?</h2>'
     '<p>More than 3,400 US institutions accept IELTS, including all the Ivy League colleges, according to IELTS. You can search for yours by name on ielts.org. IELTS for UKVI is made for UK visas. It has the same content and marking as IELTS Academic, but each US university decides if it takes a UKVI result, so ask before you send one. There is no separate IELTS score for the US student visa.</p>'
     '<p>Applying to the UK too? The rules there are different: see <a href="/uk-english-language-requirements">UK English requirements</a>.</p>'
     + src(('https://www.ielts.org/en-us/usa', 'IELTS in the USA')))],
    [('How many bands are required in IELTS for the USA?', 'It depends on the university. Many list 6.5 or 7.0 overall on ielts.org. Check your course page, including any minimum in each skill.'),
     ('Does the USA accept IELTS for UKVI?', 'Each university decides. IELTS for UKVI has the same content and marking as IELTS Academic, but it is made for UK visas, so ask the admissions office before you send it.')])

P['ielts-for-new-zealand'] = ([
    ('points-nz', None, 'rules',
     '<h2 id="points-nz">Does IELTS give you points for New Zealand residence?</h2>'
     '<p>No. In the Skilled Migrant Category, IELTS is a minimum you must meet, not something that earns points. You need 6 points in total, and a band 8 adds no more than a 6.5.</p>'
     + table('What earns points in the Skilled Migrant Category, and what does not', ['Part of your application', 'Does it earn points?'], [
         ['One skill category: your qualification, your pay or your New Zealand occupational registration', 'Yes, 3 to 6 points'],
         ['Skilled work in New Zealand', 'Yes, up to 3 points'],
         ['IELTS or another English test', 'No. You need 6.5 overall in IELTS, or the minimum in another accepted test']])
     + '<p>Since 24 August 2026 there are also two newer routes based on work experience, one for skilled work and one for trades and technicians. If you hold a full, recognised occupational registration, INZ now accepts an English result for 5 years instead of 2. If a chart gives you points for your IELTS band, it does not match INZ’s current list.</p>'
     '<p>In Australia it works the other way, and a higher English score does add points: see <a href="/australia-pr-points-calculator">Australia PR points</a>.</p>'
     + src(('https://www.immigration.govt.nz/visas/skilled-migrant-category-resident-visa/', 'Immigration New Zealand, Skilled Migrant Category')))],
    [('How many points does IELTS give for New Zealand immigration?', 'None. The Skilled Migrant Category gives points for skills and for skilled work in New Zealand. English is a separate minimum: 6.5 overall in IELTS for the main applicant.'),
     ('What PTE score do I need for a New Zealand student visa?', 'Your university or college sets it for your course, and confirms your English in your offer of place. PTE Academic 58 is the score for the Skilled Migrant Category, not for student visas.')])

P['ielts-score-for-canada-student-visa'] = ([
    ('which-test', None, 'pgwp',
     '<h2 id="which-test">Which English test counts for a Canada student visa: IELTS, PTE or CELPIP?</h2>'
     '<p>For the study permit, the test that counts is the one your college or university accepts. For the work permit and PR that follow, IRCC has its own list. This table shows where each test works:</p>'
     + table('College or university admission, post-graduation work permit and Express Entry PR', ['Test', 'Admission', 'Work permit', 'PR'], [
         ['IELTS Academic', 'Yes, the usual choice', 'No', 'No'], ['IELTS General Training', 'Only if your school says so', 'Yes', 'Yes'],
         ['PTE Academic', 'If your school lists it', 'No', 'No'], ['PTE Core', 'Only if your school says so', 'Yes', 'Yes'],
         ['CELPIP-General', 'Only if your school says so', 'Yes', 'Yes'], ['TOEFL iBT', 'If your school lists it', 'No', 'No'], ['Duolingo English Test', 'If your school lists it', 'No', 'No']])
     + '<p><strong>Is IELTS mandatory?</strong> No. IRCC does not set one IELTS score for a study permit. Each school decides the level of English it needs and which proof it takes. The old rule of 6.0 overall belonged to SDS, which is closed.</p>'
     '<p><strong>PTE Core for the work permit:</strong> CLB 7 needs at least 60 in Listening, 60 in Reading, 69 in Writing and 68 in Speaking. CLB 5 needs 39, 42, 51 and 51. Taking CELPIP instead? The levels match CLB directly, as our <a href="/celpip-score-chart">CELPIP score chart</a> shows.</p>'
     + src(('https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/applying-school-international-student.html', 'Canada.ca, applying to schools'), (IRCC_PGWP, 'Canada.ca, test scores for the work permit')))],
    [('Is IELTS mandatory for a Canada student visa?', 'No. IRCC does not set one IELTS score for a study permit. Your college or university decides which proof of English it needs, and many accept other tests such as PTE Academic or TOEFL.'),
     ('Is CELPIP accepted for a Canada student visa?', 'Only if your college or university accepts it for admission, so ask first. CELPIP-General is accepted later for the post-graduation work permit and for Express Entry.'),
     ('What PTE score is required for a Canada student visa?', 'Your school sets the PTE Academic score for admission. For the work permit after your studies you need PTE Core, not PTE Academic.')])


def ld_item(q, a):
    t = json.dumps({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}}, ensure_ascii=False, indent=1)
    return ',\n' + '\n'.join('    ' + x for x in t.split('\n'))


def main():
    sm_path = os.path.join(R, 'sitemap.xml'); sm = open(sm_path, encoding='utf-8').read(); done = 0
    for slug, (secs, faqs) in P.items():
        f = os.path.join(R, slug, 'index.html'); s = open(f, encoding='utf-8').read()
        if faqs[0][0] + '</summary>' in s: continue                                   # already added
        for sid, short, before, block in secs:
            assert f'id="{sid}"' not in s, (slug, sid); a = f'<h2 id="{before}">'; assert s.count(a) == 1, (slug, before)
            s = s.replace(a, block + '\n' + a)
            if short and '<nav class="toc"' in s:
                li = f'<li><a href="#{before}">'; nav = re.search(r'(?s)<nav class="toc".*?</nav>', s).group(); new = f'<li><a href="#{sid}">{short}</a></li>'
                li = li if li in nav else '<li><a href="#faq">'; assert nav.count(li) == 1, (slug, li)
                s = s.replace(nav, nav.replace(li, new + li))
        # questions: page data first, then the visible list, both at the end and in the same order
        ld = [m for m in re.finditer(r'(?s)<script type="application/ld\+json">(.*?)</script>', s) if 'FAQPage' in m.group(1)]; assert len(ld) == 1, slug
        old = [x for g in json.loads(ld[0].group(1))['@graph'] if g['@type'] == 'FAQPage' for x in g['mainEntity']]
        last = json.dumps(old[-1]['acceptedAnswer']['text'], ensure_ascii=False); body = ld[0].group(1); assert body.count(last) == 1, slug
        end = re.compile(r'\s*\}\s*\}').match(body, body.index(last) + len(last)).end()
        s = s.replace(body, body[:end] + ''.join(ld_item(q, a) for q, a in faqs) + body[end:])
        p = s.index('<div class="faq">', s.index('<h2 id="faq">')); d = list(re.finditer(r'(?s)<details.*?</details>', s[p:]))[len(old) - 1]
        s = s[:p + d.end()] + ''.join(f'<details><summary>{html.escape(q, False)}</summary><div>{html.escape(a, False)}</div></details>' for q, a in faqs) + s[p + d.end():]
        s, n = re.subn(r'(Last updated:? )\d{1,2} \w+ \d{4}', r'\g<1>' + DAY, s, count=1); assert n == 1, slug
        s, n = re.subn(r'("dateModified": ?")[\d-]+"', r'\g<1>' + ISO + '"', s); assert n >= 1, slug
        sm, n = re.subn(r'(<loc>https://www\.prepeve\.com/' + re.escape(slug) + r'</loc><lastmod>)[\d-]+', r'\g<1>' + ISO, sm); assert n == 1, slug
        open(f, 'w', encoding='utf-8').write(s); done += 1
    open(sm_path, 'w', encoding='utf-8').write(sm)
    print(f'{done} of {len(P)} pages changed')


if __name__ == '__main__': main()

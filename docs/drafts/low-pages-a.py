#!/usr/bin/env python3
"""PUBLISHED 1 January 2027 (PR 388), do not run again. IELTS guide pages with few views: answers to the searches Google already shows them for (HELD, not published).
Adds one section and a few questions per page. Titles, H1s, descriptions, prices, forms and existing wording are not touched.
Safe to run twice. Usage: python3 -I low-pages-a.py <site>"""
import html, json, os, re, sys
R = sys.argv[1]
DATE, SHOWN = '2027-01-01', '1 January 2027'

SCORING = 'https://ielts.org/take-a-test/your-results/ielts-scoring-in-detail'
WRITING = 'https://ielts.org/cdn/ielts-guides/ielts-writing-band-descriptors.pdf'
SPEAKING = 'https://ielts.org/cdn/ielts-downloadable-assets/ielts-guidance-and-support/ielts-guides/ielts-speaking-band-descriptors.pdf'
CLB = 'https://www.canada.ca/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/documents/language-test.html'
SAMPLES_AC = 'https://ielts.org/take-a-test/preparation-resources/sample-test-questions/academic-test'
SAMPLES_GT = 'https://ielts.org/take-a-test/preparation-resources/sample-test-questions/general-training-test'


def ext(url, text): return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'
def src(text): return f'<p class="srcline">{text}</p>'


def table(caption, heads, rows, cls=''):
    out = [f'<div class="tbl-wrap"><table class="cmp{cls}"><caption>{caption}</caption><thead><tr>', *(f'<th scope="col">{x}</th>' for x in heads), '</tr></thead><tbody>']
    for r in rows: out += [f'<tr><th scope="row">{r[0]}</th>', *(f'<td>{x}</td>' for x in r[1:]), '</tr>']
    return ''.join(out) + '</tbody></table></div>'


def ul(items): return '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
def pair(a, x, b, y): return f'<div class="ex"><div class="bad"><b>{a}</b>{x}</div><div class="good"><b>{b}</b>{y}</div></div>'


LIS = [(39, '9.0'), (37, '8.5'), (35, '8.0'), (32, '7.5'), (30, '7.0'), (26, '6.5'), (23, '6.0'), (18, '5.5'), (16, '5.0'), (13, '4.5'), (11, '4.0')]
ACR = [(39, '9.0'), (37, '8.5'), (35, '8.0'), (33, '7.5'), (30, '7.0'), (27, '6.5'), (23, '6.0'), (19, '5.5'), (15, '5.0')]
GTR = [(40, '9.0'), (39, '8.5'), (37, '8.0'), (36, '7.5'), (34, '7.0'), (32, '6.5'), (30, '6.0'), (27, '5.5'), (23, '5.0'), (19, '4.5'), (15, '4.0')]
def band(chart, n): return next(b for low, b in chart if n >= low)


# page: list of (id, heading, put before this id, html), questions, contents-list label for the first section (or None)
P = {}

P['ielts-listening-band-score'] = ([('each-mark', 'What band is 29, 34 or 36 out of 40? Every Listening score', 'mistakes-allowed',
    '<p><strong>To work out your IELTS Listening band, count your correct answers out of 40 and read across the row.</strong> There is no formula and nothing is taken off for wrong answers. For example, 29 out of 40 is Band 6.5, 34 is Band 7.5 and 36 is Band 8.0.</p>'
    + table('IELTS Listening band for every score from 40 to 16 (approximate; Academic and General Training)', ['Score', 'Band', 'Wrong or blank'],
            [(f'{n}/40', band(LIS, n), 40 - n) for n in range(40, 15, -1)], ' mk')
    + '<p>Scores of 13 to 15 are about Band 4.5, and 11 or 12 is about Band 4.0. One mark can move you half a band: 29 is 6.5 but 30 is 7.0, and 34 is 7.5 but 35 is 8.0. If you are one mark short, check your last practice test for spelling, plural and word limit mistakes first.</p>'
    + src('Official figures: ' + ext(SCORING, 'IELTS scoring in detail, ielts.org') + '. For your overall band, add your other three bands in the <a href="/ielts-band-calculator">IELTS band calculator</a>.'))],
    [('What band is 36 out of 40 in IELTS Listening?', 'About Band 8.0. 35 and 36 correct answers are both Band 8.0, and 37 moves you to 8.5.'),
     ('What band is 34 out of 40 in IELTS Listening?', 'About Band 7.5. One more correct answer, 35, is Band 8.0.'),
     ('What band is 29 out of 40 in IELTS Listening?', 'About Band 6.5. You need 30 correct answers for Band 7.0.')], None)

P['ielts-reading-band-score'] = ([('each-score', 'Every Reading score from 40 to 15, with both bands', 'official',
    '<p><strong>The same Reading score gives a different band in each test, so use the column for the test you are taking.</strong> 21 out of 40 is Band 5.5 in Academic but 4.5 in General Training. 34 out of 40 is 7.5 in Academic and 7.0 in General Training.</p>'
    + table('IELTS Reading band for every score (approximate)', ['Score', 'Academic', 'General Training'],
            [(f'{n}/40', band(ACR, n), band(GTR, n)) for n in range(40, 14, -1)], ' mk')
    + '<p>Practising for Canada PR? Mark yourself in the General Training column only. Many free practice tests are Academic, and an Academic score will make your General Training band look higher than it is.</p>')],
    [('What band is 21 out of 40 in IELTS Reading?', 'About Band 5.5 in Academic Reading and about Band 4.5 in General Training Reading.'),
     ('What band is 34 out of 40 in IELTS Reading?', 'About Band 7.5 in Academic Reading and Band 7.0 in General Training Reading.'),
     ('Is 5 in Reading a problem if my overall band is 6?', 'It depends on where you are applying. Many universities and visa rules set a minimum for each skill as well as an overall band, so a 5.0 in Reading can stop an application even with an overall 6.0. Check both numbers.')], None)

P['ielts-guide/band-scores'] = ([('averages', 'What does an average of 6.75 or 7.625 become?', 'lr',
    '<p><strong>An average of 6.75 becomes an overall 7.0, and an average of 7.625 becomes 7.5.</strong> Because there are only four bands to average, there are just eight possible endings. This table covers all of them.</p>'
    + table('How every possible average is rounded', ['Average ends in', 'Rounds to', 'Example'],
            [('.0', 'Stays the same', '7, 7, 7, 7 = 7.0 → 7.0'), ('.125', 'Down to the whole band', '8, 6.5, 6.5, 7.5 = 7.125 → 7.0'), ('.25', 'Up to .5', '8, 7.5, 6.5, 7 = 7.25 → 7.5'),
             ('.375', 'Up to .5', '8, 8, 6.5, 7 = 7.375 → 7.5'), ('.5', 'Stays the same', '8, 8, 7, 7 = 7.5 → 7.5'), ('.625', 'Down to .5', '8, 8, 7, 7.5 = 7.625 → 7.5'),
             ('.75', 'Up to the next whole band', '8, 8, 7.5, 7.5 = 7.75 → 8.0'), ('.875', 'Up to the next whole band', '8, 8, 8, 7.5 = 7.875 → 8.0')])),
    ('marks', 'IELTS marks distribution: how each test is marked', 'faq',
    '<p><strong>IELTS has no total out of 100.</strong> Each test is marked in its own way and turned into a band from 0 to 9, and all four bands count equally towards the overall band.</p>'
    + table('IELTS marking system by skill', ['Test', 'How marks are given', 'Who marks it'],
            [('Listening', '40 questions, 1 mark each', 'Marked against an answer key'), ('Reading', '40 questions, 1 mark each', 'Marked against an answer key'),
             ('Writing', 'Task 1 is one third, Task 2 is two thirds; four criteria at 25% each', 'Trained examiners'), ('Speaking', 'Four criteria at 25% each', 'A trained examiner, face to face')])
    + src('Source: ' + ext(SCORING, 'IELTS scoring in detail, ielts.org') + '. For the Writing and Speaking criteria in plain English, see <a href="/ielts-band-descriptors">IELTS band descriptors explained</a>.'))],
    [('Is there a pass mark in IELTS?', 'No. You cannot pass or fail IELTS. You get a band from 0 to 9, and the university, employer or visa office decides which band it accepts.')], 'What each average becomes')

P['ielts-band-descriptors'] = ([('meaning', 'What do Band 6, Band 7 and Band 8 mean?', 'use',
    '<p><strong>Band 6 means a competent user of English, Band 7 a good user and Band 8 a very good user.</strong> These are the official names. In everyday terms:</p>'
    + table('IELTS bands 5 to 9 in plain words', ['Band', 'Official name', 'What it means'],
            [('9', 'Expert user', 'Full command of English: accurate, fluent and with complete understanding.'), ('8', 'Very good user', 'Only occasional slips. May misunderstand something in an unfamiliar situation.'),
             ('7', 'Good user', 'Handles complex language well in general, with some errors and misunderstandings.'), ('6', 'Competent user', 'Gets the message across despite errors. Copes with fairly complex language on familiar topics.'),
             ('5', 'Modest user', 'Understands the general meaning most of the time but makes many mistakes.')])
    + '<p>Listening and Reading do not use descriptors. They are marked out of 40 and converted, so use the <a href="/ielts-listening-band-score">Listening chart</a> and the <a href="/ielts-reading-band-score">Reading chart</a> for those.</p>'
    + src('Official PDFs: ' + ext(WRITING, 'Writing band descriptors') + ' and ' + ext(SPEAKING, 'Speaking band descriptors') + ', ielts.org.'))],
    [('What does Band 6 mean in IELTS?', 'Band 6 is a competent user: you use English effectively despite some errors, and you can follow fairly complex language, mostly on familiar topics.'),
     ('What does Band 7 mean in IELTS?', 'Band 7 is a good user: you handle complex language well in general, with occasional errors and misunderstandings.'),
     ('Are there band descriptors for Listening and Reading?', 'No. Listening and Reading have 40 questions each, with one mark per correct answer, and the total is converted to a band.')], None)

P['ielts-band-calculator'] = ([('common', 'Overall band for common score combinations', 'clb',
    '<p><strong>Scores of 8, 7, 6 and 6 give an overall 7.0, because the average is 6.75.</strong> The order of the four skills makes no difference. Here are more sets of scores that people check:</p>'
    + table('Four bands and the overall band they give', ['Your four bands', 'Average', 'Overall'],
            [('9, 9, 8.5, 8', '8.625', '8.5'), ('9, 8.5, 7, 7', '7.875', '8.0'), ('8, 8, 7, 6.5', '7.375', '7.5'), ('8, 7, 7, 7', '7.25', '7.5'), ('8, 7, 6, 6', '6.75', '7.0'),
             ('7.5, 6.5, 6.5, 6', '6.625', '6.5'), ('7, 6.5, 6, 6', '6.375', '6.5'), ('6, 6, 6, 5.5', '5.875', '6.0')])
    + '<p><strong>Working backwards:</strong> add your four bands together. You need a total of at least 23 for an overall 6.0, 25 for 6.5, 27 for 7.0, 29 for 7.5 and 31 for 8.0. So if you have 7, 7 and 6.5 so far and want an overall 7.0, the fourth skill must be at least 6.5.</p>'
    + '<p>The set 8, 7, 7, 7 is the well-known <a href="/ielts-8777-canada-pr">8777 target for Canada PR</a>, where the 8 has to be in Listening.</p>')], [], None)

P['how-to-score-8-in-ielts'] = ([('total', 'What do you need in each skill for an overall 8?', 'modules',
    '<p><strong>Your four bands must add up to at least 31, which is an average of 7.75.</strong> A total of 30.5 averages 7.625 and rounds down to 7.5. Since Writing is usually the lowest, start from the Writing band you can reach:</p>'
    + table('What the other three skills must add up to', ['If Writing is', 'Other three total', 'One way to get there'],
            [('6.5', '24.5', 'Listening 8.5, Reading 8.5, Speaking 7.5'), ('7.0', '24.0', 'Listening 8.5, Reading 8.0, Speaking 7.5'), ('7.5', '23.5', 'Listening 8.0, Reading 8.0, Speaking 7.5'), ('8.0', '23.0', 'Listening 8.0, Reading 7.5, Speaking 7.5')])
    + src('Rounding rule: ' + ext(SCORING, 'IELTS scoring in detail, ielts.org') + '.'))],
    [('Is IELTS Band 8 C1 or C2?', 'C1. The IELTS website matches Bands 7 to 8 with C1 on the European CEFR scale, and C2 with the very top of the band scale. The match is approximate.'),
     ('Does an average of 7.625 give an overall 8?', 'No. 7.625 rounds down to 7.5. You need an average of 7.75, which is a total of 31 across the four skills.')], None)

P['how-to-score-8-in-ielts-listening'] = ([('from-75', 'How many mistakes give 7.5, 8, 8.5 and 9?', 'mistakes',
    '<p><strong>Eight mistakes in Listening is about Band 7.5. For Band 8 you can make five at most.</strong> So the move from 7.5 to 8 is often only one to three answers.</p>'
    + table('Listening mistakes, band and what to work on next', ['Mistakes', 'Band', 'What usually moves you up'],
            [('0 to 1', '9.0', 'Nothing left to fix but focus on the day'), ('2 to 3', '8.5', 'Checking plurals and spelling in the time at the end'), ('4 to 5', '8.0', 'Part 4 note completion, where one missed word costs a mark'),
             ('6 to 8', '7.5', 'Changed answers in Parts 1 and 3, and word limits'), ('9 to 10', '7.0', 'Maps in Part 2 and multiple choice in Part 3')])
    + '<p>Do this after your next practice test: write each wrong answer under spelling, plural, word limit, changed answer or did not hear it. The group with the most answers is what to practise that week. The <a href="/ielts-listening-band-score">Listening band score chart</a> lists the band for every score out of 40.</p>'
    + src('Test rules: ' + ext('https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-listening', 'IELTS Listening format, ielts.org') + '.'))],
    [('What band is 8 mistakes in IELTS Listening?', 'About Band 7.5, because 32 correct answers out of 40 is the start of Band 7.5.'),
     ('Do I need 8 in Listening for Canada PR?', 'Only for CLB 9, which needs 8.0 in Listening and 7.0 in the other three skills. CLB 7, the minimum for the Federal Skilled Worker Program, needs 6.0 in each skill.')], None)

P['how-to-score-8-in-ielts-reading'] = ([('gt', 'Band 8 in General Training Reading', 'timing',
    '<p><strong>In General Training Reading you need about 37 or 38 correct answers for Band 8, so you can miss only two or three.</strong> The texts are easier, but the marking is tighter than in Academic.</p>'
    + table('Reading mistakes and the band in each test (approximate)', ['Mistakes', 'Academic', 'General Training'],
            [('0', '9.0', '9.0'), ('1', '9.0', '8.5'), ('2 to 3', '8.5', '8.0'), ('4', '8.0', '7.5'), ('5', '8.0', '7.0'), ('6', '7.5', '7.0'), ('7', '7.5', '6.5'), ('8', '7.0', '6.5')])
    + '<p>IDP’s chart starts General Training Band 8 at 37 correct answers, while the IELTS website gives an average of 38. Aim for 38 in practice. In Sections 1 and 2, most lost marks are small details in notices and work rules, such as a date, a condition or an exception, so read the line before and after the answer as well.</p>'
    + src('Official averages: ' + ext(SCORING, 'IELTS scoring in detail, ielts.org') + '. Every score from 40 to 15 is in our <a href="/ielts-reading-band-score">Reading band score chart</a>.'))],
    [('What band is 8 mistakes in IELTS Reading?', 'About Band 7.0 in Academic Reading and about Band 6.5 in General Training Reading.'),
     ('What band is 37 out of 40 in IELTS Reading?', 'About Band 8.5 in Academic Reading and about Band 8.0 in General Training Reading.')], None)

P['how-to-score-8-in-ielts-writing'] = ([('gt-writing', 'How to get 8 in General Training Writing', 'prepeve',
    '<p><strong>General Training Writing is marked on the same four criteria and the same band scale as Academic. Only Task 1 changes: you write a letter instead of a report.</strong> For a Band 8 letter, every bullet point needs real detail, not just a mention, and the tone must stay the same from the greeting to the sign-off.</p>'
    '<p>Here is one paragraph from a letter to a landlord about broken heating, written two ways:</p>'
    + pair('Clear, but general', 'I am writing because the heating in our flat stopped working last week. This has been difficult for us, especially at night. I called your office twice, but nobody has come to repair it yet.',
           'Developed and precise', 'I am writing about the heating in our flat, which stopped working last Monday and has not come back on since. The nights have been particularly hard, as our daughter is only two and her room faces north. I have rung your office twice and was promised a visit both times, yet nobody has come.')
    + '<p>Both are correct English. The second one answers the reader’s next question each time: since when, why it is hard, and what was promised. That is what “well developed” means in the descriptors. We wrote both to show the difference; an examiner gives a band to the whole answer, never to one paragraph.</p>'
    '<p>For full letters in all three tones, see our <a href="/ielts-general-training-letter-samples">General Training letter samples</a>.</p>'
    + src('Official wording: ' + ext(WRITING, 'IELTS Writing band descriptors (PDF)') + ', ielts.org.'))],
    [('Is it easier to get 8 in General Training Writing than in Academic?', 'Not in the marking. Both use the same criteria and band scale, and Task 2 counts twice as much in both. Many people find a letter more familiar than describing a chart.'),
     ('What CLB level is 8 in IELTS Writing?', 'CLB 10, the highest level that earns points in Express Entry. In General Training Writing, CLB 10 starts at 7.5 and CLB 9 at 7.0.')], None)

P['how-to-score-8-in-ielts-speaking'] = ([('compare', 'The same Part 3 question answered two ways', 'mistakes',
    '<p><strong>The step up to Band 8 is easiest to hear in Part 3.</strong> Question: “Why do some people prefer to live in small towns?”</p>'
    + pair('Good, but safe', '“I think small towns are better for some people because they are quiet and there is less traffic. Also, houses are cheaper. In my town, for example, people know each other, so they feel safe.”',
           'Flexible and developed', '“It’s mostly about pace, I’d say. You can get to work in ten minutes, so you have your evenings back, and that matters a lot once you have children. That said, it probably suits people who’ve already built their careers. Someone just starting out might find it a bit limiting, because there are simply fewer jobs to move between.”')
    + '<p>The first answer is clear and correct, but it is a list of reasons. The second makes one main point, explains why it matters, then looks at who it would not suit. It uses natural phrases (“you have your evenings back”), careful language (“probably”, “might”) and a mix of sentence lengths. None of the words are rare.</p>'
    '<p>Try it with any question on our <a href="/ielts-speaking-part-3-questions">Part 3 questions</a> page: give one reason, say why it matters, then say when it is not true.</p>'
    + src('Written by us as an example. Official wording: ' + ext(SPEAKING, 'IELTS Speaking band descriptors (PDF)') + ', ielts.org.'))],
    [('What CLB level is 8 in IELTS Speaking?', 'CLB 10. In General Training Speaking, CLB 10 starts at 7.5 and CLB 9 at 7.0.')], None)

P['how-to-score-7-in-ielts-writing'] = ([('phrases', 'Phrases to use in IELTS Writing Task 2', 'mistakes',
    '<p><strong>The safest phrases are short ones that you finish with your own idea.</strong> Each of these does one job in an essay:</p>'
    + table('Short phrases for a Task 2 essay', ['Job in the essay', 'Phrase', 'Finished with a real idea'],
            [('Give your position', 'I believe … because …', 'I believe cities should charge cars to enter the centre, because the money can pay for better buses.'),
             ('Start a main idea', 'The main benefit of … is that …', 'The main benefit of working from home is that people save hours of travel every week.'),
             ('Explain it', 'This means that …', 'This means that parents can collect their children from school.'),
             ('Give an example', 'In India, for instance, …', 'In India, for instance, many shops now accept payment by phone.'),
             ('Show the other side', 'It is true that …, but …', 'It is true that cars are convenient, but buses move far more people in the same space.'),
             ('Show a result', 'As a result, …', 'As a result, fewer young people need to move to the city.'),
             ('Conclude', 'For these reasons, I think …', 'For these reasons, I think the change does more good than harm.')])
    + '<p>Use each one once at most. If a sentence would fit any essay on any topic, rewrite it. For more words that go together naturally, see <a href="/ielts-vocabulary-band-7">IELTS vocabulary for Band 7</a>.</p>'
    + src('Official wording for every band: ' + ext(WRITING, 'IELTS Writing band descriptors (PDF)') + ', ielts.org.'))],
    [('Which phrases can I use in IELTS Writing?', 'Short, flexible ones that you finish with your own idea, such as “I believe … because …”, “This means that …” and “It is true that …, but …”. Avoid long memorised sentences that would fit any topic.'),
     ('What CLB level is 7 in IELTS Writing?', 'CLB 9 in General Training. For CLB 9 overall you also need 8.0 in Listening and 7.0 in Reading and Speaking.')], None)

P['ielts-pronunciation'] = ([('say-ielts', 'How do you pronounce “IELTS”?', 'marked',
    '<p><strong>Say “EYE-elts”: the word “eye”, then “elts”, which rhymes with “belts”.</strong> It has two syllables and the stress is on the first. In dictionary symbols it is /ˈaɪ.elts/, and it sounds the same in British and American English.</p>'
    + ul(['Do not spell out the letters I-E-L-T-S. People say it as one word.', 'Do not say “eelts” or “yelts”. The I sounds like the I in “ice”.', 'It starts with a vowel sound, so it takes “an”: “an IELTS score”, “an IELTS class”.', 'The spelling is IELTS, not ILETS. It stands for International English Language Testing System.'])
    + src('You can hear the word on the ' + ext('https://dictionary.cambridge.org/pronunciation/english/ielts', 'Cambridge Dictionary pronunciation page') + '.')),
    ('band8', 'What does Band 8 pronunciation sound like?', 'mistakes',
    '<p><strong>At Band 8 the listener understands everything without effort, and your voice adds meaning.</strong> An accent is still fine. Compared with Band 6:</p>'
    + table('Pronunciation at Band 6 and Band 8, in plain English', ['What you do', 'Band 6', 'Band 8'],
            [('Being understood', 'Generally clear, but some words are hard to catch', 'Easy to understand from start to finish'), ('Rhythm', 'Breaks in odd places or rushes', 'Steady, in natural groups of words, even in long answers'),
             ('Stress and tone', 'Used sometimes, not controlled', 'Used to show what matters and how you feel'), ('Accent', 'Sometimes gets in the way', 'Hardly affects how easy you are to follow')])
    + '<p>Two exercises help most. Read a short paragraph aloud and mark one word to stress in each sentence. Then tell the same story twice, first flat and then as if to a friend, and compare the recordings.</p>'
    + src('Based on the ' + ext(SPEAKING, 'IELTS Speaking band descriptors (PDF)') + ', ielts.org. See also <a href="/how-to-score-8-in-ielts-speaking">how to score 8 in IELTS Speaking</a>.'))],
    [('How is IELTS pronounced?', 'EYE-elts, with the stress on the first part. The second part rhymes with “belts”. It is said as one word, not letter by letter.'),
     ('Is it “a IELTS” or “an IELTS”?', '“An IELTS”, as in “an IELTS score”, because the word starts with a vowel sound.'),
     ('What pronunciation do I need for Band 8 in Speaking?', 'You must be easy to understand all the way through, with natural rhythm, and use stress and tone to show meaning. A British or American accent is not needed.')], None)

P['how-long-to-prepare-for-ielts'] = ([('course-length', 'How long is an IELTS course?', 'factors',
    '<p><strong>At PrepEve, the full live IELTS course is 22 hours of one-to-one classes, which you can spread over any number of weeks up to 2 months.</strong> You choose the days and times, so the same course can take a few weeks or the full two months.</p>'
    + table('PrepEve IELTS course duration', ['Course', 'Class time', 'Time period'],
            [('Live Coaching', '22 hours, one-to-one', 'Any number of weeks, up to 2 months'), ('Exam Booster', '10 hours, one-to-one', 'Before your exam, on your 1 or 2 weakest modules'), ('Self-Paced', 'Recorded lessons', 'Open for 6 months')])
    + '<p><strong>What to expect from an IELTS preparation course:</strong> a level check first, lessons on all four skills, essays marked with the mistakes shown, speaking practice with a trainer, and full mock tests near the end. If a course has no marked writing and no speaking practice, you will still be guessing at half of your score. Fees are on our <a href="/ielts-coaching-fees-india">IELTS coaching fees</a> page.</p>'),
    ('hours', 'How many hours a day should you study?', 'plan',
    '<p><strong>The less time you have before the exam, the more hours you need each day.</strong> IDP, which runs IELTS in India, suggests these three plans for people with a job or college:</p>'
    + table('IDP’s study plans by time available', ['Time before the exam', 'Study time a day', 'Suits'],
            [('6 to 8 weeks', '3 to 4 hours', 'An urgent deadline or a bigger score jump'), ('8 to 12 weeks', '2 to 3 hours', 'Most test takers'), ('4 to 6 months', '1 to 1.5 hours', 'Busy people who prefer steady progress')])
    + '<p>These are longer than some of the times in our first table. If your English is already comfortable, you may need less.</p>'
    + src('Source: ' + ext('https://ielts.idp.com/prepare/article-realistic-study-plan-for-busy-professionals-and-students', 'IDP’s study plan for busy professionals and students') + '.'))],
    [('How many months does an IELTS course take?', 'PrepEve Live Coaching is 22 hours of one-to-one classes, taken over any number of weeks up to 2 months. The recorded Self-Paced course stays open for 6 months.'),
     ('How many days are required for IELTS preparation?', 'About 3 to 6 weeks, so roughly 20 to 40 days, if your English is comfortable and you mainly need to learn the test. Going up by a full band usually takes 2 to 4 months.'),
     ('IELTS course kitne month ka hota hai?', 'PrepEve ka Live Coaching course 22 ghante ka hai, jise aap 2 mahine ke andar apne time ke hisaab se poora kar sakte hain. Recorded Self-Paced course 6 mahine tak khula rehta hai.')], None)

P['how-to-check-ielts-result'] = ([('etrf', 'eTRF login and download', 'overall',
    '<p><strong>There is no separate eTRF login. You download the eTRF from the same IDP candidate login where you see your result.</strong> eTRF means electronic Test Report Form: the digital version of your official IELTS result.</p>'
    + ol(['Open the ' + ext('https://ieltsidpindia.com/access/candidatelogin', 'IDP candidate login') + '. Your user ID is in the email IDP sent when you registered.', 'If you never set a password or have lost it, use Forgot Password. The link goes to your registered email.', 'After you sign in, your bands appear under “Declared Result”.', 'Download the eTRF. IDP says it is ready within 2 working days of the result being declared.'])
    + '<h3>TRF number and result verification</h3><p>Your TRF number is printed at the bottom right of the form. Universities and visa offices type it into the IELTS Results Service to confirm that your result is real. That service is for organisations, so you cannot use a TRF number to look up your own result. Give the number only to places you are applying to.</p>'
    + src('Sources: ' + ext('https://ieltsidpindia.com/information/ielts-results/trf', 'IDP India on the TRF') + ' and ' + ext('https://ielts.org/organisations/ielts-for-organisations/verifying-ielts-results', 'verifying IELTS results, ielts.org') + '.'))],
    [('What is an eTRF in IELTS?', 'The electronic Test Report Form, which is the digital version of your official IELTS result. You download it from IDP’s candidate login.'),
     ('Can I check my IELTS result with a TRF number?', 'No. The TRF number is for organisations that verify results through the IELTS Results Service. You see your own result by signing in to IDP’s candidate login.'),
     ('Where is the TRF number on an IELTS result?', 'At the bottom right corner of the Test Report Form.')], None)

P['ielts-exam-centres-india'] = ([('by-state', 'IELTS exam centres by state', 'no-centre',
    '<p><strong>To find the IELTS exam centre near you, look for your state first, then check the address in the table above.</strong></p>'
    + table('States and the cities where we found an IDP test centre', ['State or territory', 'Cities with a centre'],
            [('Andhra Pradesh', 'Vijayawada, Visakhapatnam'), ('Chandigarh', 'Sector 34 and Sector 17'), ('Delhi', 'Nehru Place, Netaji Subhash Place, Rajouri Garden'), ('Gujarat', 'Ahmedabad, Rajkot, Surat, Vadodara'), ('Haryana', 'Gurugram, Karnal'),
             ('Karnataka', 'Bangalore'), ('Kerala', 'Kochi, Trivandrum'), ('Madhya Pradesh', 'Bhopal'), ('Maharashtra', 'Mumbai, Thane, Navi Mumbai, Pune'), ('Punjab', 'Amritsar, Bathinda, Jalandhar, Ludhiana, Patiala'), ('Rajasthan', 'Jaipur'),
             ('Tamil Nadu', 'Chennai, Coimbatore'), ('Telangana', 'Hyderabad'), ('Uttar Pradesh', 'Lucknow, Noida'), ('Uttarakhand', 'Dehradun'), ('West Bengal', 'Kolkata')], ' mk')
    + '<p>Several cities also have an IDP counselling office. You can ask questions there, but you cannot sit the test.</p>'),
    ('best', 'Which centre is best for the IELTS exam?', 'fee',
    '<p><strong>No centre gives easier tests or higher marks.</strong> The test and the band scale are the same everywhere, so choose the centre you can reach without stress, with a date that leaves you time to prepare. It helps to visit once, or check the route, before test day.</p>'
    '<p><strong>What to take:</strong> your original passport, the same one you used to book. IDP does not allow phones, watches or other electronic devices in the test room, and you may not be let in if you are late.</p>'
    + src('Source: ' + ext('https://ieltsidpindia.com/information/how-to-register-for-ielts', 'IDP India, how to register for IELTS') + '. Next, pick a date from the <a href="/ielts-exam-dates">IELTS exam dates</a>.'))],
    [('Which centre is best for the IELTS exam in India?', 'The nearest one that offers your test on a date that suits you. The test and the band scale are the same at every centre, so no centre is easier.'),
     ('How do I find an IELTS exam centre near me?', 'Find your state and city on this page, then open IDP’s booking site, which shows the centres and dates near you. Go by the address on your booking confirmation.'),
     ('Where are the IELTS exam centres in Kerala?', 'We found IDP test centres in Kochi (SA Road, Kadavanthra) and Trivandrum (Kumarapuram, near the Medical College).')], None)

P['ielts-listening'] = ([('rules', 'IELTS Listening time and test rules', 'types',
    '<p><strong>The recordings take about 30 minutes, and on computer you then get 2 minutes to check your answers.</strong> The extra 10 minutes to copy answers was only for the paper test, so do not plan for it. These are the rules that decide your marks:</p>'
    + table('IELTS Listening rules at a glance', ['Rule', 'What it means for you'],
            [('Each recording plays once', 'Read the questions before it starts. There is no replay.'), ('1 mark per question', '40 questions, 40 marks. No marks are taken off for a wrong answer, so fill every gap.'), ('Word limit', 'Going over it makes the answer wrong. A hyphenated word counts as one word.'),
             ('Spelling', 'Must be correct. Practise names, months and common nouns.'), ('Capital letters', 'Do not matter. Upper case and lower case are both accepted.'), ('Typing', 'Type as you listen. The test closes by itself when the time is up.')])
    + src('Sources: ' + ext('https://takeielts.britishcouncil.org/what-is-ielts/how-it-works/test-format/listening', 'British Council, Listening test format') + ' and ' + ext('https://ielts.org/take-a-test/test-types/ielts-academic-test/ielts-academic-format-listening', 'IELTS Listening format, ielts.org') + '.'))],
    [('How much time do I get to check my answers in IELTS Listening?', '2 minutes at the end on computer. The 10 minutes for copying answers was only for the paper test.'),
     ('What are the rules of the IELTS Listening test?', 'You hear each recording once, answer 40 questions for one mark each, keep to the word limit and spell answers correctly. Wrong answers do not lose marks, and capital letters do not matter.')], 'Time and rules')

P['ielts-reading-true-false-not-given'] = ([('practice-2', 'Practice exercise 2: a harder passage', 'time',
    '<p>This one has more traps: a small sum, two events in the same period, and a plan that has not happened yet. Give yourself eight minutes, then check the table.</p>'
    '<div class="soft"><h3>Practice passage (written for this page)</h3><p>In 2016 a small coastal town launched a bicycle-sharing scheme with 200 bicycles at twenty stations. Most of the early users were tourists, and some shopkeepers complained that the stations took away parking spaces. In its second year the council nearly closed the scheme. It survived because a local hospital offered to pay for new stations close to its main entrance, so that staff could cycle to work.</p>'
    '<p>By 2022 the number of bicycles had tripled, and residents were making more trips than visitors in every month except August. Traffic in the town centre also fell during this period, in which a new bypass was opened. The council now plans to add electric bicycles, which it hopes will attract people who live in the hills to the north.</p></div>'
    + ol(['Each station had ten bicycles when the scheme started.', 'The council closed the scheme in its second year.', 'A hospital helped to pay for part of the scheme.', 'There were 600 bicycles by 2022.', 'In most months of 2022, residents made more trips than visitors.', 'Traffic in the town centre fell because more people were cycling.', 'Electric bicycles are already available at some stations.'])
    + table('Answers to exercise 2', ['Statement', 'Answer', 'Why'],
            [('1', 'NOT GIVEN', 'We know there were 200 bicycles and twenty stations, but not how they were shared out.'), ('2', 'FALSE', 'It “nearly closed the scheme”, and the scheme “survived”.'), ('3', 'TRUE', 'The hospital “offered to pay for new stations”.'), ('4', 'TRUE', 'The number “had tripled” from 200.'),
             ('5', 'TRUE', '“In every month except August” means most months.'), ('6', 'NOT GIVEN', 'Both things happened in the same period, but the passage does not say one caused the other.'), ('7', 'FALSE', 'The council “now plans to add” them, so they are not there yet.')])
    + src('For real test material, use the ' + ext(SAMPLES_AC, 'official Academic') + ' and ' + ext(SAMPLES_GT, 'General Training sample questions') + ', ielts.org.'))],
    [('Does General Training Reading have True, False, Not Given questions?', 'Yes. The question type appears in both Academic and General Training Reading, and the rules are the same.')], None)

P['ielts-reading-multiple-choice'] = ([('choose-two', 'Practice: choose TWO answers', 'faq',
    '<p><strong>In a “choose TWO letters” question, treat every option as its own true or false question.</strong> Do not look for the best pair. Tick each option the text supports, and you should be left with two.</p>'
    '<div class="soft"><p><strong>Text (written for this page):</strong> “Several companies have now tested a four-day working week. In most of the trials, staff reported less stress and fewer people left their jobs. Results for sales were mixed: some firms grew, while others saw no change. Customer service teams found the new timetable hard to plan, because the phones still had to be answered on Fridays. Small firms often said they could not afford the extra staff needed to cover the gaps.”</p>'
    '<p><strong>Which TWO problems with a four-day week does the writer mention?</strong></p><p>A. Staff felt more stressed.<br>B. It was hard to cover customer service on every working day.<br>C. Sales fell at most of the companies.<br>D. Some firms could not pay for the extra staff they needed.<br>E. More employees left their jobs.</p></div>'
    '<p><strong>Answers: B and D.</strong> A and E are the opposite of the text, which says stress went down and fewer people left. C sounds likely, but the text says sales grew or stayed the same. Notice that B and D use new words for the same ideas, while the wrong options repeat words such as “staff”, “sales” and “jobs”.</p>'
    + src('More examples: ' + ext(SAMPLES_AC, 'official IELTS Reading sample questions') + ', ielts.org. For the other question types, see the <a href="/ielts-reading">IELTS Reading guide</a>.'))],
    [('How do I answer “choose TWO letters” questions in IELTS Reading?', 'Check each option against the text on its own and tick only the ones the text supports. Each correct letter usually counts as one mark, so give two answers even if you are sure of only one.')], None)

T1 = ['The table shows what share of household income families in one city spent on four items in 2005, 2015 and 2025.',
      'Overall, housing replaced food as the largest cost, and the share spent on leisure also grew. Spending on transport, by contrast, hardly changed.',
      'In 2005, food took 32% of household income, about half as much again as housing, which stood at 21%. Ten years later the two were almost equal, at 27% and 26% respectively. By 2025 the positions had reversed: housing had climbed to 33%, while food had fallen to 22%, a drop of ten percentage points over the whole period.',
      'The other two items were smaller. Transport rose by only one percentage point, from 14% to 15%, between 2005 and 2015 and then stayed at that level. Leisure was the lowest figure in every year, but it increased steadily from 8% to 11% and then 14%, so by 2025 it was almost level with transport.']
P['ielts-writing-task-1-academic'] = ([('table-task', 'Table question: sample task and answer', 'language',
    '<p><strong>To describe a table, look for the largest number, the smallest number and the biggest change before you write a word.</strong> Then group the rows that behave in the same way. Do not go through the table row by row.</p>'
    '<p><strong>Task:</strong> The table below shows the percentage of household income spent on four items in one city in 2005, 2015 and 2025. Summarise the information by selecting and reporting the main features, and make comparisons where relevant.</p>'
    + table('Share of household income spent on four items (figures invented for practice)', ['Item', '2005', '2015', '2025'], [('Food', '32%', '27%', '22%'), ('Housing', '21%', '26%', '33%'), ('Transport', '14%', '15%', '15%'), ('Leisure', '8%', '11%', '14%')])
    + f'<h3>Sample answer ({sum(len(x.split()) for x in T1)} words)</h3>' + ''.join(f'<p>{x}</p>' for x in T1)
    + '<p><strong>How it is grouped:</strong> food and housing go together because they swapped places. Transport and leisure go together because they are the small ones. That grouping is what makes it a comparison and not a list.</p>'
    + src('Official practice tasks: ' + ext('https://ielts.org/cdn/Sample-tests/ielts-academic-writing-sample-tasks-2023.pdf', 'IELTS Academic Writing sample tasks (PDF)') + ', ielts.org.'))],
    [('How do I describe a table in IELTS Writing Task 1?', 'Find the largest and smallest figures and the biggest change, put those in your overview, then group rows that behave in a similar way and compare them. Do not report every number.')], None)

P['ielts-writing-task-2-topics'] = ([('more-questions', '10 more Task 2 questions, with sample openings', 'sample',
    '<p><strong>Practise by question type as well as by topic, because the type decides your structure.</strong> There are two questions for each type below. Each opening answers the first question in its group.</p>'
    '<h3>Agree or disagree</h3>' + ul(['Prison is not the best way to reduce crime. Education and job training work better. To what extent do you agree or disagree?', 'Public transport in cities should be free for everyone. To what extent do you agree or disagree?'])
    + '<p><strong>Sample opening:</strong> Prison punishes people, but it does not always stop them from breaking the law again. I agree that education and training do more to reduce crime, although dangerous offenders still need to be locked up.</p>'
    '<h3>Discuss both views</h3>' + ul(['Some people think news should report only facts, while others want journalists to explain what events mean. Discuss both views and give your opinion.', 'Some parents let children choose their own hobbies, while others choose for them. Discuss both views and give your opinion.'])
    + '<p><strong>Sample opening:</strong> People disagree about whether journalists should explain the news or simply report it. While I understand the wish for plain facts, I think readers often need some background to make sense of them.</p>'
    '<h3>Advantages and disadvantages</h3>' + ul(['More people are renting a home all their lives instead of buying one. Do the advantages of this outweigh the disadvantages?', 'Many shops no longer accept cash. What are the advantages and disadvantages of this?'])
    + '<p><strong>Sample opening:</strong> In many cities, buying a home is no longer the normal choice. Renting gives people freedom to move, but I believe the lack of long-term security is a bigger disadvantage.</p>'
    '<h3>Problems and solutions</h3>' + ul(['Many old buildings in city centres stand empty. What problems does this cause, and what can be done about them?', 'Fewer young people play sport after they leave school. What are the reasons for this, and how can it be changed?'])
    + '<p><strong>Sample opening:</strong> Empty buildings make a city centre feel unsafe and drive shoppers away. This essay will explain these two problems and suggest that councils offer the buildings cheaply to new businesses.</p>'
    '<h3>Two-part and positive or negative</h3>' + ul(['Many small languages are disappearing. Why is this happening, and does it matter?', 'People now watch films at home more often than in cinemas. Is this a positive or negative development?'])
    + '<p><strong>Sample opening:</strong> Small languages are disappearing mainly because young people need a larger one for work. I think this matters a great deal, since a language carries stories and knowledge that are hard to translate.</p>'
    '<p>Notice that every opening already contains the writer’s position. Check your own essays against <a href="/ielts-guide/writing-task-2-mistakes">the mistakes that keep people at 6.5</a>.</p>')],
    [('What are the latest IELTS Writing Task 2 questions?', 'IELTS does not publish questions from recent tests. Lists of “latest” or “recent” questions online come from what test takers remember, so they may be wrong. Questions change, but the five types stay the same, so practise the types.'),
     ('Are Task 2 topics different in Academic and General Training?', 'Both ask for an essay of at least 250 words on a topic of general interest, and both are marked on the same four criteria. You can practise with the same question types for either test.')], None)

P['ielts-general-training-letter-samples'] = ([('openings', 'First and last lines for 10 common letters', 'formal',
    '<p><strong>Start a General Training letter with the reason you are writing, in one sentence.</strong> Then finish with what you want to happen next. Change the details in these lines to fit your task:</p>'
    + table('Opening and closing lines by type of letter', ['Letter', 'First line', 'Last line before you sign off'],
            [('Complaint', 'I am writing to complain about a phone I bought from your shop on 4 May.', 'Please let me know by Friday how you will put this right.'), ('Request', 'I am writing to ask whether I could move my appointment to next week.', 'I would be grateful for a reply before Monday.'),
             ('Apology', 'I am writing to apologise for missing the meeting on Tuesday.', 'I will make sure this does not happen again.'), ('Job application', 'I would like to apply for the part-time post advertised on your website.', 'I am available for an interview on any weekday.'),
             ('Information', 'I would like some information about your evening courses.', 'I look forward to hearing from you.'), ('Thank you (formal)', 'I am writing to thank your staff for their help last weekend.', 'Please pass on my thanks to the whole team.'),
             ('Resignation', 'I am writing to let you know that I will be leaving my job on 30 June.', 'I am happy to train the person who replaces me.'), ('Invitation (friend)', 'I’ve got some good news, and I’d love you to be part of it.', 'Let me know if you can make it!'),
             ('Advice (friend)', 'It was great to hear from you, and I’m happy to help you decide.', 'Tell me what you choose in the end.'), ('Apology (friend)', 'I’m so sorry I missed your birthday dinner.', 'Dinner is on me next time.')])
    + '<p>Keep one tone from start to finish. “I’m”, “I’d” and exclamation marks belong in letters to friends only.</p>'
    + src('Official rules and tasks: ' + ext('https://ielts.org/take-a-test/test-types/ielts-general-training-test/ielts-general-training-format-writing', 'General Training Writing format, ielts.org') + '.'))],
    [('How do I start a General Training letter?', 'Write the greeting, such as “Dear Mr Thompson,” or “Dear Sir or Madam,”, then say why you are writing in one sentence. You do not need an address or a date.'),
     ('Can I use bullet points in the letter?', 'No. Write full paragraphs, usually one for each of the three points in the task. IELTS says the letter should not have sub-headings or bullet points.')], None)

P['ielts-speaking-introduction'] = ([('introduce', 'How to introduce yourself in IELTS Speaking', 'tips',
    '<p><strong>You do not give a self-introduction speech. You answer short questions about yourself, one at a time.</strong> The examiner asks your name, checks your ID and moves on. Compare these two replies to “Do you work or are you a student?”</p>'
    + pair('Memorised', '“Good morning sir, myself Rahul. I am hailing from Jalandhar. There are four members in my family. My father is a businessman and my mother is a homemaker. My hobbies are reading and travelling.”',
           'Natural', '“I’m a student. I’m in the last year of a computer science degree, and most of my time goes into my final project at the moment.”')
    + '<p>The first reply does not answer the question, and it sounds learnt by heart. The second answers it straight away and adds one detail.</p>'
    '<h3>More introduction questions with short answers</h3>'
    + table('Common first questions and natural answers', ['Question', 'Sample answer'],
            [('What do you like most about your job?', 'The variety, I think. One day I’m with customers, and the next I’m planning stock for the whole month.'), ('Why did you choose that subject?', 'I was always good with numbers at school, and my aunt is an accountant, so I knew what the work was like.'),
             ('What do you like about your hometown?', 'Mostly the food, to be honest. There’s a street near my house where you can eat well for very little.'), ('Who do you live with?', 'With my parents and my younger brother. It can get noisy, but I’d miss them if I moved out.'),
             ('Is there anything you would change about your home?', 'I’d add a balcony. We live on the ground floor, so we don’t get much light.'), ('What do you plan to do after your studies?', 'I’d like to work for a year or two first, and then maybe do a master’s abroad.')])
    + src('What happens in Part 1: ' + ext('https://takeielts.britishcouncil.org/prepare/ielts-academic/speaking', 'British Council, IELTS Speaking') + '.'))],
    [('How do I introduce myself in IELTS Speaking?', 'Say your full name when the examiner asks for it, then answer each question directly in 2 or 3 sentences. Do not recite a speech about your family and hobbies.')], None)

P['ielts-vocabulary-band-7'] = ([('by-topic', 'Band 7 vocabulary by topic', 'collocations',
    '<p><strong>Learn three or four phrases for each common topic, always inside a sentence.</strong> These work in both Writing Task 2 and Speaking Part 3:</p>'
    + table('Topic phrases with example sentences', ['Topic', 'Useful phrases', 'In a sentence'],
            [('Education', 'practical skills, drop out, a heavy workload, lifelong learning', 'Schools should teach practical skills such as managing money.'), ('Environment', 'renewable energy, cut emissions, single-use plastic, protect wildlife', 'Cities can cut emissions by improving public transport.'),
             ('Technology', 'rely on, data privacy, keep up with, face-to-face contact', 'Older people sometimes struggle to keep up with new apps.'), ('Health', 'a balanced diet, a sedentary lifestyle, mental well-being, prevent illness', 'Office work often leads to a sedentary lifestyle.'),
             ('Work', 'job security, work-life balance, career prospects, flexible hours', 'Many graduates value flexible hours more than a high salary.'), ('Cities', 'affordable housing, traffic congestion, the cost of living, green spaces', 'Traffic congestion gets worse when there is no affordable housing near offices.'),
             ('Crime', 'break the law, a deterrent, petty crime, repeat offenders', 'Longer sentences are not always a deterrent.')], ' vocab')
    + '<p>To make a phrase your own, write two true sentences with it: one about your life and one about your country. Then use it in your next essay from our <a href="/ielts-writing-task-2-topics">Task 2 topics</a> and check that it still sounds natural.</p>'
    + src('How vocabulary is marked: ' + ext(WRITING, 'IELTS Writing band descriptors (PDF)') + ', Lexical Resource column, ielts.org.'))],
    [('Which topics should I learn vocabulary for?', 'Start with education, environment, technology, health, work, cities and crime. They are common themes in Writing Task 2 and Speaking Part 3, so the same phrases help in both.')], None)

P['grammar-for-ielts'] = ([('exercise', 'IELTS grammar practice: correct these 8 sentences', 'practise',
    '<p><strong>Each sentence has one mistake.</strong> Write your correction before you look at the answers. If you miss two of the same kind, that is the rule to study first.</p>'
    + ol(['Each of the students have a laptop.', 'If the fees will rise, fewer students will apply.', 'There are less cars on the road than before.', 'The research were carried out in 2019.', 'People which live in cities often walk more.', 'I have visited Canada in 2022.', 'Despite it was raining, the match continued.', 'He suggested me to take the test again.'])
    + table('Answers and the rule behind each one', ['No.', 'Correct sentence', 'Rule'],
            [('1', 'Each of the students has a laptop.', '“Each” takes a singular verb.'), ('2', 'If the fees rise, fewer students will apply.', 'No “will” in the “if” part.'), ('3', 'There are fewer cars on the road than before.', '“Fewer” for things you can count.'), ('4', 'The research was carried out in 2019.', '“Research” is uncountable, so it is singular.'),
             ('5', 'People who live in cities often walk more.', '“Who” for people, “which” for things.'), ('6', 'I visited Canada in 2022.', 'Past simple with a finished time.'), ('7', 'Although it was raining, the match continued.', '“Despite” needs a noun: “despite the rain”.'), ('8', 'He suggested taking the test again.', '“Suggest” is followed by -ing or “that”.')])
    + src('How grammar is marked: ' + ext(WRITING, 'IELTS Writing band descriptors (PDF)') + ', ielts.org.'))],
    [('Which grammar rules should I learn first for IELTS?', 'Start with the ones you get wrong most often. For many Indian test takers these are articles, subject-verb agreement, past simple against present perfect, and countable and uncountable nouns.')], None)

P['clb-6-ielts-score'] = ([('answers', 'How many correct answers do you need for CLB 5 and CLB 6?', 'enough',
    '<p><strong>For CLB 5 you need about 16 correct answers in Listening and 15 in General Training Reading. For CLB 6 you need about 18 and 23.</strong> Both tests have 40 questions, so you can check a practice test against this table:</p>'
    + table('Correct answers out of 40 for CLB 5, 6 and 7 (approximate)', ['CLB level', 'Listening', 'General Training Reading'], [('CLB 5', '16 to 17', '15 to 22'), ('CLB 6', '18 to 22', '23 to 29'), ('CLB 7', '23 to 31', '30 to 31')])
    + '<p>CLB stands for Canadian Language Benchmarks, the scale Canada uses to compare language tests. It has no overall score: you get one level for each skill, and most programs look at your lowest one.</p>'
    + src('Official conversion: ' + ext(CLB, 'Express Entry language test results, canada.ca') + '. To convert your own bands, use the <a href="/ielts-clb-calculator">IELTS to CLB calculator</a>.'))],
    [('Is CLB 5 the same as IELTS 5?', 'In Listening, Writing and Speaking, yes: 5.0 is CLB 5. In General Training Reading, 4.0 is already CLB 5 and 5.0 is CLB 6.'),
     ('What does CLB mean in IELTS?', 'CLB is the Canadian Language Benchmarks scale. IELTS gives you bands, and Canada converts each band to a CLB level, skill by skill.')], None)

P['clb-8-ielts-score'] = ([('examples', 'Are you CLB 8? Example score reports', 'points',
    '<p><strong>You are CLB 8 only if all four skills reach it, so one low skill changes the answer.</strong> Find the set of scores closest to yours:</p>'
    + table('IELTS General Training scores and the CLB level of each skill', ['L, R, W, S', 'CLB levels', 'Lowest level'],
            [('7.5, 6.5, 6.5, 6.5', '8, 8, 8, 8', 'CLB 8'), ('7, 7, 7, 7', '7, 9, 9, 9', 'CLB 7'), ('8, 7, 6.5, 7', '9, 9, 8, 9', 'CLB 8'), ('8.5, 7.5, 6, 6.5', '10, 9, 7, 8', 'CLB 7'), ('7.5, 7, 7, 7', '8, 9, 9, 9', 'CLB 8')])
    + '<p>The second row surprises most people. A 7 in every skill looks stronger than CLB 8, but 7.0 in Listening is only CLB 7. Half a band more in Listening fixes it.</p>'
    + src('Official conversion: ' + ext(CLB, 'Express Entry language test results, canada.ca') + '. If Listening is the skill holding you back, see <a href="/ielts-listening-band-score">how many correct answers each band needs</a>.'))],
    [('Is CLB 8 a good score for Canada PR?', 'It is above the minimum, but CLB 9 is the usual target. For a single applicant, CLB 9 in all four skills adds 32 core points and can raise your skill transferability points as well.'),
     ('Is CLB 8 the same as IELTS 8?', 'No. CLB 8 is 7.5 in Listening and 6.5 in Reading, Writing and Speaking. IELTS 8.0 is CLB 9 in Listening and CLB 10 in the other three skills.')], None)

# one-line official links beside sections that already quote the official site or need a source of their own
LINES = {'ielts-reading-band-score': ('why-different', src('Source: ' + ext(SCORING, 'IELTS scoring in detail, ielts.org') + '.')),
         'ielts-writing-task-2-topics': ('faq', src('Official practice tasks: ' + ext('https://ielts.org/take-a-test/preparation-resources/writing-test-resources', 'IELTS Writing resources, ielts.org') + '.'))}
MK = '<style>.art table.mk th,.art table.mk td{padding:5px 12px}</style>'


def add_schema(s, qa, slug):
    i = s.index('"@type": "FAQPage"'); a = s.index('[', s.index('"mainEntity"', i)); depth, q, k = 0, False, a
    while True:                                                                      # find the end of the list of questions
        c = s[k]
        if q: k += c == '\\'; q = c != '"' if c != '\\' else True
        elif c == '"': q = True
        elif c == '[': depth += 1
        elif c == ']':
            depth -= 1
            if not depth: break
        k += 1
    end = len(s[:k].rstrip())
    new = ''.join(',\n    {\n     "@type": "Question",\n     "name": ' + json.dumps(x, ensure_ascii=False) + ',\n     "acceptedAnswer": {\n      "@type": "Answer",\n      "text": ' + json.dumps(y, ensure_ascii=False) + '\n     }\n    }' for x, y in qa)
    return s[:end] + new + s[end:]


if __name__ == '__main__':
    done = 0; sm_path = os.path.join(R, 'sitemap.xml'); sm = open(sm_path, encoding='utf-8').read()
    for slug, (secs, qa, toc) in P.items():
        f = os.path.join(R, slug, 'index.html'); s = open(f, encoding='utf-8').read()
        if f'<h2 id="{secs[0][0]}"' in s: print('already there:', slug); continue
        for id_, head, before, body in secs:
            assert f'id="{id_}"' not in s, (slug, id_); mark = f'<h2 id="{before}"'
            assert s.count(mark) == 1, (slug, before)
            at = s.index(mark); sec = s.rfind('<section', 0, at)
            if sec > 0 and re.fullmatch(r'<section[^>]*>\s*', s[sec:at]): at = sec               # stay outside a box that starts here
            s = s[:at] + f'<h2 id="{id_}">{head}</h2>\n{body}\n' + s[at:]
        if slug in LINES:
            before, line = LINES[slug]; at = s.index(f'<h2 id="{before}"'); s = s[:at] + line + '\n' + s[at:]
        if toc:
            li = f'<li><a href="#{secs[0][0]}">{toc}</a></li>'; nxt = f'<li><a href="#{secs[0][2]}">'; assert s.count(nxt) == 1, slug; s = s.replace(nxt, li + nxt)
        if ' mk"' in s and MK not in s: s = s.replace('</head>', MK + '\n</head>', 1)
        if qa and '<div class="faq">' in s:
            a = s.index('<div class="faq">', s.index('<h2 id="faq"')); m = re.compile(r'</details>(?=\s*</div>)').search(s, a)
            s = s[:m.end()] + ''.join(f'<details><summary>{html.escape(x, quote=False)}</summary><div>{html.escape(y, quote=False)}</div></details>' for x, y in qa) + s[m.end():]
            s = add_schema(s, qa, slug)
        elif qa:                                                                      # a page with plain question headings and no question data
            at = s.index('<section class="endcta'); s = s[:at] + ''.join(f'<h3>{x}</h3>\n<p>{y}</p>\n' for x, y in qa) + '\n' + s[at:]
        n = 0
        s, k = re.subn(r'(<p class="meta-line">[^\n]*?Last updated: )[^<·]*?( ·|</p>)', rf'\g<1>{SHOWN}\g<2>', s, count=1); n += k
        if not n: s, k = re.subn(r'(<p class="meta-line">[^\n]*? · Updated )[^<·]*?(</p>)', rf'\g<1>{SHOWN}\g<2>', s, count=1); n += k
        if not n: s, k = re.subn(r'(<p class="meta-line">[^\n]*?Published [^<·]*?)(</p>)', rf'\g<1> · Updated {SHOWN}\g<2>', s, count=1); n += k
        assert n == 1, (slug, 'date line'); s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{DATE}"', s)
        sm, k = re.subn(r'(<loc>https://www\.prepeve\.com/' + re.escape(slug) + r'</loc>\s*<lastmod>)[^<]*', rf'\g<1>{DATE}', sm); assert k == 1, (slug, 'sitemap')
        open(f, 'w', encoding='utf-8').write(s); done += 1; print('added:', slug)
    open(sm_path, 'w', encoding='utf-8').write(sm)
    print(done, 'pages changed')

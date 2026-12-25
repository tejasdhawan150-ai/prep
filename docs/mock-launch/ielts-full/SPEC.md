# Full-length IELTS mock test: writing spec

You are rewriting ONE PrepEve IELTS mock test so it matches the length and difficulty of the real computer-delivered IELTS.
The current version is /home/user/prep/assets/mock/testN.js (read it first: it shows the data format and tone). It is far too short and too easy.
Keep its topics where they are good; rewrite freely. Write ONLY this file: SP/draft/testN.js (SP = the scratchpad path in your task). Do not edit the repo, do not commit, do not push, do not start servers, do not spawn agents.

## Hard rules
- 100% original text and questions. Never copy or closely paraphrase Cambridge, British Council, IDP or any published test.
- Facts must be true and well established. Never invent a study, statistic, quotation, person or organisation and present it as real. Say "one study" or "researchers" only for findings you are sure exist. Fictional places, companies and people are fine in Listening and in General Training Sections 1 and 2.
- British spelling. No politics, religion, violence, alcohol or anything upsetting. No real company names.
- Straight JS: `window.PE_TEST = {...}` as in the current file. Use \u2019 or real curly apostrophes inside single-quoted strings, never a bare '.

## Length (checked by the validator)
- Listening script words: Part 1 600-800, Part 2 600-800, Part 3 700-900, Part 4 700-900 (total 2,600-3,300).
- Academic reading: 3 passages, 750-950 words each, total 2,300-2,750. Each passage lettered <b>A</b>, <b>B</b>... whenever a question refers to paragraphs.
- General Training: total 2,150-2,700. Section 1 = two or three short everyday texts; Section 2 = two workplace texts; Section 3 = one 750-950 word general-interest passage.

## Difficulty
- Order of difficulty rises: Part/Passage 1 is accessible (about band 5-6), 3 and 4 need band 7+ skills.
- Questions PARAPHRASE the text; do not lift the same words. Only gap answers are copied from the text.
- Questions in each group follow the order of the text (except headings and matching).
- Listening must contain natural distractors: corrections ("no, sorry, it's..."), rejected options, two prices, an option that was true last year. The wrong options in MCQs must be mentioned in the recording and ruled out.
- Academic Passage 3 is an argument with a writer's opinion, abstract vocabulary and longer sentences.
- FALSE = contradicted by the text. NOT GIVEN = the topic is there but the claim cannot be decided. At least one of each in every T/F/NG set, and never predictable from common sense.
- Every answer must be uniquely right. Every distractor must be definitely wrong.
- Answer letters spread out: no letter used for more than half of an MCQ set.

## Question types (40 questions per section, 10 per listening part, passages 13/13/14)
Use at least 5 different types across Academic Reading, 4 in GT, and 4 in Listening. Types in the data format:
- `gap`: {type,from,to,instructions,html} with [[n]] blanks (notes, form, table, summary, sentence completion, flow chart). State the word limit exactly and keep every answer inside it.
- `mcq`: items [{n,q,o:[3 or 4 options]}]; answer 'A'..'D'. Listening uses 3 options, Reading 4.
- `multi` (NEW: choose TWO letters): {type:'multi', from:21, to:22, instructions:'Choose TWO letters, A-E.', q:'Which TWO ...?', o:[5 options]}. Answers {21:'B',22:'D'}; marked in any order. Exactly two question numbers per group.
- `tfng` (yn:true for YES/NO/NOT GIVEN), `headings` (list of roman-numeral headings, at least 2 more than needed), `match` (box + letters + items; use it for matching features, sentence endings, and "Which paragraph contains the following information?" with letters 'ABCDEFG').
- A `match` or `gap` group may carry `svg:'<svg ...>'`, shown above the questions, for a simple plan or labelled diagram. Only include one if you render it with Playwright and look at it at 375px and 1200px; text must be readable on a phone.

## Listening structure
- Part 1: phone or face-to-face conversation, everyday. Part 2: one speaker, everyday. Part 3: two speakers, university discussion. Part 4: one speaker, lecture.
- `script`: [[gender,text],...] with gender 'M' or 'F'. At most ONE man and ONE woman per part (we have two voices). Parts 2 and 4: a single voice; use 'M' in one and 'F' in the other. Break monologues into lines of 25-70 words.
- Parts 1, 2 and 3 are played in two halves. Give `split: k` (index in `script` where the second half starts), `intro` (scene + "First, you have some time to look at questions 1 to 5.") and `intro2` ("Before you hear the rest of the conversation, you have some time to look at questions 6 to 10."). The halves' question ranges must match where the answers are spoken. Part 4 has no split.
- Text will be read by a voice model: write numbers as you want them spoken when unclear, spell names as 'O, K, A, F, O, R', no brackets, no stage directions, no abbreviations a voice would misread.
- Spoken style for conversations: hesitations, short turns, questions, reactions.

## Explanations (NEW, required)
- Each listening part: `explain: {1:'...',...}`. readingA and readingG: `explain: {1:'...',...,40:'...'}`.
- One or two short sentences in simple English saying where the answer is and why the tempting wrong choice is wrong. For reading, quote the key words from the text. For NOT GIVEN say what is missing.

## Writing
- academic.t1: use the chart type assigned in your task. Data must be plausible and described as fictional or general ("in one country", "a survey of students at one college"), never attributed to a real source. Formats:
  - bar/line: chart:{type:'bar'|'line', title, unit:'%', x:['2000','2010'...], series:[['Canada',[42,79]],...], max:100}
  - pie: chart:{type:'pie', pies:[{title:'1995', slices:[['Rent',34],...]},{...}]} (each pie totals 100)
  - table: chart:{type:'table', title, cols:['City','2005','2015'], rows:[['...',12,34],...]}
  - process: chart:{type:'process', title, steps:['...', ... 6-9 short steps]}
- academic.t2, gt.t1 (letter with 3 bullets, 'Begin your letter as follows'), gt.t2: exam-style prompts as in the current file.

## Speaking
- part1: 9 questions on 3 topics, 3 each. The first question of each topic opens with "Let's talk about ..." or "Now let's talk about ...". The first topic is home, work or studies.
- part2: {card, points:[3], last, follow:'one short follow-up question'}. part3: 5 questions, rising from general to abstract. topic: short noun phrase that fits "We have been talking about ___".

## Top level
window.PE_TEST = { id:N, title:'PrepEve IELTS Mock Test N', full:true, audio:'/assets/mock/audio/tN/', listening, readingA, readingG, writing, speaking }

## Before you finish (all required)
1. `node SP/draft/valid.js N` must print PASS. Fix every error, and look at every warning.
2. Blind re-solve: go through all 120 questions using only the script/passage and question, ignoring the key; compare with the key; fix anything ambiguous, any question with two defensible answers, and any NOT GIVEN that is really FALSE.
3. Check each split: every answer for the first range is spoken before `split`, the rest after.
4. Report in under 200 words: word counts, question types used, anything you are unsure about, any fact a human should check. No file dumps.

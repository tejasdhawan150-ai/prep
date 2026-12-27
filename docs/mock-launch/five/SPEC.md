# Tests 2 to 5 for one exam

You write four practice tests in exactly the same format as the existing Test 1. Files: FIVE/{exam}/test2.js ... test5.js, where FIVE = /tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/five and {exam} is pte, celpip or fr. Test 1 is /home/user/prep/assets/mock-{exam}/test1.js: read it completely first. Copy its structure, field names, ids, clip names, numbering, timings and header comment (with the new number). Only the content changes.

Rules
- 100% original. Never copy or closely paraphrase published exam material. Fictional people, towns and organisations. Any real-world fact must be true and well known; no invented statistics about real places, no named real companies.
- No topic, text type situation or answer pattern repeated from Test 1 or between your four tests. Plan 4 topic lists before writing.
- Same difficulty and length as Test 1 (the checker compares word counts). Test 2 to 5 must be equally hard.
- Every answer has exactly one defensible right option; distractors are mentioned in the text or recording and ruled out by it. Right options are not longer or more careful than the wrong ones.
- Spread the right letters evenly and unpredictably.
- `why`: one or two short sentences in simple English that quote the key words. If a `why` names an option by letter, the letter must be right.
- Spoken text must sound like real speech and be safe for a text-to-speech voice (no abbreviations or symbols it would misread).
- No politics, religion, alcohol, violence or anything upsetting. Mixed, everyday names.
- Straight valid JS. Use curly apostrophes or escape them inside single-quoted strings.

Work through one test at a time: write the file, run `node FIVE/check.js {exam} N`, fix until PASS, look at every warning. Then solve that test yourself from the text only and correct anything ambiguous before starting the next.
Edit nothing outside FIVE/{exam}. No commits, no servers, no spawning agents. Be economical: do not print whole files, do not re-read what you wrote.
Final report in under 200 words: PASS status of each test, topics used, anything you are unsure about.

#!/bin/bash
# launch copy for the PTE, CELPIP and French mock tests
SP=/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad; P=/home/user/prep; R=$SP/relC; cd $P; git fetch -q origin main
[ -d $R ] || git worktree add -q --detach $R origin/main; cd $R && git checkout -q --detach origin/main && git reset -q --hard origin/main && git clean -fdq
for f in api/ielts-score.js api/pte-score.js api/celpip-score.js api/french-score.js api/_public.js vercel.json privacy/index.html ielts-mock-test/start pte-mock-test celpip-mock-test french-mock-test practice-room pte-question-types/index.html pte-score-chart/index.html pte-vs-ielts/index.html pte/index.html celpip-vs-ielts/index.html celpip-exam-fee/index.html tcf-canada/index.html french-for-canada-pr/index.html tef-canada/index.html assets/mock/start.js assets/mock-pte assets/mock-celpip assets/mock-fr assets/img/mock; do mkdir -p $R/$(dirname $f); cp -r $P/$f $R/$(dirname $f)/; done
for x in pte celpip french; do cp $SP/land3/$x/index.html $R/$x-mock-test/index.html; done
for p in pte-coaching celpip french-online-coaching; do cp $SP/coach/$p.html $R/$p/index.html; done
python3 - <<'P'
import re
R='/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad/relC/'
s=open(R+'sitemap.xml').read()
m=re.search(r'  <url><loc>https://www\.prepeve\.com/ielts-mock-test</loc>[^\n]*\n',s); add=''
for x in ('pte','celpip','french'):
    if '/%s-mock-test<'%x not in s: add+=re.sub(r'<lastmod>[\d-]+','<lastmod>2026-12-24',m[0].replace('ielts-mock-test',x+'-mock-test'))
s=s.replace(m[0],m[0]+add)
for p in ('pte-coaching','celpip','french-online-coaching','privacy','pte-question-types','pte-score-chart'): s=re.sub(r'(<loc>https://www\.prepeve\.com/%s</loc><lastmod>)[\d-]+'%p,r'\g<1>2026-12-24',s)
open(R+'sitemap.xml','w').write(s)
l=open(R+'llms.txt').read(); a=re.search(r'- \[[^\]]*\]\(https://www\.prepeve\.com/ielts-mock-test\)[^\n]*\n',l)
new=''.join('- [%s](https://www.prepeve.com/%s-mock-test): %s\n'%x for x in (
 ('Free PTE Mock Tests Online with AI Scoring','pte','three free PTE Academic mock tests, 25 tasks each in 20 question types, about 75 minutes, estimated score from 10 to 90 for each skill, every Reading and Listening answer explained; also task list, score tables and a 4-week plan'),
 ('Free CELPIP Mock Tests Online with Estimated CLB Level','celpip','three free CELPIP-General practice tests, each with 62 Listening and Reading questions, 2 Writing tasks and 4 Speaking tasks, estimated CELPIP/CLB level for each skill, answers explained; also correct answers needed for each level'),
 ('Free French Mock Tests for TEF Canada and TCF Canada','french','three free French practice tests with English instructions, 30 Listening and Reading questions, 2 Writing and 2 Speaking tasks each, levels A2 to B2, estimated NCLC level for each skill, answers explained in English')))
if '/pte-mock-test' not in l: l=l.replace(a[0],a[0]+new)
open(R+'llms.txt','w').write(l)
P
git add -A; git status --short | awk '{print $1" "$2}' | sed -E 's#(assets/mock[^/]*|practice-room)/.*#\1/...#' | sort | uniq -c
grep -rlF "$(cat $SP/mockkey.txt)" --exclude-dir=.git . && echo "CODE FOUND" || echo "no access code in files"
grep -rln "practice-room" --include=*.html --include=*.txt --include=*.xml . | grep -v "^./practice-room" || echo "no public mention of the practice room"

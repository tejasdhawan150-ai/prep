#!/bin/bash
# quick-script.sh "title" /abs/script.py : applies one script to a clean copy of main and releases it
SP=/tmp/claude-0/s/985936054051/scratchpad; P=/home/user/prep; R=$SP/relA; G=repos/tejasdhawan150-ai/prep; BR=claude/prepeve-conversion-redesign-hibhuq; T="$1"; shift
cd $P; git fetch -q origin main $BR; [ -d $R ] || git worktree add -q --detach $R origin/main; cd $R; git reset -q --hard; git clean -fdq; git checkout -q --detach origin/main; python3 -I "$1" "$R" | tail -1; git add -A; git status --short | wc -l
[ -n "$(git status --short)" ] || { echo "nothing changed"; exit 1; }
node -e '
const {createHash}=require("crypto"),fs=require("fs");const H=(fs.readFileSync("api/_mockkey.js","utf8").match(/[0-9a-f]{64}/)||[])[0];if(!H){console.log("no fingerprint");process.exit(1)}
const d=require("child_process").execSync("git diff --cached",{maxBuffer:1<<30}).toString();const seen=new Set(d.match(/[A-Za-z0-9_\-]{6,99}/g)||[]);for(const t of seen)if(createHash("sha256").update(t).digest("hex")===H){console.log("STOP private code found");process.exit(1)}' || exit 1
printf '%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01S6UTQ2Sxu6DNdy9cnjkSVj\n' "$T" > $SP/msg; git commit -q -F $SP/msg
M=$(git commit-tree HEAD^{tree} -p $(git rev-parse origin/$BR) -p origin/main -F $SP/msg); git push -q origin $M:refs/heads/$BR || exit 1
for i in $(seq 40); do s=$(gh api $G/commits/$M/status --jq .state); [ "$s" = success ] && break; sleep 4; done; echo "preview $s"; [ "$s" = success ] || exit 1
printf '%s\n\n🤖 Generated with [Claude Code](https://claude.com/claude-code)\n\nhttps://claude.ai/code/session_01S6UTQ2Sxu6DNdy9cnjkSVj\n' "$T" > $SP/prq.md
N=$(gh api $G/pulls -f title="$T" -f head=$BR -f base=main -F body=@$SP/prq.md --jq .number); S=$(gh api -X PUT $G/pulls/$N/merge -f merge_method=squash -f sha=$M -f commit_title="$T (#$N)" --jq .sha); echo "PR $N $S"
for i in $(seq 40); do s=$(gh api $G/commits/$S/status --jq .state); [ "$s" = success ] && break; sleep 4; done; echo "live $s"

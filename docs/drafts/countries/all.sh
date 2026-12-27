# every country page on a clean copy: bash all.sh <site>
SP=/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad; set -e
for x in A B C E; do python3 -I $SP/cp/$x/page.py $1 | tail -1; done
bash $SP/cb/canada.sh $1

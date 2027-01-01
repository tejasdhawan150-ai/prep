# whole Canada page in order: bash canada.sh <site>
SP=/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad; set -e
python3 -I $SP/cb/country-best.py $1; git -C $1 checkout -q -- ielts-coaching-uae/index.html; python3 -I $SP/cb/canada-more.py $1; python3 -I $SP/cb/canada-improve.py $1 | tail -1; python3 -I $SP/cb/canada-final.py $1

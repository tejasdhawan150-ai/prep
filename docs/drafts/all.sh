# rebuild every held draft in the right order: bash all.sh <site>
SP=/tmp/claude-0/-home-user-prep/a4b9226f-9663-57ed-b849-d8dfb3f6e6e7/scratchpad; R=$1; set -e
python3 -I $SP/cc/clean-coaching.py $R; python3 -I $SP/box/booster-boxes.py $R; python3 -I $SP/fc/clean-french.py $R | tail -1; python3 -I $SP/fc/french-courses.py $R | wc -l; [ -f $SP/fc/review-fixes.py ] && python3 -I $SP/fc/review-fixes.py $R; python3 -I $SP/sf/score-faq.py $R | tail -1
python3 -I $SP/fc/trainer-detail.py $R

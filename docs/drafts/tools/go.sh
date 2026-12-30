#!/bin/bash
# go.sh "title" /abs/script.py : full site check on relC as it stands, then release
SP=/tmp/claude-0/s/985936054051/scratchpad; rm -f $SP/sc-[0-3].txt; export NODE_PATH=$(npm root -g)
for i in 0 1 2 3; do SC_ROOT=$SP/relC SHARDS=4 SHARD=$i timeout 170 node $SP/sc4.js > $SP/sc-$i.txt 2>&1 & done; wait
grep -h FAIL $SP/sc-[0-3].txt | head -5; n=$(cat $SP/sc-[0-3].txt | grep -c "All checks passed"); echo "shards passed: $n"; [ "$n" -eq 4 ] || exit 1
bash $SP/quick-script.sh "$1" "$2"

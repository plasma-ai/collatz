#!/usr/bin/env bash
# Recompute the exhaustive finite frontier.  Expected wall time: about 45 min.
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="${1:-$HERE/output/full_frontier}"
PYTHON_BIN="${PYTHON_BIN:-python3}"
mkdir -p "$OUT"

run() {
    local name="$1"
    local start="$2"
    local end="$3"
    local threshold="$4"
    "$PYTHON_BIN" "$HERE/run_parallel_search.py" \
        --start "$start" --end "$end" --threshold "$threshold" --shards 16 \
        --max-hits-per-shard 256 --output "$OUT/$name.json" \
        2>&1 | tee "$OUT/$name.log"
}

run search_v13_20m 1 20000001 13
run search_v13_5b 20000001 5000000000 13
run search_v16_20b 5000000000 20000000000 16
run search_v19_60b 20000000000 60000000000 19
run search_v22_100b 60000000000 100000000000 22
run search_v22_200b 100000000000 200000000000 22

"$PYTHON_BIN" "$HERE/frontier_audit.py" \
    --search-dir "$OUT" --source "$HERE/search_witness.c" \
    --output "$OUT/frontier_audit.json" | tee "$OUT/frontier_audit.log"

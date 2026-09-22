#!/bin/bash
# Host reading before a paid launch or a Lean build (campaign/guides/
# captain.md "Before the first launch"). The thresholds are the guides':
# campaign/guides/commissioning.md "Render and launch one leaf" (a paid
# launch: at least 64 GiB free, no swap in use, no lean or lake process, fewer
# than 1,000 processes, fewer than 50 Python interpreters) and lean/README.md
# "Building" (a Lean build: at least 40 GiB free, the other three the same).
# lean/README.md states no interpreter count; captain.md applies the
# interpreter threshold to a build as well. Prints every reading with a
# `date -u` line and exits 1 past any threshold; the caller stops until the
# cause is found. Appends to a log when one is given.
#
# Usage: host_reading.sh launch|lean [<log path>]
set -uo pipefail
MODE=${1:?launch or lean}
LOG=${2:-}
case "$MODE" in
    launch) MIN_FREE_GIB=64 ;;
    lean) MIN_FREE_GIB=40 ;;
    *)
        echo "usage: host_reading.sh launch|lean [<log>]" >&2
        exit 2
        ;;
esac
MAX_PROCS=1000
MAX_PY=50
PAGE_SIZE=$(vm_stat | sed -n 's/.*page size of \([0-9]*\) bytes.*/\1/p')
FREE_PAGES=$(vm_stat | awk '/Pages free/ {gsub("\\.", "", $3); print $3}')
FREE_GIB=$((FREE_PAGES * PAGE_SIZE / 1073741824))
SWAP=$(sysctl -n vm.swapusage)
SWAP_USED=$(echo "$SWAP" | sed -n 's/.*used = \([0-9.]*\)M.*/\1/p')
LEAN_N=$(pgrep -x lean | wc -l | tr -d ' ')
LAKE_N=$(pgrep -x lake | wc -l | tr -d ' ')
PROCS=$(ps -e | wc -l | tr -d ' ')
PY_N=$(pgrep -x 'python3(\.[0-9]+)?' | wc -l | tr -d ' ')
FAIL=0
REPORT=$(
    echo "== host reading ($MODE) $(date -u)"
    echo "free: $FREE_PAGES pages x $PAGE_SIZE bytes = $FREE_GIB GiB (threshold $MIN_FREE_GIB GiB)"
    echo "hw.memsize: $(sysctl -n hw.memsize)"
    echo "swap: $SWAP (used $SWAP_USED M; threshold 0)"
    echo "lean processes: $LEAN_N; lake processes: $LAKE_N (threshold 0)"
    echo "processes (ps -e | wc -l): $PROCS (threshold $MAX_PROCS)"
    echo "python interpreters: $PY_N (threshold $MAX_PY)"
)
echo "$REPORT"
if [ "$FREE_GIB" -lt "$MIN_FREE_GIB" ]; then
    echo "FAIL: free memory under threshold"
    FAIL=1
fi
if [ "${SWAP_USED%.*}" != "0" ] && [ -n "$SWAP_USED" ]; then
    echo "FAIL: swap in use"
    FAIL=1
fi
if [ "$LEAN_N" != "0" ] || [ "$LAKE_N" != "0" ]; then
    echo "FAIL: a lean or lake process runs"
    FAIL=1
fi
if [ "$PROCS" -ge "$MAX_PROCS" ]; then
    echo "FAIL: process count at or over threshold"
    FAIL=1
fi
if [ "$PY_N" -ge "$MAX_PY" ]; then
    echo "FAIL: python interpreter count at or over threshold"
    FAIL=1
fi
if [ "$FAIL" = "0" ]; then echo "verdict: host reading passes for $MODE"; else echo "verdict: HOST READING FAILS for $MODE"; fi
if [ -n "$LOG" ]; then
    mkdir -p "$(dirname "$LOG")"
    {
        echo
        echo "$REPORT"
        echo "verdict: $([ "$FAIL" = "0" ] && echo pass || echo FAIL)"
    } >>"$LOG"
fi
exit "$FAIL"

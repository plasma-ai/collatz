#!/bin/bash
# Host reading before a paid launch or a Lean build (campaign/guides/
# captain.md "Before the first launch"). The thresholds are the guides',
# campaign/guides/commissioning.md "Render and launch one leaf", the same for
# a launch and a build: at least 10 GiB of memory available per Lean thread
# (LEAN_NUM_THREADS, 4 when unset as in lean/scripts/gate.sh, so 40 GiB; a
# build at 4 threads needs roughly 15 GiB, lean/README.md "Building", and the
# rest is room for the programs already running), no swap-outs during the
# reading's window and at most 1 GiB of swap in use, no lean or lake process,
# fewer than 1,000 processes, fewer than 50 Python interpreters.
# The memory figures are memory_reading.sh's, read with the platform's own
# tools and evaluated at both ends of the window.
# The swap test samples the Swapouts count at both ends of a window
# (30 seconds by default; HOST_READING_SWAP_WINDOW sets another, 0 for a
# test fixture) and reads swap in use once: pages swapped out during the
# window, or more than 1024 M in use (the figure compared as read, with its
# decimals), fail the reading; leftover swap under that figure with no
# swap-outs passes. During a campaign this swap test governs every reading,
# Lean builds included (captain.md "Lean and memory"). An unparseable
# reading fails before any threshold, with the helper's FAIL line in the
# report; on a platform with no memory reading the helper's NOTE line stands
# in the report, no memory threshold is applied and the process thresholds
# decide alone. Prints every reading with a `date -u` line and exits 1 past
# any threshold; the caller stops until the cause is found. Appends to a log
# when one is given.
#
# Usage: host_reading.sh launch|lean [<log path>]
set -uo pipefail
MODE=${1:?launch or lean}
LOG=${2:-}
case "$MODE" in
    launch | lean) ;;
    *)
        echo "usage: host_reading.sh launch|lean [<log>]" >&2
        exit 2
        ;;
esac
THREADS=${LEAN_NUM_THREADS:-4}
if ! [[ "$THREADS" =~ ^[1-9][0-9]*$ ]]; then
    echo "host_reading.sh: LEAN_NUM_THREADS must be a positive whole number, not '$THREADS'" >&2
    exit 2
fi
OPS=$(cd "$(dirname "$0")" && pwd)
MIN_AVAIL_GIB=$((THREADS * 10))
MAX_PROCS=1000
MAX_PY=50
MAX_SWAP_USED_M=1024
SWAP_WINDOW=${HOST_READING_SWAP_WINDOW:-30}
# The memory reading at both ends of the swap window: the figures are the
# first reading's, the second supplies the Swapouts count at the window's
# end. An unparseable reading keeps the helper's FAIL line in place of the
# figures, and a platform with no reading its NOTE line.
UNPARSEABLE=""
UNAVAILABLE=""
if VALUES=$(bash "$OPS/memory_reading.sh" --values); then
    eval "$VALUES"
    SWAPOUTS_BEFORE=$SWAPOUTS
    sleep "$SWAP_WINDOW"
    if VALUES=$(bash "$OPS/memory_reading.sh" --values); then
        SWAPOUTS_AFTER=$(echo "$VALUES" | sed -n 's/^SWAPOUTS=//p')
    else
        UNPARSEABLE=$VALUES
    fi
elif [ "$?" = 3 ]; then
    UNAVAILABLE=$VALUES
else
    UNPARSEABLE=$VALUES
fi
LEAN_N=$(pgrep -x lean | wc -l | tr -d ' ')
LAKE_N=$(pgrep -x lake | wc -l | tr -d ' ')
PROCS=$(ps -e | wc -l | tr -d ' ')
PY_N=$(pgrep -x 'python3(\.[0-9]+)?' | wc -l | tr -d ' ')
FAIL=0
REPORT=$(
    echo "== host reading ($MODE) $(date -u)"
    if [ -n "$UNPARSEABLE" ]; then
        echo "$UNPARSEABLE"
    elif [ -n "$UNAVAILABLE" ]; then
        echo "$UNAVAILABLE; no memory threshold applied"
    else
        echo "available: $AVAIL_GIB GiB of $((MEMSIZE / 1073741824)) GiB (threshold $MIN_AVAIL_GIB GiB, LEAN_NUM_THREADS $THREADS); used by programs $USED_GIB GiB = $USED_DETAIL; free pages $FREE_PAGES = $FREE_GIB GiB"
        echo "memory size: $MEMSIZE bytes"
        echo "swap: $SWAP (used $SWAP_USED_M M; threshold $MAX_SWAP_USED_M M)"
        echo "swapouts: $SWAPOUTS_BEFORE before, $SWAPOUTS_AFTER after, over $SWAP_WINDOW s (threshold: no rise)"
    fi
    echo "lean processes: $LEAN_N; lake processes: $LAKE_N (threshold 0)"
    echo "processes (ps -e | wc -l): $PROCS (threshold $MAX_PROCS)"
    echo "python interpreters: $PY_N (threshold $MAX_PY)"
)
echo "$REPORT"
# The memory thresholds; an unparseable reading has its FAIL line in the
# report, and a platform with no reading has no memory threshold.
if [ -n "$UNPARSEABLE" ]; then
    FAIL=1
elif [ -z "$UNAVAILABLE" ]; then
    if [ "$AVAIL_GIB" -lt "$MIN_AVAIL_GIB" ]; then
        echo "FAIL: available memory under threshold"
        FAIL=1
    fi
    # The swap figure is compared as the decimal it is read as.
    if awk -v used="$SWAP_USED_M" -v max="$MAX_SWAP_USED_M" 'BEGIN { exit !(used > max) }'; then
        echo "FAIL: more than $MAX_SWAP_USED_M M of swap in use"
        FAIL=1
    fi
    if [ "$SWAPOUTS_AFTER" -gt "$SWAPOUTS_BEFORE" ]; then
        echo "FAIL: pages swapped out during the reading"
        FAIL=1
    fi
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

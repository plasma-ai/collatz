#!/bin/bash
# Host reading before a paid launch or a Lean build (campaign/guides/
# captain.md "Before the first launch"). The thresholds are the guides':
# campaign/guides/commissioning.md "Render and launch one leaf" (a paid
# launch: at least 40 GiB of memory available, no swap-outs during the
# reading's window and at most 1 GiB of swap in use, no lean or lake process,
# fewer than 1,000 processes, fewer than 50 Python interpreters) and
# lean/README.md "Building" (a Lean build: at least 40 GiB available, the
# other three the same). Available memory is hw.memsize minus the memory
# programs use, counted as Activity Monitor counts Memory Used: vm_stat's
# anonymous pages minus the purgeable ones, plus the wired pages, plus the
# pages occupied by the compressor, times the page size; the file cache,
# which macOS evicts on demand, counts as available.
# The swap test samples vm_stat's Swapouts counter at both ends of a window
# (30 seconds by default; HOST_READING_SWAP_WINDOW sets another, 0 for a
# test fixture) and reads vm.swapusage once: pages swapped out during the
# window, or more than 1024 M in use (the figure compared as read, with its
# decimals), fail the reading; leftover swap under that figure with no
# swap-outs passes. During a campaign this swap test governs every reading,
# Lean builds included (captain.md "Lean and memory"). lean/README.md states
# no interpreter count; captain.md applies the interpreter threshold to a
# build as well. The memory figures are memory_reading.sh's, evaluated at
# both ends of the window; an unparseable reading fails before any
# threshold, with the helper's FAIL line in the report. Prints every reading
# with a `date -u` line and exits 1 past any threshold; the caller stops
# until the cause is found. Appends to a log when one is given.
#
# Usage: host_reading.sh launch|lean [<log path>]
set -uo pipefail
MODE=${1:?launch or lean}
LOG=${2:-}
case "$MODE" in
    launch) MIN_AVAIL_GIB=40 ;;
    lean) MIN_AVAIL_GIB=40 ;;
    *)
        echo "usage: host_reading.sh launch|lean [<log>]" >&2
        exit 2
        ;;
esac
OPS=$(cd "$(dirname "$0")" && pwd)
MAX_PROCS=1000
MAX_PY=50
MAX_SWAP_USED_M=1024
SWAP_WINDOW=${HOST_READING_SWAP_WINDOW:-30}
# The memory reading at both ends of the swap window: the figures are the
# first reading's, the second supplies the Swapouts count at the window's
# end. An unparseable reading keeps the helper's FAIL line in place of the
# figures.
UNPARSEABLE=""
if VALUES=$(bash "$OPS/memory_reading.sh" --values); then
    eval "$VALUES"
    SWAPOUTS_BEFORE=$SWAPOUTS
    sleep "$SWAP_WINDOW"
    if VALUES=$(bash "$OPS/memory_reading.sh" --values); then
        SWAPOUTS_AFTER=$(echo "$VALUES" | sed -n 's/^SWAPOUTS=//p')
    else
        UNPARSEABLE=$VALUES
    fi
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
    else
        echo "available: $AVAIL_GIB GiB of $((MEMSIZE / 1073741824)) GiB (threshold $MIN_AVAIL_GIB GiB); used by programs $USED_GIB GiB = anonymous $ANON_PAGES - purgeable $PURGEABLE_PAGES + wired $WIRED_PAGES + compressor $COMPRESSOR_PAGES pages x $PAGE_SIZE bytes; free pages $FREE_PAGES = $FREE_GIB GiB"
        echo "hw.memsize: $MEMSIZE"
        echo "swap: $SWAP (used $SWAP_USED_M M; threshold $MAX_SWAP_USED_M M)"
        echo "swapouts: $SWAPOUTS_BEFORE before, $SWAPOUTS_AFTER after, over $SWAP_WINDOW s (threshold: no rise)"
    fi
    echo "lean processes: $LEAN_N; lake processes: $LAKE_N (threshold 0)"
    echo "processes (ps -e | wc -l): $PROCS (threshold $MAX_PROCS)"
    echo "python interpreters: $PY_N (threshold $MAX_PY)"
)
echo "$REPORT"
# The memory thresholds; an unparseable reading has its FAIL line in the report.
if [ -n "$UNPARSEABLE" ]; then
    FAIL=1
else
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

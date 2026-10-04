#!/bin/bash
# Host reading before a paid launch or a Lean build (campaign/guides/
# captain.md "Before the first launch"). The thresholds are the guides':
# campaign/guides/commissioning.md "Render and launch one leaf" (a paid
# launch: at least 40 GiB of memory available, no swap-outs during the
# reading's window and at most 1 GiB of swap in use, no lean or lake process,
# fewer than 1,000 processes, fewer than 50 Python interpreters) and
# lean/README.md "Building" (a Lean build: at least 40 GiB available, the
# other four the same). Available memory is hw.memsize minus the memory
# programs use, counted as Activity Monitor counts Memory Used: vm_stat's
# anonymous pages minus the purgeable ones, plus the wired pages, plus the
# pages occupied by the compressor, times the page size; the file cache,
# which macOS evicts on demand, counts as available.
# The swap test samples vm_stat's Swapouts counter at both ends of a window
# (30 seconds by default; HOST_READING_SWAP_WINDOW sets another, 0 for a
# test fixture) and reads vm.swapusage once: pages swapped out during the
# window, or more than 1024 M in use, fail the reading; leftover swap under
# that figure with no swap-outs passes. During a campaign this swap test
# governs every reading, Lean builds included (captain.md "Lean and memory").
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
    launch) MIN_FREE_GIB=40 ;;
    lean) MIN_FREE_GIB=40 ;;
    *)
        echo "usage: host_reading.sh launch|lean [<log>]" >&2
        exit 2
        ;;
esac
MAX_PROCS=1000
MAX_PY=50
MAX_SWAP_USED_M=1024
SWAP_WINDOW=${HOST_READING_SWAP_WINDOW:-30}
VM_STAT=$(vm_stat)
PAGE_SIZE=$(echo "$VM_STAT" | sed -n 's/.*page size of \([0-9]*\) bytes.*/\1/p')
FREE_PAGES=$(echo "$VM_STAT" | awk '/^Pages free:/ {gsub("\\.", "", $3); print $3}')
ANON_PAGES=$(echo "$VM_STAT" | awk '/^Anonymous pages:/ {gsub("\\.", "", $3); print $3}')
PURGEABLE_PAGES=$(echo "$VM_STAT" | awk '/^Pages purgeable:/ {gsub("\\.", "", $3); print $3}')
WIRED_PAGES=$(echo "$VM_STAT" | awk '/^Pages wired down:/ {gsub("\\.", "", $4); print $4}')
COMPRESSOR_PAGES=$(echo "$VM_STAT" | awk '/^Pages occupied by compressor:/ {gsub("\\.", "", $5); print $5}')
MEMSIZE=$(sysctl -n hw.memsize)
USED_PAGES=$((ANON_PAGES - PURGEABLE_PAGES + WIRED_PAGES + COMPRESSOR_PAGES))
USED_GIB=$((USED_PAGES * PAGE_SIZE / 1073741824))
AVAIL_GIB=$(((MEMSIZE - USED_PAGES * PAGE_SIZE) / 1073741824))
FREE_GIB=$((FREE_PAGES * PAGE_SIZE / 1073741824))
SWAPOUTS_BEFORE=$(vm_stat | awk '/Swapouts/ {gsub("\\.", "", $2); print $2}')
sleep "$SWAP_WINDOW"
SWAPOUTS_AFTER=$(vm_stat | awk '/Swapouts/ {gsub("\\.", "", $2); print $2}')
SWAP=$(sysctl -n vm.swapusage)
# vm.swapusage prints the used figure as "<number>M" or "<number>G".
SWAP_USED_M=$(echo "$SWAP" | sed -n 's/.*used = \([0-9.]*\)\([MG]\).*/\1 \2/p' | awk '{ v = $1; if ($2 == "G") v = v * 1024; printf "%d", v }')
LEAN_N=$(pgrep -x lean | wc -l | tr -d ' ')
LAKE_N=$(pgrep -x lake | wc -l | tr -d ' ')
PROCS=$(ps -e | wc -l | tr -d ' ')
PY_N=$(pgrep -x 'python3(\.[0-9]+)?' | wc -l | tr -d ' ')
FAIL=0
REPORT=$(
    echo "== host reading ($MODE) $(date -u)"
    echo "available: $AVAIL_GIB GiB of $((MEMSIZE / 1073741824)) GiB (threshold $MIN_FREE_GIB GiB); used by programs $USED_GIB GiB = anonymous $ANON_PAGES - purgeable $PURGEABLE_PAGES + wired $WIRED_PAGES + compressor $COMPRESSOR_PAGES pages x $PAGE_SIZE bytes; free pages $FREE_PAGES = $FREE_GIB GiB"
    echo "hw.memsize: $MEMSIZE"
    echo "swap: $SWAP (used $SWAP_USED_M M; threshold $MAX_SWAP_USED_M M)"
    echo "swapouts: $SWAPOUTS_BEFORE before, $SWAPOUTS_AFTER after, over $SWAP_WINDOW s (threshold: no rise)"
    echo "lean processes: $LEAN_N; lake processes: $LAKE_N (threshold 0)"
    echo "processes (ps -e | wc -l): $PROCS (threshold $MAX_PROCS)"
    echo "python interpreters: $PY_N (threshold $MAX_PY)"
)
echo "$REPORT"
if [ -z "$ANON_PAGES" ] || [ -z "$PURGEABLE_PAGES" ] || [ -z "$WIRED_PAGES" ] || [ -z "$COMPRESSOR_PAGES" ] || [ "$AVAIL_GIB" -lt "$MIN_FREE_GIB" ]; then
    echo "FAIL: available memory under threshold"
    FAIL=1
fi
if [ -z "$SWAP_USED_M" ] || [ "$SWAP_USED_M" -gt "$MAX_SWAP_USED_M" ]; then
    echo "FAIL: more than $MAX_SWAP_USED_M M of swap in use"
    FAIL=1
fi
if [ -z "$SWAPOUTS_BEFORE" ] || [ -z "$SWAPOUTS_AFTER" ] || [ "$SWAPOUTS_AFTER" -gt "$SWAPOUTS_BEFORE" ]; then
    echo "FAIL: pages swapped out during the reading"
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

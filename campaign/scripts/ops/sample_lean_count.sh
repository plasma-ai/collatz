#!/bin/bash
# Sample the number of lean and lake processes and the memory reading every
# few seconds while a Lean build runs (campaign/guides/captain.md "Before the
# first launch", the baseline battery, and "Lean and memory"), appending
# "<date -u> lean=<n> lake=<n> free_pages=<n> avail_gib=<n> swap_used_m=<n>"
# lines, the memory figures from memory_reading.sh (`?` for each when the
# reading is unparseable or the platform has none); stops when the marker
# file disappears.
# Usage: sample_lean_count.sh <log> <marker file> [<interval s>]
LOG=${1:?log}
MARK=${2:?marker}
INTERVAL=${3:-5}
OPS=$(cd "$(dirname "$0")" && pwd)
while [ -e "$MARK" ]; do
    if VALUES=$(bash "$OPS/memory_reading.sh" --values); then
        eval "$VALUES"
    else
        FREE_PAGES='?'
        AVAIL_GIB='?'
        SWAP_USED_M='?'
    fi
    echo "$(date -u +%H:%M:%SZ) lean=$(pgrep -x lean | wc -l | tr -d ' ') lake=$(pgrep -x lake | wc -l | tr -d ' ') free_pages=$FREE_PAGES avail_gib=$AVAIL_GIB swap_used_m=$SWAP_USED_M" >>"$LOG"
    sleep "$INTERVAL"
done

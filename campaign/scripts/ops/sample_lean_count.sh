#!/bin/bash
# Sample the number of lean and lake processes and the free page count every
# few seconds while a Lean build runs (campaign/guides/captain.md "Before the
# first launch", the baseline battery, and "Lean and memory"), appending
# "<date -u> lean=<n> lake=<n> free_pages=<n>" lines; stops when the marker
# file disappears.
# Usage: sample_lean_count.sh <log> <marker file> [<interval s>]
LOG=${1:?log}
MARK=${2:?marker}
INTERVAL=${3:-5}
while [ -e "$MARK" ]; do
    FREE=$(vm_stat | awk '/Pages free/ {gsub("\\.", "", $3); print $3}')
    echo "$(date -u +%H:%M:%SZ) lean=$(pgrep -x lean | wc -l | tr -d ' ') lake=$(pgrep -x lake | wc -l | tr -d ' ') free_pages=$FREE" >>"$LOG"
    sleep "$INTERVAL"
done

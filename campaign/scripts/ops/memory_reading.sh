#!/bin/bash
# The memory reading, taken in one place for every ops script that needs it
# (the rule is the guides': campaign/guides/commissioning.md "Render and
# launch one leaf", lean/README.md "Building" and campaign/guides/captain.md
# "Lean and memory"). vm_stat is read once, with `sysctl -n hw.memsize` and
# `sysctl -n vm.swapusage`. Available memory is hw.memsize minus the memory
# programs use, counted as Activity Monitor counts Memory Used: vm_stat's
# anonymous pages minus the purgeable ones, plus the wired pages, plus the
# pages occupied by the compressor, times the page size; the file cache,
# which macOS evicts on demand, counts as available. Swap in use is
# vm.swapusage's used figure in MiB, a G figure converted, kept to its
# decimals so a caller compares it before any truncation; the swap-outs
# figure is vm_stat's Swapouts counter, which a caller samples at both ends
# of its window. No threshold is applied here: host_reading.sh and
# evidence_pass.sh keep their own, liveness.sh and sample_lean_count.sh
# observe.
#
# Prints the available-memory line as host_reading.sh prints it, without its
# threshold clause, then the swap line and the swapouts line. With --values
# prints instead one shell assignment per line, safe to eval: PAGE_SIZE,
# MEMSIZE, FREE_PAGES, ANON_PAGES, PURGEABLE_PAGES, WIRED_PAGES,
# COMPRESSOR_PAGES, USED_PAGES, USED_GIB, AVAIL_GIB, FREE_GIB, SWAP (quoted),
# SWAP_USED_M and SWAPOUTS. A reading with the page size, hw.memsize, the
# free count, one of the four used-page counts, the Swapouts count or the
# swap-used figure empty is unparseable: it prints `FAIL: memory reading
# unparseable (<the missing fields>)` in place of every other line and exits 1.
#
# Usage: memory_reading.sh [--values]
set -uo pipefail
FORM=${1:-}
case "$FORM" in
    "" | --values) ;;
    *)
        echo "usage: memory_reading.sh [--values]" >&2
        exit 2
        ;;
esac
VM_STAT=$(vm_stat)
PAGE_SIZE=$(echo "$VM_STAT" | sed -n 's/.*page size of \([0-9]*\) bytes.*/\1/p')
FREE_PAGES=$(echo "$VM_STAT" | awk '/^Pages free:/ {gsub("\\.", "", $3); print $3}')
ANON_PAGES=$(echo "$VM_STAT" | awk '/^Anonymous pages:/ {gsub("\\.", "", $3); print $3}')
PURGEABLE_PAGES=$(echo "$VM_STAT" | awk '/^Pages purgeable:/ {gsub("\\.", "", $3); print $3}')
WIRED_PAGES=$(echo "$VM_STAT" | awk '/^Pages wired down:/ {gsub("\\.", "", $4); print $4}')
COMPRESSOR_PAGES=$(echo "$VM_STAT" | awk '/^Pages occupied by compressor:/ {gsub("\\.", "", $5); print $5}')
SWAPOUTS=$(echo "$VM_STAT" | awk '/^Swapouts:/ {gsub("\\.", "", $2); print $2}')
MEMSIZE=$(sysctl -n hw.memsize)
SWAP=$(sysctl -n vm.swapusage)
# vm.swapusage prints the used figure as "<number>M" or "<number>G".
SWAP_USED_M=$(echo "$SWAP" | sed -n 's/.*used = \([0-9.]*\)\([MG]\).*/\1 \2/p' | awk '{ v = $1; if ($2 == "G") v = v * 1024; printf "%.2f", v }')
MISSING=""
[ -n "$PAGE_SIZE" ] || MISSING="$MISSING, page size"
[ -n "$MEMSIZE" ] || MISSING="$MISSING, hw.memsize"
[ -n "$FREE_PAGES" ] || MISSING="$MISSING, free pages"
[ -n "$ANON_PAGES" ] || MISSING="$MISSING, anonymous pages"
[ -n "$PURGEABLE_PAGES" ] || MISSING="$MISSING, purgeable pages"
[ -n "$WIRED_PAGES" ] || MISSING="$MISSING, wired pages"
[ -n "$COMPRESSOR_PAGES" ] || MISSING="$MISSING, compressor pages"
[ -n "$SWAPOUTS" ] || MISSING="$MISSING, swapouts"
[ -n "$SWAP_USED_M" ] || MISSING="$MISSING, swap used"
if [ -n "$MISSING" ]; then
    echo "FAIL: memory reading unparseable (${MISSING#, })"
    exit 1
fi
USED_PAGES=$((ANON_PAGES - PURGEABLE_PAGES + WIRED_PAGES + COMPRESSOR_PAGES))
USED_GIB=$((USED_PAGES * PAGE_SIZE / 1073741824))
AVAIL_GIB=$(((MEMSIZE - USED_PAGES * PAGE_SIZE) / 1073741824))
FREE_GIB=$((FREE_PAGES * PAGE_SIZE / 1073741824))
if [ "$FORM" = "--values" ]; then
    echo "PAGE_SIZE=$PAGE_SIZE"
    echo "MEMSIZE=$MEMSIZE"
    echo "FREE_PAGES=$FREE_PAGES"
    echo "ANON_PAGES=$ANON_PAGES"
    echo "PURGEABLE_PAGES=$PURGEABLE_PAGES"
    echo "WIRED_PAGES=$WIRED_PAGES"
    echo "COMPRESSOR_PAGES=$COMPRESSOR_PAGES"
    echo "USED_PAGES=$USED_PAGES"
    echo "USED_GIB=$USED_GIB"
    echo "AVAIL_GIB=$AVAIL_GIB"
    echo "FREE_GIB=$FREE_GIB"
    printf 'SWAP=%q\n' "$SWAP"
    echo "SWAP_USED_M=$SWAP_USED_M"
    echo "SWAPOUTS=$SWAPOUTS"
else
    echo "available: $AVAIL_GIB GiB of $((MEMSIZE / 1073741824)) GiB; used by programs $USED_GIB GiB = anonymous $ANON_PAGES - purgeable $PURGEABLE_PAGES + wired $WIRED_PAGES + compressor $COMPRESSOR_PAGES pages x $PAGE_SIZE bytes; free pages $FREE_PAGES = $FREE_GIB GiB"
    echo "swap: $SWAP (used $SWAP_USED_M M)"
    echo "swapouts: $SWAPOUTS"
fi

#!/bin/bash
# One evidence pass of the campaign loop (campaign/guides/captain.md "Each
# launch" item 6): the quick evidence set, `collatz evidence --quick --jobs 1`,
# run in a fresh detached worktree of the clone's main under the receipt dir
# and removed afterwards. The pass never runs in the clone itself, so a
# landing does not move the tree under it, its `git status` meets no merge's
# index lock, no `output/` goes stale between passes and no stop file is
# needed before a merge. The run gates nothing: exit 1 is recorded as failures
# reported and the loop keeps going (docs/tools.md "Evidence command
# contract").
#
# The pass skips itself only while a lean or lake process runs or available
# memory (as memory_reading.sh reads it) is under the Lean build threshold,
# 10 GiB per Lean thread (LEAN_NUM_THREADS, 4 when unset, so 40 GiB: the
# figure host_reading.sh applies for `lean`), or while the memory reading is
# unparseable; on a platform with no memory reading the process counts alone
# gate it. The swap test (no swap-outs during the reading's window and at
# most 1 GiB in use), the process count and the interpreter count do not
# gate it. A skip is written down with its readings, and a skip right after
# a skip exits 4: that is the line the captain reports to the maintainer.
#
# The stop file is <receipt dir>/STOP: the captain touches it to end a running
# pass, and each pass removes it first, so a stale one never skips every
# program of the next. The receipt dir keeps evidence.log, one `pass` line per
# pass with the verdict, the HEAD run and the command's summary line, which
# the captain reads at each checkpoint; <stamp>-quick.jsonl, the command's
# report; and <stamp>-quick.log, the pass's steps and the command's streams,
# filtered. The captain's folder for the log filter is RUN_CAPTAIN from the
# environment or, when the receipt dir sits under a `receipts/` folder, the
# folder above it.
#
# Usage: evidence_pass.sh <clone path> <receipt dir>
#
# Exit codes:
#   0  the evidence run passed
#   1  the evidence run reported failures or was incomplete
#   2  no clone
#   3  skipped: a lean or lake process runs, available memory is under the
#      threshold, or the memory reading is unparseable
#   4  skipped, and the previous pass was skipped too: report to the maintainer
#   5  the pass could not run: LEAN_NUM_THREADS is not a positive whole number,
#      or the worktree, its environment or the command's preflight failed
set -uo pipefail
CLONE=${1:?clone path}
OUT=${2:?receipt dir}
OPS=$(cd "$(dirname "$0")" && pwd)
CAPTAIN=${RUN_CAPTAIN:-}
case "$OUT" in */receipts/*) CAPTAIN=${CAPTAIN:-${OUT%%/receipts/*}} ;; esac
THREADS=${LEAN_NUM_THREADS:-4}
STAMP=$(date -u +%Y%m%dT%H%M%SZ)
LOG=$OUT/evidence.log
PASS_LOG=$OUT/$STAMP-quick.log
CHECKOUT=$OUT/checkout
STOP=$OUT/STOP
SCRATCH=$(mktemp -d "${TMPDIR:-/tmp}/evidence_pass.XXXXXX")
trap 'rm -rf "$SCRATCH"' EXIT
HEAD=""
SUMMARY=""
DETAIL=""
mkdir -p "$OUT"
cd "$CLONE" || exit 2
# One `pass` line per pass; the previous pass's verdict is the third word of
# the last one.
PREVIOUS=$(grep '^pass ' "$LOG" 2>/dev/null | tail -n 1 | awk '{print $3}' | tr -d ';')
record() {
    echo "pass $STAMP $*" | tee -a "$LOG"
}
if ! [[ "$THREADS" =~ ^[1-9][0-9]*$ ]]; then
    record "unrun; LEAN_NUM_THREADS must be a positive whole number, not '$THREADS'"
    exit 5
fi
MIN_AVAIL_GIB=$((THREADS * 10))
# The skip readings: the process counts, and the memory reading as
# host_reading.sh takes it; an unparseable memory reading is a skip, recorded
# with the helper's reason, and a platform with no reading leaves the
# process counts alone.
LEAN_N=$(pgrep -x lean | wc -l | tr -d ' ')
LAKE_N=$(pgrep -x lake | wc -l | tr -d ' ')
SKIP=""
if VALUES=$(bash "$OPS/memory_reading.sh" --values); then
    eval "$VALUES"
    READING="lean processes $LEAN_N, lake processes $LAKE_N, available $AVAIL_GIB GiB (threshold $MIN_AVAIL_GIB GiB)"
    if [ "$LEAN_N" != "0" ] || [ "$LAKE_N" != "0" ] || [ "$AVAIL_GIB" -lt "$MIN_AVAIL_GIB" ]; then
        SKIP=$READING
    fi
elif [ "$?" = 3 ]; then
    READING="lean processes $LEAN_N, lake processes $LAKE_N, ${VALUES#NOTE: }"
    if [ "$LEAN_N" != "0" ] || [ "$LAKE_N" != "0" ]; then
        SKIP=$READING
    fi
else
    SKIP=${VALUES#FAIL: }
fi
if [ -n "$SKIP" ]; then
    if [ "$PREVIOUS" = "skipped" ]; then
        record "skipped; $SKIP; second skip in a row, report to the maintainer"
        exit 4
    fi
    record "skipped; $SKIP"
    exit 3
fi
STALE=""
if [ -e "$STOP" ]; then
    rm -f "$STOP"
    STALE="a stale stop file was removed first"
fi
# The steps of the pass, in the pass log; the return is the pass's exit.
pass() {
    echo "== evidence pass $STAMP start $(date -u); $READING"
    if [ -n "$STALE" ]; then
        echo "$STALE"
    fi
    git worktree prune
    if [ -e "$CHECKOUT" ]; then
        echo "a checkout left by an interrupted pass is removed first"
        git worktree remove --force "$CHECKOUT" || rm -rf "$CHECKOUT"
    fi
    echo "\$ git worktree add --detach $CHECKOUT main"
    if ! git worktree add --detach "$CHECKOUT" main; then
        DETAIL="the worktree could not be added"
        return 5
    fi
    HEAD=$(git -C "$CHECKOUT" rev-parse HEAD)
    echo "HEAD $HEAD"
    if ! cd "$CHECKOUT"; then
        DETAIL="the worktree could not be entered"
        return 5
    fi
    # The worktree's own environment: the launchers can inherit another
    # worktree's project selection (the station scripts clear the same).
    unset VIRTUAL_ENV UV_PROJECT UV_PROJECT_ENVIRONMENT UV_WORKING_DIR UV_NO_PROJECT
    export PYTHONPATH="$CHECKOUT"
    echo "\$ uv sync --group test --group lint --group type"
    if ! uv sync --group test --group lint --group type; then
        DETAIL="the environment sync failed"
        return 5
    fi
    echo "\$ uv run --no-sync collatz evidence --quick --jobs 1 --stop-file $STOP --report $OUT/$STAMP-quick.jsonl"
    uv run --no-sync collatz evidence --quick --jobs 1 --stop-file "$STOP" --report "$OUT/$STAMP-quick.jsonl" 2>&1 | tee "$SCRATCH/streams"
    COMMAND_EXIT=${PIPESTATUS[0]}
    echo "command exit $COMMAND_EXIT"
    SUMMARY=$(grep '^evidence: ' "$SCRATCH/streams" | tail -n 1)
    case "$COMMAND_EXIT" in
        0 | 1) return "$COMMAND_EXIT" ;;
    esac
    DETAIL="the command exited $COMMAND_EXIT before any program ran (a usage error or a failed preflight)"
    return 5
}
# The checkout goes whatever the pass's exit; the clone is left as found.
remove() {
    cd "$CLONE" || return
    if [ -e "$CHECKOUT" ]; then
        echo "\$ git worktree remove --force $CHECKOUT"
        git worktree remove --force "$CHECKOUT" || rm -rf "$CHECKOUT"
        if [ -e "$CHECKOUT" ]; then echo "$CHECKOUT still present"; else echo "checkout removed"; fi
    fi
    echo "== evidence pass $STAMP end $(date -u)"
}
pass >>"$PASS_LOG" 2>&1
STATUS=$?
remove >>"$PASS_LOG" 2>&1
python3 "$OPS/filter_log.py" --clone "$CLONE" --captain "$CAPTAIN" "$PASS_LOG" >/dev/null
case "$STATUS" in
    0) record "passed; HEAD $HEAD; $SUMMARY" ;;
    1) record "failures; HEAD $HEAD; $SUMMARY" ;;
    *) record "unrun; $DETAIL; see $STAMP-quick.log" ;;
esac
exit "$STATUS"

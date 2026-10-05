#!/bin/bash
# One-shot main-step capture (campaign/guides/captain.md "Each launch" item 9):
# when `fractal node activity <node> --json` shows the main step ended, copy the node
# worktree's status, tracked diff, untracked corpus files and the checkpoint
# frontier.md before INTEGRATE changes them. `watch_main_end.sh` polls the
# activity rows and runs this script once on the watched run's main-step end row;
# run by hand, it captures whatever is on disk at the moment it is called.
# The capture log goes through `filter_log.py`.
#
# The campaign folder for the log filter is RUN_CAMPAIGN from the environment
# or, when the out dir sits under a `receipts/` folder, the folder above it.
#
# Usage: main_capture.sh <node name> <clone path> <out dir>
NODE=${1:?node name}
CLONE=${2:?clone path}
OUT=${3:?out dir}
OPS=$(cd "$(dirname "$0")" && pwd)
CAMPAIGN=${RUN_CAMPAIGN:-}
case "$OUT" in */receipts/*) CAMPAIGN=${CAMPAIGN:-${OUT%%/receipts/*}} ;; esac
WT=$CLONE/.worktrees/$NODE
ND=$WT/.fractal/$NODE
mkdir -p "$OUT/untracked"
cd "$CLONE" || exit 2
{
    echo "== main step capture of $NODE, $(date -u)"
    echo "\$ fractal node activity $NODE --json (the rows at capture time)"
    fractal node activity "$NODE" --json
    echo "\$ git -C $WT status --porcelain --untracked-files=all"
    git -C "$WT" status --porcelain --untracked-files=all
    echo "\$ git -C $WT rev-parse HEAD"
    git -C "$WT" rev-parse HEAD
} >"$OUT/capture.log" 2>&1
git -C "$WT" diff >"$OUT/tracked.diff" 2>&1
git -C "$WT" diff --stat >"$OUT/tracked.stat" 2>&1
# Untracked files outside the node's own .fractal/ tree are the corpus
# candidate; copy them with their relative paths.
git -C "$WT" ls-files --others --exclude-standard | grep -v '^\.fractal/' | while IFS= read -r rel; do
    mkdir -p "$OUT/untracked/$(dirname "$rel")"
    cp "$WT/$rel" "$OUT/untracked/$rel"
done
cp "$ND/memory/frontier.md" "$OUT/frontier.md" 2>/dev/null
echo "== end $(date -u)" >>"$OUT/capture.log"
python3 "$OPS/filter_log.py" --clone "$CLONE" --campaign "$CAMPAIGN" "$OUT/capture.log"
echo "captured to $OUT at $(date -u)"

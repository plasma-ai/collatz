#!/bin/bash
# The validated merge (campaign/guides/captain.md "Landing" item 3): `fractal
# node merge <node> --validate=campaign/stations/<station>/scripts/validate.sh`
# from the clone root on main, through the clean-environment wrapper, with the
# Lean host reading first (the merge validation is a Lean build: captain.md
# "Lean and memory"), the wall time, and the squash inspection written to the
# receipt folder. No model is called.
#
# One capped Lean compile at a time: the merge validation waits for a host
# with no other compile, not for a host with no paid node. The Lean host
# reading is what enforces that (it fails when any lean or lake process runs),
# so this script refuses on a second compile, not on a running node. The
# census of active and paused nodes is still read and kept with the receipt,
# and an unread census still refuses, because a census that could not be read
# is not a census.
#
# After the merge the clone's `lean/.lake/validated.json` must name the tree
# `HEAD:lean` (the gate writes no receipt when its lean/ inputs moved during
# validation). A fork from a clone whose receipt is stale would make the
# node's first hooked commit a full Lean build it was never commissioned to
# run, so the script exits 6 on a mismatch and nothing forks until validate.sh
# has been rerun on the clone.
#
# The captain's folder for the log filter is RUN_CAPTAIN from the environment
# or, when the receipt dir sits under a `receipts/` folder, the folder above it.
#
# Exit status: 2 no clone; 3 not on main; 4 the host reading, which includes
# another lean or lake process already running; 5 the active-node read itself
# failed; 6 receipt mismatch after the merge; otherwise the merge command's
# own exit.
#
# Usage: run_merge.sh <node name> <clone path> <receipt dir> [<station, default crew>]
NODE=${1:?node name}
CLONE=${2:?clone path}
OUT=${3:?receipt dir}
STATION=${4:-crew}
OPS=$(cd "$(dirname "$0")" && pwd)
CAPTAIN=${RUN_CAPTAIN:-}
case "$OUT" in */receipts/*) CAPTAIN=${CAPTAIN:-${OUT%%/receipts/*}} ;; esac
VALIDATE=campaign/stations/$STATION/scripts/validate.sh
mkdir -p "$OUT"
cd "$CLONE" || exit 2
if [ "$(git branch --show-current)" != "main" ]; then
    echo "the clone is not on main; refusing" | tee "$OUT/merge.log"
    exit 3
fi
if ! bash "$OPS/host_reading.sh" lean "$OUT/host_reading.log"; then
    echo "host reading failed at the Lean thresholds: another lean or lake process is running, or a memory or process threshold is past; one compile at a time, so the merge waits" | tee -a "$OUT/merge.log"
    exit 4
fi
if ! fractal node list --all --status active,paused --json >"$OUT/node_list_active.json" 2>&1; then
    echo "the active-node read failed (see node_list_active.json); the census is not established and the merge waits" | tee -a "$OUT/merge.log"
    exit 5
fi
if [ "$(tr -d '[:space:]' <"$OUT/node_list_active.json")" != "[]" ]; then
    echo "nodes are active or paused; the merge runs anyway under the one-compile-at-a-time rule, the Lean reading having passed; their rows stay in node_list_active.json for the receipt" | tee -a "$OUT/merge.log"
fi
{
    echo "== merge start $(date -u); clone branch $(git branch --show-current); HEAD $(git rev-parse HEAD); tree $(git rev-parse 'HEAD^{tree}')"
    echo "\$ bash $OPS/launch_clean.sh fractal node merge $NODE --validate=$VALIDATE"
    bash "$OPS/launch_clean.sh" fractal node merge "$NODE" --validate="$VALIDATE"
    MERGE_EXIT=$?
    echo "merge exit $MERGE_EXIT"
    echo "== merge end $(date -u); HEAD $(git rev-parse HEAD); tree $(git rev-parse 'HEAD^{tree}')"
} >>"$OUT/merge.log" 2>&1
{
    echo "== squash inspection $(date -u)"
    echo "\$ git log --oneline -3"
    git log --oneline -3
    echo "\$ git show --stat --format='%H%n%an <%ae>%n%ad%n%s%n%n%b' HEAD"
    git show --stat --format='%H%n%an <%ae>%n%ad%n%s%n%n%b' HEAD
    echo "\$ git show --name-only --format= HEAD"
    git show --name-only --format= HEAD
    echo "\$ private runtime material in the squash (expected no line): grep -E '\\.fractal/main\\.|headless\\.log|\\.db|\\.status|/tmp/'"
    git show --name-only --format= HEAD | grep -E '\.fractal/main\.|headless\.log|\.db|\.status|/tmp/'
    echo "grep exit $? (1 = none found)"
    echo "\$ child seed on main (expected no line): git ls-tree -r --name-only HEAD | grep '^\\.fractal/main\\.'"
    git ls-tree -r --name-only HEAD | grep '^\.fractal/main\.'
    echo "grep exit $? (1 = none found)"
    echo "\$ ls -A .fractal/ (expected: .settings.json and main only)"
    ls -A .fractal/
    echo "\$ git status --porcelain --untracked-files=all"
    git status --porcelain --untracked-files=all
    echo "\$ git diff --stat $NODE HEAD -- . ':(exclude).fractal' (expected: no tracked difference between the node branch and main, the seed aside)"
    git diff --stat "$NODE" HEAD -- . ':(exclude).fractal'
    echo "diff exit $?"
    echo "\$ git log --oneline -2 $NODE (the merge-back commit 'merge main (post-squash)' expected on top)"
    git log --oneline -2 "$NODE"
    echo "\$ cat lean/.lake/validated.json"
    cat lean/.lake/validated.json
    echo
    echo "\$ git rev-parse HEAD:lean"
    git rev-parse HEAD:lean
    RECEIPT_TREE=$(python3 -c 'import json, sys; d = json.load(open(sys.argv[1])); print(d.get("tree", "") if d.get("version") == 2 else "")' lean/.lake/validated.json 2>/dev/null)
    HEAD_LEAN=$(git rev-parse HEAD:lean)
    if [ -n "$RECEIPT_TREE" ] && [ "$RECEIPT_TREE" = "$HEAD_LEAN" ]; then
        RECEIPT_OK=0
        echo "receipt check: the version-2 receipt names HEAD:lean ($HEAD_LEAN); a fork's hook skips the Lean leg"
    else
        RECEIPT_OK=6
        echo "receipt check: MISMATCH (receipt tree '$RECEIPT_TREE', HEAD:lean $HEAD_LEAN); a fork's first hooked commit would build Lean it was never commissioned to build; rerun validate.sh on the clone before anything forks"
    fi
    echo "\$ HEAD tree for the message amendment check: $(git rev-parse 'HEAD^{tree}')"
    echo "\$ fractal node list --all --json"
    fractal node list --all --json
    echo "\$ fractal node list --all --status active,paused --json"
    fractal node list --all --status active,paused --json
    echo "\$ python3 $OPS/classify_processes.py"
    python3 "$OPS/classify_processes.py"
    echo "classifier exit $?"
    echo "== end $(date -u)"
} >"$OUT/squash_inspection.log" 2>&1
python3 "$OPS/filter_log.py" --clone "$CLONE" --captain "$CAPTAIN" "$OUT/merge.log" "$OUT/squash_inspection.log" "$OUT/host_reading.log"
if [ "$MERGE_EXIT" != "0" ]; then
    echo "merge FAILED (exit $MERGE_EXIT) $(date -u); follow the command's diagnosis (runtime.md, Integrate a durable contribution, item 4); nothing to amend"
    exit "$MERGE_EXIT"
fi
echo "merge done $(date -u); amend the squash message to a descriptive summary and confirm the tree id is unchanged before push_landing.sh"
echo "after the amend, $NODE is retired: no further --continue and no second merge (the merge-back commit and the advanced merge base point at the replaced squash); further work on the same route is a fresh node"
if [ "$RECEIPT_OK" != "0" ]; then
    echo "receipt MISMATCH on the clone (see squash_inspection.log); no node forks until validate.sh has been rerun and the receipt names HEAD:lean"
    exit 6
fi

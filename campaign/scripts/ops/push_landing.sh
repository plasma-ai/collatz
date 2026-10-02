#!/bin/bash
# The batch push (campaign/guides/captain.md "Landing" item 4): from the clone
# on main with a clean tree, fetch origin, refuse unless origin/main is an
# ancestor of main (a fast-forward), scan every commit of the batch for
# private run material, record the batch's commit list, and push with the
# explicit refspec (the clone's push.default is `nothing`, so only this form
# pushes). Prints the hand step for the working checkout and never runs it.
#
# The campaign folder for the log filter is RUN_CAMPAIGN from the environment
# or, when the receipt dir sits under a `receipts/` folder, the folder above it.
#
# Exit status: the logged block's own (0 pushed or nothing to push; 3 not on
# main; 4 dirty tree; 5 origin/main moved, reconcile by the transfer of
# campaign/guides/runtime.md "Transfer from an independent campaign
# repository"; otherwise the push's own exit), taken from PIPESTATUS so a
# refusal inside the tee pipeline is the script's result, not the filter's 0.
#
# Usage: push_landing.sh <clone path> <receipt dir>
CLONE=${1:?clone path}
OUT=${2:?receipt dir}
OPS=$(cd "$(dirname "$0")" && pwd)
CAMPAIGN=${RUN_CAMPAIGN:-}
case "$OUT" in */receipts/*) CAMPAIGN=${CAMPAIGN:-${OUT%%/receipts/*}} ;; esac
mkdir -p "$OUT"
cd "$CLONE" || exit 2
LOG=$OUT/push.log
{
    echo "== push start $(date -u); branch $(git branch --show-current); HEAD $(git rev-parse HEAD)"
    if [ "$(git branch --show-current)" != "main" ]; then
        echo "not on main; refusing"
        exit 3
    fi
    if [ -n "$(git status --porcelain)" ]; then
        echo "working tree not clean; refusing"
        git status --porcelain
        exit 4
    fi
    echo "\$ git fetch origin"
    git fetch origin
    echo "fetch exit $?"
    echo "origin/main $(git rev-parse origin/main)"
    if ! git merge-base --is-ancestor origin/main main; then
        echo "origin/main is not an ancestor of main: a hand landing moved it; land by the guide's cherry-pick transfer at a fully stopped boundary (captain.md, Landing item 4); refusing"
        exit 5
    fi
    echo "\$ batch: git log --oneline origin/main..main"
    git log --oneline origin/main..main
    COUNT=$(git rev-list --count origin/main..main)
    echo "commits in the batch: $COUNT"
    if [ "$COUNT" = "0" ]; then
        echo "nothing to push"
        exit 0
    fi
    echo "\$ private run material in the batch (expected no line): git log --name-only --format= origin/main..main | grep -E '\\.fractal/main\\.|headless\\.log|\\.db|\\.status|/tmp/'"
    git log --name-only --format= origin/main..main | grep -E '\.fractal/main\.|headless\.log|\.db|\.status|/tmp/'
    echo "grep exit $? (1 = none found)"
    echo "\$ generic merge messages left in the batch (expected no line; each squash is amended to a descriptive summary before the push): git log --format=%s origin/main..main | grep -E '^merge main\\.'"
    git log --format=%s origin/main..main | grep -E '^merge main\.'
    echo "grep exit $? (1 = none found)"
    echo "\$ session identifiers and tool footers in the batch messages (expected no line)"
    git log --format=%B origin/main..main | grep -n -i -E 'session|Generated with'
    echo "grep exit $? (1 = none found)"
    echo "\$ git push origin main:main"
    git push origin main:main
    PUSH_EXIT=$?
    echo "push exit $PUSH_EXIT"
    echo "origin/main after: $(git rev-parse origin/main)"
    echo "== push end $(date -u)"
    echo
    echo "Hand step, outside any script (captain.md, Landing item 5): in the working checkout run 'git status --porcelain'; only when it prints nothing, run 'git pull --ff-only'. If it prints anything, wait and say so in the checkpoint report."
    exit "$PUSH_EXIT"
} 2>&1 | tee -a "$LOG"
STATUS=${PIPESTATUS[0]}
python3 "$OPS/filter_log.py" --clone "$CLONE" --campaign "$CAMPAIGN" "$LOG"
echo "push_landing exit $STATUS (0 pushed or nothing to push; 3, 4, 5 refused; otherwise the push's own exit)"
exit "$STATUS"

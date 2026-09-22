#!/bin/bash
# Retire the campaign clone when the captain is told to (campaign/guides/
# captain.md "Records and closeout": the clone is long-lived across waves and
# removed only after every landing batch is pushed and every receipt folder is
# complete). Records the size, the branch heads and the live-node check before
# the removal, then the removal's exit and end time. Refuses when the working
# tree is not clean or when main holds commits origin/main does not (unpushed
# landings). The clone's basename is derived from the path given.
#
# `--allow-unpushed-baseline <commit>` exempts exactly the named commit from
# the unpushed check, for a clone whose setup commit was never published.
# Landings are fast-forward pushes that carry the setup commit with the first
# batch, so the plain check passes and the option is not normally passed. The
# exemption is exact: the commits main holds and origin/main lacks must be
# that one commit, so an unpushed landing still refuses, and the exempt
# commit's stat goes to the log before the removal.
#
# Usage: remove_clone.sh [--allow-unpushed-baseline <commit>] <clone> <log>
BASELINE=""
if [ "$1" = "--allow-unpushed-baseline" ]; then
    BASELINE=${2:?baseline commit for --allow-unpushed-baseline}
    shift 2
fi
CLONE=${1:?clone path}
LOG=${2:?log path}
NAME=$(basename "$CLONE")
{
    echo "== clone removal start $(date -u)"
    if [ -n "$(git -C "$CLONE" status --porcelain)" ]; then
        echo "working tree not clean; refusing"
        exit 4
    fi
    git -C "$CLONE" fetch origin
    if ! git -C "$CLONE" merge-base --is-ancestor main origin/main; then
        UNPUSHED=$(git -C "$CLONE" rev-list origin/main..main)
        EXEMPT=""
        if [ -n "$BASELINE" ]; then
            EXEMPT=$(git -C "$CLONE" rev-parse --verify "$BASELINE^{commit}")
        fi
        if [ -z "$EXEMPT" ] || [ "$UNPUSHED" != "$EXEMPT" ]; then
            echo "main holds commits origin/main does not (unpushed landings); refusing"
            exit 5
        fi
        echo "the named baseline commit is the only commit origin/main lacks; exempted by the caller's flag"
        echo "\$ git -C <clone> show --stat --format='%H%n%s' <baseline>"
        git -C "$CLONE" show --stat --format='%H%n%s' "$EXEMPT"
    fi
    echo "\$ du -sh <clone>"
    du -sh "$CLONE" | sed "s#$CLONE#<clone>#"
    echo "\$ git -C <clone> for-each-ref refs/heads"
    git -C "$CLONE" for-each-ref --format='%(refname:short) %(objectname:short)' refs/heads
    echo "\$ fractal node list --all --status active,paused --json (from the clone)"
    (cd "$CLONE" && fractal node list --all --status active,paused --json)
    echo "\$ ps: processes naming the clone path"
    ps -axo pid,command | awk -v n="$NAME" 'index($0, n) {c++} END {print "count including this awk: " c + 0}'
    echo "\$ rm -rf <clone>"
    rm -rf "$CLONE"
    RM_EXIT=$?
    echo "exit $RM_EXIT"
    if [ -e "$CLONE" ]; then echo "<clone> still present"; else echo "<clone> removed"; fi
    echo "== clone removal end $(date -u)"
} >>"$LOG" 2>&1
exit "$RM_EXIT"

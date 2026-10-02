#!/bin/bash
# Background evidence loop (campaign/guides/captain.md "Each launch" item 6):
# runs evidence_pass.sh once a day (every 86400 seconds) until the named
# root's subtree has ended, then one last time. The end test is
# liveness_loop.sh's: `fractal node list <root> --all --status active,paused
# --json` prints `[]` and `fractal node status <root>` reports the root
# neither active nor paused; it is taken every 900 seconds of the wait, so
# the last pass comes soon after the tree ends rather than a day later. A
# failed status read keeps the loop going and is written down. No pass exit
# stops the loop: failures reported (1), a skip (3), a second skip in a row
# (4, the line the captain reports to the maintainer) and a pass that could
# not run (5) are all in the pass's own `pass` line, and the next pass comes
# at the next interval.
#
# Usage: evidence_loop.sh <root node name> <clone path> <receipt dir> [<interval s>]
NODE=${1:?root node name}
CLONE=${2:?clone path}
OUT=${3:?receipt dir}
INTERVAL=${4:-86400}
STEP=900
OPS=$(cd "$(dirname "$0")" && pwd)
LOG=$OUT/evidence.log
cd "$CLONE" || exit 2
# The subtree has ended: the root neither active nor paused and no descendant
# active or paused. A failed status read is written down and reads as not ended.
ended() {
    local active
    active=$(fractal node list "$NODE" --all --status active,paused --json 2>/dev/null | tr -d '[:space:]')
    STATUS=$(fractal node status "$NODE" 2>/dev/null | head -n 1 | awk '{print $1}')
    if [ -z "$STATUS" ]; then
        echo "loop: status read failed at $(date -u); the loop continues" >>"$LOG"
        return 1
    fi
    [ "$active" = "[]" ] && [ "$STATUS" != "active" ] && [ "$STATUS" != "paused" ]
}
while true; do
    bash "$OPS/evidence_pass.sh" "$CLONE" "$OUT" >/dev/null
    if ended; then
        echo "loop: $NODE is $STATUS and no descendant is active or paused at $(date -u); last pass appended" >>"$LOG"
        break
    fi
    WAITED=0
    while [ "$WAITED" -lt "$INTERVAL" ]; do
        if [ $((INTERVAL - WAITED)) -lt "$STEP" ]; then
            sleep $((INTERVAL - WAITED))
        else
            sleep "$STEP"
        fi
        WAITED=$((WAITED + STEP))
        if ended; then
            break
        fi
    done
done

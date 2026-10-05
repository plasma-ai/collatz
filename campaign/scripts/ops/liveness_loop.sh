#!/bin/bash
# Background liveness loop (campaign/guides/captain.md "Each launch" item 6):
# runs liveness.sh from the clone every 900 seconds until the named root's
# subtree has ended, then one last time. One loop for the run's root, the top
# admiral: it ends when `fractal node list <root> --all --status
# active,paused --json` prints `[]` (no descendant active or paused; the
# positional form lists the subtree and never the root's own row) and
# `fractal node status <root>` reports the root itself neither active nor
# paused, which is why the root's own row is read from `status`. A failed
# status read keeps the loop going and is written down. The loop writes a
# run start marker line into the log first, so liveness.sh's swap-out rise
# compares blocks of this run only: a continuation or a new wave starts a
# new baseline.
#
# Usage: liveness_loop.sh <root node name> <clone path> <log path> [<interval s>]
NODE=${1:?root node name}
CLONE=${2:?clone path}
LOG=${3:?log path}
INTERVAL=${4:-900}
OPS=$(cd "$(dirname "$0")" && pwd)
cd "$CLONE" || exit 2
mkdir -p "$(dirname "$LOG")"
echo "==== liveness loop start $(date -u) node $NODE" >>"$LOG"
while true; do
    bash "$OPS/liveness.sh" "$NODE" "$CLONE" "$LOG" >/dev/null
    ACTIVE=$(fractal node list "$NODE" --all --status active,paused --json 2>/dev/null | tr -d '[:space:]')
    STATUS=$(fractal node status "$NODE" 2>/dev/null | head -n 1 | awk '{print $1}')
    if [ -z "$STATUS" ]; then
        echo "loop: status read failed at $(date -u); the loop continues" >>"$LOG"
    elif [ "$ACTIVE" = "[]" ] && [ "$STATUS" != "active" ] && [ "$STATUS" != "paused" ]; then
        echo "loop: $NODE is $STATUS and no descendant is active or paused at $(date -u); last check appended" >>"$LOG"
        break
    fi
    sleep "$INTERVAL"
done

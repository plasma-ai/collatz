#!/bin/bash
# Liveness check (campaign/guides/captain.md "Each launch" item 6), run from
# the clone every fifteen minutes and at each step boundary the captain
# notices. Appends one block to the liveness log with a `date -u` line: node
# status, the node's subtree `node list <node> --all --json` against `--all
# --live --json` (the positional form of operations.md "Observation and
# resources"; it lists descendants and never the node's own row), cost spent
# and remaining, the root inbox, the process classifier, the memory reading
# (available memory, swap in use and swap-outs, as memory_reading.sh prints
# them, with no threshold applied), the rise in the Swapouts count since the
# previous block of the same loop run (the brake's D of captain.md "Lean and
# memory", read against the last `swapouts:` line after the loop's last run
# start marker; `first block` when there is none since the marker, so a
# continuation or a new wave starts a new baseline), the process count, the
# node memory (one footprint line per node under the root's worktree prefix,
# the largest footprint first, each process attributed to the node whose
# `.worktrees/<node>` its arguments or working directory name, through
# footprints.sh --worktrees, and the tree total over the prefix: the
# per-node line is the figure the brake's KILL rule compares across nodes,
# the tree total the figure the share is read against; a resident-set sum
# would miss memory in the compressor and in swap) and the last five lines
# of the node's headless.log. Nothing here attaches to the node or answers
# it.
#
# Usage: liveness.sh <node name> <clone path> <log path>
NODE=${1:?node name, for example main.top_admiral}
CLONE=${2:?clone path}
LOG=${3:?log path}
OPS=$(cd "$(dirname "$0")" && pwd)
SCRATCH=$(mktemp -d "${TMPDIR:-/tmp}/liveness.XXXXXX")
trap 'rm -rf "$SCRATCH"' EXIT
mkdir -p "$(dirname "$LOG")"
# The previous block's Swapouts count within this loop run, read before this
# block is appended: the last `swapouts:` line after the last run start
# marker (the whole log when no loop wrote one).
PREVIOUS_SWAPOUTS=$(awk '/^==== liveness loop start / {previous = ""} /^swapouts: / {previous = $2} END {print previous}' "$LOG" 2>/dev/null)
LIST=$SCRATCH/list
LIVE=$SCRATCH/live
FOOTPRINTS=$SCRATCH/footprints
cd "$CLONE" || exit 2
{
    echo
    echo "==== liveness $(date -u) node $NODE"
    echo "\$ fractal node status $NODE"
    fractal node status "$NODE"
    echo "exit $?"
    echo "\$ fractal node list $NODE --all --json (the node's descendants; its own row is in status above)"
    fractal node list "$NODE" --all --json >"$LIST" 2>&1
    echo "exit $?"
    cat "$LIST"
    echo
    echo "\$ fractal node list $NODE --all --live --json"
    fractal node list "$NODE" --all --live --json >"$LIVE" 2>&1
    echo "exit $?"
    cat "$LIVE"
    echo
    if cmp -s "$LIST" "$LIVE"; then
        echo "list against live: identical"
    else
        echo "list against live: DIFFER (relabel or omitted worktree; written down)"
        diff "$LIST" "$LIVE"
    fi
    echo "\$ fractal node cost spent $NODE"
    fractal node cost spent "$NODE"
    echo "exit $?"
    echo "\$ fractal node cost remaining $NODE"
    fractal node cost remaining "$NODE"
    echo "exit $? (stale during a Codex step, as documented)"
    echo "\$ fractal radio messages --all --json (the root inbox; the captain is its reader)"
    fractal radio messages --all --json
    echo "exit $?"
    echo "\$ python3 $OPS/classify_processes.py"
    python3 "$OPS/classify_processes.py"
    echo "exit $?"
    echo "\$ memory reading (observation only; the launch thresholds are not applied here)"
    READING=$(bash "$OPS/memory_reading.sh")
    echo "$READING"
    SWAPOUTS=$(echo "$READING" | sed -n 's/^swapouts: //p')
    if [ -z "$SWAPOUTS" ]; then
        echo "swapouts since previous block: no reading"
    elif [ -z "$PREVIOUS_SWAPOUTS" ]; then
        echo "swapouts since previous block: first block"
    else
        echo "swapouts since previous block: $((SWAPOUTS - PREVIOUS_SWAPOUTS))"
    fi
    echo "processes (ps -e | wc -l): $(ps -e | wc -l | tr -d ' ')"
    WT="$CLONE/.worktrees/$NODE"
    echo "\$ node memory: footprint (top's MEM column, footprints.sh --worktrees) per node under $WT, each process by the worktree in its arguments or its working directory (children's worktrees share the prefix)"
    # One footprint reading with its worktree field: a line per node found
    # under the prefix, the largest footprint first (the KILL rule's ranking;
    # LC_ALL=C keeps the order the same in every locale), then the tree total
    # over the prefix.
    if bash "$OPS/footprints.sh" --worktrees >"$FOOTPRINTS"; then
        awk -v wt="$WT" 'index($4, wt) == 1 {node = $4; sub(/.*\/\.worktrees\//, "", node); s[node] += $2; n[node]++} END {for (node in s) printf "node %s: %.2f GiB footprint over %d rows\n", node, s[node] / 1073741824, n[node]}' "$FOOTPRINTS" | LC_ALL=C sort -k3,3gr -k2,2
        awk -v wt="$WT" 'index($4, wt) == 1 {s += $2; n++} END {printf "tree total under the worktree prefix: %.2f GiB footprint over %d rows\n", s / 1073741824, n}' "$FOOTPRINTS"
    else
        echo "node memory: no reading (footprints.sh failed)"
    fi
    HL="$WT/.fractal/$NODE/headless.log"
    echo "\$ tail -n 5 $HL"
    if [ -f "$HL" ]; then
        tail -n 5 "$HL"
    else
        echo "(no headless.log yet)"
    fi
    echo "==== end $(date -u)"
} >>"$LOG" 2>&1
echo "appended to $LOG"

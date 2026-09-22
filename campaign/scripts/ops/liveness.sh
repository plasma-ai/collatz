#!/bin/bash
# Liveness check (campaign/guides/captain.md "Each launch" item 6), run from
# the clone every fifteen minutes and at each step boundary the captain
# notices. Appends one block to the liveness log with a `date -u` line: node
# status, the node's subtree `node list <node> --all --json` against `--all
# --live --json` (the positional form of operations.md "Observation and
# resources"; it lists descendants and never the node's own row), cost spent
# and remaining, the root inbox, the process classifier, the host reading
# (free pages, process count), the node's memory (the resident-set sum of the
# loop's process group and of every row naming the node's worktree prefix,
# the reading captain.md "Lean and memory" asks for) and the last five lines
# of the node's headless.log. Nothing here attaches to the node or answers it.
#
# Usage: liveness.sh <node name> <clone path> <log path>
NODE=${1:?node name, for example main.top_admiral}
CLONE=${2:?clone path}
LOG=${3:?log path}
OPS=$(cd "$(dirname "$0")" && pwd)
SCRATCH=$(mktemp -d "${TMPDIR:-/tmp}/liveness.XXXXXX")
mkdir -p "$(dirname "$LOG")"
LIST=$SCRATCH/list
LIVE=$SCRATCH/live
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
    echo "\$ host reading (observation only; the launch thresholds are not applied here)"
    vm_stat | sed -n '1,4p'
    echo "processes (ps -e | wc -l): $(ps -e | wc -l | tr -d ' ')"
    WT="$CLONE/.worktrees/$NODE"
    echo "\$ node memory: rss sum (ps rss is KiB) of the loop's process group and of rows naming $WT (children's worktrees share the prefix)"
    LOOP_PGID=$(ps -axo pgid,args | awk -v wt="$WT" 'index($0, "_loop") && index($0, wt) && !index($0, "awk -v wt=") {print $1; exit}')
    if [ -n "$LOOP_PGID" ]; then
        ps -axo pgid,rss,args | awk -v g="$LOOP_PGID" '$1 == g {s += $2; n++} END {printf "loop process group %s: %.2f GiB resident over %d rows\n", g, s / 1048576, n}'
    else
        echo "loop process group: no _loop row for this worktree (the node is not running, or is booting)"
    fi
    ps -axo pid,pgid,rss,args | awk -v wt="$WT" 'index($0, wt) && !index($0, "awk -v wt=") {s += $3; n++} END {printf "rows naming the worktree prefix: %.2f GiB resident over %d rows\n", s / 1048576, n}'
    HL="$WT/.fractal/$NODE/headless.log"
    echo "\$ tail -n 5 $HL"
    if [ -f "$HL" ]; then
        tail -n 5 "$HL"
    else
        echo "(no headless.log yet)"
    fi
    echo "==== end $(date -u)"
} >>"$LOG" 2>&1
rm -rf "$SCRATCH"
echo "appended to $LOG"

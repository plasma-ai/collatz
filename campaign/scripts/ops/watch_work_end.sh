#!/bin/bash
# Background watcher for the WORK end row (campaign/guides/captain.md "Each
# launch" item 9). It polls `fractal node activity <node> --json` from the
# clone root through the clean-environment wrapper until the watched run's
# WORK step ends, then runs work_capture.sh once with the same arguments and
# exits. The capture has to happen while the WORK products are still on disk:
# COMMIT can start milliseconds after the WORK end row and rewrite the
# worktree, so the watcher is started with the node and left in the
# background (`liveness_loop.sh` is started the same way).
#
# What is watched: the newest run in the rows at the first readable poll (the
# captain starts the watcher right after `fractal node start`, so that is the
# run just armed). The capture fires on that run's first WORK end row of any
# status, so a WORK step that ended in failure is captured too. Rows come
# newest first, so the run end row is read before the WORK end row; the whole
# array is scanned before a verdict is taken. A WORK end row is `event` "end"
# with `step_name` "WORK"; the run end row is `event` "end" with no `step_id`
# and no `iter_id`.
#
# A poll that cannot be read is written down and retried; five unreadable
# polls in a row stop the watcher (a mistyped node name stops it in under
# three minutes at the default interval, rather than polling forever).
#
# `--from-file <json>` replays a saved activity array instead of running the
# command: one pass, no sleep, and the capture is printed rather than run, so
# the row schema can be exercised against the fixtures under fixtures/
# without a node.
#
# Usage: watch_work_end.sh [--from-file <json>] <node name> <clone path> <out dir> [<interval s>]
#
# Exit codes:
#   0  the WORK end row was seen and work_capture.sh ran and exited 0
#   2  bad arguments, five unreadable polls in a row, or a failed capture
#   3  the watched run ended and its rows carry no WORK end row
#   4  replay only: the saved rows show neither a WORK end nor a run end row
FROMFILE=""
if [ "$1" = "--from-file" ]; then
    FROMFILE=${2:?json file for --from-file}
    shift 2
fi
NODE=${1:?node name, for example main.top_admiral}
CLONE=${2:?clone path}
OUT=${3:?out dir, the same one work_capture.sh is given}
INTERVAL=${4:-30}
OPS=$(cd "$(dirname "$0")" && pwd)
SCRATCH=$(mktemp -d "${TMPDIR:-/tmp}/watch_work_end.XXXXXX")
trap 'rm -rf "$SCRATCH"' EXIT
ROWS=$SCRATCH/activity.json
ERR=$SCRATCH/activity.err
RUN=""
FAILS=0
mkdir -p "$OUT"
LOG=$OUT/watch.log
echo "== watch_work_end for $NODE every ${INTERVAL}s, $(date -u)" >>"$LOG"
if [ -n "$FROMFILE" ]; then
    echo "watch: replay of a saved activity array; no command is run and no capture is taken" >>"$LOG"
else
    cd "$CLONE" || exit 2
fi
while true; do
    if [ -n "$FROMFILE" ]; then
        cp "$FROMFILE" "$ROWS" 2>"$ERR"
    else
        bash "$OPS/launch_clean.sh" fractal node activity "$NODE" --json >"$ROWS" 2>"$ERR"
    fi
    # One verdict line per poll: workend, runend, waiting, norun or unreadable.
    VERDICT=$(
        python3 - "$ROWS" "$RUN" <<'PY'
import json
import sys

path = sys.argv[1]
want = sys.argv[2]
try:
    with open(path) as handle:
        rows = json.load(handle)
except Exception:
    print('unreadable')
    raise SystemExit(0)
rows = [row for row in rows if isinstance(row, dict)] if isinstance(rows, list) else None
if rows is None:
    print('unreadable')
    raise SystemExit(0)
runs = [row['run_id'] for row in rows if row.get('run_id') is not None]
if not runs:
    print('norun')
    raise SystemExit(0)
run = int(want) if want else max(int(value) for value in runs)
mine = sorted((row for row in rows if row.get('run_id') == run),
              key=lambda row: str(row.get('timestamp')))
work = [row for row in mine
        if row.get('event') == 'end' and row.get('step_name') == 'WORK']
if work:
    print('workend %d %s %s' % (run, work[0].get('timestamp'), work[0].get('status')))
    raise SystemExit(0)
over = [row for row in mine if row.get('event') == 'end'
        and row.get('step_id') is None and row.get('iter_id') is None]
if over:
    print('runend %d %s' % (run, over[0].get('status')))
    raise SystemExit(0)
started = [row.get('step_name') for row in mine
           if row.get('event') == 'start' and row.get('step_name')]
print('waiting %d %s' % (run, started[-1] if started else 'no step yet'))
PY
    )
    KIND=$(echo "$VERDICT" | awk '{print $1}')
    case "$KIND" in
        workend)
            echo "watch: $VERDICT at $(date -u)" >>"$LOG"
            if [ -n "$FROMFILE" ]; then
                echo "watch: replay, the capture is not run" >>"$LOG"
                echo "replay: $VERDICT; the capture would be bash $OPS/work_capture.sh $NODE $CLONE $OUT"
                exit 0
            fi
            bash "$OPS/work_capture.sh" "$NODE" "$CLONE" "$OUT" >>"$LOG" 2>&1
            STATUS=$?
            echo "watch: work_capture exit $STATUS at $(date -u)" >>"$LOG"
            if [ "$STATUS" -ne 0 ]; then
                echo "capture failed with exit $STATUS; see $LOG"
                exit 2
            fi
            echo "captured on $VERDICT; see $LOG"
            exit 0
            ;;
        runend)
            echo "watch: $VERDICT at $(date -u): the run ended with no WORK end row; no capture" >>"$LOG"
            echo "no capture: $VERDICT"
            exit 3
            ;;
        waiting | norun)
            FAILS=0
            RUN=$(echo "$VERDICT" | awk '{print $2}')
            echo "watch: $VERDICT at $(date -u)" >>"$LOG"
            if [ -n "$FROMFILE" ]; then
                echo "replay: $VERDICT; the watcher would poll again"
                exit 4
            fi
            ;;
        *)
            FAILS=$((FAILS + 1))
            echo "watch: the activity rows were unreadable ($FAILS of 5) at $(date -u)" >>"$LOG"
            cat "$ERR" >>"$LOG" 2>/dev/null
            if [ -n "$FROMFILE" ]; then
                echo "replay: the file is not an activity array"
                exit 2
            fi
            if [ "$FAILS" -ge 5 ]; then
                echo "watch: five unreadable polls in a row; the watcher stops" >>"$LOG"
                echo "the activity rows were unreadable five times; see $LOG"
                exit 2
            fi
            ;;
    esac
    sleep "$INTERVAL"
done

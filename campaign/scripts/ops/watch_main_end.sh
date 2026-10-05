#!/bin/bash
# Background watcher for the main step's end row (campaign/guides/captain.md "Each
# launch" item 9). It polls `fractal node activity <node> --json` from the
# clone root through the clean-environment wrapper until the watched run's
# main step ends, then runs main_capture.sh once with the same arguments and
# exits. The capture has to happen while the main step's products are still on
# disk: COMMIT can start milliseconds after the main step's end row and rewrite the
# worktree, so the watcher is started with the node and left in the
# background (`liveness_loop.sh` is started the same way).
#
# What is watched: the newest run in the rows at the first readable poll (the
# captain starts the watcher right after `fractal node start`, so that is the
# run just armed). The capture fires on that run's first main-step end row of
# any status, so a main step that ended in failure is captured too. Rows come
# newest first, so the run end row is read before the main step's end row; the
# whole array is scanned before a verdict is taken. A main-step end row is
# `event` "end" with `step_name` naming the station's main step; the run end row
# is `event` "end" with no `step_id` and no `iter_id`.
#
# The main step is found by role, not by a literal name: the station is read
# from the node record (`_template.toml`, its `path`) under the clone's
# worktree for the node, and the step's name is the station's entry in the
# validator's MAIN table (campaign/scripts/validate_stations.py). A replay
# (`--from-file`) has no node record and accepts every station's main step.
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
# Usage: watch_main_end.sh [--from-file <json>] <node name> <clone path> <out dir> [<interval s>]
#
# Exit codes:
#   0  the main step's end row was seen and main_capture.sh ran and exited 0
#   2  bad arguments, five unreadable polls in a row, or a failed capture
#   3  the watched run ended and its rows carry no main-step end row
#   4  replay only: the saved rows show neither a main-step end nor a run end row
FROMFILE=""
if [ "$1" = "--from-file" ]; then
    FROMFILE=${2:?json file for --from-file}
    shift 2
fi
NODE=${1:?node name, for example main.top_admiral}
CLONE=${2:?clone path}
OUT=${3:?out dir, the same one main_capture.sh is given}
INTERVAL=${4:-30}
OPS=$(cd "$(dirname "$0")" && pwd)
VALIDATOR=$OPS/../validate_stations.py
NODE_DIR=$CLONE/.worktrees/$NODE/.fractal/$NODE
SCRATCH=$(mktemp -d "${TMPDIR:-/tmp}/watch_main_end.XXXXXX")
trap 'rm -rf "$SCRATCH"' EXIT
ROWS=$SCRATCH/activity.json
ERR=$SCRATCH/activity.err
RUN=""
FAILS=0
mkdir -p "$OUT"
LOG=$OUT/watch.log
echo "== watch_main_end for $NODE every ${INTERVAL}s, $(date -u)" >>"$LOG"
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
    # One verdict line per poll: mainend, runend, waiting, norun or unreadable.
    VERDICT=$(
        python3 - "$ROWS" "$RUN" "$NODE_DIR" "$VALIDATOR" "$FROMFILE" <<'PY'
import importlib.util
import json
import os
import sys
import tomllib

path, want, node_dir, validator, replay = sys.argv[1:6]
# the main step by role: the station's MAIN entry, every station's on a replay
spec = importlib.util.spec_from_file_location('validate_stations', validator)
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
main_steps = set(module.MAIN.values())
if not replay:
    try:
        with open(os.path.join(node_dir, '_template.toml'), 'rb') as handle:
            station = str(tomllib.load(handle).get('path', '')).rstrip('/').rsplit('/', 1)[-1]
        main_steps = {module.MAIN[station]}
    except (OSError, KeyError, tomllib.TOMLDecodeError):
        pass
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
        if row.get('event') == 'end' and row.get('step_name') in main_steps]
if work:
    print('mainend %d %s %s' % (run, work[0].get('timestamp'), work[0].get('status')))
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
        mainend)
            echo "watch: $VERDICT at $(date -u)" >>"$LOG"
            if [ -n "$FROMFILE" ]; then
                echo "watch: replay, the capture is not run" >>"$LOG"
                echo "replay: $VERDICT; the capture would be bash $OPS/main_capture.sh $NODE $CLONE $OUT"
                exit 0
            fi
            bash "$OPS/main_capture.sh" "$NODE" "$CLONE" "$OUT" >>"$LOG" 2>&1
            STATUS=$?
            echo "watch: main_capture exit $STATUS at $(date -u)" >>"$LOG"
            if [ "$STATUS" -ne 0 ]; then
                echo "capture failed with exit $STATUS; see $LOG"
                exit 2
            fi
            echo "captured on $VERDICT; see $LOG"
            exit 0
            ;;
        runend)
            echo "watch: $VERDICT at $(date -u): the run ended with no main-step end row; no capture" >>"$LOG"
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

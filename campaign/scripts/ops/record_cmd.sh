#!/bin/bash
# Run one Fractal command from the clone root through the clean-environment
# wrapper and append its command line, output, exit code and `date -u` start
# and end lines to a log (campaign/guides/captain.md "Each launch": init and
# start commands recorded with every flag). The caller filters the log with
# filter_log.py before it is kept. The ops folder is this script's own
# directory.
#
# Usage: record_cmd.sh <clone path> <log path> <command> [<args>...]
CLONE=${1:?clone path}
LOG=${2:?log path}
shift 2
OPS=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$(dirname "$LOG")"
cd "$CLONE" || exit 2
{
    echo
    echo "== start $(date -u)"
    printf '$'
    printf ' %q' "$@"
    echo
    bash "$OPS/launch_clean.sh" "$@"
    echo "exit $?"
    echo "== end $(date -u)"
} >>"$LOG" 2>&1
tail -n 40 "$LOG"

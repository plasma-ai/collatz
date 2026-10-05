#!/bin/bash
# Runaway guard (campaign/guides/captain.md "Lean and memory" and "Each
# launch" item 6), started at launch beside the liveness loop and stopped at
# closeout. A single process can balloon to hundreds of GiB in well under
# the fifteen minutes between liveness blocks, which the brake cannot catch,
# so this loop reads every process's footprint through footprints.sh (top's
# MEM column, the figure the liveness block sums per node) every 10 seconds
# and ends any process of this user whose footprint exceeds the limit, 32
# GiB by default: TERM first, then KILL after 10 seconds if the pid is still
# alive. Each kill is logged with the UTC time, the pid, the footprint in
# GiB and the full command line (`ps -o command= -p <pid>`, taken before the
# TERM); a KILL after the wait gets its own line. The guard never ends
# itself or the helper it runs. RUNAWAY_GUARD_LIMIT_GIB sets the limit;
# RUNAWAY_GUARD_EXEMPT, an extended regex matched against the full command
# line and empty by default, exempts a planned heavy run (the captain sets
# it for that run only); RUNAWAY_GUARD_INTERVAL (or the third argument) and
# RUNAWAY_GUARD_KILL_WAIT set the poll interval and the TERM-to-KILL wait in
# seconds. The guard runs until the stop file exists (the captain touches it
# at closeout) and removes a stale one first, so a stop file left behind
# never ends the next guard at once. One guard per log: it holds a lock
# directory beside the log (`<log>.lock`, since this host has no flock
# binary) for its lifetime, a second start exits 3 with a message while the
# lock is held, and the stale stop file is removed only after the lock is
# taken, so a new guard never removes a live guard's stop request; to change
# the exemption, touch the stop file, wait for the `guard stopped` line, then
# start again. The lock records the guard's pid: a lock whose pid is gone or is
# not a guard (left by a SIGKILL, a crash or a reboot) is stale, and the new
# guard replaces it and logs `stale lock from pid <n> replaced` rather than
# refusing, so a run never proceeds unguarded behind a dead lock. A failed or
# empty footprint reading is written down as a blind poll, so a broken top is
# visible in the log. A killed tool call fails inside its node and the node
# continues.
#
# Usage: runaway_guard.sh <log> <stop file> [<interval s>]
LOG=${1:?log}
STOP=${2:?stop file}
INTERVAL=${3:-${RUNAWAY_GUARD_INTERVAL:-10}}
LIMIT_GIB=${RUNAWAY_GUARD_LIMIT_GIB:-32}
EXEMPT=${RUNAWAY_GUARD_EXEMPT:-}
KILL_WAIT=${RUNAWAY_GUARD_KILL_WAIT:-10}
ME=${USER:-$(id -un)}
OPS=$(cd "$(dirname "$0")" && pwd)
LOCK=$LOG.lock
mkdir -p "$(dirname "$LOG")"
STALE_LOCK=""
if ! mkdir "$LOCK" 2>/dev/null; then
    # The holder is a live guard only when its pid runs this script.
    HOLDER=$(cat "$LOCK/pid" 2>/dev/null)
    if [ -n "$HOLDER" ] && kill -0 "$HOLDER" 2>/dev/null; then
        case "$(ps -o command= -p "$HOLDER")" in
            *bash\ *runaway_guard.sh\ *)
                echo "runaway guard: another guard holds $LOCK (pid $HOLDER); not started" >&2
                exit 3
                ;;
        esac
    fi
    rm -rf "$LOCK"
    if ! mkdir "$LOCK" 2>/dev/null; then
        echo "runaway guard: the lock $LOCK could not be taken; not started" >&2
        exit 3
    fi
    STALE_LOCK=${HOLDER:-none recorded}
fi
echo "$$" >"$LOCK/pid"
SCRATCH=$(mktemp -d "${TMPDIR:-/tmp}/runaway_guard.XXXXXX")
trap 'rm -rf "$SCRATCH" "$LOCK"' EXIT
if [ -n "$STALE_LOCK" ]; then
    echo "$(date -u) stale lock from pid $STALE_LOCK replaced" >>"$LOG"
fi
if [ -e "$STOP" ]; then
    rm -f "$STOP"
    echo "$(date -u) a stale stop file was removed first" >>"$LOG"
fi
echo "$(date -u) guard started: limit $LIMIT_GIB GiB, interval $INTERVAL s, kill wait $KILL_WAIT s, exempt '${EXEMPT:-(none)}'" >>"$LOG"
while [ ! -e "$STOP" ]; do
    bash "$OPS/footprints.sh" >"$SCRATCH/footprints" 2>"$SCRATCH/footprints.err" &
    HELPER_PID=$!
    if ! wait "$HELPER_PID"; then
        echo "$(date -u) blind poll: footprints.sh failed: $(paste -sd ' ' "$SCRATCH/footprints.err")" >>"$LOG"
        sleep "$INTERVAL"
        continue
    fi
    if ! grep -q . "$SCRATCH/footprints"; then
        echo "$(date -u) blind poll: footprints.sh returned no rows" >>"$LOG"
        sleep "$INTERVAL"
        continue
    fi
    # The rows of this user over the limit, the guard and its helper excepted,
    # as "<pid> <footprint GiB>".
    awk -v me="$ME" -v limit="$LIMIT_GIB" -v self="$$" -v helper="$HELPER_PID" '$3 == me && $1 != self && $1 != helper && $2 > limit * 1073741824 { printf "%s %.2f\n", $1, $2 / 1073741824 }' "$SCRATCH/footprints" >"$SCRATCH/over"
    TERMED=""
    while read -r PID FOOTPRINT; do
        COMMAND=$(ps -o command= -p "$PID")
        if [ -z "$COMMAND" ]; then
            continue
        fi
        if [ -n "$EXEMPT" ] && grep -Eq -- "$EXEMPT" <<<"$COMMAND"; then
            continue
        fi
        echo "$(date -u) TERM pid $PID footprint $FOOTPRINT GiB (limit $LIMIT_GIB GiB) command: $COMMAND" >>"$LOG"
        kill -TERM "$PID" 2>/dev/null
        TERMED="$TERMED $PID"
    done <"$SCRATCH/over"
    if [ -n "$TERMED" ]; then
        sleep "$KILL_WAIT"
        for PID in $TERMED; do
            if kill -0 "$PID" 2>/dev/null; then
                echo "$(date -u) KILL pid $PID still alive $KILL_WAIT s after TERM" >>"$LOG"
                kill -KILL "$PID" 2>/dev/null
            fi
        done
    fi
    sleep "$INTERVAL"
done
echo "$(date -u) guard stopped: stop file $STOP present" >>"$LOG"

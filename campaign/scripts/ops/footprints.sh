#!/bin/bash
# The footprint of every process (campaign/guides/captain.md "Lean and
# memory"), read once and printed one line per process as
# "<pid> <bytes> <user>". On macOS (`uname -s`) it is `top -l 1 -stats
# pid,mem,user`: top's MEM column is the figure the brake's KILL rule
# compares across nodes and the share is read against, because under memory
# pressure a runaway's memory sits in the compressor and in swap, which a
# resident-set sum (ps rss) cannot see. This is the one parser of that
# column (a K, M, G or T suffix, a plain byte count, a trailing + or -
# stripped), so runaway_guard.sh, liveness.sh and share_check.sh read the
# same figure and cannot disagree. Elsewhere, where top has no such column,
# the resident set from `ps -Ao pid=,rss=,user=` stands in, in KiB, so the
# figure there leaves out memory in swap. No filter and no threshold is
# applied here: the callers keep their own.
#
# With --worktrees each line carries a fourth field, the node worktree the
# process belongs to: the `.worktrees/<node>` path named in its arguments
# (`ps -Ao pid,args`), or else the working directory `lsof` reports under
# one, or `-`. liveness.sh and share_check.sh attribute footprints to nodes
# through this field, so the two agree on which process is whose.
#
# On macOS a top output without its `PID` header is unparseable: the helper
# prints `FAIL: footprints unparseable (no PID header)` on stderr, no rows,
# and exits 1, so a caller never reads a blind poll as zero.
#
# Usage: footprints.sh [--worktrees]
set -uo pipefail
FORM=${1:-}
case "$FORM" in
    "" | --worktrees) ;;
    *)
        echo "usage: footprints.sh [--worktrees]" >&2
        exit 2
        ;;
esac
if [ "$(uname -s)" = Darwin ]; then
    TOP=$(top -l 1 -stats pid,mem,user)
    if ! grep -q '^PID ' <<<"$TOP"; then
        echo "FAIL: footprints unparseable (no PID header)" >&2
        exit 1
    fi
    ROWS=$(echo "$TOP" | awk '
        /^PID / { rows = 1; next }
        rows && NF >= 3 {
            mem = $2
            sub(/[+-]$/, "", mem)
            unit = substr(mem, length(mem))
            scale = 1
            if (unit == "K") scale = 1024
            else if (unit == "M") scale = 1048576
            else if (unit == "G") scale = 1073741824
            else if (unit == "T") scale = 1099511627776
            if (scale > 1) mem = substr(mem, 1, length(mem) - 1)
            printf "%s %.0f %s\n", $1, mem * scale, $3
        }')
else
    ROWS=$(ps -Ao pid=,rss=,user= | awk 'NF >= 3 { printf "%s %.0f %s\n", $1, $2 * 1024, $3 }')
fi
if [ "$FORM" != "--worktrees" ]; then
    if [ -n "$ROWS" ]; then
        echo "$ROWS"
    fi
    exit 0
fi
SCRATCH=$(mktemp -d "${TMPDIR:-/tmp}/footprints.XXXXXX")
trap 'rm -rf "$SCRATCH"' EXIT
echo "$ROWS" >"$SCRATCH/rows"
# The process table and the working directories, taken before the join so no
# row of the join itself is in them; a path's worktree is its
# `/.worktrees/<node>` component with everything before it.
ps -Ao pid,args >"$SCRATCH/table"
lsof -a -d cwd -u "$(id -un)" -Fpn >"$SCRATCH/cwd" 2>/dev/null || true
awk '
    FILENAME == ARGV[1] && NF { row[++n] = $0; pid[n] = $1; next }
    FILENAME == ARGV[2] {
        for (i = 2; i <= NF; i++) {
            if (index($i, "/.worktrees/")) {
                field = $i
                sub(/^[^\/]*/, "", field)
                if (match(field, /\/\.worktrees\/[A-Za-z0-9_.-]+/)) {
                    wt[$1] = substr(field, 1, RSTART + RLENGTH - 1)
                    break
                }
            }
        }
        next
    }
    FILENAME == ARGV[3] {
        if (substr($0, 1, 1) == "p") p = substr($0, 2)
        else if (substr($0, 1, 1) == "n" && !(p in wt)) {
            path = substr($0, 2)
            if (match(path, /\/\.worktrees\/[A-Za-z0-9_.-]+/)) wt[p] = substr(path, 1, RSTART + RLENGTH - 1)
        }
    }
    END { for (i = 1; i <= n; i++) printf "%s %s\n", row[i], (pid[i] in wt) ? wt[pid[i]] : "-" }
' "$SCRATCH/rows" "$SCRATCH/table" "$SCRATCH/cwd"

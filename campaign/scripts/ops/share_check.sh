#!/bin/bash
# The share check before a child launch (campaign/guides/captain.md "Lean and
# memory", commissioning.md "Render and launch one leaf", children.md "Record
# and render"), run by the node that launches the child from its own
# worktree. The tree's current footprint is the sum, through footprints.sh
# --worktrees, over every process whose worktree lies under the clone's
# `.worktrees/`; that total plus 4 GiB for the child must stay within the
# share of the machine's memory set aside for the tree minus 16 GiB, one
# Lean turn kept free, so a full tree never trips the brake's STOP when a
# build starts. The share is the figure the launching node's commission
# carries: the captain writes it into the root's commission and each admiral
# copies it into its children's. The clone is the second argument or, from a
# node worktree, the checkout `git rev-parse --git-common-dir` belongs to.
# Prints the figures and exits 0 when the launch fits, 1 with a REFUSED line
# when it does not, 2 on a bad argument, no clone or no footprint reading.
#
# Usage: share_check.sh <share GiB> [<clone path>]
set -uo pipefail
SHARE_GIB=${1:?share GiB}
case "$SHARE_GIB" in
    *[!0-9]* | "")
        echo "usage: share_check.sh <share GiB> [<clone path>]" >&2
        exit 2
        ;;
esac
CLONE=${2:-$(dirname "$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null)")}
if ! CLONE=$(cd "$CLONE" 2>/dev/null && pwd -P) || [ ! -d "$CLONE/.git" ]; then
    echo "share check: no clone at '${2:-the current checkout}'" >&2
    exit 2
fi
OPS=$(cd "$(dirname "$0")" && pwd)
CHILD_GIB=4
LEAN_GIB=16
PREFIX=$CLONE/.worktrees/
if ! FOOTPRINTS=$(bash "$OPS/footprints.sh" --worktrees); then
    echo "share check: no footprint reading; the launch waits"
    exit 2
fi
# The tree's footprint in bytes and its row count, over the clone's
# worktrees; the comparison is on the bytes, the GiB figures are for reading.
TREE=$(awk -v prefix="$PREFIX" 'index($4, prefix) == 1 {s += $2; n++} END {printf "%.0f %d", s, n}' <<<"$FOOTPRINTS")
TREE_BYTES=${TREE% *}
ROWS=${TREE#* }
TREE_GIB=$(awk -v bytes="$TREE_BYTES" 'BEGIN { printf "%.2f", bytes / 1073741824 }')
LIMIT_GIB=$((SHARE_GIB - LEAN_GIB))
echo "share check: tree footprint $TREE_GIB GiB over $ROWS rows under $PREFIX; with the child's $CHILD_GIB GiB against the share $SHARE_GIB GiB minus $LEAN_GIB GiB = $LIMIT_GIB GiB"
if [ $((TREE_BYTES + CHILD_GIB * 1073741824)) -gt $((LIMIT_GIB * 1073741824)) ]; then
    echo "REFUSED: the tree's $TREE_GIB GiB plus $CHILD_GIB GiB exceeds $LIMIT_GIB GiB; no child launch until the tree is smaller"
    exit 1
fi
echo "share check passes: the launch fits"

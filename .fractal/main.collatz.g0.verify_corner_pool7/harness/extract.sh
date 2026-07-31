#!/usr/bin/env bash
set -euo pipefail

PIN="95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"
WORKTREE_ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
DEST="$NODE_DIR/tmp/frozen"
STAGE="$(mktemp -d "$NODE_DIR/tmp/frozen.stage.XXXXXX")"

cleanup() {
  rm -rf -- "$STAGE"
}
trap cleanup EXIT

git -C "$WORKTREE_ROOT" cat-file -e "$PIN^{commit}"

if (($#)); then
  git -C "$WORKTREE_ROOT" archive --format=tar "$PIN" -- "$@" |
    tar -xf - -C "$STAGE"
  paths="$(printf '%s,' "$@")"
  paths="${paths%,}"
else
  git -C "$WORKTREE_ROOT" archive --format=tar "$PIN" |
    tar -xf - -C "$STAGE"
  paths="<whole-tree>"
fi

printf '%s\n' "$PIN" >"$STAGE/.frozen-pin"
rm -rf -- "$DEST"
mv -- "$STAGE" "$DEST"
trap - EXIT

printf 'EXTRACT PASS pin=%s dest=%s paths=%s\n' "$PIN" "$DEST" "$paths"

#!/bin/sh
# Re-extract and run the frozen author's four evidence legs.
set -eu

ROOT=$(cd "${1:-.}" && pwd)
PIN=bfee10d38d829b5326df0e757213070aea9bde8d
TARGET=math/g2_divergence/z/L584_canonical_word_values_form_all_scale
PYTHON=${PYTHON:-python3}
case "$PYTHON" in
  /*) ;;
  */*) PYTHON="$ROOT/$PYTHON" ;;
  *) PYTHON=$(command -v "$PYTHON") ;;
esac
TMP=$(mktemp -d "${TMPDIR:-/tmp}/l584-author.XXXXXX")
trap 'rm -rf "$TMP"' EXIT HUP INT TERM

git -C "$ROOT" archive "$PIN" "$TARGET" | tar -xf - -C "$TMP"
cd "$TMP"
"$PYTHON" "$TARGET/evidence/main.py"

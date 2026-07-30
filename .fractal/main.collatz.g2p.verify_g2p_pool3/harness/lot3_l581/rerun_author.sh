#!/bin/sh
# Re-extract and run the two frozen L581 author evidence legs.
set -eu

ROOT=$(cd "${1:-.}" && pwd)
PIN=bfee10d38d829b5326df0e757213070aea9bde8d
TARGET=math/g2_divergence/div/L581_supercritical_count_escape
CARD_BLOB=298c0515f66a5bfc34f00e0ce3a46c9d3a9af685
PROOF_BLOB=2ebb1777ceebb72ce424238405c348fbad453d33
MAIN_BLOB=1609b5e28ee412dd5791703c5b6728bc627bada1
CAPPED_BLOB=e3a33a4a6271a96bdb3715ae6cf7afbfe086ffdc
PYTHON=${PYTHON:-python3}

case "$PYTHON" in
  /*) ;;
  */*) PYTHON="$ROOT/$PYTHON" ;;
  *) PYTHON=$(command -v "$PYTHON") ;;
esac

check_blob() {
  path=$1
  expected=$2
  actual=$(git -C "$ROOT" rev-parse "$PIN:$path")
  if [ "$actual" != "$expected" ]; then
    echo "FAIL frozen blob $path: got $actual, expected $expected" >&2
    exit 1
  fi
  echo "PASS frozen blob $path -> $actual"
}

check_blob "$TARGET/_index.md" "$CARD_BLOB"
check_blob "$TARGET/_proof.md" "$PROOF_BLOB"
check_blob "$TARGET/evidence/main.py" "$MAIN_BLOB"
check_blob "$TARGET/evidence/capped_stream.py" "$CAPPED_BLOB"

TMP=$(mktemp -d "${TMPDIR:-/tmp}/l581-author.XXXXXX")
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
git -C "$ROOT" archive "$PIN" "$TARGET" | tar -xf - -C "$TMP"

cd "$TMP/$TARGET/evidence"
"$PYTHON" main.py
"$PYTHON" capped_stream.py


#!/usr/bin/env bash
set -euo pipefail

PIN="${PIN_OVERRIDE:-7840f2ce30cbd07cdf88029c005e29590e612c18}"
ROOT="$(git rev-parse --show-toplevel)"
PYTHON_BIN="${PYTHON_BIN:-$(command -v python3)}"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
EVIDENCE="math/g1_tower/L601_tape_infinitude_form/evidence"

[[ "$PYTHON_BIN" = /* ]]
cd "$ROOT"
git cat-file -e "$PIN^{commit}"
git archive "$PIN" "$EVIDENCE/" | tar -xf - -C "$TMP"

echo "CHECK pinned-author-evidence"
echo "PIN=$(git rev-parse "$PIN^{commit}")"
echo "PYTHON_BIN=$PYTHON_BIN"
"$PYTHON_BIN" --version
"$PYTHON_BIN" "$TMP/$EVIDENCE/main.py"
"$PYTHON_BIN" "$TMP/$EVIDENCE/verify/l601_reproduction.py" \
  --boundary-max-n 64 --linear-length 512
"$PYTHON_BIN" "$TMP/$EVIDENCE/verify/l601_h1_weakening.py" \
  --max-peak 256
echo "RESULT=PASS pinned primary evidence and both adopted verifier legs"


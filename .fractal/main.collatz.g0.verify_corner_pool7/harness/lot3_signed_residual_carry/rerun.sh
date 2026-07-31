#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/../.." && pwd)"
WORKTREE="$(git rev-parse --show-toplevel)"
PIN=95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d
REL=math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/signed_residual_carry/independent_recheck.py
PY="$NODE_DIR/tmp/venv/bin/python"

if [[ ! -x "$PY" ]]; then
  python3 -m venv "$NODE_DIR/tmp/venv"
fi
git cat-file -e "$PIN^{commit}"
FRESH="$(mktemp -d "$NODE_DIR/tmp/lot3_fresh.XXXXXX")"
git archive "$PIN" | tar -xf - -C "$FRESH"
OUT="$FRESH/output"
mkdir -p "$OUT"

set +e
"$PY" "$FRESH/$REL" "$OUT" >"$FRESH/author.out" 2>&1
rc=$?
set -e
cat "$FRESH/author.out"
count="$(grep -c '^PASS  ' "$FRESH/author.out" || true)"
printf 'AUTHOR EXIT=%d PASS_ROWS=%s FRESH=%s\n' "$rc" "$count" "${FRESH#"$WORKTREE/"}"
if [[ "$rc" -ne 0 ]] || [[ "$count" -ne 21 ]]; then
  echo "AUTHOR RERUN FAIL: exit/count mismatch" >&2
  exit 1
fi
for carrier in \
  "51870 prefix states" \
  "all cells to length 12  91 cells" \
  "47 closed orbits" \
  "15 representatives" \
  "INDEPENDENT RECHECK PASS: 0 failures"
do
  if ! grep -Fq "$carrier" "$FRESH/author.out"; then
    echo "AUTHOR RERUN FAIL: missing $carrier" >&2
    exit 1
  fi
done
echo "AUTHOR RERUN SUMMARY 1/1 engine from fresh git-archive bytes; 21/21 carriers"

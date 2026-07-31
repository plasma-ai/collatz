#!/usr/bin/env bash
set -euo pipefail

PIN="${PIN_OVERRIDE:-7840f2ce30cbd07cdf88029c005e29590e612c18}"
ROOT="$(git rev-parse --show-toplevel)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

PATHS=(
  lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean
  lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Fidelity.lean
  lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Minimal.lean
  lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Proof.lean
  math/lemmas.md
  math/g1_tower/L601_tape_infinitude_form/_index.md
)

cd "$ROOT"
echo "CHECK pin-bytes"
echo "PIN_REQUESTED=$PIN"
git cat-file -e "$PIN^{commit}"
echo "PIN_RESOLVED=$(git rev-parse "$PIN^{commit}")"
git archive "$PIN" "${PATHS[@]}" | tar -xf - -C "$TMP"

echo "SHA256_BEGIN"
for path in "${PATHS[@]}"; do
  test -f "$TMP/$path"
  digest="$(shasum -a 256 "$TMP/$path" | awk '{print $1}')"
  printf '%s  %s\n' "$digest" "$path"
done
echo "SHA256_END"

row_count="$(grep -cF '| L601 |' "$TMP/math/lemmas.md")"
echo "L601_ROW_COUNT=$row_count"
test "$row_count" -eq 1
grep -nF '| L601 |' "$TMP/math/lemmas.md"
echo "RESULT=PASS frozen pin resolves, all six files extract, and one L601 row exists"

#!/usr/bin/env bash
set -euo pipefail

OLD="009a3af42b189bd38eb6cf0a99a102c5c69b9313"
PIN="7840f2ce30cbd07cdf88029c005e29590e612c18"
ROOT="$(git rev-parse --show-toplevel)"
STATEMENT="lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean"
FIDELITY="lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Fidelity.lean"
MINIMAL="lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Minimal.lean"
PROOF="lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Proof.lean"
CARD="math/g1_tower/L601_tape_infinitude_form/_index.md"
LEDGER="math/lemmas.md"

cd "$ROOT"
echo "CHECK repair-delta"
echo "OLD=$OLD"
echo "PIN=$PIN"
echo "CHANGED_SUBJECT_PATHS_BEGIN"
git diff --name-status "$OLD" "$PIN" -- \
  "$STATEMENT" "$FIDELITY" "$MINIMAL" "$PROOF" "$CARD" "$LEDGER"
echo "CHANGED_SUBJECT_PATHS_END"
echo "EXACT_NONLEDGER_HUNKS_BEGIN"
git diff --no-ext-diff --unified=3 "$OLD" "$PIN" -- \
  "$STATEMENT" "$FIDELITY" "$MINIMAL" "$PROOF" "$CARD"
echo "EXACT_NONLEDGER_HUNKS_END"
echo "OLD_L601_ROW_BEGIN"
git show "$OLD:$LEDGER" | grep -nF '| L601 |'
echo "OLD_L601_ROW_END"
echo "PIN_L601_ROW_BEGIN"
git show "$PIN:$LEDGER" | grep -nF '| L601 |'
echo "PIN_L601_ROW_END"

old_false="$(git show "$OLD:$STATEMENT" | grep -cF 'The only junk convention is intentional')"
new_false="$(git show "$PIN:$STATEMENT" | grep -cF 'The only junk convention is intentional' || true)"
statement_vacuity="$(git show "$PIN:$STATEMENT" | grep -cF 'vacuously true on any word whose pd positions are eventually absent')"
fidelity_vacuity="$(git show "$PIN:$FIDELITY" | grep -cF 'The pd-free vacuity boundary')"
fidelity_continuum="$(git show "$PIN:$FIDELITY" | grep -cF 'continuum-sized pd-free stratum')"
card_vacuity="$(git show "$PIN:$CARD" | grep -cF 'Convention on pd-free words')"
statement_continuum="$(git show "$PIN:$STATEMENT" | grep -cF 'continuum-sized' || true)"
card_continuum="$(git show "$PIN:$CARD" | grep -cF 'continuum-sized' || true)"

printf 'OLD_FALSE_SENTENCE_COUNT=%s\n' "$old_false"
printf 'PIN_FALSE_SENTENCE_COUNT=%s\n' "$new_false"
printf 'STATEMENT_VACUITY_DISCLOSURE_COUNT=%s\n' "$statement_vacuity"
printf 'FIDELITY_BOUNDARY_PIN_COUNT=%s\n' "$fidelity_vacuity"
printf 'FIDELITY_CONTINUUM_DISCLOSURE_COUNT=%s\n' "$fidelity_continuum"
printf 'CARD_VACUITY_NOTE_COUNT=%s\n' "$card_vacuity"
printf 'STATEMENT_CONTINUUM_DISCLOSURE_COUNT=%s\n' "$statement_continuum"
printf 'CARD_CONTINUUM_DISCLOSURE_COUNT=%s\n' "$card_continuum"

test "$old_false" -eq 1
test "$new_false" -eq 0
test "$statement_vacuity" -eq 1
test "$fidelity_vacuity" -eq 1
test "$fidelity_continuum" -eq 1
test "$card_vacuity" -eq 1
echo "RESULT=PASS exact repair delta and disclosure matrix reproduced"


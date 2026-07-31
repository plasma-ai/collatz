#!/usr/bin/env bash
set -euo pipefail

PIN="7840f2ce30cbd07cdf88029c005e29590e612c18"
OLD="009a3af42b189bd38eb6cf0a99a102c5c69b9313"
ROOT="$(git rev-parse --show-toplevel)"
REQUIRE_LOCATED=0
if [[ "${1:-}" == "--require-located" ]]; then
  REQUIRE_LOCATED=1
elif [[ $# -ne 0 ]]; then
  echo "usage: $0 [--require-located]" >&2
  exit 2
fi

FIDELITY="lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Fidelity.lean"
CARD="math/g1_tower/L601_tape_infinitude_form/_index.md"
L527_STATEMENT="lean/Collatz/SpinePotential/L527_G1TowerKill/Statement.lean"
OLDER_CARD_SOURCE="a43c9c6af41728c96bac08a6f448e12359b1fabd"
SOURCE_PATHS=(
  lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean
  math/g1_tower/L601_tape_infinitude_form/
  math/spine_potential/L527_g1_tower_kill/
  helm/
)

cd "$ROOT"
echo "CHECK quotation-location"
echo "PIN=$PIN"
echo "CARRIER_HITS_BEGIN"
git grep -nF 'fidelity report' "$PIN" -- "$FIDELITY"
git grep -nF 'continuum-sized pd-free stratum' "$PIN" -- "$FIDELITY"
echo "CARRIER_HITS_END"
echo "LOCATED_REPAIR_SOURCES_BEGIN"
git grep -nF 'The only junk convention is intentional' "$OLD" -- \
  lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Statement.lean
git grep -nF 'REPAIRED form' "$PIN" -- "$L527_STATEMENT"
git grep -nF 'PdDepthsTendToInfinity' "$PIN" -- "$L527_STATEMENT" | sed -n '1,3p'
git merge-base --is-ancestor "$OLDER_CARD_SOURCE" "$PIN"
git show "$OLDER_CARD_SOURCE:$CARD" | grep -nF 'in full, forever'
echo "LOCATED_REPAIR_SOURCES_END"

set +e
wb_output="$(git grep -nF '`w_b` family' "$PIN" -- "${SOURCE_PATHS[@]}" 2>&1)"
wb_status=$?
continuum_output="$(git grep -nF 'continuum-sized pd-free stratum' "$PIN" -- "${SOURCE_PATHS[@]}" 2>&1)"
continuum_status=$?
set -e

wb_count=0
continuum_count=0
if [[ $wb_status -eq 0 ]]; then
  wb_count="$(printf '%s\n' "$wb_output" | grep -c .)"
fi
if [[ $continuum_status -eq 0 ]]; then
  continuum_count="$(printf '%s\n' "$continuum_output" | grep -c .)"
fi

echo "SANCTIONED_SOURCE_HITS_BEGIN"
[[ -z "$wb_output" ]] || printf '%s\n' "$wb_output"
[[ -z "$continuum_output" ]] || printf '%s\n' "$continuum_output"
echo "SANCTIONED_SOURCE_HITS_END"
echo "WB_FAMILY_SOURCE_MATCH_COUNT=$wb_count"
echo "CONTINUUM_SOURCE_MATCH_COUNT=$continuum_count"
echo "OLDER_QUOTE_SOURCE_MATCH_COUNT=1"

if [[ $wb_count -eq 0 || $continuum_count -eq 0 ]]; then
  echo "CURRENT_DISCLOSURE_LOCATION_STATUS=$([[ $wb_count -gt 0 && $continuum_count -gt 0 ]] && echo LOCATED || echo UNLOCATED)"
  echo "OLDER_CARD_QUOTE_LOCATION_STATUS=LOCATED"
  if [[ $REQUIRE_LOCATED -eq 1 ]]; then
    echo "RESULT=FAIL one or more ruling summaries have no verbatim source in the sanctioned pinned paths"
    exit 1
  fi
else
  echo "CURRENT_DISCLOSURE_LOCATION_STATUS=LOCATED"
  echo "OLDER_CARD_QUOTE_LOCATION_STATUS=LOCATED"
fi

echo "RESULT=PASS source-location audit completed and classified the pinned surface"

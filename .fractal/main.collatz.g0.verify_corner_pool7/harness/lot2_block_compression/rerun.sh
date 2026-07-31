#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/../.." && pwd)"
PY="$NODE_DIR/tmp/venv/bin/python"
BASE="$NODE_DIR/tmp/frozen/math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression"
OUT="$NODE_DIR/tmp/lot2_author_rerun"

if [[ ! -x "$PY" ]]; then
  python3 -m venv "$NODE_DIR/tmp/venv"
fi
bash "$NODE_DIR/harness/extract.sh"
rm -rf -- "$OUT"
mkdir -p "$OUT/block" "$OUT/ifs" "$OUT/comb_basic" "$OUT/comb_rich"

run_and_require() {
  local name="$1"
  local required="$2"
  shift 2
  local output="$OUT/$name.out"
  set +e
  "$@" >"$output" 2>&1
  local rc=$?
  set -e
  cat "$output"
  printf 'AUTHOR EXIT %s=%d\n' "$name" "$rc"
  if [[ "$rc" -ne 0 ]] || ! grep -Fq "$required" "$output"; then
    echo "AUTHOR RERUN FAIL $name required=$required" >&2
    exit 1
  fi
}

run_and_require block_compression "BLOCK COMPRESSION PASS: 0 failures" \
  "$PY" "$BASE/block_compression.py" "$OUT/block"
run_and_require suboctave_fast "cells hit=131/131" \
  "$PY" "$BASE/suboctave_fast.py"
run_and_require corner_comb_basic "in_band=226224 (86.3%) distinct cells=226224" \
  "$PY" "$BASE/corner_comb_family.py" "$OUT/comb_basic" 9 basic
run_and_require corner_comb_rich "in_band=58394 (89.1%) distinct cells=58394" \
  "$PY" "$BASE/corner_comb_family.py" "$OUT/comb_rich" 4 rich
run_and_require ifs_interval "N_occ >= cells in that range = 1200537821090292886602" \
  "$PY" "$BASE/ifs_interval.py" "$OUT/ifs"
run_and_require ifs_depth20 "k_1=20, best e_1=9" \
  "$PY" "$BASE/ifs_depth20.py"
run_and_require prefix_entropy "n= 32: P(n)=    34028047" \
  "$PY" "$BASE/prefix_entropy.py"
run_and_require comb_membership "COMB MEMBERSHIP PASS: 0 failures" \
  "$PY" "$BASE/comb_membership.py"
run_and_require full_modulus "RESULT PASS" \
  "$PY" "$BASE/full_modulus_congruence.py"

echo "AUTHOR RERUN SUMMARY 9/9 invocations (8 engines) printed required carriers"

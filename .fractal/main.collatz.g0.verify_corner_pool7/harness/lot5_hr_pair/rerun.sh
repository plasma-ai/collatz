#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/../.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
PIN="95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d"
REL="math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free"
PY="${PYTHON:-python3}"
DEST="${1:-$(mktemp -d "$NODE_DIR/tmp/lot5_author.XXXXXX")}"
FRESH="$DEST/fresh"
OUT="$DEST/output"
mkdir -p "$FRESH" "$OUT"

git -C "$ROOT" cat-file -e "${PIN}^{commit}"
git -C "$ROOT" archive "$PIN" -- \
  "$REL/hr_geometric_gap.py" \
  "$REL/hr_geometric_gap_output.json" \
  "$REL/norm_bound_check.py" \
  "$REL/norm_bound_output.json" \
  "$REL/cp_witness_periods.py" \
  "$REL/cp_witness_output.json" \
  "$REL/cond3_scope.py" \
  "$REL/cond3_scope_output.json" |
  tar -xf - -C "$FRESH"
E="$FRESH/$REL"

run_clean() {
  local name="$1"
  shift
  set +e
  timeout 1200 "$@" >"$DEST/$name.out" 2>&1
  local rc=$?
  set -e
  cat "$DEST/$name.out"
  printf 'AUTHOR ENGINE %s EXIT=%d\n' "$name" "$rc"
  [[ "$rc" -eq 0 ]]
}

run_control() {
  local name="$1"
  shift
  set +e
  timeout 1200 "$@" >"$DEST/control_$name.out" 2>&1
  local rc=$?
  set -e
  tail -n 8 "$DEST/control_$name.out" || true
  if [[ "$rc" -eq 0 ]]; then
    printf 'AUTHOR CONTROL MISSED %s\n' "$name" >&2
    return 1
  fi
  printf 'AUTHOR CONTROL FIRED %s rc=%d\n' "$name" "$rc"
}

run_clean hr "$PY" "$E/hr_geometric_gap.py" "$OUT/hr.json"
cmp "$OUT/hr.json" "$E/hr_geometric_gap_output.json"
echo "AUTHOR PAYLOAD BYTE MATCH hr_geometric_gap"
run_clean norm "$PY" "$E/norm_bound_check.py" "$OUT/norm.json"
cmp "$OUT/norm.json" "$E/norm_bound_output.json"
echo "AUTHOR PAYLOAD BYTE MATCH norm_bound"
run_clean cp "$PY" "$E/cp_witness_periods.py" "$OUT/cp.json"
cmp "$OUT/cp.json" "$E/cp_witness_output.json"
echo "AUTHOR PAYLOAD BYTE MATCH cp_witness"
run_clean cond3 "$PY" "$E/cond3_scope.py" "$OUT/cond3.json"
cmp "$OUT/cond3.json" "$E/cond3_scope_output.json"
echo "AUTHOR PAYLOAD BYTE MATCH cond3_scope"

run_control hr_n1 "$PY" "$E/hr_geometric_gap.py" "$OUT/hr_n1.json" n1_ratio_too_big
run_control hr_n2 "$PY" "$E/hr_geometric_gap.py" "$OUT/hr_n2.json" n2_threshold_half
run_control hr_n3 "$PY" "$E/hr_geometric_gap.py" "$OUT/hr_n3.json" n3_linear_reach
run_control norm_cert "$PY" "$E/norm_bound_check.py" "$OUT/norm_cert.json" --control cert_break
run_control norm_proxy "$PY" "$E/norm_bound_check.py" "$OUT/norm_proxy.json" --control k_proxy
run_control cp_fake "$PY" "$E/cp_witness_periods.py" "$OUT/cp_fake.json" fake_period
run_control cond_all "$PY" "$E/cond3_scope.py" "$OUT/cond_all.json" assume_all_levels

echo "AUTHOR RERUN PASS engines=4 payload_byte_matches=4 controls_fired=7"

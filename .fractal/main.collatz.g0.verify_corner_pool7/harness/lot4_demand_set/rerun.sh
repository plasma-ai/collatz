#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/../.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
PIN="95fc8d11302a29f2171f09b9a0c0d9e8fedb5c4d"
REL="math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free"
PY="${PYTHON:-python3}"
DEST="${1:-$(mktemp -d "$NODE_DIR/tmp/lot4_author.XXXXXX")}"
FRESH="$DEST/fresh"
OUT="$DEST/output"
mkdir -p "$FRESH" "$OUT"

git -C "$ROOT" cat-file -e "$PIN^{commit}"
git -C "$ROOT" archive "$PIN" -- \
  "$REL/demand_set_check.py" \
  "$REL/independent_audit.py" \
  "$REL/demand_set_output.json" \
  "$REL/cond3_scope.py" \
  "$REL/cp_witness_periods.py" |
  tar -xf - -C "$FRESH"
E="$FRESH/$REL"

run_clean() {
  local name="$1"
  shift
  set +e
  timeout 300 "$@" >"$DEST/$name.out" 2>&1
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
  timeout 300 "$@" >"$DEST/control_$name.out" 2>&1
  local rc=$?
  set -e
  tail -n 3 "$DEST/control_$name.out" || true
  if [[ "$rc" -eq 0 ]]; then
    printf 'AUTHOR CONTROL MISSED %s\n' "$name" >&2
    return 1
  fi
  printf 'AUTHOR CONTROL FIRED %s rc=%d\n' "$name" "$rc"
}

run_clean primary "$PY" "$E/demand_set_check.py" "$OUT/generated.json"
cmp "$OUT/generated.json" "$E/demand_set_output.json"
echo "AUTHOR PAYLOAD BYTE-DIFF PASS regenerated=committed"

run_clean independent "$PY" "$E/independent_audit.py" \
  "$OUT/generated.json" "$OUT/independent.json"
run_clean cond3_scope "$PY" "$E/cond3_scope.py" "$OUT/cond3.json"
run_clean cp_witness "$PY" "$E/cp_witness_periods.py" "$OUT/cp.json"

"$PY" - "$OUT/generated.json" "$OUT/independent.json" <<'PY'
import json
import sys

primary = json.load(open(sys.argv[1]))
independent = json.load(open(sys.argv[2]))
finite = primary["finite_demand_certificate"]
expected = {
    "levels": 110,
    "cond3_failing_levels": 68,
    "max_chosen_determinant": 667,
}
for key, value in expected.items():
    if finite.get(key) != value:
        raise SystemExit(f"quoted carrier mismatch {key}: {finite.get(key)} != {value}")
ratio = finite["minimum_last_activation_G_ratio"]
if (ratio["numerator"], ratio["denominator"], ratio["j"], ratio["r"]) != (
    "665", "8", 8, 6
):
    raise SystemExit(f"minimum G-ratio carrier mismatch: {ratio}")
if len(finite["direct_gcd_cross_checks"]) != 6:
    raise SystemExit("direct-conductor cross-check count is not 6")
if finite["undecided_W"] or finite["undecided_Cond3"]:
    raise SystemExit("certificate contains an undecided comparison")
if independent["selected_rows_rechecked"] != 110:
    raise SystemExit("second implementation did not recheck 110 selected rows")
print(
    "AUTHOR QUOTED CARRIERS PASS "
    "levels=110 cond3=68 undecided=0 max_d=667 direct=6 "
    "min_G=665/8@(6,8)"
)
PY

for control in average_wrong_threshold beta_accept gcd_skip twin_ignore; do
  run_control "primary_$control" "$PY" "$E/demand_set_check.py" \
    "$OUT/control_primary_$control.json" --control "$control"
done
run_control independent_tamper "$PY" "$E/independent_audit.py" \
  "$OUT/generated.json" "$OUT/control_independent.json" --control tamper_chosen
run_control cond3_assume_all "$PY" "$E/cond3_scope.py" \
  "$OUT/control_cond3.json" assume_all_levels
run_control cp_fake_period "$PY" "$E/cp_witness_periods.py" \
  "$OUT/control_cp.json" fake_period

echo "AUTHOR RERUN PASS engines=4 controls_fired=7"

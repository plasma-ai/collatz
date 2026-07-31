#!/usr/bin/env bash
set -euo pipefail

PIN=fcd08fb40b8834aa267eda51b37269f495dc6fba
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
PYTHON="${PYTHON:-python3}"
OUT="$NODE_DIR/tmp/lot1-rerun"
FROZEN="$NODE_DIR/tmp/frozen/$PIN"
EVIDENCE_REL=math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms

mkdir -p "$OUT"
bash "$NODE_DIR/harness/extract.sh" | tee "$OUT/extract.txt"
cd "$FROZEN/$EVIDENCE_REL"

run_default() {
  local engine="$1"
  local name="${engine%.py}"
  nice -n 15 "$PYTHON" "$engine" "$OUT/author-$name" | tee "$OUT/$name.txt"
}

run_default main.py
run_default adaptive.py
run_default granularity.py
run_default crosscheck.py
run_default corner_sign_certificate.py
run_default quadratic_wall.py
run_default independent_division_check.py

for control in add_remainder drop_delta wrong_relation; do
  nice -n 15 "$PYTHON" quadratic_wall.py "$OUT/author-control-$control" \
    --control "$control" | tee "$OUT/author-control-$control.txt"
  grep -qx 'status=control-detected' "$OUT/author-control-$control.txt"
done

cd "$ROOT"
"$PYTHON" - "$OUT" <<'PY'
import json
import pathlib
import sys

out = pathlib.Path(sys.argv[1])
names = {
    "main": 13,
    "adaptive": 7,
    "granularity": 15,
    "crosscheck": 14,
    "corner_sign_certificate": 5,
    "quadratic_wall": 56,
    "independent_division_check": 11,
}
total = 0
for name, expected in names.items():
    report = json.loads((out / f"author-{name}" / "report.json").read_text())
    checks = len(report["checks"])
    failures = report["failures"]
    assert checks == expected, (name, checks, expected)
    assert not failures, (name, failures)
    assert report["status"] == "pass", (name, report["status"])
    total += checks
assert total == 121, total
print(f"author_checks={total} failures=0")
print("author_status=pass")
PY

"$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/verifier" | tee "$OUT/verifier.txt"
bash "$SCRIPT_DIR/controls.sh" | tee "$OUT/verifier-controls.txt"

printf 'frozen_pin=%s\n' "$PIN"
printf 'status=pass\n'

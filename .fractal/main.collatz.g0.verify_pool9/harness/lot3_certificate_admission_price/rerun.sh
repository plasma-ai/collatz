#!/usr/bin/env bash
set -euo pipefail

PIN=fcd08fb40b8834aa267eda51b37269f495dc6fba
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
PYTHON="${PYTHON:-python3}"
FROZEN="$NODE_DIR/tmp/frozen/$PIN"
EVIDENCE_REL=math/spine_potential/L526_no_nontrivial_t_cycles/leads/certificate_admission_price/evidence

mkdir -p "$NODE_DIR/tmp"
OUT="$(mktemp -d "$NODE_DIR/tmp/lot3-rerun.XXXXXX")"
printf 'run_output=%s\n' "$OUT"
bash "$NODE_DIR/harness/extract.sh" | tee "$OUT/extract.txt"
ENGINE="$FROZEN/$EVIDENCE_REL/main.py"

run_author() {
  local name="$1"
  local expected="$2"
  shift 2
  nice -n 15 "$PYTHON" "$ENGINE" "$@" > "$OUT/author-$name.json"
  "$PYTHON" - "$OUT/author-$name.json" "$expected" <<'PY'
import json
import sys

path, expected = sys.argv[1:]
data = json.load(open(path))
assert data["status"] == expected, (path, data["status"], expected)
print(
    "author_file=%s status=%s control=%s control_detected=%s failures=%d"
    % (
        path,
        data["status"],
        data["control"],
        data["control_detected"],
        len(data["failures"]),
    )
)
PY
}

run_author clean pass
for control in wrong-criterion altered-witness same-prime twin; do
  run_author "control-$control" control-detected --control "$control"
done

# Read and compare the author receipts, not merely their return codes.  Three
# controls mutate their named quantity.  The fourth is the exact refutation:
# the twin payload is the clean payload after deleting only mode/status fields.
"$PYTHON" - "$OUT" "$ENGINE" <<'PY' | tee "$OUT/author-control-audit.txt"
import json
import pathlib
import sys

out = pathlib.Path(sys.argv[1])
source = pathlib.Path(sys.argv[2]).read_text()
load = lambda name: json.loads((out / name).read_text())
clean = load("author-clean.json")
wrong = load("author-control-wrong-criterion.json")
altered = load("author-control-altered-witness.json")
same = load("author-control-same-prime.json")
twin = load("author-control-twin.json")
assert all(
    data["status"] == "control-detected"
    for data in (wrong, altered, same, twin)
)

def row(data, cell, window):
    return next(r for r in data["rows"] if r["cell"] == cell and r["W"] == window)

assert row(clean, "(8,5)", 10_374_665)["in_window"] == 15
assert row(altered, "(8,5)", 10_374_665)["in_window"] == 14
assert clean["same_prime_cell"]["in_window_realizable"] == 330_805
assert same["same_prime_cell"]["in_window_realizable"] == 330_804
assert "max(gaps) <= w" in source  # wrong-criterion's negated predicate

for data in (clean, twin):
    for key in ("control", "control_detected", "status"):
        data.pop(key, None)
equal = clean == twin
direct = (
    'if args.control == "twin":' in source
    and 'report["control_detected"] = report["twin_control"]["all_inhabited"]'
    in source
)
assert equal and direct
print("author_controls_interface=4 detected=4")
print("author_actual_mutations=3")
print("author_twin_payload_equal_after_mode_fields_removed=true")
print("author_twin_direct_normal-fact_assignment=true")
print("page_four_planted_controls_claim_refuted=true")
PY

nice -n 15 "$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/verifier" \
  --author-clean "$OUT/author-clean.json" \
  --author-twin "$OUT/author-control-twin.json" \
  --author-source "$ENGINE" | tee "$OUT/verifier.txt"
grep -qx 'page_verdict=refuted-as-stated' "$OUT/verifier.txt"
grep -qx 'status=pass' "$OUT/verifier.txt"

bash "$SCRIPT_DIR/controls.sh" "$OUT/verifier-controls" \
  | tee "$OUT/verifier-controls.txt"
grep -qx 'verifier_controls=5 detected=5' "$OUT/verifier-controls.txt"
grep -qx 'status=pass' "$OUT/verifier-controls.txt"

cd "$ROOT"
printf 'frozen_pin=%s\n' "$PIN"
printf 'lot3_verdict=refuted-as-stated\n'
printf 'status=pass\n'

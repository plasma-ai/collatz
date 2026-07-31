#!/usr/bin/env bash
set -euo pipefail

PIN=fcd08fb40b8834aa267eda51b37269f495dc6fba
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
PYTHON="${PYTHON:-python3}"
FROZEN="$NODE_DIR/tmp/frozen/$PIN"
EVIDENCE_REL=math/spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/succinct_identity

mkdir -p "$NODE_DIR/tmp"
OUT="$(mktemp -d "$NODE_DIR/tmp/lot4-rerun.XXXXXX")"
printf 'run_output=%s\n' "$OUT"
bash "$NODE_DIR/harness/extract.sh" | tee "$OUT/extract.txt"

AUTHOR_SCAN="$FROZEN/$EVIDENCE_REL/succinct_gcd_identity.py"
AUTHOR_ANCHOR="$FROZEN/$EVIDENCE_REL/known_prime_anchor.py"
COMMITTED_SCAN="$FROZEN/$EVIDENCE_REL/succinct_gcd_identity_output_20000.json"

set +e
nice -n 15 "$PYTHON" "$AUTHOR_SCAN" 20000 > "$OUT/author-scan.json"
AUTHOR_SCAN_EXIT=$?
nice -n 15 "$PYTHON" "$AUTHOR_ANCHOR" > "$OUT/author-anchor.json"
AUTHOR_ANCHOR_EXIT=$?
set -e

"$PYTHON" - "$OUT/author-scan.json" "$COMMITTED_SCAN" \
  "$AUTHOR_SCAN_EXIT" "$OUT/author-anchor.json" "$AUTHOR_ANCHOR_EXIT" <<'PY'
import json
import sys

scan_path, committed_path, scan_exit, anchor_path, anchor_exit = sys.argv[1:]
scan = json.load(open(scan_path))
committed = json.load(open(committed_path))
anchor = json.load(open(anchor_path))
assert int(scan_exit) == 0
assert int(anchor_exit) == 0
assert scan == committed
assert scan["corner_domain"]["d_range"] == [1, 20000]
assert scan["corner_nontrivial_G_d"] == []
assert scan["corner_H_d_nontrivial_count"] == 11925
assert scan["corner_max_H_d_bits"] == 328
assert anchor["p"] == 17218217
assert anchor["p_divides_corner_Delta"] is True
assert anchor["g_mod_p"] == 12705234
assert anchor["ord_p(g)"] == 17218216
print("author_scan_exit=0")
print("author_scan_range=1..20000")
print("author_scan_nontrivial_G=0")
print("author_scan_H_nontrivial=11925 max_bits=328")
print("author_scan_matches_committed_json=true")
print("author_anchor_exit=0")
print("author_anchor=p:17218217 g:12705234 order:17218216")
PY

# Plant the precise corner failure that the author's final SystemExit omits.
# Only CORNER_A changes, and the bounded run ends at d=6, where G_6=7.
"$PYTHON" - "$AUTHOR_SCAN" "$OUT/author-scan-A-plus-1.py" <<'PY'
import pathlib
import sys

source = pathlib.Path(sys.argv[1]).read_text()
old = "CORNER_A = 325919355854421968365"
new = "CORNER_A = 325919355854421968366"
assert source.count(old) == 1
pathlib.Path(sys.argv[2]).write_text(source.replace(old, new))
PY
set +e
nice -n 15 "$PYTHON" "$OUT/author-scan-A-plus-1.py" 6 \
  > "$OUT/author-scan-A-plus-1.json"
AUTHOR_MUTATED_EXIT=$?
set -e
"$PYTHON" - "$OUT/author-scan-A-plus-1.json" "$AUTHOR_MUTATED_EXIT" <<'PY'
import json
import sys

data = json.load(open(sys.argv[1]))
exit_status = int(sys.argv[2])
assert data["corner_domain"]["A"] == 325919355854421968366
assert data["corner_domain"]["d_range"] == [1, 6]
assert data["corner_nontrivial_G_d"] == [{
    "d": 6,
    "G_d": "7",
    "G_d_bits": 3,
    "H_d": "7",
    "H_d_bits": 3,
}]
assert data["toy_failures"] == []
assert data["small_grid_failures"] == []
assert exit_status == 0
print("author_corner_failure_control=A_plus_1")
print("author_corner_failure_witness=d:6 G_d:7")
print("author_corner_failure_exit=0")
print("author_corner_failure_flipped_exit=false")
PY

nice -n 15 "$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/verifier" \
  --author-clean "$OUT/author-scan.json" \
  --author-anchor "$OUT/author-anchor.json" \
  --author-mutated "$OUT/author-scan-A-plus-1.json" \
  --author-mutated-exit "$AUTHOR_MUTATED_EXIT" \
  --author-source "$AUTHOR_SCAN" | tee "$OUT/verifier.txt"
grep -qx 'page_exit_gate_refuted=true' "$OUT/verifier.txt"
grep -qx 'page_verdict=refuted-as-stated' "$OUT/verifier.txt"
grep -qx 'status=pass' "$OUT/verifier.txt"

bash "$SCRIPT_DIR/controls.sh" "$OUT/verifier-controls" \
  "$OUT/verifier/scan-cache.json" \
  "$OUT/author-scan.json" \
  "$OUT/author-anchor.json" \
  "$OUT/author-scan-A-plus-1.json" \
  "$AUTHOR_SCAN" \
  "$AUTHOR_MUTATED_EXIT" | tee "$OUT/verifier-controls.txt"
grep -qx 'verifier_controls=6 detected=6' "$OUT/verifier-controls.txt"
grep -qx 'status=pass' "$OUT/verifier-controls.txt"

cd "$ROOT"
printf 'frozen_pin=%s\n' "$PIN"
printf 'lot4_verdict=refuted-as-stated\n'
printf 'status=pass\n'

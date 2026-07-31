#!/usr/bin/env bash
set -euo pipefail

PIN=fcd08fb40b8834aa267eda51b37269f495dc6fba
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
PYTHON="${PYTHON:-python3}"
FROZEN="$NODE_DIR/tmp/frozen/$PIN"
ROUTE_REL=math/spine_potential/L526_no_nontrivial_t_cycles/routes/wrap_undershoot_stratification

mkdir -p "$NODE_DIR/tmp"
OUT="$(mktemp -d "$NODE_DIR/tmp/lot5-rerun.XXXXXX")"
printf 'run_output=%s\n' "$OUT"
bash "$NODE_DIR/harness/extract.sh" | tee "$OUT/extract.txt"

AUTHOR_CHECKER="$FROZEN/$ROUTE_REL/evidence/m3_corner_pin/check_m3_corner_rung.py"
AUTHOR_WALK="$FROZEN/$ROUTE_REL/evidence/m3_corner_pin/walk_record_witness_test.py"

set +e
nice -n 15 "$PYTHON" "$AUTHOR_CHECKER" > "$OUT/author-checker.out" 2> "$OUT/author-checker.err"
AUTHOR_CLEAN_EXIT=$?
set -e
grep -q '^RESULT PASS:' "$OUT/author-checker.out"
test "$AUTHOR_CLEAN_EXIT" -eq 0
printf 'author_checker_exit=%s\n' "$AUTHOR_CLEAN_EXIT"
tail -1 "$OUT/author-checker.out"

# A single mutation makes all 27 LP cases report feasible.  The frozen
# assertion must reject that central failure.
"$PYTHON" - "$AUTHOR_CHECKER" "$OUT/author-checker-control.py" <<'PY'
from pathlib import Path
import sys

source = Path(sys.argv[1]).read_text()
old = "            if fm_infeasible(rows, 6):\n"
new = "            if False and fm_infeasible(rows, 6):  # planted feasible control\n"
assert source.count(old) == 1
Path(sys.argv[2]).write_text(source.replace(old, new))
PY
set +e
nice -n 15 "$PYTHON" "$OUT/author-checker-control.py" \
  > "$OUT/author-checker-control.out" 2> "$OUT/author-checker-control.err"
AUTHOR_CONTROL_EXIT=$?
set -e
test "$AUTHOR_CONTROL_EXIT" -ne 0
grep -q 'AssertionError: corner survival system' "$OUT/author-checker-control.err"
printf 'author_checker_control_exit=%s\n' "$AUTHOR_CONTROL_EXIT"

# Emulate a cold extraction safely: deny the source's external-worktree read
# without ever opening that external path.  The script must fail because it
# carries no relative or packaged-data fallback.
set +e
"$PYTHON" - "$AUTHOR_WALK" > "$OUT/author-walk-cold.out" \
  2> "$OUT/author-walk-cold.err" <<'PY'
import builtins
import runpy
import sys

real_open = builtins.open

def frozen_only_open(path, *args, **kwargs):
    if "main.collatz.g0.scout2" in str(path):
        raise PermissionError("cold extraction denies external worktree: main.collatz.g0.scout2")
    return real_open(path, *args, **kwargs)

builtins.open = frozen_only_open
runpy.run_path(sys.argv[1], run_name="__main__")
PY
COLD_WALK_EXIT=$?
set -e
test "$COLD_WALK_EXIT" -ne 0
grep -q 'PermissionError' "$OUT/author-walk-cold.err"
printf 'author_walk_cold_exit=%s\n' "$COLD_WALK_EXIT"

# Relocation-only diagnostic: this is not credited as the cold rerun, but it
# reads the two profiles from the pin and records the author's intended output.
"$PYTHON" - "$AUTHOR_WALK" "$OUT/author-walk-relocated.py" "$FROZEN" <<'PY'
from pathlib import Path
import sys

source = Path(sys.argv[1]).read_text().splitlines()
hits = [index for index, line in enumerate(source) if line.startswith("WT = ")]
assert hits == [26]
source[hits[0]] = "WT = " + repr(sys.argv[3])
Path(sys.argv[2]).write_text("\n".join(source) + "\n")
PY
nice -n 15 "$PYTHON" "$OUT/author-walk-relocated.py" \
  > "$OUT/author-walk-relocated.out"
grep -q '368/368 rotations survive, 0 undershoot, 0 ambiguous' \
  "$OUT/author-walk-relocated.out"
tail -1 "$OUT/author-walk-relocated.out"

nice -n 15 "$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/verifier" \
  --frozen-root "$FROZEN" \
  --author-clean-output "$OUT/author-checker.out" \
  --author-clean-exit "$AUTHOR_CLEAN_EXIT" \
  --author-control-stderr "$OUT/author-checker-control.err" \
  --author-control-exit "$AUTHOR_CONTROL_EXIT" \
  --cold-walk-stderr "$OUT/author-walk-cold.err" \
  --cold-walk-exit "$COLD_WALK_EXIT" | tee "$OUT/verifier.txt"
grep -qx 'word_rung_scope_refuted=true' "$OUT/verifier.txt"
grep -qx 'walk_cold_rerun_refuted=true' "$OUT/verifier.txt"
grep -qx 'm92_certificate_preserved=false' "$OUT/verifier.txt"
grep -qx 'page_verdict=refuted-as-stated' "$OUT/verifier.txt"
grep -qx 'status=pass' "$OUT/verifier.txt"

bash "$SCRIPT_DIR/controls.sh" "$OUT/verifier-controls" \
  "$FROZEN" \
  "$OUT/author-checker.out" "$AUTHOR_CLEAN_EXIT" \
  "$OUT/author-checker-control.err" "$AUTHOR_CONTROL_EXIT" \
  "$OUT/author-walk-cold.err" "$COLD_WALK_EXIT" \
  "$OUT/verifier/audit.json" \
  | tee "$OUT/verifier-controls.txt"
grep -qx 'verifier_controls=6 detected=6' "$OUT/verifier-controls.txt"
grep -qx 'status=pass' "$OUT/verifier-controls.txt"

cd "$ROOT"
printf 'frozen_pin=%s\n' "$PIN"
printf 'lot5_verdict=refuted-as-stated\n'
printf 'status=pass\n'

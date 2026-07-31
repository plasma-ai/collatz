#!/usr/bin/env bash
set -euo pipefail

PIN=fcd08fb40b8834aa267eda51b37269f495dc6fba
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
PYTHON="${PYTHON:-python3}"
FROZEN="$NODE_DIR/tmp/frozen/$PIN"
EVIDENCE_REL=math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/relative_phase_wall

mkdir -p "$NODE_DIR/tmp"
# A fresh output root prevents a prior report.json from satisfying this run's
# count assertions if an upstream engine ever exits without rewriting it.
OUT="$(mktemp -d "$NODE_DIR/tmp/lot2-rerun.XXXXXX")"
printf 'run_output=%s\n' "$OUT"
bash "$NODE_DIR/harness/extract.sh" | tee "$OUT/extract.txt"
EVIDENCE="$FROZEN/$EVIDENCE_REL"

# The page's advertised orchestrator, run from the archive root because its
# exemplar driver deliberately resolves a second frozen evidence tree there.
cd "$FROZEN"
nice -n 15 "$PYTHON" "$EVIDENCE/main.py" | tee "$OUT/author-main.txt"
grep -qx 'engines_failed=0' "$OUT/author-main.txt"
grep -qx 'status=pass' "$OUT/author-main.txt"

# Re-run each mathematical engine separately so its printed checks and JSON
# are retained and counted rather than hidden behind the orchestrator.
nice -n 15 "$PYTHON" "$EVIDENCE/run_all.py" "$OUT/primary" \
  | tee "$OUT/author-primary.txt"
nice -n 15 "$PYTHON" "$EVIDENCE/independent_wall_check.py" "$OUT/independent" \
  | tee "$OUT/author-independent.txt"
nice -n 15 "$PYTHON" "$EVIDENCE/converge_independent.py" \
  | tee "$OUT/author-converge.txt"
nice -n 15 "$PYTHON" "$EVIDENCE/phase_wall_extension.py" \
  | tee "$OUT/author-extension.txt"
nice -n 15 "$PYTHON" "$EVIDENCE/resolve_independent.py" "$OUT/resolve" \
  | tee "$OUT/author-resolve.txt"
nice -n 15 "$PYTHON" "$EVIDENCE/rerun_exemplar_75.py" "$OUT/exemplar" \
  | tee "$OUT/author-exemplar.txt"

# Exercise all four RESOLVE mutations directly.  Their rc=1 and named [FAIL]
# output are the verdict flip; an exception or empty output is not accepted.
for control in truncated_log weak_power saturate_model bad_window; do
  set +e
  nice -n 15 "$PYTHON" "$EVIDENCE/resolve_independent.py" \
    "$OUT/resolve-control-$control" --control="$control" \
    > "$OUT/author-resolve-control-$control.txt" 2>&1
  rc=$?
  set -e
  cat "$OUT/author-resolve-control-$control.txt"
  [[ "$rc" -eq 1 ]]
  grep -q '^\[FAIL\]' "$OUT/author-resolve-control-$control.txt"
  grep -qx 'status=fail' "$OUT/author-resolve-control-$control.txt"
done

cd "$ROOT"
"$PYTHON" - "$OUT" <<'PY'
import json
import pathlib
import sys

out = pathlib.Path(sys.argv[1])
primary = json.loads((out / "primary/primary/report.json").read_text())
independent = json.loads((out / "independent/report.json").read_text())
resolve = json.loads((out / "resolve/report.json").read_text())
exemplar = json.loads((out / "exemplar/driver_report.json").read_text())
assert len(primary["checks"]) == 23 and primary["failures"] == 0
assert len(independent["checks"]) == 11 and independent["failures"] == 0
assert len(resolve["checks"]) == 19 and resolve["checks_failed"] == 0
assert len(exemplar["checks"]) == 6 and all(exemplar["checks"].values())

def ok_lines(name):
    text = (out / name).read_text().splitlines()
    assert not any(line.startswith("[FAIL]") for line in text), name
    return sum(line.startswith("[OK]") for line in text)

converge = ok_lines("author-converge.txt")
extension = ok_lines("author-extension.txt")
assert converge == 17, converge
assert extension == 19, extension
total = 23 + 11 + converge + extension + 19 + 6
assert total == 95, total
print(f"author_checks={total} failures=0")
print("author_controls=8 detected=8")
print("author_status=pass")
PY

"$PYTHON" "$SCRIPT_DIR/audit.py" "$OUT/verifier" | tee "$OUT/verifier.txt"
bash "$SCRIPT_DIR/controls.sh" | tee "$OUT/verifier-controls.txt"

printf 'frozen_pin=%s\n' "$PIN"
printf 'status=pass\n'

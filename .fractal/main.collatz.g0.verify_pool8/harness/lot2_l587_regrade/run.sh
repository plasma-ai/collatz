#!/usr/bin/env bash
set -euo pipefail

PIN=5204a79cc259b282121763f233f2bc7486dde708
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
NODE_DIR="$(cd "$HERE/../.." && pwd -P)"
WORKTREE="$(git -C "$HERE" rev-parse --show-toplevel)"
PYTHON=python3

SCRATCH="$(mktemp -d "$NODE_DIR/tmp/lot2_harness.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
git -C "$WORKTREE" archive "$PIN" \
  math/g0_cycles/L587_single_seam_shell_all_magnitudes \
  math/lemmas.md \
  .fractal/main.collatz.g0.verify_pool6/report.md |
  tar -x -C "$SCRATCH"
LOT="$SCRATCH/math/g0_cycles/L587_single_seam_shell_all_magnitudes"

echo "PIN $PIN"
"$PYTHON" -c 'import platform; print("ENV python=" + platform.python_version())'

hash_outputs() {
  (
    cd "$LOT/evidence"
    find cover/output mag2_census/output -type f -print0 |
      sort -z |
      xargs -0 shasum -a 256
  )
}

hash_outputs >"$SCRATCH/before.sha256"
echo "AUTHOR_REPRO start (CPU limit 600s)"
(
  ulimit -t 600
  cd "$LOT/evidence"
  "$PYTHON" main.py
)
echo "AUTHOR_REPRO PASS"
hash_outputs >"$SCRATCH/after.sha256"
diff -u "$SCRATCH/before.sha256" "$SCRATCH/after.sha256"
before_count="$(wc -l <"$SCRATCH/before.sha256" | tr -d ' ')"
after_count="$(wc -l <"$SCRATCH/after.sha256" | tr -d ' ')"
index_hash="$(rg 'mag2_census/output/_index.md$' "$SCRATCH/after.sha256" | awk '{print $1}')"
test "$before_count" = 14
test "$after_count" = 14
test "$index_hash" = 8b12e2806fa171f3ddcc1f77356d096ea4e3bdbd44919416eb86ec0927422d43
echo "INDEX_PRESERVATION PASS files=14 index_hash=$index_hash"

expect_flip() {
  local label="$1"
  shift
  local log="$SCRATCH/control_${label}.log"
  if "$@" >"$log" 2>&1; then
    echo "CONTROL_FLIP $label NOT_OBSERVED"
    cat "$log"
    return 1
  fi
  echo "CONTROL_FLIP $label observed"
  sed -n '1,14p' "$log"
}

"$PYTHON" "$HERE/surface_audit.py" --lot "$LOT" --check keeper
keeper_control="$SCRATCH/keeper_control"
cp -R "$LOT" "$keeper_control"
"$PYTHON" - "$keeper_control/evidence/verify/_index.md" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text()
old = "the wrap seams' current warrant"
assert old in s
p.write_text(s.replace(old, "historical corroboration for the wrap seams", 1))
PY
expect_flip keeper_page "$PYTHON" "$HERE/surface_audit.py" \
  --lot "$keeper_control" --check keeper

"$PYTHON" "$HERE/surface_audit.py" --lot "$LOT" --check j22
j22_control="$SCRATCH/j22_control"
cp -R "$LOT" "$j22_control"
"$PYTHON" - "$j22_control/_index.md" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text()
old = "was verified exactly through `j = 22`"
assert old in s
p.write_text(s.replace(old, "has no separate j=22 reproducibility claim", 1))
PY
expect_flip j22_page "$PYTHON" "$HERE/surface_audit.py" \
  --lot "$j22_control" --check j22

"$PYTHON" "$HERE/surface_audit.py" --lot "$LOT" --check docstring
doc_control="$SCRATCH/doc_control"
cp -R "$LOT" "$doc_control"
"$PYTHON" - "$doc_control/evidence/cover/main.py" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text()
old = """Self-contained, standard library only. Divisibility and certificate
checks are exact integer arithmetic; the continued fraction, alpha, and
log_3 seeds are derived from fixed-precision Decimal.ln() approximants
(exact operations on uncertified approximants, not certified
transcendental comparisons)."""
assert old in s
p.write_text(s.replace(old, "Self-contained, standard library only, exact integer arithmetic throughout.", 1))
PY
expect_flip docstring_regression "$PYTHON" "$HERE/surface_audit.py" \
  --lot "$doc_control" --check docstring

"$PYTHON" "$HERE/surface_audit.py" --lot "$LOT" --check generator
generator_control="$SCRATCH/generator_control"
cp -R "$LOT" "$generator_control"
"$PYTHON" - "$generator_control/evidence/mag2_census/main.py" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text()
old = """if out.exists():
        # regenerate data files but preserve the committed wiki index stub
        for child in out.iterdir():
            if child.name == "_index.md":
                continue
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    out.mkdir(parents=True, exist_ok=True)"""
new = """if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)"""
assert old in s
p.write_text(s.replace(old, new, 1))
PY
expect_flip generator_regression "$PYTHON" "$HERE/surface_audit.py" \
  --lot "$generator_control" --check generator

"$PYTHON" "$HERE/history_scope.py" --repo "$WORKTREE"
expect_flip history_core_change "$PYTHON" "$HERE/history_scope.py" \
  --repo "$WORKTREE" --control

(
  ulimit -t 600
  "$PYTHON" "$HERE/direct_reproduction.py" --lot "$LOT"
)
expect_flip direct_modulus "$PYTHON" "$HERE/direct_reproduction.py" \
  --lot "$LOT" --control

echo "VERDICT_SURFACE refuted-as-stated"
echo "LOT2_RESULT PASS (verdict witnesses reproduced: refuted-as-stated)"

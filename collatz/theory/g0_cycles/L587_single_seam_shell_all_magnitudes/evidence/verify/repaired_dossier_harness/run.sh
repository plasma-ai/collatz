#!/usr/bin/env bash
# evidence: entry historical 2026-07-31
set -euo pipefail

# Not rerun; the text of that date is not retained.
PIN=2026-07-31T06:43:51Z
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
WORKTREE="$(git -C "$HERE" rev-parse --show-toplevel)"
PYTHON=python3

SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/l587_harness.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
git -C "$WORKTREE" archive "$PIN" \
  math/g0_cycles/L587_single_seam_shell_all_magnitudes \
  math/lemmas.md |
  tar -x -C "$SCRATCH"
SUBJECT="$SCRATCH/math/g0_cycles/L587_single_seam_shell_all_magnitudes"

echo "PIN $PIN"
"$PYTHON" -c 'import platform; print("ENV python=" + platform.python_version())'

hash_outputs() {
  (
    cd "$SUBJECT/evidence"
    find cover/output mag2_census/output -type f -print0 |
      sort -z |
      xargs -0 shasum -a 256
  )
}

hash_outputs >"$SCRATCH/before.sha256"
echo "AUTHOR_REPRO start"
(
  cd "$SUBJECT/evidence"
  "$PYTHON" main.py
)
echo "AUTHOR_REPRO PASS"
hash_outputs >"$SCRATCH/after.sha256"
diff -u "$SCRATCH/before.sha256" "$SCRATCH/after.sha256"
before_count="$(wc -l <"$SCRATCH/before.sha256" | tr -d ' ')"
after_count="$(wc -l <"$SCRATCH/after.sha256" | tr -d ' ')"
test "$before_count" = 14
test "$after_count" = 14
git -C "$WORKTREE" show \
  "$PIN:math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/mag2_census/output/_index.md" |
  cmp - "$SUBJECT/evidence/mag2_census/output/_index.md"
echo "INDEX_PRESERVATION PASS files=14 index byte-identical to the pinned commit"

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

"$PYTHON" "$HERE/surface_audit.py" --subject "$SUBJECT" --check keeper
keeper_control="$SCRATCH/keeper_control"
cp -R "$SUBJECT" "$keeper_control"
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
  --subject "$keeper_control" --check keeper

"$PYTHON" "$HERE/surface_audit.py" --subject "$SUBJECT" --check j22
j22_control="$SCRATCH/j22_control"
cp -R "$SUBJECT" "$j22_control"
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
  --subject "$j22_control" --check j22

"$PYTHON" "$HERE/surface_audit.py" --subject "$SUBJECT" --check docstring
doc_control="$SCRATCH/doc_control"
cp -R "$SUBJECT" "$doc_control"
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
  --subject "$doc_control" --check docstring

"$PYTHON" "$HERE/surface_audit.py" --subject "$SUBJECT" --check generator
generator_control="$SCRATCH/generator_control"
cp -R "$SUBJECT" "$generator_control"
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
  --subject "$generator_control" --check generator

"$PYTHON" "$HERE/history_scope.py" --repo "$WORKTREE"
expect_flip history_core_change "$PYTHON" "$HERE/history_scope.py" \
  --repo "$WORKTREE" --control

"$PYTHON" "$HERE/direct_reproduction.py" --subject "$SUBJECT"
expect_flip direct_modulus "$PYTHON" "$HERE/direct_reproduction.py" \
  --subject "$SUBJECT" --control

echo "VERDICT_SURFACE refuted-as-stated"
echo "RESULT PASS (verdict witnesses reproduced: refuted-as-stated)"

#!/usr/bin/env bash
# evidence: entry historical 2026-07-31
set -euo pipefail

# Not rerun; the text of that date is not retained.
PIN=2026-07-31T06:43:51Z
BASE=2026-07-30T21:38:29Z
SUBJECT_REL=math/g0_cycles/L588_corner_window_word_faithfulness
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
WORKTREE="$(git -C "$HERE" rev-parse --show-toplevel)"
PYTHON="${PYTHON:-$(command -v python3)}"
test -x "$PYTHON"

SCRATCH="$(mktemp -d)"
trap 'rm -rf "$SCRATCH"' EXIT
mkdir -p "$SCRATCH/frozen" "$SCRATCH/base"
git -C "$WORKTREE" archive "$PIN" "$SUBJECT_REL" |
  tar -x -C "$SCRATCH/frozen"
git -C "$WORKTREE" archive "$BASE" "$SUBJECT_REL" |
  tar -x -C "$SCRATCH/base"
SUBJECT="$SCRATCH/frozen/$SUBJECT_REL"
BASE_SUBJECT="$SCRATCH/base/$SUBJECT_REL"
LICENSE="$HERE/assets/repair_requirements.md"

echo "PIN $PIN"
echo "BASE $BASE"
"$PYTHON" -c 'import platform; print("ENV python=" + platform.python_version())'
echo "FROZEN_FILES=$(find "$SUBJECT" -type f | wc -l | tr -d ' ')"

before="$(shasum -a 256 "$SUBJECT/evidence/output/summary.txt" | awk '{print $1}')"
echo "AUTHOR_REPRO start (CPU limit 180s)"
(
  cd "$SCRATCH/frozen"
  ulimit -t 180
  "$PYTHON" "$SUBJECT_REL/evidence/main.py"
)
after="$(shasum -a 256 "$SUBJECT/evidence/output/summary.txt" | awk '{print $1}')"
test "$before" = "$after"
echo "AUTHOR_REPRO PASS summary_sha256=$after"

echo "ADOPTED_KEEPER_CENSUS start (four ordinary + four controlled)"
(
  cd "$SCRATCH/frozen"
  ulimit -t 180
  PYTHON="$PYTHON" bash "$SUBJECT_REL/evidence/verify/run_all.sh"
)
echo "ADOPTED_KEEPER_CENSUS PASS ordinary=4 controlled=4"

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
  sed -n '1,16p' "$log"
}

"$PYTHON" "$HERE/surface_audit.py" \
  --subject "$SUBJECT" --license "$LICENSE" --check control-count
expect_flip count_regression "$PYTHON" "$HERE/surface_audit.py" \
  --subject "$SUBJECT" --license "$LICENSE" --check control-count --mutant count-three

"$PYTHON" "$HERE/surface_audit.py" \
  --subject "$SUBJECT" --license "$LICENSE" --check stale-readme
PAGE_MUTANT="$SCRATCH/page_mutant"
cp -R "$SUBJECT" "$PAGE_MUTANT"
"$PYTHON" - "$PAGE_MUTANT/evidence/verify/README.md" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text(encoding="utf-8")
old_counterexample = "exact consequence-surface counterexample at `x = 1`"
old_attack = (
    "Its `x = 1` witness attacks the card's consequence\n"
    "  sentence, which the candidate's threshold-success loop excludes."
)
assert text.count(old_counterexample) == 1
assert text.count(old_attack) == 1
text = text.replace(
    old_counterexample,
    "historical x = 1 boundary regression",
).replace(
    old_attack,
    "Its `x = 1` witness documents why the current qualifier is needed.",
)
path.write_text(text, encoding="utf-8")
PY
expect_flip readme_page_copy_repair "$PYTHON" "$HERE/surface_audit.py" \
  --subject "$PAGE_MUTANT" --license "$LICENSE" --check stale-readme

"$PYTHON" "$HERE/surface_audit.py" \
  --subject "$SUBJECT" --license "$LICENSE" --check current-leg
expect_flip current_leg_added "$PYTHON" "$HERE/surface_audit.py" \
  --subject "$SUBJECT" --license "$LICENSE" --check current-leg --mutant add-current-leg

"$PYTHON" "$HERE/surface_audit.py" \
  --subject "$SUBJECT" --license "$LICENSE" --check caps-sentence
expect_flip caps_narrowed "$PYTHON" "$HERE/surface_audit.py" \
  --subject "$SUBJECT" --license "$LICENSE" --check caps-sentence --mutant clarify-caps

"$PYTHON" "$HERE/history_scope.py" \
  --base-subject "$BASE_SUBJECT" --frozen-subject "$SUBJECT"
expect_flip history_core_change "$PYTHON" "$HERE/history_scope.py" \
  --base-subject "$BASE_SUBJECT" --frozen-subject "$SUBJECT" --control

(
  ulimit -t 180
  "$PYTHON" "$HERE/word_first_reproduction.py"
)
expect_flip word_modulus "$PYTHON" "$HERE/word_first_reproduction.py" --control

echo "VERDICT_SURFACE refuted-as-stated"
echo "REGRADE_RESULT PASS (verdict witnesses reproduced: refuted-as-stated)"

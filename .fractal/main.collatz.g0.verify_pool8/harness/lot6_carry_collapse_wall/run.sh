#!/usr/bin/env bash
set -euo pipefail

PIN=5204a79cc259b282121763f233f2bc7486dde708
REL=math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
NODE_DIR="$(cd "$HERE/../.." && pwd -P)"
WORKTREE="$(git -C "$HERE" rev-parse --show-toplevel)"
if [[ -z "${PYTHON:-}" ]]; then
  VENV="$NODE_DIR/tmp/venv_lot6"
  if [[ ! -x "$VENV/bin/python" ]]; then
    python3 -m venv "$VENV"
  fi
  PYTHON="$VENV/bin/python"
fi
test -x "$PYTHON"

SCRATCH="$(mktemp -d "$NODE_DIR/tmp/lot6_harness.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
mkdir -p "$SCRATCH/frozen" "$SCRATCH/mutants"
git -C "$WORKTREE" archive "$PIN" \
  "$REL/carry_collapse.md" \
  "$REL/evidence/carry_collapse" \
  "$REL/leads/full_modulus_exponential_congruence/_index.md" \
  math/lemmas.md | tar -x -C "$SCRATCH/frozen"
git -C "$WORKTREE" show main.collatz.g0:math/lemmas.md >"$SCRATCH/live_lemmas.md"

PAGE="$SCRATCH/frozen/$REL/carry_collapse.md"
EVID="$SCRATCH/frozen/$REL/evidence/carry_collapse"
echo "PIN $PIN"
"$PYTHON" -c 'import platform; print("ENV python=" + platform.python_version())'
find "$SCRATCH/frozen" -type f -print | LC_ALL=C sort | sed 's#^.*/frozen/##'

echo "AUTHOR_MAIN start (CPU limit 300s)"
(
  ulimit -t 300
  "$PYTHON" "$EVID/main.py"
)
echo "AUTHOR_ADDENDUM start (CPU limit 300s)"
(
  ulimit -t 300
  "$PYTHON" "$EVID/resolution_addendum.py"
)

for mode in shift-endpoint swap-endpoints twin-sign alter-period; do
  log="$SCRATCH/main_control_${mode}.log"
  (ulimit -t 300; "$PYTHON" "$EVID/main.py" --control "$mode") >"$log" 2>&1
  grep -F "status=control-detected" "$log" >/dev/null
  echo "AUTHOR_CONTROL main.py $mode detected"
done
for mode in drop-k-in-decoder fake-collision h-slack c-star-plus unit-wrong; do
  log="$SCRATCH/addendum_control_${mode}.log"
  (ulimit -t 300; "$PYTHON" "$EVID/resolution_addendum.py" --control "$mode") >"$log" 2>&1
  grep -F "status=control-detected" "$log" >/dev/null
  echo "AUTHOR_CONTROL resolution_addendum.py $mode detected"
done

"$PYTHON" "$HERE/algebra_audit.py" --page "$PAGE"
"$PYTHON" "$HERE/numeric_audit.py" \
  --page "$PAGE" --addendum "$EVID/resolution_addendum.py"
"$PYTHON" "$HERE/profile_audit.py" \
  --page "$PAGE" --profile "$EVID/profile.json" --profile-b "$EVID/profile_B.json"
"$PYTHON" "$HERE/coverage_audit.py" --page "$PAGE" --source "$EVID/main.py"
"$PYTHON" "$HERE/surface_audit.py" \
  --page "$PAGE" --evidence-index "$EVID/_index.md" \
  --main-source "$EVID/main.py" --addendum "$EVID/resolution_addendum.py"
"$PYTHON" "$HERE/dependency_audit.py" \
  --frozen-ledger "$SCRATCH/frozen/math/lemmas.md" \
  --live-ledger "$SCRATCH/live_lemmas.md"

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
  sed -n '1,20p' "$log"
}

cp "$PAGE" "$SCRATCH/mutants/page_entropy.md"
"$PYTHON" - "$SCRATCH/mutants/page_entropy.md" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]); t=p.read_text(); assert t.count("H(1261/2000)<0.950288") == 1
p.write_text(t.replace("H(1261/2000)<0.950288", "H(1261/2000)<0.94"))
PY
expect_flip entropy_threshold \
  "$PYTHON" "$HERE/numeric_audit.py" --page "$SCRATCH/mutants/page_entropy.md" \
  --addendum "$EVID/resolution_addendum.py"

cp "$PAGE" "$SCRATCH/mutants/page_bracket.md"
"$PYTHON" - "$SCRATCH/mutants/page_bracket.md" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]); t=p.read_text(); old=r"- \(\Delta>2^{A-74}\)"
assert t.count(old) == 1
p.write_text(t.replace(old, r"- \(\Delta>2^{A-73}\)"))
PY
expect_flip bracket_74_to_73 \
  "$PYTHON" "$HERE/numeric_audit.py" --page "$SCRATCH/mutants/page_bracket.md" \
  --addendum "$EVID/resolution_addendum.py"

cp "$EVID/main.py" "$SCRATCH/mutants/main_gate.py"
"$PYTHON" - "$SCRATCH/mutants/main_gate.py" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]); t=p.read_text(); old="    if max_s <= 1:\n"
assert t.count(old) == 1
p.write_text(t.replace(old, "    if max_s >= 1:\n"))
PY
expect_flip kill_gate_inverted "$PYTHON" "$SCRATCH/mutants/main_gate.py"

cp "$PAGE" "$SCRATCH/mutants/page_profile.md"
"$PYTHON" - "$SCRATCH/mutants/page_profile.md" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]); t=p.read_text(); old="245875282659861121781"
assert t.count(old) == 1
p.write_text(t.replace(old, "245875282659861121780"))
PY
expect_flip profile_numerator \
  "$PYTHON" "$HERE/profile_audit.py" --page "$SCRATCH/mutants/page_profile.md" \
  --profile "$EVID/profile.json" --profile-b "$EVID/profile_B.json"

cp "$PAGE" "$SCRATCH/mutants/page_one_sided.md"
"$PYTHON" - "$SCRATCH/mutants/page_one_sided.md" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]); t=p.read_text(); old="The test is sound in the PRE-KILLED direction only."
assert t.count(old) == 1
p.write_text(t.replace(old, "The test is sound in the SURVIVES direction only."))
PY
expect_flip one_sided_prose \
  "$PYTHON" "$HERE/algebra_audit.py" --page "$SCRATCH/mutants/page_one_sided.md"

cp "$EVID/main.py" "$SCRATCH/mutants/main_uncapped.py"
"$PYTHON" - "$SCRATCH/mutants/main_uncapped.py" <<'PY'
from pathlib import Path
import sys
p=Path(sys.argv[1]); t=p.read_text(); old="][:900]"
assert t.count(old) == 1
p.write_text(t.replace(old, "]"))
PY
expect_flip pair_cap_repair \
  "$PYTHON" "$HERE/coverage_audit.py" --page "$PAGE" \
  --source "$SCRATCH/mutants/main_uncapped.py"

echo "VERDICT_SURFACE refuted-as-stated"
echo "LOT6_RESULT PASS (verdict witness reproduced: refuted-as-stated)"

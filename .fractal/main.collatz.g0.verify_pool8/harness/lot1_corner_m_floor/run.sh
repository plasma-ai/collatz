#!/usr/bin/env bash
set -euo pipefail

PIN=5204a79cc259b282121763f233f2bc7486dde708
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
NODE_DIR="$(cd "$HERE/../.." && pwd -P)"
WORKTREE="$(git -C "$HERE" rev-parse --show-toplevel)"
VENV="$NODE_DIR/tmp/venv"

if [[ ! -x "$VENV/bin/python" ]]; then
  python3 -m venv "$VENV"
  "$VENV/bin/python" -m pip install --disable-pip-version-check \
    -r "$NODE_DIR/harness/requirements.txt"
fi
"$VENV/bin/python" - <<'PY'
import mpmath
assert mpmath.__version__ == "1.3.0", mpmath.__version__
print("ENV mpmath=1.3.0")
PY

SCRATCH="$(mktemp -d "$NODE_DIR/tmp/lot1_harness.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
git -C "$WORKTREE" archive "$PIN" \
  math/g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor \
  math/g0_cycles/L119_hercher_ladder_stall/_index.md \
  math/lemmas.md | tar -x -C "$SCRATCH"
MATH_ROOT="$SCRATCH/math"
LOT="$MATH_ROOT/g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor"

echo "PIN $PIN"
echo "AUTHOR_REPRO start"
(cd "$LOT" && "$VENV/bin/python" evidence/main.py)
echo "AUTHOR_REPRO PASS"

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
  sed -n '1,4p' "$log"
}

# Author-driver planted mutation: a wrong t0 literal must flip RESULT PASS.
cp "$LOT/evidence/main.py" "$SCRATCH/author_mutated.py"
"$VENV/bin/python" - "$SCRATCH/author_mutated.py" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text()
old = "T0_LIT = 11235001691093021257301"
new = "T0_LIT = 11235001691093021257302"
assert old in s
p.write_text(s.replace(old, new, 1))
PY
expect_flip author_t0 "$VENV/bin/python" "$SCRATCH/author_mutated.py"

"$VENV/bin/python" "$HERE/certified_floor.py" --root "$MATH_ROOT"
expect_flip floor "$VENV/bin/python" "$HERE/certified_floor.py" \
  --root "$MATH_ROOT" --control

"$VENV/bin/python" "$HERE/allocation_reproduction.py" --root "$MATH_ROOT"
expect_flip allocation "$VENV/bin/python" "$HERE/allocation_reproduction.py" \
  --root "$MATH_ROOT" --control

"$VENV/bin/python" "$HERE/slack_attack.py" --root "$MATH_ROOT"
expect_flip slack "$VENV/bin/python" "$HERE/slack_attack.py" \
  --root "$MATH_ROOT" --control

"$VENV/bin/python" "$HERE/ingredient_scan.py" --root "$MATH_ROOT"
expect_flip ingredients "$VENV/bin/python" "$HERE/ingredient_scan.py" \
  --root "$MATH_ROOT" --control

echo "LOT1_RESULT PASS (verdict witness reproduced: refuted-as-stated)"

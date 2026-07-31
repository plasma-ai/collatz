#!/usr/bin/env bash
set -euo pipefail

PIN=5204a79cc259b282121763f233f2bc7486dde708
FM_REL=math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence
M2_REL=math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/full_modulus_m2
ADJ_REL=math/g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/adjacent_cluster_transport
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
NODE_DIR="$(cd "$HERE/../.." && pwd -P)"
WORKTREE="$(git -C "$HERE" rev-parse --show-toplevel)"
PYTHON="${PYTHON:-$NODE_DIR/tmp/venv/bin/python}"
test -x "$PYTHON"

SCRATCH="$(mktemp -d "$NODE_DIR/tmp/lot4_harness.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
mkdir -p "$SCRATCH/frozen" "$SCRATCH/m2_output"
git -C "$WORKTREE" archive "$PIN" "$FM_REL" "$M2_REL" "$ADJ_REL" |
  tar -x -C "$SCRATCH/frozen"
FM="$SCRATCH/frozen/$FM_REL/_index.md"
M2="$SCRATCH/frozen/$M2_REL"
ADJ="$SCRATCH/frozen/$ADJ_REL"

echo "PIN $PIN"
"$PYTHON" -c 'import platform; print("ENV python=" + platform.python_version())'
echo "FROZEN_FILES=$(find "$SCRATCH/frozen" -type f | wc -l | tr -d ' ')"

echo "AUTHOR_M2 start (CPU limit 300s)"
(
  ulimit -t 300
  "$PYTHON" "$M2/run_all.py" "$SCRATCH/m2_output"
)
grep -F '"result": "PASS"' "$SCRATCH/m2_output/aggregate_result.json" >/dev/null
echo "AUTHOR_M2 PASS"

echo "AUTHOR_ADJACENT start (CPU limit 300s)"
(
  ulimit -t 300
  "$PYTHON" "$ADJ/evidence/new_adjacent_cluster.py"
)
echo "AUTHOR_ADJACENT PASS"

echo "AUTHOR_ENVELOPE start (CPU limit 60s)"
(
  ulimit -t 60
  "$PYTHON" "$ADJ/evidence/new_cluster_envelope.py"
)
echo "AUTHOR_ENVELOPE PASS"

"$PYTHON" "$HERE/m2_audit.py" --page "$FM"
"$PYTHON" "$HERE/adjacent_audit.py" \
  --page "$ADJ/_index.md" --source "$ADJ/evidence/new_adjacent_cluster.py"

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
  sed -n '1,24p' "$log"
}

MUT="$SCRATCH/mutants"
mkdir -p "$MUT"

cp "$FM" "$MUT/m2_bound.md"
"$PYTHON" - "$MUT/m2_bound.md" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
t = p.read_text()
assert t.count(r"a=v_2(x+1)\le72") == 1
p.write_text(t.replace(r"a=v_2(x+1)\le72", r"a=v_2(x+1)\le73"))
PY
expect_flip m2_bound_72_to_73 "$PYTHON" "$HERE/m2_audit.py" --page "$MUT/m2_bound.md"

cp "$FM" "$MUT/m2_direction.md"
"$PYTHON" - "$MUT/m2_direction.md" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
t = p.read_text()
assert t.count(r"0<R<2^{L+147}") == 1
p.write_text(t.replace(r"0<R<2^{L+147}", r"0<R>2^{L+147}"))
PY
expect_flip m2_bound_direction "$PYTHON" "$HERE/m2_audit.py" --page "$MUT/m2_direction.md"

cp "$ADJ/_index.md" "$MUT/adjacent_witness.md"
"$PYTHON" - "$MUT/adjacent_witness.md" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
t = p.read_text()
assert t.count("budget 401 < 5·665/4") == 1
p.write_text(t.replace("budget 401 < 5·665/4", "budget 402 < 5·665/4"))
PY
expect_flip adjacent_witness_numerator "$PYTHON" "$HERE/adjacent_audit.py" \
  --page "$MUT/adjacent_witness.md" --source "$ADJ/evidence/new_adjacent_cluster.py"

cp "$ADJ/evidence/new_cluster_envelope.py" "$MUT/envelope_claim.py"
"$PYTHON" - "$MUT/envelope_claim.py" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
t = p.read_text()
assert t.count("CMAX = 47") == 1
p.write_text(t.replace("CMAX = 47", "CMAX = 1000000"))
PY
expect_flip envelope_claim_violation "$PYTHON" "$MUT/envelope_claim.py"

cp "$ADJ/evidence/new_cluster_envelope.py" "$MUT/envelope_guard.py"
"$PYTHON" - "$MUT/envelope_guard.py" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
t = p.read_text()
assert t.count("if not allok:") == 1
p.write_text(t.replace("if not allok:", "if allok:"))
PY
expect_flip envelope_guard_inverted "$PYTHON" "$MUT/envelope_guard.py"

cp "$ADJ/_index.md" "$MUT/scope_repaired.md"
"$PYTHON" - "$MUT/scope_repaired.md" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
t = p.read_text()
assert "then applies **verbatim**" in t
p.write_text(t.replace(
    "then applies **verbatim**",
    "is invoked below only for the expressly stated k = 2 case",
))
PY
expect_flip scope_surface_repair "$PYTHON" "$HERE/adjacent_audit.py" \
  --page "$MUT/scope_repaired.md" --source "$ADJ/evidence/new_adjacent_cluster.py"

echo "VERDICT_SURFACE refuted-as-stated"
echo "LOT4_RESULT PASS (core calculations survived; exact page witnesses reproduced)"

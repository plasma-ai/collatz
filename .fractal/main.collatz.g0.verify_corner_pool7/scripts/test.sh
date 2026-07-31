#!/usr/bin/env bash
set -euo pipefail
# Verify-steward gate battery (read-only on math/: the no-merge blind holds).
TOOLS=/Users/aturner/.pyenv/versions/plasma/bin/tools
WIKI=/Users/aturner/.pyenv/versions/plasma/bin/wiki
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/.." && pwd)"
cd "$(git rev-parse --show-toplevel)"

# Frozen corpus gates.
$WIKI update --path math --check
$WIKI lint --path math
$TOOLS reflint
$TOOLS ledger --check

# Preserved verifier artifacts.
bash "$NODE_DIR/harness/extract.sh"
bash "$NODE_DIR/harness/lot1_l619/run.sh"
bash "$NODE_DIR/harness/lot1_l619/run.sh" --controls
$WIKI lint --path="$NODE_DIR/memory"

PY="$NODE_DIR/tmp/venv/bin/python"
"$PY" -m py_compile "$NODE_DIR/harness/lot1_l619/audit.py"
"$PY" - "$NODE_DIR/harness/lot1_l619/audit.py" <<'PY'
import ast
from pathlib import Path
import sys

path = Path(sys.argv[1])
tree = ast.parse(path.read_text(), filename=str(path))
float_literals = [
    node for node in ast.walk(tree)
    if isinstance(node, ast.Constant) and isinstance(node.value, float)
]
if float_literals:
    raise SystemExit(f"float literal(s) in exact checking path: {float_literals}")
print("exact-arithmetic AST gate: no float literals")
PY

REPORT="$NODE_DIR/report/report.md"
grep -Fqx "## Independence" "$REPORT"
grep -Fqx "## Lot 1 — L619 corner-prefix budget exclusion (second cycle)" "$REPORT"
grep -Fqx "**refuted-as-stated.**" "$REPORT"
grep -Fqx "## Debts (staged-but-unrun checks, named exactly)" "$REPORT"
if grep -Fq "PENDING-FINAL-READ" "$REPORT"; then
  echo "report still carries unresolved live-ledger placeholder" >&2
  exit 1
fi

echo "steward gate battery: all green"

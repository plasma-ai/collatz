#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd -- "$SCRIPT_DIR/../.." && pwd)"
FROZEN="$NODE_DIR/tmp/frozen"
LOT_REL="math/g0_cycles/L619_corner_prefix_budget_exclusion"
PY="$NODE_DIR/tmp/venv/bin/python"
TAIL_MAX=10
CLOSURE_MAX=12
SAMPLES=4096
WORD_GATE_MAX=14

if [[ ! -x "$PY" ]]; then
  python3 -m venv "$NODE_DIR/tmp/venv"
fi

if [[ "${1:-}" == "--controls" ]]; then
  if [[ ! -f "$FROZEN/.frozen-pin" ]]; then
    bash "$NODE_DIR/harness/extract.sh"
  fi
  CONTROL_DIR="$NODE_DIR/tmp/lot1_author_control"
  rm -rf -- "$CONTROL_DIR"
  mkdir -p "$CONTROL_DIR"
  cp "$FROZEN/$LOT_REL/evidence/main.py" "$CONTROL_DIR/main.py"
  "$PY" - "$CONTROL_DIR/main.py" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()
old = "K = 205632218873398596256"
new = "K = 205632218873398596257"
if text.count(old) != 1:
    raise SystemExit("control setup failed: K carrier not unique")
path.write_text(text.replace(old, new))
PY
  set +e
  "$PY" "$CONTROL_DIR/main.py" >"$CONTROL_DIR/output.txt" 2>&1
  author_control_rc=$?
  set -e
  cat "$CONTROL_DIR/output.txt"
  if [[ "$author_control_rc" -eq 0 ]]; then
    echo "CONTROL MISSED  author evidence accepted K+1 mutation"
    exit 1
  fi
  echo "CONTROL FIRED  author evidence rejects K+1 mutation (exit=$author_control_rc)"

  MOD4_CONTROL_DIR="$NODE_DIR/tmp/lot1_mod4_control"
  rm -rf -- "$MOD4_CONTROL_DIR"
  mkdir -p "$MOD4_CONTROL_DIR"
  cp "$FROZEN/$LOT_REL/evidence/main.py" "$MOD4_CONTROL_DIR/main.py"
  "$PY" - "$MOD4_CONTROL_DIR/main.py" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()
old = "(3 * x + 1) % 4 == 0"
new = "(3 * x + 1) % 4 == 2"
if text.count(old) != 1:
    raise SystemExit("control setup failed: mod-4 conjunct carrier not unique")
path.write_text(text.replace(old, new))
PY
  set +e
  "$PY" "$MOD4_CONTROL_DIR/main.py" >"$MOD4_CONTROL_DIR/output.txt" 2>&1
  mod4_control_rc=$?
  set -e
  cat "$MOD4_CONTROL_DIR/output.txt"
  if [[ "$mod4_control_rc" -eq 0 ]]; then
    echo "CONTROL MISSED  author evidence accepted mod-4 residue mutation"
    exit 1
  fi
  echo "CONTROL FIRED  author evidence rejects mod-4 residue mutation (exit=$mod4_control_rc)"

  "$PY" "$SCRIPT_DIR/audit.py" \
    --root "$FROZEN" \
    --tail-max "$TAIL_MAX" \
    --closure-max "$CLOSURE_MAX" \
    --samples "$SAMPLES" \
    --word-gate-max "$WORD_GATE_MAX" \
    --controls
  echo "CONTROL SUMMARY  8/8 checking-leg controls fired"
  exit 0
fi

if (($#)); then
  echo "usage: $0 [--controls]" >&2
  exit 2
fi

# Re-extract before every adjudicating run so the author comparison begins from
# committed bytes, not from the output written by an earlier invocation.
bash "$NODE_DIR/harness/extract.sh"
EXPECTED="$NODE_DIR/tmp/lot1_author_expected.json"
cp "$FROZEN/$LOT_REL/evidence/output/result.json" "$EXPECTED"

set +e
"$PY" "$FROZEN/$LOT_REL/evidence/main.py" \
  >"$NODE_DIR/tmp/lot1_author_evidence.out" 2>&1
author_rc=$?
set -e
cat "$NODE_DIR/tmp/lot1_author_evidence.out"
if [[ "$author_rc" -ne 0 ]]; then
  echo "FAIL  author_evidence  exit=$author_rc"
  exit 1
fi
if ! grep -Fxq "16/16 checks passed" "$NODE_DIR/tmp/lot1_author_evidence.out"; then
  echo "FAIL  author_evidence  missing printed 16/16 summary"
  exit 1
fi
if ! cmp -s "$EXPECTED" "$FROZEN/$LOT_REL/evidence/output/result.json"; then
  echo "FAIL  author_evidence  regenerated result differs from frozen snapshot"
  diff -u "$EXPECTED" "$FROZEN/$LOT_REL/evidence/output/result.json" || true
  exit 1
fi
echo "PASS  author_evidence  printed 16/16, exit=0, result.json byte-identical"

"$PY" "$SCRIPT_DIR/audit.py" \
  --root "$FROZEN" \
  --tail-max "$TAIL_MAX" \
  --closure-max "$CLOSURE_MAX" \
  --samples "$SAMPLES" \
  --word-gate-max "$WORD_GATE_MAX"

echo "SUMMARY  6/6 lot-1 checking legs passed"

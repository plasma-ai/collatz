#!/usr/bin/env bash
set -euo pipefail

PIN=5204a79cc259b282121763f233f2bc7486dde708
REL=math/g0_cycles/L618_depth_m_collapse_identity
LICENSE_REL=.fractal/main.collatz.g0.verify_de_pool5/report/report.md
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
NODE_DIR="$(cd "$HERE/../.." && pwd -P)"
WORKTREE="$(git -C "$HERE" rev-parse --show-toplevel)"
if [[ -z "${PYTHON:-}" ]]; then
  VENV="$NODE_DIR/tmp/venv"
  if [[ ! -x "$VENV/bin/python" ]]; then
    python3 -m venv "$VENV"
  fi
  if ! "$VENV/bin/python" -c 'import gmpy2; assert gmpy2.version()=="2.3.1"' \
      >/dev/null 2>&1; then
    "$VENV/bin/python" -m pip install --disable-pip-version-check \
      -r "$NODE_DIR/harness/requirements.txt"
  fi
  PYTHON="$VENV/bin/python"
fi
test -x "$PYTHON"
"$PYTHON" -c 'import gmpy2; assert gmpy2.version()=="2.3.1"; print("ENV gmpy2="+gmpy2.version())'

SCRATCH="$(mktemp -d "$NODE_DIR/tmp/lot5_harness.XXXXXX")"
trap 'rm -rf "$SCRATCH"' EXIT
mkdir -p "$SCRATCH/frozen" "$SCRATCH/author_out" "$SCRATCH/mutants"
git -C "$WORKTREE" archive "$PIN" "$REL" "$LICENSE_REL" math/lemmas.md |
  tar -x -C "$SCRATCH/frozen"
git -C "$WORKTREE" show main.collatz.g0:math/lemmas.md >"$SCRATCH/live_lemmas.md"

PAGE="$SCRATCH/frozen/$REL/size_law_addendum.md"
RECEIPT="$SCRATCH/frozen/$REL/evidence/size_law_135"
LICENSE="$SCRATCH/frozen/$LICENSE_REL"
echo "PIN $PIN"
echo "FROZEN_FILES=$(find "$SCRATCH/frozen" -type f | wc -l | tr -d ' ')"

echo "AUTHOR_PROBE start (CPU limit 120s, in-program alarm 90s)"
(
  ulimit -t 120
  "$PYTHON" "$RECEIPT/probe.py" --timeout-seconds 90 --out "$SCRATCH/author_out"
)
"$PYTHON" "$HERE/author_reproduction.py" \
  --committed "$RECEIPT" --generated "$SCRATCH/author_out"
"$PYTHON" "$HERE/manifest_audit.py" --receipt-dir "$RECEIPT"
"$PYTHON" "$HERE/page_audit.py" --page "$PAGE" --license "$LICENSE"
"$PYTHON" "$HERE/dependency_audit.py" \
  --page "$PAGE" \
  --frozen-ledger "$SCRATCH/frozen/math/lemmas.md" \
  --live-ledger "$SCRATCH/live_lemmas.md"

echo "DISJOINT_RECOMPUTE start (CPU limit 180s)"
(
  ulimit -t 180
  "$PYTHON" "$HERE/disjoint_recompute.py" --pairs "$RECEIPT/pairs.tsv"
)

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
  sed -n '1,26p' "$log"
  if [[ $(wc -l <"$log") -gt 26 ]]; then
    echo "... control tail ..."
    tail -n 12 "$log"
  fi
}

# Docket-mandated gate: a planted exception must set status=exceptions and exit 1.
cp "$RECEIPT/probe.py" "$SCRATCH/mutants/probe_exception.py"
"$PYTHON" - "$SCRATCH/mutants/probe_exception.py" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
t = p.read_text()
old = "    exceptions_empty = not (split_ex or sandwich_ex or valuation_ex)\n"
new = "    sandwich_ex.append([999, 999, False, False])  # planted verifier exception\n" + old
assert t.count(old) == 1
p.write_text(t.replace(old, new))
PY
mkdir -p "$SCRATCH/control_exception_out"
expect_flip planted_exception_exit_1 \
  "$PYTHON" "$SCRATCH/mutants/probe_exception.py" \
  --timeout-seconds 90 --out "$SCRATCH/control_exception_out"

cp -R "$RECEIPT" "$SCRATCH/mutants/receipt_bad_hash"
"$PYTHON" - "$SCRATCH/mutants/receipt_bad_hash/SHA256SUMS.txt" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1]); t = p.read_text(); p.write_text(("0" if t[0] != "0" else "1") + t[1:])
PY
expect_flip manifest_wrong_hash \
  "$PYTHON" "$HERE/manifest_audit.py" \
  --receipt-dir "$SCRATCH/mutants/receipt_bad_hash"

cp "$PAGE" "$SCRATCH/mutants/page_bad_base.md"
"$PYTHON" - "$SCRATCH/mutants/page_bad_base.md" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1]); t = p.read_text()
assert t.count("812529386124876 <") == 1
p.write_text(t.replace("812529386124876 <", "812529386124877 <"))
PY
expect_flip page_displayed_constant \
  "$PYTHON" "$HERE/page_audit.py" \
  --page "$SCRATCH/mutants/page_bad_base.md" --license "$LICENSE"

expect_flip sandwich_bound_direction \
  "$PYTHON" "$HERE/disjoint_recompute.py" --control reverse-lower

cp -R "$SCRATCH/author_out" "$SCRATCH/mutants/author_bad_result"
"$PYTHON" - "$SCRATCH/mutants/author_bad_result/result.json" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1]); t = p.read_text()
assert t.count('"pair_count": 135') == 1
p.write_text(t.replace('"pair_count": 135', '"pair_count": 134'))
PY
expect_flip tampered_result_json \
  "$PYTHON" "$HERE/author_reproduction.py" \
  --committed "$RECEIPT" --generated "$SCRATCH/mutants/author_bad_result"

cp "$PAGE" "$SCRATCH/mutants/page_bad_matching.md"
"$PYTHON" - "$SCRATCH/mutants/page_bad_matching.md" <<'PY'
from pathlib import Path
import sys
p = Path(sys.argv[1]); t = p.read_text()
assert t.count("`A_3 A_2 = 153`") == 1
p.write_text(t.replace("`A_3 A_2 = 153`", "`A_3 A_2 = 152`"))
PY
expect_flip matching_term_numerator \
  "$PYTHON" "$HERE/page_audit.py" \
  --page "$SCRATCH/mutants/page_bad_matching.md" --license "$LICENSE"

echo "VERDICT_SURFACE refuted-as-stated"
echo "LOT5_RESULT PASS (verdict witness reproduced: refuted-as-stated)"

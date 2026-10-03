#!/bin/bash
# Leg H — the author's reproducibility notes, rerun verbatim from
# preserved committed bytes (reproducibility notes are claims: the
# stated line is rerun exactly and the stated outcomes are asserted).
#
# Asserts: the committed evidence/main.py at the pin, run full and
# --quick, exits 0 with "ALL CHECKS PASS (17 checks)" resp.
# "(16 checks)" (counts from the committed evidence/_index.md), full
# run under the docstring's "< 60 s". Wall times are printed for the
# report (the evidence page's 0.8 s / 0.3 s are measurements on the
# author's machine, not asserted here).
#
# What would make this leg fail: any of the 17 committed checks going
# red on rerun, a check-count mismatch against the evidence page, exit
# code drift, or a full run breaching its own < 60 s claim.
#
# This leg intentionally RUNS AUTHOR CODE — it is the reproducibility
# check, not the independent reproduction (that is leg E).
#
# Rerun: bash leg_h_author_rerun.sh
set -uo pipefail

SOURCE_DATE=2026-07-27
CLAIM=math/wall/wallb/d2_d3/L199_depth_budget_law
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SNAPSHOT="$HERE/../assets/frozen_author_rerun"
REPO="$(git -C "$HERE" rev-parse --show-toplevel)"  # adopted-copy adaptation: original computed ../../.. from the verifier seed

WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

# The original leg uses the repository tools package; that import is unchanged.
# The flat package resolves from the live repository root on PYTHONPATH.
python3 -c '
import json, pathlib, sys
snapshot = pathlib.Path(sys.argv[1])
manifest = json.loads((snapshot / "manifest.json").read_text())
if manifest["source_date"] != sys.argv[2]:
    raise SystemExit("frozen author inputs do not match their manifest/source date")
' "$SNAPSHOT" "$SOURCE_DATE" || { echo "frozen input snapshot missing or source-date mismatch"; exit 1; }
tar -xzf "$SNAPSHOT/author_rerun.tar.gz" -C "$WORK" || exit 1

fail=0
cd "$WORK/$CLAIM/evidence"

t0=$SECONDS
out_full="$(PYTHONPATH="$REPO" python3 main.py 2>&1)"
rc_full=$?
t_full=$((SECONDS - t0))

t0=$SECONDS
out_quick="$(PYTHONPATH="$REPO" python3 main.py --quick 2>&1)"
rc_quick=$?
t_quick=$((SECONDS - t0))

check() {
  local name="$1" ok="$2"
  if [[ "$ok" == "0" ]]; then echo "  [ok] $name"
  else echo "  [FAIL] $name"; fail=1; fi
}

check "full run exits 0" "$rc_full"
grep -q 'ALL CHECKS PASS (17 checks)' <<<"$out_full"
check "full run: ALL CHECKS PASS (17 checks)" "$?"
[[ $t_full -lt 60 ]]
check "full run < 60 s (measured ~${t_full}s; author page: 0.8 s)" "$?"
check "--quick run exits 0" "$rc_quick"
grep -q 'ALL CHECKS PASS (16 checks)' <<<"$out_quick"
check "--quick run: ALL CHECKS PASS (16 checks)" "$?"

if [[ $fail -ne 0 ]]; then
  echo "--- full output ---"; echo "$out_full"
  echo "--- quick output ---"; echo "$out_quick"
fi
echo "LEG H: $([[ $fail -eq 0 ]] && echo PASS || echo FAIL)"
exit $fail

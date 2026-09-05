#!/usr/bin/env bash
# run_all.sh — every leg of the verify_l198 attack harness; exits 0
# iff all legs pass. Rerun from a clean clone of this repo:
#   bash collatz/theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/verify/run_all.sh
# Requirements: python3 and tar on PATH; pip must resolve the frozen
# package dependencies.
# Exact-arithmetic discipline: every leg is integer-only (no floats on
# any claim-bearing path); see each leg's docstring.
set -u

HERE="$(cd "$(dirname "$0")" && pwd)"
SNAPSHOT="$HERE/../assets/frozen_author_rerun"
PIN=9c3fef71fe7d43a7af769ad3548a15c6e2575d9d
WORK="${TMPDIR:-/tmp}/verify_l198_harness.$$"
mkdir -p "$WORK"
trap 'rm -rf "$WORK"' EXIT

fail=0
run() {  # run <label> <cmd...>
  echo "=== $1 ==="
  shift
  if "$@"; then echo "--- leg OK"; else echo "--- leg FAILED"; fail=1; fi
}

mutate_red() {  # each leg must go RED under MUTATE=1 (not decoration)
  echo "=== self-red: $1 (MUTATE=1 must exit nonzero) ==="
  shift
  if MUTATE=1 "$@" > /dev/null 2>&1; then
    echo "--- self-red FAILED (mutated leg passed — leg is decoration)"
    fail=1
  else
    echo "--- self-red OK"
  fi
}

run "leg 1: closed-form by-K reproduction (disjoint route)" \
    python3 "$HERE/leg1_closedform_by_K.py"
run "leg 2: exhaustive t-scan simulation cross-check" \
    python3 "$HERE/leg2_simulation_scan.py"
run "leg 3: LTE first principles to j = 3000 + symbolic bound" \
    python3 "$HERE/leg3_lte_firstprinciples.py"
run "leg 4: survival cone admissibility + Delta R + domination" \
    python3 "$HERE/leg4_survival_cone.py"

mutate_red "leg 1" python3 "$HERE/leg1_closedform_by_K.py"
mutate_red "leg 2" python3 "$HERE/leg2_simulation_scan.py"
mutate_red "leg 3" python3 "$HERE/leg3_lte_firstprinciples.py"
mutate_red "leg 4" python3 "$HERE/leg4_survival_cone.py"

# leg 5: author evidence rerun, verbatim, from preserved bytes at the
# pin. The claim-local snapshot contains the program, the tools import
# closure and its original installation metadata for the isolated venv.
echo "=== leg 5: author evidence rerun from pinned bytes ==="
if python3 -c '
import hashlib, json, pathlib, sys
snapshot = pathlib.Path(sys.argv[1])
manifest = json.loads((snapshot / "manifest.json").read_text())
archive = snapshot / "author_rerun.tar.gz"
if (manifest["source_commit"] != sys.argv[2]
        or hashlib.sha256(archive.read_bytes()).hexdigest() != manifest["archive_sha256"]):
    raise SystemExit("frozen author inputs do not match their manifest/pin")
' "$SNAPSHOT" "$PIN" \
    && tar -xzf "$SNAPSHOT/author_rerun.tar.gz" -C "$WORK"; then
  python3 -m venv "$WORK/venv"
  "$WORK/venv/bin/pip" -q install "$WORK/tools" || fail=1
  start=$(date +%s)
  if "$WORK/venv/bin/python" \
      "$WORK/math/wall/wallb/d2_d3/L198_coupled_perk_sweep/evidence/main.py"; then
    echo "--- leg OK (wall time $(( $(date +%s) - start )) s)"
  else
    echo "--- leg FAILED"; fail=1
  fi
else
  echo "--- leg FAILED (frozen input snapshot does not resolve)"; fail=1
fi

echo
if [ "$fail" -eq 0 ]; then echo "run_all: ALL LEGS PASS"; else echo "run_all: FAILURES PRESENT"; fi
exit "$fail"

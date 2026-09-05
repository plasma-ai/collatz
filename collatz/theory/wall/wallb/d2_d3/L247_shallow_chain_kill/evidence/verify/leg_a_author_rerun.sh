#!/bin/bash
# L247 verify leg A — author-route rerun from preserved committed bytes at the pin.
#
# Extracts the frozen claim evidence (L247), the sibling L246 evidence
# (the statement's "forward cross-validation ... 200/2001/20011 bits"
# exhibit lives there), and the pinned `tools` import closure from
# the claim-local snapshot into a fresh scratch directory; runs both evidence legs in FULL mode with the
# pinned tools first on PYTHONPATH; and asserts the statement's
# committed-exhibit numerics appear in the output verbatim.
#
# Rerun: bash leg_a_author_rerun.sh        Exit 0 = all checks pass.
set -uo pipefail

PIN=9c3fef71fe7d43a7af769ad3548a15c6e2575d9d
PY=${PLASMA_PY:-python3}
HERE="$(cd "$(dirname "$0")" && pwd)"
# Mechanical self-containment maintenance: the original pin's input bytes
# are preserved beside this leg and still extracted into fresh scratch.
SNAPSHOT="$HERE/../assets/frozen_author_rerun"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
fail=0

"$PY" -c '
import hashlib, json, pathlib, sys
snapshot = pathlib.Path(sys.argv[1])
manifest = json.loads((snapshot / "manifest.json").read_text())
archive = snapshot / "author_rerun.tar.gz"
if (manifest["source_commit"] != sys.argv[2]
        or hashlib.sha256(archive.read_bytes()).hexdigest() != manifest["archive_sha256"]):
    raise SystemExit("frozen author inputs do not match their manifest/pin")
' "$SNAPSHOT" "$PIN" || { echo "FAIL frozen input snapshot missing or altered"; exit 1; }
tar -xzf "$SNAPSHOT/author_rerun.tar.gz" -C "$WORK" || exit 1
cd "$WORK"

export PYTHONPATH="$WORK/tools"
GOT_TOOLS="$("$PY" -c 'import tools; print(tools.__file__)')"
case "$GOT_TOOLS" in
  "$WORK"/*) echo "PASS pinned tools imported: $GOT_TOOLS" ;;
  *) echo "FAIL tools resolved outside the pin extraction: $GOT_TOOLS"
     fail=1 ;;
esac

expect() {  # expect <log> <grep-pattern> <label>
  if grep -q "$2" "$1"; then echo "PASS $3"; else echo "FAIL $3"; fail=1; fi
}

L247_LOG="$WORK/l247_full.log"
(cd "$WORK/math/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence" \
    && "$PY" main.py) >"$L247_LOG" 2>&1
if [[ $? -eq 0 ]]; then echo "PASS L247 evidence/main.py (full) exit 0"
else echo "FAIL L247 evidence/main.py (full) nonzero exit"; fail=1; fi
expect "$L247_LOG" "start bitlen 28836" "L247: r = 16 start bitlen 28836"
expect "$L247_LOG" "start bitlen 6193"  "L247: r = 12 start bitlen 6193"
expect "$L247_LOG" "start bitlen 85"    "L247: r = 1 start bitlen 85"
expect "$L247_LOG" "r = 12 chain start reproduces the committed sha256" \
    "L247: r = 12 committed digest reproduced"
expect "$L247_LOG" "r = 16 chain start reproduces the committed sha256" \
    "L247: r = 16 committed digest reproduced"
expect "$L247_LOG" "+9/2 > 0" "L247: m = 4 response sum +9/2 datum"
expect "$L247_LOG" "max deep run 2" \
    "L247: global max consecutive deep steps = 2 (lemma sharp and live)"

L246_LOG="$WORK/l246_full.log"
(cd "$WORK/math/wall/wallb/d2_d3/L246_chain_ledger/evidence" \
    && "$PY" main.py) >"$L246_LOG" 2>&1
if [[ $? -eq 0 ]]; then echo "PASS L246 evidence/main.py (full) exit 0"
else echo "FAIL L246 evidence/main.py (full) nonzero exit"; fail=1; fi
expect "$L246_LOG" "forward 200-bit"   "L246: forward cross-validation 200"
expect "$L246_LOG" "forward 2001-bit"  "L246: forward cross-validation 2001"
expect "$L246_LOG" "forward 20011-bit" "L246: forward cross-validation 20011"

exit $fail

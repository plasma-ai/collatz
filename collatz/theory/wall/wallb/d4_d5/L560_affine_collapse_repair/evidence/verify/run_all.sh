#!/bin/bash
# Runs every attack/verification leg for the L560 whole-row verification.
# Exit 0 iff all legs pass. Rerun from any state:
#   bash run_all.sh
# Legs 1-4 are pure-stdlib Python (int + fractions.Fraction, no floats,
# no sampling). Leg 5 extracts preserved bytes from the pinned commit and
# reruns the author's evidence verbatim.
set -uo pipefail
cd "$(dirname "$(realpath "$0")")"
fail=0

for leg in leg1_affine_stepwise.py leg2_ledger_unaligned.py \
           leg3_sign_family.py leg4_noneating_aptail.py; do
  echo "=== $leg ==="
  python3 "$leg" || fail=1
  echo
done

# Leg 5 -- author-route reproducibility check (NOT the disjoint leg).
# Extracts the frozen author program and tools import closure from the
# claim-local snapshot into a throwaway directory and reruns the author's
# evidence verbatim (--quick, then full), requiring exit 0 from both.
echo "=== leg5_verbatim_rerun ==="
PIN=1daf126307b33f8a11b2d1582d6b5690043c82c0
CLAIM=math/wall/wallb/d4_d5/L560_affine_collapse_repair
SNAPSHOT="../assets/frozen_author_rerun"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
if python3 -c '
import hashlib, json, pathlib, sys
snapshot = pathlib.Path(sys.argv[1])
manifest = json.loads((snapshot / "manifest.json").read_text())
archive = snapshot / "author_rerun.tar.gz"
if (manifest["source_commit"] != sys.argv[2]
        or hashlib.sha256(archive.read_bytes()).hexdigest() != manifest["archive_sha256"]):
    raise SystemExit("frozen author inputs do not match their manifest/pin")
' "$SNAPSHOT" "$PIN" \
   && tar -xzf "$SNAPSHOT/author_rerun.tar.gz" -C "$TMP" \
   && (cd "$TMP/$CLAIM/evidence" && PYTHONPATH="$TMP/tools" python3 main.py --quick > /dev/null) \
   && (cd "$TMP/$CLAIM/evidence" && PYTHONPATH="$TMP/tools" python3 main.py > /dev/null); then
  echo "leg5 PASS: author evidence green in both modes from frozen bytes"
else
  echo "leg5 FAIL: author evidence rerun"
  fail=1
fi

if [[ $fail -ne 0 ]]; then
  echo "run_all: FAILURES PRESENT"
else
  echo "run_all: all legs pass"
fi
exit $fail

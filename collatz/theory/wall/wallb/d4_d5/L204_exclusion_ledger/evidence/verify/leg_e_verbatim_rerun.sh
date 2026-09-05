#!/bin/bash
# Leg E -- author-route reproducibility check (NOT the disjoint leg).
#
# Extracts the frozen claim directory and the shared tools package from
# the pinned commit into a throwaway directory, reruns the author's
# stated evidence line verbatim (main.py --quick, then full), requires
# exit 0 from both, and diffs the regenerated output/ledger_summary.md
# against the committed bytes. Would-fail inputs: a red author check, or
# a regenerated summary differing from the committed snapshot.
set -euo pipefail

PIN=9c3fef71fe7d43a7af769ad3548a15c6e2575d9d
CLAIM=math/wall/wallb/d4_d5/L204_exclusion_ledger
REPO="$(git -C "$(dirname "$(realpath "$0")")" rev-parse --show-toplevel)"

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

git -C "$REPO" cat-file -e "$PIN"
git -C "$REPO" archive "$PIN" "$CLAIM" tools | tar -x -C "$TMP"

cd "$TMP/$CLAIM/evidence"
cp output/ledger_summary.md "$TMP/committed_ledger_summary.md"

PYTHONPATH="$TMP/tools" python3 main.py --quick
PYTHONPATH="$TMP/tools" python3 main.py

diff "$TMP/committed_ledger_summary.md" output/ledger_summary.md
echo "PASS  leg_e: author evidence green in both modes; regenerated"
echo "      ledger_summary.md matches committed bytes at the pin"

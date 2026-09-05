#!/bin/bash
# Leg E -- author-route reproducibility check (NOT the disjoint leg).
#
# Extracts the frozen author program, tools import closure and required
# table fixture from the claim-local snapshot into a throwaway directory.
# Reruns the author's stated evidence line verbatim (main.py --quick, then full), requires
# exit 0 from both, and diffs the regenerated output/ledger_summary.md
# against the committed bytes. Would-fail inputs: a red author check, or
# a regenerated summary differing from the committed snapshot.
set -euo pipefail

PIN=9c3fef71fe7d43a7af769ad3548a15c6e2575d9d
CLAIM=math/wall/wallb/d4_d5/L204_exclusion_ledger
HERE="$(cd "$(dirname "$(realpath "$0")")" && pwd)"
SNAPSHOT="$HERE/../assets/frozen_author_rerun"

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

python3 -c '
import hashlib, json, pathlib, sys
snapshot = pathlib.Path(sys.argv[1])
manifest = json.loads((snapshot / "manifest.json").read_text())
archive = snapshot / "author_rerun.tar.gz"
if (manifest["source_commit"] != sys.argv[2]
        or hashlib.sha256(archive.read_bytes()).hexdigest() != manifest["archive_sha256"]):
    raise SystemExit("frozen author inputs do not match their manifest/pin")
' "$SNAPSHOT" "$PIN"
tar -xzf "$SNAPSHOT/author_rerun.tar.gz" -C "$TMP"

cd "$TMP/$CLAIM/evidence"
cp output/ledger_summary.md "$TMP/committed_ledger_summary.md"

PYTHONPATH="$TMP/tools" python3 main.py --quick
PYTHONPATH="$TMP/tools" python3 main.py

diff "$TMP/committed_ledger_summary.md" output/ledger_summary.md
echo "PASS  leg_e: author evidence green in both modes; regenerated"
echo "      ledger_summary.md matches committed bytes at the pin"

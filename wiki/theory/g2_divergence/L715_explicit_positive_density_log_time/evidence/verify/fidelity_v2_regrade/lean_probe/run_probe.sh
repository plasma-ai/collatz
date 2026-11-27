#!/usr/bin/env bash
# Grader's Lean probe for the L715 fidelity grade.
#
# Compiles the frozen subject's statement-side modules (Core, Constants,
# Statement) with the pinned toolchain against a prebuilt Mathlib at the
# pinned revision, then elaborates GradeProbe.lean, which must succeed, and
# each file in mutations/, each of which must fail. Exits nonzero if the
# probe fails or if any mutation elaborates.
#
# Usage: run_probe.sh <lake-packages-dir> <subject-dir>
#   <lake-packages-dir> holds mathlib, batteries, aesop, Qq, proofwidgets,
#   plausible, LeanSearchClient and importGraph, built at the revisions in
#   the subject's lean/lake-manifest.json. It is only read.
#
# Rerun from this folder, where <packages> is the .lake/packages folder of any
# Lake checkout of the subject's lean/ at its pinned dependency revisions:
#   nice -n 10 bash run_probe.sh <packages> ../../subject > run_probe_output.txt 2>&1
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
PKG="$(cd "${1:?lake packages dir}" && pwd -P)"
SUBJECT="$(cd "${2:?subject dir}" && pwd -P)"
TOOLCHAIN="$(tr -d '[:space:]' < "$SUBJECT/lean/lean-toolchain")"
LEAN="$HOME/.elan/toolchains/${TOOLCHAIN//\//--}"
LEAN="${LEAN//:/---}/bin/lean"
BUILD="$HERE/.build"
LIMIT_SECONDS=900

echo "toolchain: $TOOLCHAIN ($("$LEAN" --short-version))"
# The dependency checkouts must sit at the subject's pinned revisions.
python3 -I - "$SUBJECT/lean/lake-manifest.json" "$PKG" <<'EOF' || exit 1
import json, subprocess, sys
manifest, pkg = sys.argv[1], sys.argv[2]
bad = 0
for p in json.load(open(manifest))["packages"]:
    if p["name"] == "Cli":
        continue
    head = subprocess.run(["git", "-C", f"{pkg}/{p['name']}", "rev-parse", "HEAD"],
                          capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "-C", f"{pkg}/{p['name']}", "status", "--porcelain",
                            "--untracked-files=no"], capture_output=True, text=True).stdout
    ok = head == p["rev"] and not dirty
    bad += not ok
    print(f"dependency {p['name']}: {'pinned, clean' if ok else 'MISMATCH'}")
sys.exit(1 if bad else 0)
EOF

rm -rf "$BUILD"
mkdir -p "$BUILD/src" "$BUILD/olean"
# Copy the frozen statement-side sources; the probe never edits the subject.
for rel in Collatz/Core.lean Collatz/Core/Maps.lean Collatz/Core/Orbits.lean \
    Collatz/Core/ParityVec.lean Collatz/Core/CycleEquation.lean \
    Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Constants.lean \
    Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Statement.lean; do
    mkdir -p "$(dirname "$BUILD/src/$rel")"
    cp "$SUBJECT/lean/$rel" "$BUILD/src/$rel"
    cmp -s "$SUBJECT/lean/$rel" "$BUILD/src/$rel" || { echo "copy differs: $rel"; exit 1; }
done

LEAN_PATH="$BUILD/olean"
for p in mathlib batteries aesop Qq proofwidgets plausible LeanSearchClient importGraph; do
    LEAN_PATH="$LEAN_PATH:$PKG/$p/.lake/build/lib/lean"
done
export LEAN_PATH

run_lean() {
    perl -e 'alarm shift; exec @ARGV' "$LIMIT_SECONDS" \
        "$LEAN" -DautoImplicit=false "$@"
}

compile() {
    local rel="$1"
    local out="$BUILD/olean/${rel%.lean}.olean"
    mkdir -p "$(dirname "$out")"
    run_lean -R "$BUILD/src" -o "$out" -i "${out%.olean}.ilean" "$BUILD/src/$rel" \
        || { echo "compile failed: $rel"; exit 1; }
    echo "compiled $rel"
}

compile Collatz/Core/Maps.lean
compile Collatz/Core/Orbits.lean
compile Collatz/Core/ParityVec.lean
compile Collatz/Core/CycleEquation.lean
compile Collatz/Core.lean
compile Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Constants.lean
compile Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Statement.lean

# Relative paths keep Lean's messages free of host paths.
cd "$HERE"
echo "==== GradeProbe.lean (must elaborate with no error)"
run_lean -R . -o "$BUILD/olean/GradeProbe.olean" -i "$BUILD/olean/GradeProbe.ilean" \
    GradeProbe.lean
PROBE_RC=$?
echo "GradeProbe.lean exit: $PROBE_RC"

MUT_BAD=0
for f in mutations/*.lean; do
    [ -e "$f" ] || continue
    echo "==== mutation $(basename "$f") (must fail)"
    run_lean -R mutations "$f" 2>&1 | grep -E ': error|^error' | head -5
    rc=${PIPESTATUS[0]}
    if [ "$rc" -eq 0 ]; then
        echo "mutation $(basename "$f"): ELABORATED (harness defect)"
        MUT_BAD=1
    else
        echo "mutation $(basename "$f"): failed as required (exit $rc)"
    fi
done

rm -rf "$BUILD"
if [ "$PROBE_RC" -ne 0 ] || [ "$MUT_BAD" -ne 0 ]; then
    echo "PROBE FAIL"
    exit 1
fi
echo "PROBE PASS"

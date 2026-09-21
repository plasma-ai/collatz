#!/usr/bin/env bash
# gate.sh -- the corpus gate: kernel-check everything, then audit.
#
# Modes:
#   (default)      in-place: gate the working tree's lean/ project.
#   --clean [rev]  clean checkout: `git archive` the given revision
#                  (default HEAD) to a temp dir and gate there.
#                  Mandatory, run by a NON-AUTHOR, at every tier-2
#                  promotion.
#
# The gate is two commands plus one freshness check: `lake build`
# (the kernel checks every proof and every Fidelity example/#guard --
# the lakefile glob builds all modules unconditionally),
# `lake exe audit --check` (axiom hygiene over every constant,
# claim-surface shape, manifest freshness), and the self-test stamp
# check (the audit's refusals were re-proven against the surface as
# it stands -- a stale stamp means Audit/, the pins, harness, or fixtures
# moved since scripts/audit_selftest.sh last passed). Exit nonzero
# iff any fails.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
LEAN_DIR="$(dirname "$SCRIPT_DIR")"

if [[ "$#" -gt 0 ]]; then
    if [[ "$1" != "--clean" || "$#" -gt 2 || "${2:-HEAD}" == -* ]]; then
        echo "Usage: scripts/gate.sh [--clean [rev]]" >&2
        exit 2
    fi
    REV="$(git -C "$LEAN_DIR" rev-parse --verify --end-of-options "${2:-HEAD}^{commit}")"
    GATE_TEMP_DIR="$(mktemp -d)"
    trap 'rm -rf -- "$GATE_TEMP_DIR"' EXIT
    # Archive from lean/ so the extracted project has no extra path prefix.
    git -C "$LEAN_DIR" archive "$REV" | tar -x -C "$GATE_TEMP_DIR"
    LEAN_DIR="$GATE_TEMP_DIR"
    # A clean archive has no compiled dependencies: fetch them before building.
    (cd "$LEAN_DIR" && lake exe cache get)
fi

# Lake resolves this project and its generated manifest from lean/.
cd "$LEAN_DIR"
# A source-only dependency checkout must never trigger a Mathlib source build.
if [[ ! -f .lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean &&
    ! -f .lake/packages/mathlib/.lake/build/lib/Mathlib.olean ]]; then
    echo "Error: Mathlib binary cache is missing; run 'lake exe cache get' from lean/." >&2
    echo "Refusing to run 'lake build' because it may build Mathlib from source." >&2
    exit 1
fi
lake build
lake exe audit --check

# self-test freshness: the stamp must match the audited surface
STAMP="$LEAN_DIR/scripts/selftest.stamp"
if [[ ! -f "$STAMP" ]]; then
    echo "Error: no audit self-test stamp; run scripts/audit_selftest.sh." >&2
    exit 1
fi
EXPECTED_DIGEST="$(<"$STAMP")"
ACTUAL_DIGEST="$("$LEAN_DIR/scripts/selftest_digest.sh")"
if [[ "$ACTUAL_DIGEST" != "$EXPECTED_DIGEST" ]]; then
    echo "Error: audit self-test stamp is stale; run scripts/audit_selftest.sh." >&2
    exit 1
fi
echo "Lean gate passed."

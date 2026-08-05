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
# it stands -- a stale stamp means Audit/, the pins, or the fixtures
# moved since scripts/audit_selftest.sh last passed). Exit nonzero
# iff any fails.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LEAN_DIR="$(dirname "$SCRIPT_DIR")"

if [[ "${1:-}" == "--clean" ]]; then
  REV="${2:-HEAD}"
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  # run from lean/, so the archive is the lean/ subtree itself
  git -C "$LEAN_DIR" archive "$REV" | tar -x -C "$TMP"
  LEAN_DIR="$TMP"
fi

cd "$LEAN_DIR"
lake exe cache get
lake build
lake exe audit --check

# self-test freshness: the stamp must match the audited surface
STAMP="$LEAN_DIR/scripts/selftest.stamp"
if [[ ! -f "$STAMP" ]]; then
  echo "gate FAIL: no self-test stamp -- run scripts/audit_selftest.sh"
  exit 1
fi
if [[ "$("$LEAN_DIR/scripts/selftest_digest.sh")" != "$(cat "$STAMP")" ]]; then
  echo "gate FAIL: self-test stamp is stale (Audit/, the pins, or the" \
       "fixtures moved) -- run scripts/audit_selftest.sh"
  exit 1
fi
echo "self-test stamp fresh"

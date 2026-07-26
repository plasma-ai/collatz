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
# The gate is two commands: `lake build` (the kernel checks every
# proof and every Fidelity example/#guard -- the lakefile glob builds
# all modules unconditionally) and `lake exe audit --check` (axiom
# hygiene over every constant, claim-surface shape, manifest
# freshness). Exit nonzero iff either fails.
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

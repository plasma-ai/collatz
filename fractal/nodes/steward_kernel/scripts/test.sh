#!/usr/bin/env bash
set -euo pipefail

# The kernel steward's gate battery -- the GATES fill of the kernel profile, read from disk.
# ---------------------------------------------------------------------------
# Tool identity is a path, never a version string (fractal/manual/runbook.md): the
# battery runs the interpreter and the `tools`/`wiki` entry points of the
# campaign venv -- the one whose `fractal` launched this node -- and prints
# their paths so the provenance is on the record. The venv reaches the node
# as VIRTUAL_ENV: fractal's start.sh forwards the launching shell's (an
# activated venv exports it) or names the repo's own `.venv`. A PATH lookup
# is not identity (a shim answers for a foreign install), so no venv named
# means no battery. COLLATZ_BIN names the bin directory outright.
# Committed content carries no machine-local path.
if [ -n "${COLLATZ_BIN:-}" ]; then
  BIN="$COLLATZ_BIN"
elif [ -n "${VIRTUAL_ENV:-}" ]; then
  BIN="$VIRTUAL_ENV/bin"
else
  echo "gate battery: no campaign venv named -- activate it before \`fractal node start\` (so VIRTUAL_ENV reaches the node) or set COLLATZ_BIN to its bin directory" >&2
  exit 1
fi
PY="$BIN/python"
TOOLS="$BIN/tools"
WIKI="$BIN/wiki"
for tool in "$BIN/fractal" "$PY" "$TOOLS" "$WIKI"; do
  if [ ! -x "$tool" ]; then
    echo "gate battery: missing tool $tool -- $BIN is not the campaign venv (the harness, tools, and wiki install together)" >&2
    exit 1
  fi
done
echo "gate battery: tools from $BIN"

cd "$(git rev-parse --show-toplevel)"

# lake build exits 0 over a literal `sorry`; only the audit printout warrants
# hygiene. The manifest is refreshed by the seat (`lake exe audit --emit`) when
# declarations moved; --check judges the committed one every iteration.
(cd lean && lake build)
(cd lean && lake exe audit --check)
"$TOOLS" ledger --check
"$TOOLS" reflint

# Touched paths vs the parent branch (fractal names a child <parent>.<name>),
# working tree AND untracked files included -- git diff alone is blind to a
# never-committed file.
BRANCH="$(git rev-parse --abbrev-ref HEAD)"
PARENT="${BRANCH%.*}"
BASE_REF="$(git merge-base HEAD "$PARENT" 2>/dev/null || git rev-parse HEAD)"
touched() {
  { git diff --name-only "$BASE_REF" -- "$1"
    git ls-files --others --exclude-standard -- "$1"
  } | sort -u
}

if [ -n "$(touched collatz/)" ]; then
  "$WIKI" update --path collatz
  "$WIKI" lint --path collatz
fi

echo "kernel gate battery: all green"

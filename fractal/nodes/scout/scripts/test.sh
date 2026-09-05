#!/usr/bin/env bash
set -euo pipefail

# The scout gate battery (the standard battery, scoped to this node).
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

# tools ledger FIRST -- the ledger regenerates only when it runs, never as a
# side effect of a wiki sweep.
"$TOOLS" ledger

"$WIKI" update --path collatz
"$WIKI" lint --path collatz
"$WIKI" update --path wiki
"$WIKI" lint --path wiki
"$WIKI" update --path fractal/manual
"$WIKI" lint --path fractal/manual

"$TOOLS" ledger --check
"$TOOLS" reflint
"$TOOLS" display-gate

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

# pytest tools when tools/ is touched
if [ -n "$(touched tools/)" ]; then
  "$PY" -m pytest tools -q
fi

# Touched evidence legs, FULL mode -- evidence is accepted on a full run with
# the printed output read; --quick is a smoke test and never grounds an
# acceptance, promotion, or merge.
for leg in $(touched 'collatz/*' | grep '/evidence/main\.py$' || true); do
  if [ -f "$leg" ]; then
    echo "=== evidence leg: $leg ==="
    "$PY" "$leg"
  fi
done

echo "gate battery: all green"

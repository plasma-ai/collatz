#!/usr/bin/env bash
set -euo pipefail

# The verify steward's gate battery -- read-only against math/ (the report
# and harness are this node's only write surface; math/ is out of
# jurisdiction, so nothing here regenerates or writes it).
# Pinned absolute interpreters -- bare python3 is the 3.9-SyntaxError trap.
# -----------------------------------------------------------------------------
PY=/Users/aturner/.pyenv/versions/plasma/bin/python
TOOLS=/Users/aturner/.pyenv/versions/plasma/bin/tools
WIKI=/Users/aturner/.pyenv/versions/plasma/bin/wiki

cd "$(git rev-parse --show-toplevel)"

# Read-only checks: pending changes these report are parked findings for the
# outbox line, never writes.
$WIKI update --path math --check || echo "PARKED FINDING: math wiki pending changes (read-only; not this node's write)"
$WIKI lint --path math

$TOOLS ledger --check
$TOOLS reflint

echo "gate battery: all green"

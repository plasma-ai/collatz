#!/usr/bin/env bash
set -euo pipefail

# Verify-profile gate battery (read-only forms -- math/ is out of
# jurisdiction for this node; pending changes are findings, never writes).
# Pinned absolute interpreters -- bare python3 is the 3.9-SyntaxError trap.
# -----------------------------------------------------------------------------
TOOLS=/Users/aturner/.pyenv/versions/plasma/bin/tools
WIKI=/Users/aturner/.pyenv/versions/plasma/bin/wiki

cd "$(git rev-parse --show-toplevel)"

$WIKI update --path math --check
$WIKI lint --path math
$TOOLS reflint
$TOOLS ledger --check

echo "verify gate battery: all green"

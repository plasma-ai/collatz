#!/usr/bin/env bash
set -euo pipefail

# Verify-steward gate battery (blind profile: read-only against math/ --
# this node never writes math/, wiki/, or helm/; its GATES fill is the law).
# Pinned absolute interpreters -- bare python3 is the 3.9-SyntaxError trap.
# -----------------------------------------------------------------------------
TOOLS=/Users/aturner/.pyenv/versions/plasma/bin/tools
WIKI=/Users/aturner/.pyenv/versions/plasma/bin/wiki

cd "$(git rev-parse --show-toplevel)"

$WIKI update --path math --check
$WIKI lint --path math
$TOOLS reflint
$TOOLS ledger --check

echo "steward gate battery: all green"

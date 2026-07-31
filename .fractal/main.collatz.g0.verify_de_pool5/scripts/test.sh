#!/usr/bin/env bash
set -euo pipefail
# Verify-steward gate battery (read-only on math/: the no-merge blind holds).
TOOLS=/Users/aturner/.pyenv/versions/plasma/bin/tools
WIKI=/Users/aturner/.pyenv/versions/plasma/bin/wiki
cd "$(git rev-parse --show-toplevel)"
$WIKI update --path math --check
$WIKI lint --path math
$TOOLS reflint
$TOOLS ledger --check
echo "steward gate battery: all green"

#!/usr/bin/env bash
set -euo pipefail

# The node's gate battery (the Part II standard battery, scoped to this node).
# Pinned absolute interpreters -- bare python3 is the 3.9-SyntaxError trap.
# -----------------------------------------------------------------------------
PY=/Users/aturner/.pyenv/versions/plasma/bin/python
TOOLS=/Users/aturner/.pyenv/versions/plasma/bin/tools
WIKI=/Users/aturner/.pyenv/versions/plasma/bin/wiki

cd "$(git rev-parse --show-toplevel)"

# tools ledger FIRST -- the ledger regenerates only when it runs, never as a
# side effect of a wiki sweep.
$TOOLS ledger

$WIKI update --path math
$WIKI lint --path math
$WIKI update --path wiki
$WIKI lint --path wiki
$WIKI update --path helm
$WIKI lint --path helm

$TOOLS ledger --check
$TOOLS reflint
$TOOLS display-gate

# pytest tools when tools/ is touched (vs the branch base, working tree AND
# untracked files included -- git diff alone is blind to a never-committed file)
BASE_REF=$(git merge-base HEAD main.collatz.g0 || git rev-parse HEAD)
touched() {
  { git diff --name-only "$BASE_REF" -- "$1"
    git ls-files --others --exclude-standard -- "$1"
  } | sort -u
}
if [ -n "$(touched tools/)" ]; then
  $PY -m pytest tools -q
fi

# touched evidence legs, FULL mode -- evidence is accepted on a full run with
# the printed output read; --quick is a smoke test and never grounds an
# acceptance, promotion, or merge.
for leg in $(touched 'math/*' | grep '/evidence/main\.py$'); do
  if [ -f "$leg" ]; then
    echo "=== evidence leg: $leg ==="
    $PY "$leg"
  fi
done

echo "gate battery: all green"

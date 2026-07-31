#!/usr/bin/env bash
set -euo pipefail

# Scout gate battery: claim ledger, reference linter, math wiki root,
# and this node's memory wiki. Pinned absolute interpreters per the
# operator-discipline law; run from the worktree root.
# --------------------------------------------------------------------
TOOLS=/Users/aturner/.pyenv/versions/plasma/bin/tools
WIKI=/Users/aturner/.pyenv/versions/plasma/bin/wiki
cd "$(git rev-parse --show-toplevel)"

"$TOOLS" ledger --check
"$TOOLS" reflint
"$WIKI" update --path math
"$WIKI" lint --path math
"$WIKI" lint --path .fractal/main.collatz.port.scout/memory

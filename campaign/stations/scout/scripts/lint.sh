#!/usr/bin/env bash
set -euo pipefail

# The commit battery from this worktree's tools: Lean legs only when the
# prospective lean/ tree differs from the last validated one, and no leg
# skipped for a missing tool counted as a pass.
WORKTREE_DIR="$(git rev-parse --show-toplevel)"
cd "$WORKTREE_DIR"
export PYTHONPATH="$WORKTREE_DIR${PYTHONPATH:+:$PYTHONPATH}"
uv run --no-sync collatz gate --lean-if-changed --strict

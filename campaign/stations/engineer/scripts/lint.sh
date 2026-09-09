#!/usr/bin/env bash
set -euo pipefail

# The commit battery from this worktree's tools: Lean legs only when the
# prospective lean/ tree differs from the last validated one, and no leg
# skipped for a missing tool counted as a pass.
WORKTREE_DIR="$(git rev-parse --show-toplevel)"
cd "$WORKTREE_DIR"
# Native launchers can inherit another worktree's project environment.
unset VIRTUAL_ENV UV_PROJECT UV_PROJECT_ENVIRONMENT UV_WORKING_DIR UV_NO_PROJECT
export PYTHONPATH="$WORKTREE_DIR"
uv run --no-sync collatz gate --lean-if-changed --strict

#!/usr/bin/env bash
set -euo pipefail

# The full battery for parent integration and manual upstream intake.
WORKTREE_DIR="$(git rev-parse --show-toplevel)"
cd "$WORKTREE_DIR"
export PYTHONPATH="$WORKTREE_DIR${PYTHONPATH:+:$PYTHONPATH}"
uv run --no-sync collatz gate --lean --strict

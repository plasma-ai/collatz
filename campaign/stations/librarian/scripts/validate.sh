#!/usr/bin/env bash
set -euo pipefail

# The full native battery for parent integration and manual upstream intake.
WORKTREE_DIR="$(git rev-parse --show-toplevel)"
cd "$WORKTREE_DIR"
# Native launchers can inherit another worktree's project environment.
unset VIRTUAL_ENV UV_PROJECT UV_PROJECT_ENVIRONMENT UV_WORKING_DIR UV_NO_PROJECT
export PYTHONPATH="$WORKTREE_DIR"
uv run --no-sync wiki update --check --path campaign/guides
uv run --no-sync wiki lint --path campaign/guides
uv run --no-sync collatz gate --path . --lean --strict "$@"

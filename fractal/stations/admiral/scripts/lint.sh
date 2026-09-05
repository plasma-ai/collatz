#!/usr/bin/env bash
set -euo pipefail

# Use this worktree's implementation even when the executable is installed
# from another checkout. The repository gate includes its tools test suite.
WORKTREE_DIR="$(git rev-parse --show-toplevel)"
cd "$WORKTREE_DIR"
export PYTHONPATH="$WORKTREE_DIR/tools${PYTHONPATH:+:$PYTHONPATH}"
tools gate --lean

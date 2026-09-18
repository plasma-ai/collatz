#!/usr/bin/env bash
set -euo pipefail

# Launch-environment checks: the local tools, the agent binaries the deployed
# steps route to, and the compiled Lean cache a Lean-touching commit will
# need (a source-only mathlib checkout is not a compiled cache).
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
for tool in git uv lake; do
    command -v "$tool" >/dev/null || {
        echo "Missing launch dependency: $tool" >&2
        exit 1
    }
done
WORKTREE_DIR="$(git rev-parse --show-toplevel)"
cd "$WORKTREE_DIR"
# Native launchers can inherit another worktree's project environment.
unset VIRTUAL_ENV UV_PROJECT UV_PROJECT_ENVIRONMENT UV_WORKING_DIR UV_NO_PROJECT
export PYTHONPATH="$WORKTREE_DIR"
while IFS= read -r agent; do
    command -v "$agent" >/dev/null || {
        echo "Missing step agent: $agent" >&2
        exit 1
    }
done < <(awk '/^agent:/ {print $2}' "$SCRIPT_DIR"/../steps/*.md | sort -u)
uv sync --group test --group lint --group type
if [ ! -f lean/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean ] \
    && [ ! -f lean/.lake/packages/mathlib/.lake/build/lib/Mathlib.olean ]; then
    echo "lean/.lake is cold; fetching the mathlib cache" >&2
    (cd lean && lake exe cache get)
fi

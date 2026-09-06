#!/usr/bin/env bash
set -euo pipefail

# Install dependencies in the launch environment before starting a node.
# Nodes must not retarget a shared editable installation during an iteration.
for tool in python tools wiki pre-commit lake; do
    command -v "$tool" >/dev/null || {
        echo "Missing launch dependency: $tool" >&2
        exit 1
    }
done

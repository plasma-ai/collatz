#!/usr/bin/env bash
set -euo pipefail

# The same complete mechanical battery runs before a work-product commit.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
exec "$SCRIPT_DIR/lint.sh" "$@"

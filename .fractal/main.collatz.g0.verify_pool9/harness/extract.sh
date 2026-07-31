#!/usr/bin/env bash
set -euo pipefail

PIN=fcd08fb40b8834aa267eda51b37269f495dc6fba
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
DEST="$NODE_DIR/tmp/frozen/$PIN"

mkdir -p "$DEST"
git -C "$ROOT" archive "$PIN" \
  wiki/nodes/verify.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/degree_two_carry_forms.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms \
  | tar -x -C "$DEST"

printf 'pin=%s\n' "$PIN"
printf 'frozen_dir=%s\n' "$DEST"
printf 'status=archive-extracted\n'

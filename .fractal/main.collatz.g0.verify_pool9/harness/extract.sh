#!/usr/bin/env bash
set -euo pipefail

PIN=fcd08fb40b8834aa267eda51b37269f495dc6fba
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NODE_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
ROOT="$(git -C "$SCRIPT_DIR" rev-parse --show-toplevel)"
DEST="$NODE_DIR/tmp/frozen/$PIN"

mkdir -p "$DEST"
git -C "$ROOT" archive "$PIN" \
  math/lemmas.md \
  wiki/nodes/verify.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/degree_two_carry_forms.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/relative_phase_wall.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/relative_phase_wall \
  math/spine_potential/L526_no_nontrivial_t_cycles/leads/certificate_admission_price \
  math/spine_potential/L526_no_nontrivial_t_cycles/leads/linear_form_kernel/_index.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/routes/conductor_discrepancy_orbit/_index.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/routes/conductor_discrepancy_orbit/evidence/orbit_probe \
  math/spine_potential/L526_no_nontrivial_t_cycles/routes/mixed_exponent_prime_frontier \
  math/spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve \
  math/spine_potential/L526_no_nontrivial_t_cycles/routes/_index.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/routes/wrap_undershoot_stratification \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/carry_collapse.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/_index.md \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/profile.json \
  math/spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/carry_collapse/profile_B.json \
  | tar -x -C "$DEST"

printf 'pin=%s\n' "$PIN"
printf 'frozen_dir=%s\n' "$DEST"
printf 'status=archive-extracted\n'

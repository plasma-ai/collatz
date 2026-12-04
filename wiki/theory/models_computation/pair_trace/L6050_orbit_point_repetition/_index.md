---
name: theory/models_computation/pair_trace/L6050_orbit_point_repetition
desc: "Actual integer residues give forward repetition bounds and full backward prime-power bounds; arbitrary incoming complexity remains unbounded."
tags: []
sources: []
id: L6050
statement: |
  For T(x)=(3x+1)/2 on odd x and x/2 on even x, let u have
  length ell>=1, odd count o and carry C, and D=3^o-2^ell>0.
  If a positive integer x agrees with u repeated periodically for m>=ell
  parity symbols, then 2^m divides Dx+C and 2^m<=Dx+C<3^o(x+C/3^o).
  If an actual positive source reaches x through u^r, the full divisor
  3^(ro) divides Dx+C. If also A>=1, x<LA and 3^(ro)/2^(r ell)>A,
  then 2^(r ell)<(L+1)3^ell. On a dense positive tail beginning at a
  full block entrance x_0, every orbit-point repetition margin is less
  than log2(x_0+20).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6050_orbit_point_repetition

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6050_orbit_point_repetition/_proof|_proof]]: Actual integer residues give forward repetition bounds and full backward prime-power bounds; arbitrary incoming complexity remains unbounded.

[[theory/models_computation/pair_trace/L6050_orbit_point_repetition/evidence/_index|evidence/]]: Check forward and backward orbit-point divisibility, dense-factor scope and signed controls.

***

The [proof](_proof.md) states the complete conventions, integer inputs, and scope. Standing is author-recorded, tier 0; no independent examination or Lean warrant is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|The arithmetic-selection sketch]] explains how this result constrains the still-open fixed-source JOIN construction.

## Roadmap

The stated result is established at author standing. The original-source supplier, the signed annular estimate and nontrivial positive-cycle exclusion remain open. The claim does not supply a universal gaining head.

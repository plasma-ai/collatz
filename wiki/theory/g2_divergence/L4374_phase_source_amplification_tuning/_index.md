---
name: theory/g2_divergence/L4374_phase_source_amplification_tuning
title: "Primitive source amplification and fixed-value tuning"
desc: "Linear-cost primitive phase annihilators retain a prescribed source, while independent unit-jump combinations tune full primitive height to the fixed-seed consumer boundary."
tags: []
sources: []
id: L4374
statement: |
  Fix a positive integer z_0. For the full phase rows of L4368, every R>=1, C>0, source threshold
  s_*>0 and m>=1 admit four phases and a primitive integer vector gamma
  annihilating rows 0 through m, with sum gamma_i x_i/C>=s_* and
  sum |gamma_i|=O_(R,C,s_*)(m). The phases may be chosen in open intervals.
  For an interior isolated last-row jump J in {1,-1,3,-3}, choose two
  phase pairs straddling that jump with different positive source gaps
  s_1,s_2. Their combination with weights p,1-p is primitive, vanishes
  before m and has value J at m. Choosing p nearest
  (J/(z_0 H_m)-s_2)/(s_1-s_2) gives first scaled source s satisfying
  |s-J/z_0|<=H_m|s_1-s_2|/2. Along isolated cells whose widths tend to
  zero, s->J/z_0. Whenever these are clean actual same-seed banks, the
  complete odd evaluation cofactor is one and
  2^sigma=|J|/(|s|+|J-z_0 s|)->z_0. Thus this explicit tuning family
  reaches the critical consumer height, not unbounded surplus. No uniform
  linear cost is asserted for the isolated-jump tuning. Unbounded original
  pd depths with finite deposits supply the requisite clean open-interval
  realizations; bounded-depth phase coverage remains outside the claim.
status: proved
standing: stale
tier: 0
depends_on: ["L4360", "L4367", "L4368", "L4369", "L4370"]
created: 2026-10-27T00:02:51Z
updated: 2026-10-31T20:26:15Z
---

# Primitive source amplification and fixed-value tuning

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4374_phase_source_amplification_tuning/_proof|_proof]]: Linear-cost primitive phase annihilators retain a prescribed source, while independent unit-jump combinations tune full primitive height to the fixed-seed consumer boundary.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This result does not settle L528.
It is stale because it rests on L4360, L4367, L4369 and L4370, which are
stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope. Its dependencies are
[[theory/g2_divergence/L4360_first_failed_shift_primitive_content/_index|L4360]], [[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|L4367]], [[theory/g2_divergence/L4368_full_phase_integral_lattice/_index|L4368]], [[theory/g2_divergence/L4369_bounded_span_odd_firing/_index|L4369]], [[theory/g2_divergence/L4370_last_phase_target_small_source/_index|L4370]]; their mathematical roles are stated in the proof.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/source_budget|The source and height analysis places the result in the whole-target sketch]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page gives the finite domains and limitations]].
The infinite conclusions rest on the written arguments, not the finite tests.

## Roadmap

The stated proposition is proved at author standing. Selected full primitive
height on an actual H2 history remains open.

Lifting the stale mark needs an independent re-verification of the whole
card, once L4360, L4367, L4369 and L4370 are re-verified.

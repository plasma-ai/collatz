---
name: theory/models_computation/pair_trace/L10423_atomic_forcing_obstructions
desc: "Actual-source families rule out uniform atomic forcing payments, while a two-step block bounds the cycle-state atoms."
tags: []
sources: []
id: L10423
statement: |
  Use the actual root tree, harmonic norm N, F=(O-E)/2 and J_p of L10422.
  No finite universal C satisfies N(F delta_{r,q})<=C Delta(r,q)
  on all reached states: O^{2j}E reaches r=(q-1)/2, q=3^{2j+1},
  where this ratio exceeds 4q/21.
  With b_2=c^2/(1+c)^2-1/4>0, every q=3^h>=3 satisfies
  N((J_p^2-J^2)delta_{r,q})<=4b_2 for r=1 or r=2.
  Reached states (7,3^{h+1}) exist for every h>=1 and obey
  N((J_p^2-J^2)delta_{7,q})>=b_2(9q/17-4), so no uniform atomic
  two-step bound holds across all reached states.
  These statements do not refute a weighted aggregate or a fixed-source interval estimate.
status: proved
tier: 0
depends_on: [L10419, L10422]
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:52:28Z
---

# theory/models_computation/pair_trace/L10423_atomic_forcing_obstructions

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10423_atomic_forcing_obstructions/_proof|_proof]]: Actual integer families delimit atomic forcing bounds and the two-step repair.

***

The two-step grouping removes the pole at states 1 and 2 but still needs an aggregate payment near state 7.

**Dependency roles.** [[theory/models_computation/pair_trace/L10419_harmonic_current_transport/_index|L10419 defines the exact primitive and carry]]; [[theory/models_computation/pair_trace/L10422_coalesced_forcing_transport/_index|L10422 defines the actual biased one- and two-step operators]].

The [proof](_proof.md) gives the argument.

## Verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/evidence/_index|The executable evidence]] states its exact finite coverage; it does not replace the all-depth proof.

## Roadmap

The stated result is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/_index|The consuming argument]] retains its unpaid forcing estimate.

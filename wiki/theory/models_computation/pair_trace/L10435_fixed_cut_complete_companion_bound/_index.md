---
name: theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound
desc: "The fixed original cut 47 has an explicit all-horizon signed-debt bound with the entire growing companion law."
tags: []
sources: []
id: L10435
statement: |
  For the positive shortcut quantities of L10432, at the fixed cut M=47,
  sum_{n>=0}(R_n^[47])_+<4730649.
  Therefore B_{r,K}(47)<4730649 for all K and r=0,1, and
  P_{r,K}(47)=4730649-B_{r,K}(47) is nonnegative at every horizon.
  The second-copy domain is the full M_n at every n, not a truncated set.
status: proved
tier: 0
lean: Collatz.L10435.claim
depends_on: [L10427, L10429, L10430, L10432]
created: 2026-10-28T15:30:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10435_fixed_cut_complete_companion_bound/_proof|_proof]]: The fixed original cut 47 has an explicit all-horizon signed-debt bound with the entire growing companion law.

***

The estimate includes the canonical tails 41 and 47 of 27 and 31, and the entire original interval (16,32]. Its use of certified convergence of a finite set does not prove the universal supplier.

**Dependency roles.** [[theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|L10429 supplies the exact pair kernel and retained terminal boundary]]; [[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_index|L10432 supplies the literal fixed-cut recurrence and diagonal]].

The [proof](_proof.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. The declaration named in the `lean:` field,
`Collatz.L10435.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its proof
imports the Lean proof of
[[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_index|L10432]]
and, through it, the vocabulary and lemmas of
[[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427]],
[[theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|L10429]]
and
[[theory/models_computation/pair_trace/L10430_quadratic_block_transport/_index|L10430]].
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the card stays at tier 0 and no independent
review is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.

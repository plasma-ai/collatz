---
name: theory/models_computation/pair_trace/L10431_instantaneous_source_prefix_payment
desc: "Instantaneous absorption in every initial original-source cut is false even with the full companion law."
tags: []
sources: []
id: L10431
statement: |
  With the actual two-copy rows R_n(m) of L10430, for every n>=0 and
  every integer M>=2, sum_{m in M_n,m<=M}R_n(m)<=0.
status: refuted
tier: 0
depends_on: [L10430]
created: 2026-10-28T15:30:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/models_computation/pair_trace/L10431_instantaneous_source_prefix_payment

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10431_instantaneous_source_prefix_payment/_refutation|_refutation]]: Instantaneous absorption in every initial original-source cut is false even with the full companion law.

***

Original integer order alone does not make each time slice nonpositive. The tested repair sums these literal rows across time with a constant depending on the fixed cut.

**Dependency roles.** [[theory/models_computation/pair_trace/L10430_quadratic_block_transport/_index|L10430 defines the complete signed four-suffix rows]].

The [refutation](_refutation.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.

- [ ] The statement speaks of "the actual two-copy rows R_n(m) of L10430".
  L10430 defines those rows in its proof, not in its statement. A definition
  of R_n(m) in a statement field, here or on L10430, would close this.

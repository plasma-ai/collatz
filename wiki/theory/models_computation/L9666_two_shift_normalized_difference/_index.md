---
name: theory/models_computation/L9666_two_shift_normalized_difference
desc: "Unlimited two-shift normalized differences have exact minimum 2 gcd(N,D)/D."
tags: []
sources: []
id: L9666
statement: |
  Let N be odd, D>0 coprime to six and N!=D,-D. For each sign remove
  the two- and three-parts of N-D and N+D, forming the two mixed affine
  families S(D+Ht)/D. Across their normalized nonzero images, the least
  nonzero absolute difference is exactly 2 gcd(N,D)/D. A Bezout
  construction attains it with the finite parameter bounds in the proof;
  on an actual source with an exponent-one unit it compiles with support
  at most seven and explicit source-window coefficient costs.
status: proved
tier: 0
depends_on: [L9665]
created: 2026-10-29T01:25:00Z
updated: 2026-10-29T01:34:44Z
---

# theory/models_computation/L9666_two_shift_normalized_difference

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9666_two_shift_normalized_difference/_proof|_proof]]: Bezout attainment gives exact minimum 2 gcd(N,D)/D across both normalized shifts.

***

The [proof](_proof.md) states the complete argument and its scope.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/evidence/_index|retained evidence]]
reconstructs the required finite instances and exact coefficient witnesses.
No independent verification, Lean proof or exclusion of ordinary cycles is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/mixed_fibres/_index|complete-source argument]] keeps the universal
strict-band supplier open.

## Roadmap

The stated result has no remaining mathematical obligation at author standing.
The source-selection gap and the tested repairs are described in the linked
research argument; they are not part of this conclusion.

**Dependency role.** [[theory/models_computation/L9665_mixed_affine_two_fibre_constructor/_index|L9665]] supplies the full mixed-orbit attainment and literal source lifts.

---
name: theory/models_computation/L9667_unbounded_single_channel_pair_obstruction
desc: "One complete mixed residue group has minimum norm one and normalized pair gap two."
tags: []
sources: []
id: L9667
statement: |
  For D=5, H=4670029 and a=(5+2H)/5=9340063/5, the full nonzero
  mixed affine family 2(D+Ht)/D has minimum native {2,3} norm one.
  The least nonzero absolute difference between any two of its normalized
  images is exactly two. Thus nonintegrality alone forces neither a
  single norm below one nor a nonzero literal normalized pair below two
  on a specified channel, even with unbounded parameters.
status: proved
tier: 0
depends_on: [L9665]
created: 2026-10-29T01:25:00Z
updated: 2026-10-29T01:34:44Z
---

# theory/models_computation/L9667_unbounded_single_channel_pair_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9667_unbounded_single_channel_pair_obstruction/_proof|_proof]]: A complete 1296-element group has no normalized single or pair in the forbidden band.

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

**Dependency role.** [[theory/models_computation/L9665_mixed_affine_two_fibre_constructor/_index|L9665]] supplies the scalar mixed-orbit attainment used for every primitive odd lift.

---
name: theory/models_computation/L9665_mixed_affine_two_fibre_constructor
desc: "Exact mixed-family zero removal and two-fibre selection retain literal source-window costs."
tags: []
sources: []
id: L9665
statement: |
  Let N be odd, D>0 prime to six, epsilon in {+1,-1}, and
  N-epsilon D=SH be nonzero, with S=2^b3^s and H prime to six.
  The scalar family F_t=S(D+Ht)/D has exact zero parameter -D/H when
  integral and none otherwise. After its removal the minimum native
  product norm is m/D, where m is the least nonzero representative
  magnitude in D<2,3> modulo |H|. If a=N/D is an actual coordinate of
  a positive rational 3x+1 source with an exponent-one unit u, then
  v_t=(S-epsilon t)u+tE_a represents F_t, has even coefficient sum,
  mass at most 5S+6|t|, height at most 3S+4|t| and support at most three.
  For any finite indexed pool of normalized numerators z_j from that
  channel, subtract the exact equal-image pair count Z from
  B=#{j<k: |z_j-z_k|<2D}. Some pair of lifts gives a nonzero even
  residual below two exactly when B-Z>0, with support at most seven
  and the sum of the two explicit source-window mass and height bounds.
status: proved
tier: 0
depends_on: [L9663]
created: 2026-10-29T01:25:00Z
updated: 2026-10-29T01:34:44Z
---

# theory/models_computation/L9665_mixed_affine_two_fibre_constructor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9665_mixed_affine_two_fibre_constructor/_proof|_proof]]: Exact zero removal, finite mixed-orbit minima and conditional two-fibre literal costs.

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

**Dependency role.** [[theory/models_computation/L9663_source_local_smooth_division/_index|L9663]]
supplies the actual-source smooth-division identity and its coefficient costs.

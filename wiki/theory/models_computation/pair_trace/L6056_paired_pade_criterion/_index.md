---
name: theory/models_computation/pair_trace/L6056_paired_pade_criterion
desc: "Adjacent canonical approximants prevent simultaneous evaluated vanishing; a simultaneous integer-height estimate remains necessary."
tags: []
sources: []
id: L6056
statement: |
  Let r=8/9, z=2/3, b_j be strictly increasing integers, and
  f(X)=sum_(j>=0) r^(b_(j+1)-b_1) X^j. Let rational pairs P_n,Q_n
  of degree at most n satisfy Q_n f-P_n=O(X^(2n+1)).
  For adjacent pairs the cross determinant is kappa_n X^(2n+1).
  If kappa_n is nonzero along unbounded adjacent pairs, their normalized
  evaluations (U_n,V_n)=c_n(P_n(z),Q_n(z)) are integer pairs, and both
  precision-minus-log-height margins tend to infinity, then f(z) is
  irrational. A valid precision lower bound is
  Theta_n=v2(c_n)+2n+1+min_j[v2(q_(n,j))+3(b_(2n+2-j)-b_1)],
  over nonzero coefficients q_(n,j) of Q_n; the height is
  max(abs(U_n),abs(V_n)). No individual evaluated error need be identified
  as nonzero. Consecutive formal continued-fraction columns give the
  same criterion across degree gaps via their monomial determinant.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6056_paired_pade_criterion

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6056_paired_pade_criterion/_proof|_proof]]: Adjacent canonical approximants prevent simultaneous evaluated vanishing; a simultaneous integer-height estimate remains necessary.

[[theory/models_computation/pair_trace/L6056_paired_pade_criterion/evidence/_index|evidence/]]: Check canonical Padé determinants, degree-gap repairs, exact integer normalization and conservative precision.

***

The [proof](_proof.md) states the complete conventions, integer inputs, and scope. Standing is author-recorded, tier 0; no independent examination or Lean warrant is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|The arithmetic-selection sketch]] explains how this result constrains the still-open fixed-source JOIN construction.

## Roadmap

The stated result is established at author standing. The original-source supplier, the signed annular estimate and nontrivial positive-cycle exclusion remain open. The claim does not supply a universal gaining head.

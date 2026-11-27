---
name: theory/g1_tower/L3501_paid_covering_families
title: Paid covering families and primitive odd-content combinations
desc: |
  A direct case split removes combination loss; literal odd-content combinations preserve degree with an exact paid gain bound.
tags: []
sources: []
id: L3501
statement: |
  Let actual integer source lifts C_i for the same word and alpha have
  nonzero images R_i=p^L_i C_i(2/p,Z)=g_i z_i, certified orders k_i>=0,
  and full graded costs U_(B,i) at an integer B>=1. Set G_i=2^k_i g_i/U_(B,i).
  Any positive integer alpha=N<=B is a common integer root of all z_i with
  G_i>1. In particular no such bank exists if, for each r modulo 3,
  some row has G_i>1 and z_i(r) nonzero modulo 3; these rows may have
  different degree and contact bounds.
  If instead the rows share degree bounds L,D and contact through M, put
  K=max k_i, H=sum c_i 2^(K-k_i)z_i for integers c_i, and assume H is
  nonzero with content h. Clearing denominators in the literal source
  sum c_i 2^(K-k_i) C_i/g_i gives a lift of the same degree and contact,
  primitive polynomial H/h, and gain at least
  oddpart(h)/(sum_i |c_i|/G_i), with certified order max(0,K-v2(h)).
  If at most three input primitive polynomials have no common root modulo 3,
  coefficients c_i in {-1,0,1} can make the output nonzero at every residue
  modulo 3, with gain at least min_i G_i/3 and no increase in degree.
status: proved
tier: 0
depends_on: [L3498]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# Paid covering families and primitive odd-content combinations

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3501_paid_covering_families/_proof|_proof]]: A direct case split removes combination loss; literal odd-content combinations preserve degree with an exact paid gain bound.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

**Dependency role.** [[theory/g1_tower/L3498_graded_source_ceiling/_index|L3498 supplies the graded norm and nonzero integer ceiling]].

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|paid prefix construction]] explains the
role and limits of this result in the L527 argument. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/_index|portable evidence]] checks actual lifts,
primitive contents and original-bank controls.

## Roadmap

The stated construction is proved at its recorded standing. Its use in a
cofinal certificate supplier for arbitrary H1 remains open.

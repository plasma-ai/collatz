---
name: theory/g1_tower/L3209_coupled_complete_block_correction
desc: "The full normal-cut correction is weighted total variation, and coupling it to source refinement gives a sufficient block bound."
tags: []
sources: []
id: L3209
statement: |
  At two normal cuts 2n<2m, n>=1, of the same complete carry source,
  with nested certified horizons H_m>=H_n>=1 and guarded charts U_j,
  the unique same-image rational lifts satisfy
  P_m(z)-(q/2)^(m-n)P_n(z)=(3q-2)C(z) and the analogous identity
  for B with D(z), with deg C,deg D<=m-1 and Cf-D=O(q^(n+m)).
  For u_i=2^i*3^(m-i)*[q^i]C, u_-1=u_m=0, the correction cost is
  2*sum_(i=0)^m abs(u_i-u_(i-1)). Put Z_j=B_(H_j)U_j,
  g_j(w)=h_j(Z_j w)/Q_j, S=Z_n^(-1)Z_m, and
  A=norm(S,g_n)/2^(H_m-H_n). Let B be the operator cost of the full
  correction composed with Z_m, divided by Q_m*g_n(w). Then
  abs(A-B)<=C_block<=A+B<=(1+E)A, where E is the same-image correction
  operator from h_n and C_block=sup g_m/g_n. Cofinal product decay
  of A+B contradicts a uniform integer ceiling; a positive-power
  product bound contradicts a subpolynomial integer ceiling, using the
  fixed guarded chart coordinate (3,1) at one original integer.
status: proved
tier: 0
depends_on: [L3200, L3202, L3206]
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:38:54Z
---

# theory/g1_tower/L3209_coupled_complete_block_correction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3209_coupled_complete_block_correction/_proof|_proof]]: Author-recorded proof of the full normal-cut correction is weighted total variation, and coupling it to source refinement gives a sufficient block bound.

***

**Standing.** Author-recorded proof, tier 0; no independent verification
or formal proof is claimed. The [proof](_proof.md) gives the full argument.
This result does not settle L527.

## Statement

At two normal cuts 2n<2m, n>=1, of the same complete carry source,
with nested certified horizons H_m>=H_n>=1 and guarded charts U_j,
the unique same-image rational lifts satisfy
P_m(z)-(q/2)^(m-n)P_n(z)=(3q-2)C(z) and the analogous identity
for B with D(z), with deg C,deg D<=m-1 and Cf-D=O(q^(n+m)).
For u_i=2^i*3^(m-i)*[q^i]C, u_-1=u_m=0, the correction cost is
2*sum_(i=0)^m abs(u_i-u_(i-1)). Put Z_j=B_(H_j)U_j,
g_j(w)=h_j(Z_j w)/Q_j, S=Z_n^(-1)Z_m, and
A=norm(S,g_n)/2^(H_m-H_n). Let B be the operator cost of the full
correction composed with Z_m, divided by Q_m*g_n(w). Then
abs(A-B)<=C_block<=A+B<=(1+E)A, where E is the same-image correction
operator from h_n and C_block=sup g_m/g_n. Cofinal product decay
of A+B contradicts a uniform integer ceiling; a positive-power
product bound contradicts a subpolynomial integer ceiling, using the
fixed guarded chart coordinate (3,1) at one original integer.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/_index|complete-block construction]] explains its role and remaining
arithmetic obligation. Definitions of the full normal-cut norm are in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/definitions|the common conventions]].

## How to verify

Read the proof and run the command on the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/_index|shared exact evidence page]]. Finite checks support the
construction and counterexamples; they do not replace the general proof.

## Roadmap

The complete-block identity and conditional criterion are closed at author standing. The arbitrary-H1 product estimate remains open.

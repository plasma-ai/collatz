---
name: theory/g1_tower/L12560_quadratic_point_selection
title: Quadratic point characters and an adaptive prime bound
desc: |
  Nonsquare discriminants select rational-source escape; finite-field planes and a conditional adaptive-prime estimate retain all coefficient costs.
tags: []
sources: []
id: L12560
statement: |
  Let Phi_m(A)=3^(m-1)(P0(2/3),P1(2/3),P2(2/3))=(a,b,c) for an
  integral normal quadratic. A nonsquare b^2-4ac modulo an odd prime
  implies A(2/3,-C)!=0 for every rational C. For a two-dimensional
  subspace V of F_p^3 with equation sa+tb+uc=0, V contains a nonsquare
  discriminant iff t^2-su!=0. If at most three normal integral forms
  of full weighted norm <=B have images spanning such a discriminant,
  a centered residue combination selects one with norm <=3(p-1)B/2.
  For two independent integer images with coordinate height <=H that
  span a rational plane with primitive normal (s,t,u) and t^2-su!=0,
  let M be any nonzero coordinate of their cross product and
  D=6(t^2-su)M. A suitable prime is at most (2 ceil(log2|D|)+4)^2,
  and |D|<=96H^6. Thus if H=3^(m-1)B and B=2^O(m), adaptive prime
  choice and its integral combination cost at most O(m^2)B. This
  conditional construction does not acquire a priced non-tangent pair.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# Quadratic point characters and an adaptive prime bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12560_quadratic_point_selection/_proof|_proof]]: Nonsquare discriminants select rational-source escape; finite-field planes and a conditional adaptive-prime estimate retain all coefficient costs.

***

The [proof](_proof.md) gives the conventions, complete argument and scope.
This result is used in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/selected_regeneration|the selected-class regeneration sketch]].

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification is claimed. The cofinal selected-price supplier and L527 remain open.

**How to verify.** Read the statement and [proof](_proof.md).

## Roadmap

The stated result is established at author standing. It supplies no cofinal
price bound on one actual positive integer H1 source.

---
name: theory/g1_tower/L12237_modular_value_dual_price
desc: "Freeing the head at fixed value residue gives an exact finite-phase price and a complete dual projection law; order-two phases can still be expensive."
id: L12237
statement: |
  Let Lambda be a rank-r Euclidean lattice, with f(Lambda)=delta Z, delta>0, and intrinsic covector ell. For m>=2, Lambda_m={v in Lambda:f(v) in m delta Z} has index m and dual Lambda*+Z ell/(m delta). If f(u)=delta and 1<=a<m, the complete phase of au+Lambda_m has order m/gcd(a,m), no perpendicular part, and pointwise dual price max_(1<=t<m) dist(ta/m,Z)/dist(t ell/(m delta),Lambda*). For m=2 this is 1/(2 dist(ell/(2 delta),Lambda*)). Under a primitive inclusion Lambda1 in Lambda0 and orthogonal projection P of their spans, Lambda1*=P Lambda0* and ell1=P ell0. The specified actual C63 order-63-to-64 control keeps delta=2^87 and phase order two while the optimal full odd-value coefficient l1 price increases by more than eleven bits.
status: proved
tier: 0
depends_on: ["L11763"]
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T21:03:13Z
---

# theory/g1_tower/L12237_modular_value_dual_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12237_modular_value_dual_price/_proof|_proof]]: Complete author proof and exact scope of L12237.

***

The [proof](_proof.md) gives the author argument and its exact scope.
No independent or formal verification tier is claimed.

## Roadmap

This is a by-product of the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/_index|complete-block original-source sketch]].
It supports exact membership or pricing, while the H1-conditioned
nonroot price remains open. It does not establish a weaker keystone.

## How to verify

Read the proof, including its control restrictions, and run the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/_index|portable exact evidence]].
The evidence checks the declared finite inputs and witnesses; general
statements use the proof rather than numerical extrapolation.

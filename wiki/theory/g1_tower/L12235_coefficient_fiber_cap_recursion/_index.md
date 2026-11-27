---
name: theory/g1_tower/L12235_coefficient_fiber_cap_recursion
desc: "The complete zero-image fiber is a lower-cap contact module multiplied by pz minus two; its block quotient retains odd cap factors."
id: L12235
statement: |
  For E_b(S)=p^D S(2/p,-X) with p>=3 odd and K_N(b) the full integral contact module, ker(E_b|K_N(b))=(pz-2)K_N(b-1). For a block [n0,n1), let R and Rminus be its residual images of K_n0(b) and K_n0(b-1). Then I_n0/I_n1 is isomorphic to R/(p shift-2I)Rminus, so its rank is rank R-rank Rminus. If these ranks equal r, the index is 2^r [R:Rminus]. It need not be a power of two: the actual start x=3, p=3, caps (2,2), block [1,3) has index 28. For nonzero integer C, in common cleared weights multiplication by pz-2 is twice the zero-padded difference map, with l1 bounds 4/m and 4 on a band of m lower coordinates.
status: proved
tier: 0
depends_on: ["L12229"]
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T21:03:13Z
---

# theory/g1_tower/L12235_coefficient_fiber_cap_recursion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12235_coefficient_fiber_cap_recursion/_proof|_proof]]: Complete author proof and exact scope of L12235.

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

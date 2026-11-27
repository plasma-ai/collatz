---
name: theory/g1_tower/L12236_strengthened_head_boundary
desc: "A fixed low head has a strengthened-order tail kernel and a nonzero value character; changing the selected head can sharply reduce coefficient price."
id: L12236
statement: |
  Fix a nonzero integer C. Assume 1<=s<=min b_j and N>=s. The projection of K_N(b) onto its coefficients of z-degree less than s has kernel z^s K_(N-s)(b-s). If f=ev_C E_b and G_s=2^s gcd f_low(K_(N-s)(b-s)) is positive, f modulo G_s is a well-defined character of that head image. A nonzero character forbids zero actual value for every completion. The tail price scales exactly by 2^s in the natural weighted coefficient metric, and its full Gram-adjugate phase is preserved by this padding. In the specified actual C=28 control, a changed head class has a complete coefficient lift below 2^35 whereas every lift of the specified exact-value polynomial costs more than 2^64.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T21:03:13Z
---

# theory/g1_tower/L12236_strengthened_head_boundary

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12236_strengthened_head_boundary/_proof|_proof]]: Complete author proof and exact scope of L12236.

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

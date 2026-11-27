---
name: theory/g1_tower/L12234_complete_block_contact_transition
desc: "Complete integral contacts across arbitrary blocks retain every Taylor term and reconstruct the full kernel before image saturation."
id: L12234
statement: |
  Let F be an integral formal series, p an odd integer at least three, and K_N(b) the full integral kernel of S(z,F)=0 modulo z^N with degree caps b on its Y-coefficient polynomials. For n0<n1, write P=F_<n0 and w=F_[n0,n1). The Hasse expansion S(z,F)=sum_a w^a D_Y^[a]S(z,P) modulo z^n1 gives the complete block row map. Its kernel on K_n0(b), at the final caps b, is exactly K_n1(b). Only terms with a ord(w)<n1 are needed. A linear truncation is not valid without 2 ord(w)>=n1. The retained literal reset and C63 controls reconstruct the direct complete kernels and all frame pivot contents; the corresponding frame images miss 75, 85 and 7 binary index bits.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T21:03:13Z
---

# theory/g1_tower/L12234_complete_block_contact_transition

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12234_complete_block_contact_transition/_proof|_proof]]: Complete author proof and exact scope of L12234.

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

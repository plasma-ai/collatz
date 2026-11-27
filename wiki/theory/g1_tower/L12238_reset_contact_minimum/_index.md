---
name: theory/g1_tower/L12238_reset_contact_minimum
desc: "An actual family has vanishing relative reset mass but an exact growing complete coefficient minimum; direct original-image pricing is cheaper and still unpaid."
id: L12238
statement: |
  Put a=2^20 and, for even d>=8, x_d=a(2^(d+5)-101)/3 and C_d=x_d+1. At degree four, caps (3,3,3,3,3), order eight, every literal source has prefix (a-1,a,0,0,2a,0,0,28a). The minimum complete weighted coefficient l1 price over all nonzero contacts is 8 C_d^2+(25a-16)C_d+23a^2-25a+8, uniquely attained up to sign by the displayed quadratic contact. The full value ideal is 2^49 Z, while the relative real reset mass is 112/(729*2^d-2160), tending to zero. In the full odd-saturated original image, the minimum original norm on the layer v2(content)<49 is 2^18(C_d+b), b=649a+1, attained by plus or minus 2^18(X-b). Its primitive conductor is 31 and its primitive margin is negative.
status: proved
tier: 0
depends_on: ["L12228"]
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T21:03:13Z
---

# theory/g1_tower/L12238_reset_contact_minimum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12238_reset_contact_minimum/_proof|_proof]]: Complete author proof and exact scope of L12238.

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

---
name: theory/g1_tower/L3676_proportional_gap_scalar_stabilizer
desc: Only rational scalar multipliers preserve the five-condition field descent space.
tags: []
sources: []
id: L3676
statement: Let F=Q(t), t^20=2, and let pi have weights 1,1,2,2,2,2 on E={0,3,8,11,15,16}.
  For V={A in F:pi(A t^e)=pi(A)pi(t^e) for e in E minus {0}}, {u in F:uV is contained in V}=Q.
  The integral units among these scalars are only +/-1. Coupled transformations of source
  coordinates and different descent spaces are outside this assertion.
status: proved
tier: 0
depends_on:
- L3667
created: '2026-10-27T19:00:00Z'
updated: 2026-10-27T19:10:06Z
---

# theory/g1_tower/L3676_proportional_gap_scalar_stabilizer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3676_proportional_gap_scalar_stabilizer/_proof|_proof]]: Only rational scalar multipliers preserve the five-condition field descent space. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated scope. No independent review or formal verification is claimed.
The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 defines the five-condition descent space used by the source construction]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-image evidence reconstructs the exact finite checks and countermodels]].
Its finite successes do not establish a cofinal height or shape bound.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient|The actual-image sketch states the remaining index and ordinary-shape obligations]].

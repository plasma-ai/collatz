---
name: theory/g1_tower/pointwise_slack/L8860_unbounded_ternary_floor_edges
desc: |
  Every dyadic clock admits a source-one toll-seven floor edge when the ternary exponent is unrestricted.
tags: []
sources: []
id: L8860
statement: |
  For every integer h>=2 and every integer K>=max(h,3), there are
  infinitely many integers D>=h such that n=(3^D+7)/2^K is a
  positive integer prime to six. The edge 2^K n=3^D*1+7 has exact
  dyadic valuation K and satisfies 7^1000<=2^(951K).
  Consequently an eventual absence of source-one floor edges at high K
  cannot hold without a restriction on D.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T13:12:21Z
---

# theory/g1_tower/pointwise_slack/L8860_unbounded_ternary_floor_edges

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8860_unbounded_ternary_floor_edges/_proof|_proof]]: Every dyadic clock admits a source-one toll-seven floor edge when the ternary exponent is unrestricted.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.



**How to verify.** Read the [complete argument](_proof.md) and the
[[theory/g1_tower/pointwise_slack/evidence/_index|shared exact evidence and its finite coverage]].
The [[research/spine_potential/pointwise_slack/spans|small-source analysis]] explains the role of this
statement and the remaining arithmetic gap.

## Roadmap

The stated argument has no open step at author standing. The generalized
infinite-path exclusion remains open.

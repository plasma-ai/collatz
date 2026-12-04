---
name: theory/g1_tower/pointwise_slack/L8856_tree_diameter_price
desc: |
  Separated leaf positions force a harmonic total of proper subtree diameters in any bounded-arity tree.
tags: []
sources: []
id: L8856
statement: |
  Let a finite rooted tree have between two and R children at each
  internal vertex, R>=2. Associate real positions with its leaves,
  and suppose r selected leaves have pairwise separation at least k>0.
  For each vertex let d_v be the diameter of all positions below it.
  Put l=floor(r/R), H_l=sum_(j=1)^l 1/j and H_0=0. Then
  sum_proper_internal d_v >= k(r H_l-R l)/(R-1), where proper
  internal vertices exclude the root. This holds for arbitrary
  partitions of positions, without interval or balance assumptions.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# theory/g1_tower/pointwise_slack/L8856_tree_diameter_price

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8856_tree_diameter_price/_proof|_proof]]: Complete author argument for L8856.

***

## Statement and standing

The statement above is proved in [_proof.md](_proof.md). This is an
author-recorded proof, tier 0, without independent verification. It
does not prove the generalized infinite-path exclusion.



## How to verify

Read the complete proof and its scope restrictions. The shared
[[theory/g1_tower/pointwise_slack/evidence/_index|evidence entry point]]
checks the retained finite controls and exact identities; its finite
coverage is not a proof of an asymptotic assertion.

## Roadmap

The stated result has no open proof step at author standing. The
[[research/spine_potential/pointwise_slack/_index|research sketch]] keeps
the ordinary-source arithmetic supplier open and explains this result's
role and limitations.

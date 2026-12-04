---
name: theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting
desc: |
  Every internal gcd credit has an exact binary imbalance price and an arbitrary-arity lower bound.
tags: []
sources: []
id: L8855
statement: |
  Let T be a finite rooted tree with at least two positive integer
  leaves and at least two children at each internal vertex. Let sigma_v be the sum
  of leaves below v, g_v the full gcd of its child subtotals, r_v its
  arity, and out(x) the positive part of x prime to six. With base-two
  logs put L=sum_leaves log out(sigma_v), S=sum_proper_internal
  log out(sigma_v), and R_delta=(1+delta)S-sum_internal
  (r_v+delta)log out(g_v), where delta>=0. Then
  R_delta>=(delta/2)S-(1+delta/2)L. For binary T, if
  I=sum_internal log(out(sigma_left)out(sigma_right)/out(g_v)^2),
  then I>=0 and equality holds after adding (1+delta/2)I to the
  right side. These identities and bounds hold prime by prime.
  Consequently primes absent from every leaf core have nonnegative
  total contribution to R_delta. Proper vertices exclude the root
  and leaves. No corresponding assertion about selective prices is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting/_proof|_proof]]: Complete author argument for L8855.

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

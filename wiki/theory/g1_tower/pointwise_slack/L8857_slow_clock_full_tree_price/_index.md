---
name: theory/g1_tower/pointwise_slack/L8857_slow_clock_full_tree_price
desc: |
  All bounded-arity complete fixed-slack tree prices are superlinear on equal-clock slow-clock families.
tags: []
sources: []
id: L8857
statement: |
  Consider any sequence of finite positive integer paths with ordinary
  source M prime to six, positive banks and tolls prime to six,
  2^K_i m_(i+1)=3^K_i m_i+C_i, K_i>=2, and C_i^1000<=2^(951K_i).
  Write B_j=sum_(i<j)K_i, N=B_n, X=2^N m_n and let the affine
  leaves be x_0=3^N M and x_(i+1)=2^B_i 3^(N-B_(i+1))C_i.
  Suppose along the sequence N tends to infinity, k=max_i K_i=o(N),
  and log2 M=O(N). Fix R>=2 and delta>0. For each rooted subtotal
  tree with these leaves and arities 2<=r_v<=R, let g_v be the full
  child gcd and define P_delta=delta log2 X+(1+delta)sum_proper
  log2 out(sigma_v)-sum_internal(r_v+delta)log2 out(g_v).
  Then inf_T P_delta(T)/N tends to infinity. This statement concerns
  the complete price, not a selective certificate or path exclusion.
status: proved
tier: 0
depends_on: [L8855, L8856]
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# theory/g1_tower/pointwise_slack/L8857_slow_clock_full_tree_price

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8857_slow_clock_full_tree_price/_proof|_proof]]: Complete author argument for L8857.

***

## Statement and standing

The statement above is proved in [_proof.md](_proof.md). This is an
author-recorded proof, tier 0, without independent verification. It
does not prove the generalized infinite-path exclusion.

**Dependency roles.**
[[theory/g1_tower/pointwise_slack/L8855_full_tree_prime_accounting/_index|L8855]]
controls all negative gcd credits.
[[theory/g1_tower/pointwise_slack/L8856_tree_diameter_price/_index|L8856]]
forces the superlinear proper-subtotal charge for every tree.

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

---
name: theory/g1_tower/pointwise_slack/L8854_equal_clock_place_separation
desc: |
  Exact equal-clock source fibres, a null exceptional set, and its 2-adic Hausdorff dimension.
tags: []
sources: []
id: L8854
statement: |
  Fix h>=2 and let V(K) count positive integers C prime to six with
  C^1000<=2^(951K). On odd 2-adic banks w, admit clock K>=h when
  C=-3^K*w modulo 2^K, taken in [0,2^K), is counted by V(K), and
  (3^K*w+C)/2^K is odd. For a fixed finite word K_0,...,K_(n-1),
  the normalized Haar measure of odd sources following it is
  product_i V(K_i)/2^K_i. Almost every odd source admits no infinite
  path with K_i eventually at least 68. The set admitting an infinite
  path with K_i tending to infinity has Hausdorff dimension .951 in
  the metric |x-y|_2. For a fixed infinite word with K_i tending to
  infinity and K_n=o(sum_(i<n)K_i), its compatible source set also
  has dimension .951. For a positive ordinary source M prime to six,
  these accepted paths are exactly the positive integer D_i=K_i paths
  with the stated floors and unit banks; their real envelope holds
  with c=1. No exclusion of any specified ordinary source is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:39:39Z
updated: 2026-10-28T11:39:39Z
---

# theory/g1_tower/pointwise_slack/L8854_equal_clock_place_separation

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8854_equal_clock_place_separation/_proof|_proof]]: Complete author argument for L8854.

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

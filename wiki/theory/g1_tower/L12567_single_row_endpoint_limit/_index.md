---
name: theory/g1_tower/L12567_single_row_endpoint_limit
title: Exact single-row endpoint gain and its half-clock limit
desc: |
  Exact single-row endpoint gain and its half-clock limit, with its precise source scope and author-recorded argument.
tags: []
sources: []
id: L12567
statement: |
  On the frozen dyadic source branch of L12566, a native row with
  r=d-a>=1 and [z^r]F^j nonzero modulo three has weighted magnitude at
  least 2^(-gamma*d+min(M_j(r),d+r)-log2(3)*r)/3, where
  M_j(r)=min_{k>r,[z^k]F^j!=0}(k+v2([z^k]F^j)). On the complete half-clock
  word R_j=j(j+3)/2, E_j=1+floor(R_j/2), the maximum of 2^M_j(r)/3^r
  over all eligible r>=1 is 2^93/3^54 for j=1 and 2^11/3^5 for j=2.
  Thus this row-denominator gain is bounded on a literal formal H1 word
  of finite real mass. For an actual positive orbit its first-power gain
  at a deposit r is exactly (C+F_<=r(2/3))/u, where u is the complete
  positive odd cofactor after the next odd run.
status: proved
tier: 0
depends_on: [L12566, L12568]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:08:21Z
---

# Exact single-row endpoint gain and its half-clock limit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12567_single_row_endpoint_limit/_proof|_proof]]: Exact single-row endpoint gain and its half-clock limit, including all quantifiers, costs and scope limitations.

***

The [proof](_proof.md) states all conventions and the argument.

**Dependency roles.** [[theory/g1_tower/L12566_dyadic_source_endpoint_branch/_index|L12566 supplies the dyadic branch and its exact denominators]]; [[theory/g1_tower/L12568_paid_endpoint_certificates/_index|L12568 supplies the finite half-clock maximum and its complete tail coverage]].

**Standing.** Author-recorded, tier 0. No independent review or formal
verification is claimed. This result neither proves nor refutes L527.

**How to verify.** Read the stated argument and its scope. Numerical
witnesses, where used, have their exact replay with
[[theory/g1_tower/L12568_paid_endpoint_certificates/_index|the paid endpoint certificates]].

## Roadmap

The stated proved result is closed at author standing. Its consequence for
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/endpoint_regeneration|the selected-price construction]]
leaves the cofinal actual-H1 estimate open.

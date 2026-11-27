---
name: theory/g0_cycles/L2511_unrooted_opposite_anchor_bound
desc: >-
  L2511: the opposite-degree strict bound fails at an arbitrary root of a primitive literal word.
tags: []
sources: []
id: L2511
statement: >-
  For every rooted primitive cyclic positive word e of length K>=2,
  let E=sum e_i, Q=2^E, D=Q-3^K>0 and
  P_e(X)=sum_i 2^(sum_(j<i)e_j)*X^(K-1-i). If the closed literal
  unit source has minimum at least three, then
   gcd(core Res(X^(K+1)-3Q,P_e), core Res(3X^(K-1)-Q,P_e))<D,
  where core removes only factors two and three.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T17:23:50Z
updated: 2026-10-27T17:23:23Z
---

# theory/g0_cycles/L2511_unrooted_opposite_anchor_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2511_unrooted_opposite_anchor_bound/_refutation|_refutation]]: Argument and exact scope for L2511.

***

The [counterexample](_refutation.md) retains positivity, primitivity,
unit forcing and minimum above three. Only the specified
minimum-discrepancy root is absent. The normalized primitive supplier
remains open.


**Standing.** Author-recorded, tier 0; no independent verification is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/paired_anchors/evidence/_index|exact evidence contract]] supplies the retained witnesses, full command and finite scope. Computation does not prove an unstated uniform bound.

## Roadmap

No mathematical gap remains in this stated result. The [[research/g0_cycles/shared_integer_values/paired_anchors/_index|whole-target sketch]] retains its open strict supplier.

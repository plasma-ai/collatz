---
name: theory/models_computation/L11206_thue_separable_support_price
title: "The support price of an exactly separated Thue twist"
desc: "Exact separation forces quadratic support width; bounded exceptional-row repairs and the specified common-denominator certificate fail."
tags: []
sources: []
id: L11206
statement: |
  For the Thue tape and kernel Gamma of L11178, let n>=3 and let
  0!=lambda in Gamma have support Sigma. If r^E_(J+t+j)=a_t b_j
  for all 0<=t<n and j in Sigma, then |Sigma|>=n+1, every distinct
  support indices differ by at least n-1, and the support width is at
  least n(n-1). Thus no such vector exists at d=ceil(5n/3).
  For d>=n(n-1) and n>=23, the common-denominator sufficient-price
  quantity nu+11-D3 log2(3) is negative for every J>=0, with nu,D3
  as in L11178. This does not bound individual content refunds.
  If d<2n and separation is allowed to fail only on a common set R
  of rows, then |R|>=floor((n-1)/2). This is a row-exception obstruction,
  not a lower bound on the matrix rank of a correction.
status: proved
tier: 0
depends_on: [L11178, L13280]
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# The support price of an exactly separated Thue twist

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11206_thue_separable_support_price/_proof|_proof]]: Exact separation forces quadratic support width; bounded exceptional-row repairs and the specified common-denominator certificate fail.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

The [proof](_proof.md) uses
[[theory/models_computation/L13280_quadratic_source_full_spark/_index|L13280's nonzero square minors]],
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178's full local prices nu and D3]],
a self-contained overlap-free argument and an exact rational quadratic
bound. Periodic clocks need not obey the support-spacing condition.

**How to verify.** The universal proof is algebraic and combinatorial.
The `interval_banks` leg of the
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|shared evidence]] checks the displayed exact
polynomial bound and finite letter-count controls.

## Roadmap

Exact separation and a bounded number of exceptional rows do not supply
the desired short annihilator. A priced structured correction, sums of
separated pieces, or individual wide-vector refunds remain available;
none is excluded by this scoped statement.

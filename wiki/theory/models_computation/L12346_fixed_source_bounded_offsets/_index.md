---
name: theory/models_computation/L12346_fixed_source_bounded_offsets
title: "One ordinary source with bounded offsets at any finite prime depths"
desc: "An infinite positive modified path retains native odd-count normalization, bounded completion and arbitrary fixed local depths, but changes the exact unit offset."
tags: []
sources: []
id: L12346
statement: |
  For every positive odd integer N, K>=2 and H>=1 there exists
  an infinite positive ordinary integer path x0=N using x_(j+1)=x_j/2
  at even states and x_(j+1)=(3x_j+b_j)/2 at odd states, where
  1<=b_j<=B=1+2^K*3^H*(2^(K+1)-1) and b_j=1 mod 2^K*3^H.
  Its first K parity letters equal those of the literal +1 path from N.
  After that prefix its actual parity blocks are 1^K and 1^K0,
  with the optional zero selected by Thue-Morse. The path tends to
  infinity and its parity is not eventually periodic. If o_j is its
  actual odd count and t_j=2^j x_j/3^o_j, then t_j is increasing
  and bounded. More precisely, with q=2^(K+1)/3^K<1 and
  C_K=sum_(r=0)^(K-1)2^r/3^(r+1), its limit is at most
  t_K+(2^K/3^o_K)*B*C_K/(1-q).
  Unit parity Hankel orders are cofinal. At each such order d, put
  M=2d and E=sum_(j<M) e_j b_j X^j/3^o_(j+1), taking the
  summand to be zero at an even step. The contact space over Z_(2)
  defined by deg A,deg P<=d and AE-P=0 mod X^M maps isomorphically
  onto Z_(2)^2 by (A,P) -> (A(2),(N A(2)+P(2))/2^M).
  The construction does not assert b_j=1; it is not a literal Collatz orbit.
status: proved
tier: 0
depends_on: ["L11172"]
created: 2026-10-29T15:55:00Z
updated: 2026-12-09T09:10:34Z
---

# One ordinary source with bounded offsets at any finite prime depths

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12346_fixed_source_bounded_offsets/_proof|_proof]]: Complete author derivation with original source, all denominator and content costs, and exact control boundaries.

***

The [complete author proof](_proof.md) states the full source,
denominator, endpoint and control scope. The
[[research/models_computation/native_source_modules/evidence/_index|shared exact evidence]]
reconstructs its finite tests; these supplement the written proof and
award no independent standing. The
[[research/models_computation/native_source_modules/exact_offset|research argument]]
identifies the remaining useful-price and native-occurrence obligations.

**Dependency roles.** [[theory/models_computation/L11172_native_unit_hankel_orders/_index|L11172 records the finite-field nonrationality and cofinal-Hankel criterion]]; the modified path's interpolation is rederived in the proof.

Author-recorded, tier 0. No uniform source supplier, pillar, whole
conjecture, independently confirmed keystone or independent examination is claimed.

## Roadmap

The stated modified-path counterexample with bounded completion and changed unit offset is closed at author standing (tier 0; no independent review or Lean formalization). Discharging the useful-price and exact-unit-offset native-occurrence obligations in [[research/models_computation/native_source_modules/exact_offset|the exact-offset research argument]] remains open.

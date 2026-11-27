---
name: theory/models_computation/L13110_complete_native_carry_intervals
desc: "Nested rational intervals exactly price every bounded carry on a fixed finite native pair, with odd denominators and near-shift horizon bounds."
tags: []
sources: []
id: L13110
statement: |
  Let N>=0 be an integer, put r=9/8, and let positive ordinary binary-native paths g,a
  survive through N, with g_0=G>a_0=A>0. The intervals
  I_t=[a_t/(g_t+1),(a_t+1)/g_t] are nested. For any positive
  rational theta=u/v with positive integers u,v, the integers c_t=v a_t-u g_t obey
  -v<=c_t<=u for all 0<=t<=N exactly when theta lies in I_N.
  They obey 8c_(t+1)=9c_t+v eta_t-u e_t. Choosing
  theta=a_N/g_N for odd g_N and theta=a_N/(g_N+1) otherwise
  gives 0<theta<1 with odd reduced denominator v<=g_N+1<=r^N(G+1).
  More generally, suppose -1<=a_t-theta g_(s+t)<=theta through N
  with the same original G>A, and set lambda=theta r^(s+k),
  M=N-k, 0<=k<=N. If 0<|lambda-1|(G+1)<1, then a_k is G
  or G+1 when lambda>1, and G-1 or G when lambda<1. In the
  unequal case 8^M divides max(G,a_k). In the equal case
  (lambda-1)r^M G<=1 for lambda>1, and
  (1-lambda)r^M G<=lambda for lambda<1. These are finite-pair
  statements and do not select a smaller surviving source.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T11:04:53Z
---

# theory/models_computation/L13110_complete_native_carry_intervals

[[theory/models_computation/_index|..]]

[[theory/models_computation/L13110_complete_native_carry_intervals/_proof|_proof]]: Full author proof retaining original sources, native guards and the stated scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is claimed. The [proof](_proof.md) establishes the stated
finite and conditional bounds, not E9 or Collatz boundedness.

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/_index|The source-qualified research owner explains the remaining coverage and continuation gaps]].
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/_index|The exact evidence checks the native witnesses, parameter bounds and controls]].

## How to verify

Read the statement and proof, then run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/main.py
```

## Roadmap

The stated bounds are proved at author scope. Universal source coverage,
complete native termination and the separate DEPTH/FAST bridge remain open.

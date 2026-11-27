---
name: theory/models_computation/growing_burst_arithmetic/L8175_bezout_burst_basis
title: "L8175: A signed Bezout basis for every short-burst tape"
desc: "A signed Bezout basis for every short-burst tape."
tags: []
sources: []
id: "L8175"
statement: "Let h>=1, k_0,...,k_h in {2,3}, a_j=sum_{i=1}^j(k_i+1), b_j=sum_{i=j+1}^{h-1}k_i, U_j=2^{a_j}3^{b_j} (0<=j<h), K=sum_{i=0}^{h-1}k_i, D=a_h and I=h(h-1)/2. There is an invertible lower triangular integer matrix B depending only on the tape, with (BU)_j=3^{b_j} and row-j l1 norm at most 13^j. If V is a positive odd integer realizing every native e_i=1 conductor, put X=3^K V and z=(X,U_0,...,U_{h-1}). This vector is primitive. Use (X,BU) at infinity, (X+sum U,U_0,...,U_{h-1}) at two and coordinates at three. Their form product is P=core_3(V)/2^{D+sum a_j}; their joint determinant height is at most (h+1)13^I, with at most 2h+1 distinct forms and determinant product |det B|>=1. Put d=h+1 and Y=3^K V. If P<d^{-d}, the balanced Q=Y P^{-1/d} and delta=(-log P)/(d log Y-log P) satisfy Q>max(H_L^{1/(2h+1)},d^{1/delta}) and H_Q(z)=Q^{-delta}. The condition P<d^{-d} holds eventually along any such infinite tape with fixed V. Direct restriction to the offset line gives product core_3(V)/2^D, losing the factor 2^{sum a_j}; no bound on compatible native exceptions is asserted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T19:52:10Z
---

# L8175: A signed Bezout basis for every short-burst tape

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8175_bezout_burst_basis/_proof|_proof]]: Author proof with all source, content and height qualifications.

***

Let h>=1, k_0,...,k_h in {2,3}, a_j=sum_{i=1}^j(k_i+1), b_j=sum_{i=j+1}^{h-1}k_i, U_j=2^{a_j}3^{b_j} (0<=j<h), K=sum_{i=0}^{h-1}k_i, D=a_h and I=h(h-1)/2. There is an invertible lower triangular integer matrix B depending only on the tape, with (BU)_j=3^{b_j} and row-j l1 norm at most 13^j. If V is a positive odd integer realizing every native e_i=1 conductor, put X=3^K V and z=(X,U_0,...,U_{h-1}). This vector is primitive. Use (X,BU) at infinity, (X+sum U,U_0,...,U_{h-1}) at two and coordinates at three. Their form product is P=core_3(V)/2^{D+sum a_j}; their joint determinant height is at most (h+1)13^I, with at most 2h+1 distinct forms and determinant product |det B|>=1. Put d=h+1 and Y=3^K V. If P<d^{-d}, the balanced Q=Y P^{-1/d} and delta=(-log P)/(d log Y-log P) satisfy Q>max(H_L^{1/(2h+1)},d^{1/delta}) and H_Q(z)=Q^{-delta}. The condition P<d^{-d} holds eventually along any such infinite tape with fixed V. Direct restriction to the offset line gives product core_3(V)/2^D, losing the factor 2^{sum a_j}; no bound on compatible native exceptions is asserted.

## Standing and verification

The [complete argument](_proof.md) is author-recorded, tier 0. No independent review or formal verification is claimed.


The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/_index|shared exact evidence]] checks finite native instances, full coefficients and the stated control failures. It does not establish an infinite-orbit estimate by enumeration. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/main.py
```

## Roadmap

The stated proposition is proved at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/_index|source Hankel sketch]] records its role and the remaining original-height estimate. This result does not prove L529.

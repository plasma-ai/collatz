---
name: theory/models_computation/L7725_automatic_halving_sparse_peels
title: "An automatic halving order with sparse finite peels and full limit"
desc: "For positive n=sum_i b_i 2^i, put p(n)=v2(n) mod 2 and A(n)=sum_i b_(2i+p(n)) 2^i."
tags: []
sources: []
id: "L7725"
statement: "For positive n=sum_i b_i 2^i, put p(n)=v2(n) mod 2 and A(n)=sum_i b_(2i+p(n)) 2^i. The descending lexicographic order R0 on (A(n),n) is synchronous on canonical least-significant-first right-padded binary words, strict, transitive and well founded, with order type omega^2. It contains every even halving edge. Its finite-fibre deletion sets are exactly S_k={n:A(n)<=k}, regular with |S_k intersect [1,X]|<=4k sqrt(X), but their union is all positive integers. It fails the Collatz edge 3->5."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# An automatic halving order with sparse finite peels and full limit

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7725_automatic_halving_sparse_peels/_proof|_proof]]: Author-recorded argument with its exact domain, guards and limitations.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent examination or formal verification is claimed.



**Evidence.** [[research/models_computation/automatic_order_compatibility/return_compatibility/evidence/_index|The shared exact replay]] checks the retained finite
witnesses and controls. It does not independently certify a general theorem.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/return_compatibility/_index|The all-input comparison construction]] remains open; this result
does not settle the Collatz conjecture.

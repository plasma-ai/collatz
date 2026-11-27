---
name: theory/models_computation/L11231_centered_native_filter_price
title: "Complete centered native filters and their inverse-lift price"
desc: "The joint correction module has one centered binary quotient, a complete terminal conductor, and a degree-independent inverse lift preserving primitive source price."
tags: []
sources: []
id: "L11231"
statement: "Put p=243, q=128, R=115, c=371 and lambda=p/q. Let K>=1, L>=0, N=L+K+1, e_0,...,e_(N-1) be binary, and y_0,...,y_N be positive integers with y_i=106 modulo115 and q y_(i+1)=p y_i+R e_i. Set b_i=2y_i+1, h_i=2e_i-1, A_i=y_i+e_i and Z_i=c y_i+q+R e_i. The map from integral U,V of degree at most L to W=(X-1)U+R(X+1)V has kernel (U,V)=(-R(X+1)T,(X-1)T), deg T<=L-1, and image exactly the polynomials of degree at most L+1 with W(1) divisible by230. For any integral W of degree at most L+1 with sum_i w_i h_(i+j)=0 for every0<=j<K, E_j=W(S)b_j/2 is integral for 0<=j<=K, q E_(j+1)=p E_j for0<=j<K and q^K divides E_0; also E_0=W(S)A_0. For a joint image, S_j=U(S)A_j+V(S)Z_j=q E_j/R and q^(K+1) divides S_0. For W(1)=230k the lift V=k, u_0=W(1)/2-w_0, u_i=sum_(j>i)w_j for 1<=i<=L satisfies H_lambda(U)+371H_lambda(V)<=(128/115)H_lambda(W)+|w_0|<=(243/115)H_lambda(W). Every centered W may be lifted after multiplication by230, giving joint value2qE_0 and the same full primitive affine direction at the physical original n=(36y_0-251)/115. Moreover E_0=-17W(1)/2 modulo115, |E_0|<=(y_0+1)H_lambda(W)-||W||_1/2, and y_0 lambda^K |W(lambda)|>||W||_1/2 implies E_0 is nonzero. Clearing the full affine denominator d and content g>0 gives primitive precision at least7K+v2(d)-v2(g) and multiplies the magnitude ceiling by d/g. No uniform bound on a useful W is asserted."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T05:59:25Z
updated: 2026-10-29T06:05:16Z
---

# Complete centered native filters and their inverse-lift price

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11231_centered_native_filter_price/_proof|_proof]]: Exact endpoint algebra and polynomial division give the full conductor and a constant weighted inverse-lift loss.

[[theory/models_computation/L11231_centered_native_filter_price/evidence/_index|evidence/]]: Exact finite endpoint, saturated-kernel, primitive-price and positive-zero checks for L11231.

***

**Conventions.** S is the forward shift, H_lambda(W)=sum |w_i|lambda^i,
and a polynomial of degree at most -1 is zero. All endpoints through y_N
are retained. The affine expression at n holds with the finite digit word
fixed; content means the gcd of both integer coefficients after clearing
their entire common denominator.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary
and complete at the stated finite-source scope. No independent examination
or Lean proof is held. A nonzero formal polynomial may still evaluate to zero.

**Use.**
[[research/models_computation/source_arithmetic_tools/logarithms/joint_filters|The joint-filter argument uses this quotient to locate the actual useful-value gap]].
[[research/models_computation/source_arithmetic_tools/logarithms/centered_slope|The rational-slope repair seeks a uniformly small row whose value is positive]].
The constant inverse-lift cost removes a degree loss in conversion; it
does not bound that row's weighted height.

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11231_centered_native_filter_price/evidence/main.py`.
These finite checks
use all 8190 words of lengths one through twelve and the retained positive
zero fixtures. They test the formulas, not an infinite useful-row theorem.

## Roadmap

The stated quotient, conductor, guards and inverse-lift bound are established
at author standing. A source-sensitive bound for a nonzero selected class
remains open and is outside this claim.

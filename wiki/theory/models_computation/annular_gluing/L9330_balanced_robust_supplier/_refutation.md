---
name: theory/models_computation/annular_gluing/L9330_balanced_robust_supplier/_refutation
title: "A robust comparison at every balanced window"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# A robust comparison at every balanced window

***

## Exact counterexample

Take N=48,d=36 and the word

```text
100000000100000010000100001010010101011011111111
```

The 24 by 24 matrix (e_(k-j))_(24<=k<=47,0<=j<=23) has
determinant -25. Thus no nonzero comparison has degree below 24;
the degree-sum identity of
[[theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy/_index|L9318]] gives
reduced degrees (24,24).

For M=(e_(k-j))_(37<=k<=47,0<=j<=36), let c be the exact
rational 11-entry dual vector in
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|the retained witness assets]]. Direct rational
multiplication gives, with u=2048/2187,

```text
max_j |u^j-(cM)_j| <= 41377340822/2^40
                    < 47021442854/2^40 <= u^48.
```

For every coefficient vector b with Mb=0, therefore,
|B(u)|<=||b||_1 max_j|u^j-(cM)_j|<||b||_1 u^48.
This excludes every robust comparison at this degree, at every
coefficient height. The checker verifies the displayed inequalities
with rational arithmetic; no floating optimization is trusted.
The word has a positive compatible source in y=0 modulo 139, of
531 bits, constructed and replayed as one native integer path.

## A sign repair of the same word

Use B=X^20(1-X^5) and
A=X^20[(1-X^5)(1+X^9)+X^16]. Both evaluate positively at any
0<u<1. This is a true degree-36 comparison, with nonzero dividend
for every positive source. Removing X^20 yields a degree-16
comparison of the first 28 digits; shifting multiplies both cleared
evaluations and the price by Q^20. Hence

```text
Q^48/T_shifted = Q^28/[P^12(P^5+Q^5)].
```

The price exceeds 2^118 for 2187/2048, 2^61 for 243/128 and
2^29 for 9/8. This is unchanged reuse, as
[[theory/models_computation/annular_gluing/L9322_weighted_comparison_price/_index|L9322 requires]],
not a new deposit from a shifted row. The witness refutes the
every-window robust rule only. Eventual or cofinal robust suppliers,
paid pairs, native exclusion, and Collatz termination remain open.

---
name: theory/models_computation/annular_gluing/L9331_one_positive_comparison_supplier/_refutation
title: "One positive coefficient at every balanced window"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# One positive coefficient at every balanced window

***

## An antichain obstruction

The exact 192-digit word in
[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/_index|the witness assets]] has a nonsingular
96 by 96 matrix (e_(k-j))_(96<=k<=191,0<=j<=95). The degree-sum
identity of [[theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy/_index|L9318]]
therefore gives reduced degrees (96,96).

At d=144 the matrix M=(e_(k-j))_(145<=k<=191,0<=j<=144)
has nonzero columns forming an antichain: for every ordered pair
i!=j a retained row index k satisfies M_(k,i)=1 and M_(k,j)=0.
All 145*144=20880 witness indices are checked directly against
the word, without a search or numerical optimization.

Suppose Mb=0 and only b_j is positive. If b_i<0, the row witnessing
M_(k,i)=1, M_(k,j)=0 makes (Mb)_k strictly negative. If there is no
negative coefficient, a nonzero entry in column j also contradicts
Mb=0. Thus no such b exists. Applying the same argument to -b
shows that every nonzero kernel row has at least two coefficients
of each sign. The obstruction includes all monomial shifts and
arbitrary heights.

## Scope and repair

This refutes universal availability of the nonnegative-companion
class in [[theory/models_computation/annular_gluing/L9326_native_comparison_sign_certificates/_index|L9326]],
not every positive realization or real sign certificate. Exact
mixed-sign evaluated pairs on this same word are retained for all
three native ratios. Their Q^192/max(T_1,T_2) exceed respectively
2^196, 2^114, 2^500 for 243/128, 9/8, 2187/2048. The checker
reconstructs a positive source in each native class and replays
it as one integer path, verifying the pair determinant, divisibility
and costs. No such source is spliced into another orbit. Finite paid
pairs do not prove cofinal affordability.

---
name: theory/g1_tower/L3862_sparse_coefficient_product_count/_proof
desc: Proof and exact scope of L3862.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:40:00Z
---

# theory/g1_tower/L3862_sparse_coefficient_product_count/_proof

The [[theory/g1_tower/L3862_sparse_coefficient_product_count/_index|claim card]] states the complete hypotheses and standing.

For every counted tuple, (2^L/product C_i)^(1+t)>=1. Summing this
majorant over all positive integer tuples gives

    Q_m(L) <= 2^((1+t)L) (sum_(n>=1)n^(-1-t))^m.

The decreasing-summand integral bound is sum n^(-1-t)<=1+1/t.
For L>0 choose t=m/(L ln 2). The logarithm of the resulting bound is
L+m log2(e(1+L ln 2/m)). At L=0 every coefficient must equal one.

There are at most floor(K) source choices, binom(N-1,m-1) binary
position choices, and binom(P+1,m+1) choices for the distinct ordered
phases. The latter bound allows any terminal phase, so it remains an
upper bound when p_m=0 is fixed. Multiply by the coefficient count.
Usual binomial bounds binom(n,k)<=(en/k)^k give the displayed asymptotic
form when the linear bounds for P and L are fixed. Empty parameter
classes contribute zero. Their logarithm is interpreted only when the
class is nonempty.

The count deliberately forgets coprimality and divisibility conditions;
forgetting them only enlarges it. No factor 2^-N may be appended without
a separate residue estimate. A small finite configuration set can still
contain the required residue zero. The bound has no ordinary-integer
orbit conclusion by itself.

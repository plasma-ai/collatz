---
name: theory/g1_tower/L10459_positive_nonrational_source_control/_proof
title: Proof of a positive nonrational series with a fixed negative dyadic value
desc: Bounded positive digits and nonrational ternary reduction coexist with exact source capture, forcing the full escaping-price exponent.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Proof of a positive nonrational series with a fixed negative dyadic value

This proves [[theory/g1_tower/L10459_positive_nonrational_source_control/_index|L10459]] at author standing.
The parity choice makes every $y_l-c_l$ even, so all states are
integers. Telescoping the recurrence gives
$$
 -3=\sum_{l<N}c_l(2/3)^l+(2/3)^Ny_N.
$$
The remainder tends to zero in $\mathbb Q_2$, proving the dyadic value.
Over the reals the positive series converges and is at most
$2/(1-2/3)=6$.

A rational series over $\mathbb F_3$ has an eventually periodic
coefficient sequence. Here the two residues identify the actual
digits one and two, so rationality of the reduction would make the
integer digit sequence eventually periodic. Then $F$ would be a
rational function over $\mathbb Q$ with denominator dividing
$1-z^p$ for some positive $p$, after a finite initial part. At $2/3$
this denominator is nonzero, and the rational value would agree in
both completions. It cannot be both positive and $-3$.
Thus the reduction is nonrational.

The contact condition means
$Q_0+\sum_{j=1}^4 Q_jF^j$ has all coefficients below $N$ zero.
It has integral coefficients, so its value at $2/3$ has dyadic
valuation at least $N$. Hence the nonzero integer $I$ is divisible
by $2^N$ and $|I|\geq2^N$.

Write $q$ for the concatenated coefficients of $Q_1,\ldots,Q_4$.
Since $0<2/3<1$ and the coefficients of $F^j$ are positive, truncation
and the triangle inequality give
$|Q_0(2/3)|\leq6^4\|q\|_1$.
Also $\sum_{j=1}^4 3^j|Q_j(2/3)|\leq3^4\|q\|_1$.
Combining these estimates proves the stated lower bound.
Its leading exponent is $N/n-\log_2 3$, leaving no fixed positive
improvement at either named contact.

This is not a literal ordered even-letter series: because every
coefficient is positive, a literal word would have at least one even
letter at every odd coordinate, forcing its coefficient at coordinate
$l$ to be at least $2^l$. Already $c_2=2<4$. The example therefore
refutes the generic supplier, not a supplier using the full staircase.

---
name: theory/models_computation/growing_burst_arithmetic/L8179_paid_positive_quadratic/_proof
title: "Proof of L8179"
desc: "Complete author argument with native source and height qualifications."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Proof of L8179

***

Write s_i=2^{C-b_i}r_i. The determinant hypothesis means that r_1 and
r_2 have no common real root, including the case of a constant row.
Therefore Q=s_1^2+s_2^2 is positive on R. Each s_i(V) is an integer
multiple of 2^C, even when b_i is negative, so v_2(Q(V))>=2C.

The coefficient one-norm is submultiplicative. Hence

\[
\|Q\|_1\le \sum_i(2^{C-b_i}H_i)^2
\le 2^{2C-2\min_i G_i+1}. \tag{1}
\]

For a positive integer V, every monomial 1,V,V^2 is at most V^2.
Thus 0<Q(V)<=||Q||_1 V^2. Combining this with Q(V)>=2^{2C}
and taking logarithms proves both claimed inequalities.

If g is the positive gcd of the three coefficients, the primitive
polynomial Q/g has certificate 2C-v_2(g) and height ||Q||_1/g.
The net gain changes by log_2(g)-v_2(g), exactly the logarithm of
the odd part of g. No content may be omitted before this calculation.

## Exact original pullback

In a native burst chart V=(n_0+1)/2^{k_0}, write
Q(X)=C_2X^2+C_1X+C_0. Its integer pullback is

\[
2^{2k_0}Q((n_0+1)/2^{k_0})
=C_2n_0^2+(2C_2+2^{k_0}C_1)n_0
 +C_2+2^{k_0}C_1+2^{2k_0}C_0.
\]

All three coefficients and their common content remain in its price.
The same original supplies both rows. Two independent polynomial kernel
vectors whose affine images are proportional do not meet the determinant
hypothesis. Squaring two rows that share the source root does not repair
nonvanishing. This construction instead replaces the choice of which
independent row is nonzero by an everywhere-positive degree-two form.

## Scope

The statement is elementary integer arithmetic and transports to other
affine maps. It gives no map-specific height gain. Its use in the
rectangular construction needs two independent images with large paid
gain at the same original and order. That input is open. In particular,
the result does not exclude the positive cycles of 3x-1 or 5x+1.

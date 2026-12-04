---
name: theory/models_computation/annular_gluing/L12838_nonlinear_source_comparisons/_proof
title: "Nonlinear source dividends and affordable comparison rows: argument"
desc: "Exact author-recorded argument, controls and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Nonlinear source dividends and affordable comparison rows: argument

***

## Integral source dividend

An actual prefix gives

\[
P^N Y+R\sum_{i<N}e_i P^{N-1-i}Q^i=Q^N y_N.
\]

Thus F_N(Q/P)=-PY/R modulo Q^N in the ring localized at odd integers.
Both P and R are odd. Substitute this congruence into Psi and multiply
by R^k P^d. The result is the integral polynomial D(Y), divisible by
Q^N. The triangle inequality gives the cost T, and Y^j<(Y+1)^k for
0<=j<=k makes the bound strict when Psi is nonzero. A nonzero dividend
has absolute value at least Q^N. This is the claimed source price.

The use of an ordinary integer source is essential: a divisible nonzero
rational or 2-adic value has no such Archimedean lower bound. A separate
compatible source for each word cannot supply successive returns of one
original.

## Short rows without a root guard

Let n=(k+1)(d+1)>N. Every entry in the matrix of the truncated
coefficients of Psi(X,F_N(X)) is at most M=(N+k)^(k-1) in absolute
value. This follows by counting compositions in coefficients of F_N^j.
Choose

\[
H=(nM+1)^{\lfloor N/(n-N)\rfloor+2}.
\]

The (H+1)^n vectors in {0,...,H}^n have at most (nMH+1)^N images.
The first count is larger, since H^(n-N)>(nM+1)^N. Two vectors
collide, producing a nonzero integral row of Euclidean norm at most
H sqrt(n).

If every A_j(Q/P)=0, divide every A_j by the primitive polynomial
PX-Q. Gauss's lemma keeps the quotient coefficients integral. Its
nonzero constant term preserves the order of vanishing at X=0.
For any nonzero coefficient polynomial C with coefficient vector c,

\[
\|(PX-Q)C\|_2^2=(P-Q)^2\|C\|_2^2
+PQ\left(c_0^2+c_{\rm last}^2+\sum_j(c_j-c_{j-1})^2\right)
>\|C\|_2^2.
\]

Repeated common division terminates, does not increase total norm, and
leaves a nonzero evaluated D. Pad the coefficients to the original degree
d. Their total l1 norm is at most nH, so

\[
T\le nH P^{d+k},\qquad Q^N/T\ge Q^N/(nH P^{d+k})\longrightarrow\infty.
\]

For fixed k and theta, H is polynomial in N. The allowed theta interval
is nonempty exactly when P<Q^(k+1). For k=2, theta=3/8 works for
9/8, 243/128 and 2187/2048. The proof supplies no root guard.

## Nonlinear example and control

For the actual source Y=198535, word 101011011, N=9 and d=3, use

\[
\Psi=-2X^3+(1+X+3X^3)Z+(-1-X+X^2)Z^2.
\]

Its cleared dividend is -64881Y^2-26217Y-1024 and T=185434. It has
no positive real root, no root modulo 3 and nonsquare discriminant
421578513. The price squared is 67108864/92717. Nonsquare rational
specialization of the discriminant also shows that this polynomial is
not a product of rational linear factors over Q(X).

For any actual source, (Y+1)^k T<Q^N forces D(Y)=0 for every row.
The positive 3/2 ceiling path beginning at Y=1 is an infinite integer
control: every sufficiently affordable row vanishes there. Cheapness
alone therefore gives no ratio-independent exclusion. Pure X shifts
multiply D,T and Q^N by the same power of Q and leave prices unchanged.
All native-cycle controls and the rational alternating member -8/17
are retained in the executable evidence.

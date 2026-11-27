---
name: theory/g0_cycles/L2987_cyclic_shadow_floor_bounds/_proof
desc: "Explicit lower and upper heights for rational cyclic shadows cover only their stated ordinary floor premises."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2987_cyclic_shadow_floor_bounds/_proof

***

## Cyclic heights

For a rotation beginning at phase \(i\), let \(B_0=0\) and let \(B_j\)
be the sum of its first \(j\) positive exponents. Cyclic composition gives

\[
D x_i=S_i,\qquad
S_i=\sum_{j=0}^{K-1}3^{K-1-j}2^{B_j},\qquad D=2^A-3^K>0.
\]

Since \(B_j\ge j\),

\[
S_i\ge\sum_{j=0}^{K-1}3^{K-1-j}2^j=3^K-2^K.
\]

This proves \(x_i\ge Y>0\), including both cyclic seams. Multiplying the
actual rows and dividing by \(3^K\prod_i x_i\) gives

\[
e^\Lambda=\prod_i\left(1+\frac1{3x_i}\right)
\le\left(1+\frac1{3m}\right)^K.
\]

Solving the inequality gives \(m\le C\).

## The exact floor scope

If \(Y\ge1\), all labels are at least one. Hence the next row gives
\(3x_i+1=2^{a_i}x_{i+1}\ge2^{a_i}\).
For an ordinary source, \(L\) consecutive one-exponents give

\[
x_{i+L}+1=(3/2)^L(x_i+1).
\]

The terminal label is odd, so \(2^{L+1}\mid x_i+1\); positivity gives
\(x_i+1\ge2^{L+1}\). A rational shadow meets this last *real inequality*
whenever \(Y+1\ge2^{L+1}\). This does not assert the divisibility or
integrality of that shadow. If a model is also required to obey a strict
verified-range premise \(m>X\), the sufficient condition is \(Y>X\).
The word \((2)\), with \(Y=m=C=X=1\), disproves the non-strict substitute.

For any specified finite list of these floors, an upper comparison
\(C<H\), and a verified-range comparison \(Y>X\), a rational shadow
satisfying those comparisons is a model of those real premises and the
exact affine rows. It defeats a contradiction derived from *only those
premises*. It says nothing about an additional congruence, repeated-block
floor, selected minor, or ordinary-source assumption.

## Native signs and clearing

The proof uses positive multiplier-three unit forcing. Replacing the
forcing by \(-1\), or replacing three by five, changes the numerator
formula and the product identity. Literal positive clearing by \(q\)
replaces \((x,1)\) by \((qx,q)\); the one-run expression becomes
\(qx+q\), not \(qx+1\). The evidence retains the native rows in those
controls. No nonzero ordinary minor is assigned a subunit native norm.

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/limits|The exact repetition example]] shows why these floors do not exhaust even the elementary repeated-block conditions.

---
name: theory/g1_tower/L12294_bounded_digits_same_order_repair/_proof
title: "Bounded evaluation digits leave a same-order integral contact repair: proof"
desc: "Each original image coordinate has an explicit short integral digit section, and native membership is exactly its capped mixed residual repair."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T15:55:00Z
---

# Bounded evaluation digits leave a same-order integral contact repair: proof

***

This proves [[theory/g1_tower/L12294_bounded_digits_same_order_repair/_index|L12294]] at author standing.

The image of \(b\mapsto3^D b(2/3)\) on integral polynomials
of degree at most \(d\) is \(3^{D-d}\mathbb Z\): the coefficient
weights have this gcd. Write \(u=I/3^{D-d}\). For \(a=d,d-1,\ldots,1\),
choose the unique \(b_a\in\{-1,0,1\}\) satisfying
\(b_a2^a\equiv u\pmod3\), and replace \(u\) by
\((u-b_a2^a)/3\). Set \(b_0\) to the final integer.
The recursion gives
\[
I=\sum_{a=0}^d b_a2^a3^{D-a}.
\]
Consequently
\[
\left|b_0-\frac{I}{3^D}\right|
 \le\sum_{a=1}^d(2/3)^a<2,
\]
which proves both asserted strict bounds, including \(d=0\).

For the native tuple, its individual evaluation lattice is
\(\mathbb Z\times(3\mathbb Z)^4\). Apply the construction to get
\(B=(B_0,\ldots,B_4)\) with the prescribed five coordinates.
If \(Q\) has the same image, every \(Q_j-B_j\) vanishes at
\(2/3\). The primitive integer polynomial \(3z-2\) divides it
in \(\mathbb Z[z]\): division holds over \(\mathbb Q[z]\), and
Gauss's lemma preserves the integer quotient. Degree drops by one.
Thus all integral tuples with that image are precisely
\[
Q_j=B_j+(3z-2)R_j,
\qquad \deg R_0\le n-2,\quad\deg R_j\le n-3\ (j\ge1).
\]
Substituting \(F\) proves the contact equivalence in the statement.
Here division by \(3z-2\) is in \(\mathbb Q[z]/(z^N)\), where
the constant coefficient is invertible. The requirement is that the
right side belong to the image of the **integral capped** map
\(R\mapsto\sum R_jF^j\bmod z^N\). Being an integral formal jet
alone does not establish this membership. This is the exact same-order
kernel and cokernel distinction in
[[theory/g1_tower/L12290_native_image_jet_cokernel/_index|L12290]].

The finite witness in
[[theory/g1_tower/L12295_filtered_native_image_witness/_index|L12295]]
has a digit price of 56 but a failed contact at \(z^{30}\). A retained
integral correction of price 2238 before multiplication by \(3z-2\)
restores a contact of price 2560. Neither correction price is asserted
to be minimal. The remaining construction must choose an escaping image
jointly with a cheap solution of this inhomogeneous system; changing a
representative of a fixed image does not change its original value.

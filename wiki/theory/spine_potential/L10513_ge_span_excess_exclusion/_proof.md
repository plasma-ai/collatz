---
name: theory/spine_potential/L10513_ge_span_excess_exclusion/_proof
title: "Finite span exclusion for binary source forms"
desc: "Finite span exclusion for binary source forms."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Finite span exclusion for binary source forms

For $P(X)=\sum_{i=0}^d c_iX^i\in K$ put
$Y_j=\sum_i c_i y_{i+j}$. Subtracting the literal recurrences gives
$qY_{j+1}=pY_j$ for $j<s$. Coprimality gives $q^s\mid Y_0$ in
$\mathbb Z$. Moreover $y_i+1\le\rho^i(y_0+1)$, so

$$|Y_0|\le H(P)(y_0+1)V_d.$$

Thus a form below the stated threshold has $Y_0=0$. If the last minimum
is below it, such forms span $\ker_{\mathbb Q}H$. The vector
$(y_0,\ldots,y_d)$ belongs to the row space of $H$; write
$y_i=\sum_{j<s}\lambda_j e_{i+j}$.

Put $F(z)=\sum e_jz^j$, $Y(z)=\sum_{i=0}^d y_i z^i$,
$L(z)=\sum_{j<s}\lambda_jz^{s-1-j}$, and let $N$ be the part of $LF$
of degree below $s-1$. The row-space identity gives
$z^{s-1}Y=LF-N\pmod {z^{d+s}}$. The state recurrence gives
$(q-pz)Y=qy_0+RzF\pmod {z^{d+1}}$. Consequently

$$B F-A=0\pmod {z^{d+s}},\quad
B=(q-pz)L-Rz^s,\quad A=(q-pz)N+qy_0z^{s-1}.$$

Here $\deg B\le s$, $\deg A<s$, and, with $\sigma=q/p$,
$B(\sigma)=-R\sigma^s\ne0$ and $A(\sigma)/B(\sigma)=-py_0/R$.
The coefficients of degrees $s,\ldots,s+d-1$ in $BF$ give a nonzero
kernel vector for $G$, after reversing the coefficients of $B$. This proves
the rank conclusion and its contrapositive. No assertion $B(0)\ne0$ is used.

For the height bound choose $k$ independent rows and $k$ pivot columns.
Let $M$ be the largest absolute $k$-minor of those rows. For every free
column Cramer's rule supplies an integer kernel vector: its free coordinate
is the pivot determinant and its pivot coordinates are replacement minors.
These $d+1-k$ vectors are independent and have height at most $M$.
Border a binary $k$-square matrix with a row and column of ones, with
remaining block $1-2A$. Its determinant has magnitude $2^k|\det A|$.
Hadamard on this sign matrix proves $M\le(k+1)^{(k+1)/2}/2^k$.
For rank zero the coordinate vectors suffice.

The proof uses one ordinary integer source for divisibility. The universal
minor bound is superexponential in $s$ and does not supply an affordable
last minimum at arbitrarily large scales.

**Verification.** Author-recorded argument; finite checks do not constitute independent verification.

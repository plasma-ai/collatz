---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/boundary_tools
title: "Boundary certificates and free-coordinate Mahler control"
desc: "Primitive index polynomials and one shifted origin block certify specialization without a generic rational lower bound."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Boundary certificates and free-coordinate Mahler control

***

These author-recorded arguments support the boundary branch of the
[integral-selection sketch](_index.md). They concern finite polynomial
vectors, not real versus two-adic infinite sums.

## The primitive index polynomial

Let $K=\ker_{\mathbb Q[Y]}T$ of rank $r=n+1$. Its quotient is
isomorphic to the polynomial image of $T$, hence is torsion-free and
free over $\mathbb Q[Y]$. Thus $K$ is a direct summand. Choose a primitive
integer polynomial Pluecker vector $\omega$ of $K$, with polynomial
and integer content removed. It is nonzero at every rational point.
For an independent integral family $S$, Gauss divisibility gives

$$\bigwedge S=g_S\omega,\qquad g_S\in\mathbb Z[Y].$$

For completeness, write the rational proportionality factor as a reduced
fraction of integer polynomials. Its denominator must divide every
coordinate of $\omega$; primitive polynomial and integer content exclude
such a denominator. This justifies integrality of $g_S$.

At $q=8/9$, the family drops rank precisely when $9Y-8$ divides $g_S$.
If $g_S=Y^a h$ with $h(0)\ne0$, multiplicity $m$ at this point forces

$$8^m\mid h(0),\qquad9^m\mid\operatorname{lc}g_S.$$

Thus $v_2(h(0))\le2$ or $v_3(\operatorname{lc}g_S)\le1$ suffices for
full rank. These are sufficient tests, not existence theorems. An
unqualified sum of root valuations would omit coefficient content:
$2(Y+2)$ has constant valuation two but its only root has valuation one.
The elementary divisibility argument avoids that error. The rational
point in homogeneous coordinates is $[8:9]$.

Use the shifted columns $J$ of
[[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_index|L9950, whose origin block is unimodular]].
Let $\Delta=\det T[:,J]$ and $G$ be the primitive gcd of all maximal
minors. Since $\Delta(0)=1$, also $G(0)=\pm1$. Complementary minors give

$$\det S[:,J^c]=\pm(\Delta/G)g_S,\qquad(\Delta/G)(0)=\pm1.$$

The lowest nonzero coefficient of this one free minor has exactly the
same valuation at two as $h(0)$. Its leading valuation at three also
agrees with that of $g_S$ when $\operatorname{lc}\Delta=\pm1$.
Without this extra condition, a sampled-minor gcd only gives an upper
bound for the leading valuation; it is not the exact index polynomial.

The fixed columns $1,\ldots,n$ cannot replace the shifted choice:
at $n=2$, word $00100$, their constant block is
$\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$.
Nor is the row-normalized matrix at infinity always rank one: for
$n=3$ and the all-one word its leading rows have their unique ones in
columns $6,6,0$ and have rank two. The elementary mod-three certificate
uses neither claim.

## Free coordinates and Mahler measure

For a vector polynomial define

$$\log M(R)=\int_0^1\log\|R(e^{2\pi it})\|_2\,dt.$$

For any nonzero integer minor $\Delta=\det T[:,J]$, Hadamard and the
Cramer identity on the unit circle give

$$
\|R\|_2\le\|R_{J^c}\|_2(1+A_n/|\Delta|),\quad
|\Delta|\le n^{n/2},\quad
A_n=n(n-1)^{(n-1)/2}\sqrt{n(n+1)}.
$$

Indeed the adjugate has operator norm at most
$n(n-1)^{(n-1)/2}$ and the free block has operator norm at most
$\sqrt{n(n+1)}$. Integrate the logarithm and use $M(\Delta)\ge1$:

$$M(R)\le\sup_{|y|=1}\|R_{J^c}(y)\|_2\,(n^{n/2}+A_n).$$

For integral $R$ of degree at most $D$, scalar coefficient estimates
$|[Y^j]R_k|\le\binom Dj M(R_k)\le\binom Dj M(R)$ imply

$$\|9^D R(8/9)\|_\infty\le17^D M(R).$$

Exact division by a nonzero integer polynomial $g$ divides vector Mahler
measure by $M(g)\ge1$. Thus primitive polynomial division never raises
this measure. This still does not pay the degree of a reduced family.
If free-coordinate height is $2^{o(n^2)}$ and $D=\theta n^2+O(n)$,
the sufficient threshold is

$$\theta<\frac{120-68\log_2 3}{\log_2 17}.$$

The coefficient-height threshold instead has $\log_2 9$ in the denominator.
Both retain the full original prefix. Neither is a degree bound.

## What the boundary image bound does supply

[[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_index|L9950 charges the actual origin index]].
An HNF basis of its full-rank image has entries at most $I_D$. At the
origin the dependent coordinates obey a consecutive-sum recurrence of
length $\ell\in\{1,2,3\}$. The inverse series
$(1-Y)/(1-Y^\ell)$ has coefficients $0,1,-1$. At most two free boundary
coordinates enter each dependent coordinate. Hence this image basis has
full constant-vector height at most $2I_D$.

This is a bound on constants. The integer polynomial vectors lifting
those constants can be much more expensive, as the explicit quotient
counterexample in [limits](limits.md) shows. A small nonunit index and
small real representatives do not settle the needed arithmetic lift.

---
name: theory/g1_tower/L3514_modular_prescribed_source_lattice/_proof
title: Evaluated-contact lattices with a prescribed coefficient — proof
desc: A homomorphism to a cyclic dyadic group and an adjacent-column identity give the exact lattice index and prescribed-coordinate projection.
tags: []
sources: []
created: 2026-10-27T13:47:48Z
updated: 2026-10-27T13:47:48Z
---

# Evaluated-contact lattices with a prescribed coefficient — proof

***

All the $P_i$ have integer coefficients, $x$-degree at most $L$,
and $P_i(x,f(x))=O(x^{L+1})$. Thus $V_i(z)=p^LP_i(q,z)$ is
integral and $V_i(f(q))$ is divisible by $2^{L+1}$ in
$\mathbb Z_2$. To compute this value modulo $2^\nu$, use only
$f_n$ for $n<\nu$: every omitted term has valuation at least
$\nu$, and evaluation of an integer polynomial preserves that
congruence.

The image of the homomorphism

$$\mathbb Z^{m+1}\longrightarrow\mathbb Z/2^\nu\mathbb Z,
\qquad a\longmapsto\sum_i a_i r_i$$

has size $2^\nu/\gamma$, where
$\gamma=\gcd(2^\nu,r_0,\ldots,r_m)$. Its kernel is exactly
$\Lambda$, proving the index formula and the evaluated order of every
source in it. The formal contact remains at least $L+1$; no larger
formal order follows from this calculation.

For the surjective projection, set $j=L-d$. The assumed range makes
both $(1,j)$ and $(1,j+1)$ available correction columns. Direct
subtraction of their numerator truncations gives

$$pV_{1,j+1}(z)-2V_{1,j}(z)=2^{L+1}f_d.$$

The right side has exactly valuation $L+1$. Every correction column
has valuation at least $L+1$ when evaluated at $f(q)$. Consequently
their residues generate precisely the multiples of $2^{L+1}$ modulo
$2^\nu$. The base residue $r_0$ is such a multiple. For any integer
$c$, a correction therefore solves
$\sum_{i>0}a_i r_i=-cr_0\pmod{2^\nu}$. This proves the prescribed
projection is all of $\mathbb Z$, as well as the simplified index.

This argument can use a correction coefficient of size comparable to
$2^{\nu-L-1}$. Its existence is therefore not a cheap-lift theorem.
The original integer ceiling still requires a nonzero evaluated bank
value to have absolute value at least its certified divisor. Both
offset signs and multiplier five retain that requirement.

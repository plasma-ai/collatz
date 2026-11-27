---
name: theory/g1_tower/L3496_full_coefficient_norm/_proof
title: Full coefficient norm and aligned nonlinear squares — proof
desc: |
  Exact norm, content, valuation and root accounting for actual polynomial lifts.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Full coefficient norm and aligned nonlinear squares — proof

Write $C(q,Z)=\sum c_{jk}q^jZ^k$. Its evaluated coefficient of $Z^k$
is $\sum_j c_{jk}2^jp^{L-j}$, an integer. The triangle inequality gives

$$
\|p^LC(2/p,Z)\|_1\le W_L(C).
$$

For $N\ge1$ and $\deg_Z C\le D$, it follows that
$|R(N)|\le N^D W_L(C)$. If $g=\operatorname{content}(R)>0$ and $z=R/g$
has no positive integer root, then $z(N)$ is a nonzero integer. A certified
order $k\le v_2(z(N))$ therefore gives

$$
2^k\le |z(N)|\le N^D W_L(C)/g.
$$

This proves the integer ceiling for either offset sign. The common integer
$N$ is essential when the ceiling is used along many prefixes. Finite
realizers can instead supply a different ceiling for each prefix.

For the numerator comparison, suppose
$C=\sum_{k=1}^D(-e)^kA_kZ^k-B$ and
$B=[\sum A_kf^k]_{0..L}$, with $f_n\ge0$. Then

$$
W_L(C)=\sum_kD_L(A_k)+D_L(B),\qquad
D_L(B)\le\sum_kD_L(A_k)F_L^k.
$$

The second inequality follows by expanding each convolution, taking
absolute values, and allowing all terms in the product of the finite
nonnegative sums. Since $1+F^k\le(1+F)^k$ for $k\ge1$, the comparison in
the statement follows. Only a finite $F_L$ is used. The actual signed
coefficients of $B$ may be much cheaper than that upper bound.

For products, the weight of $q^{i+j}$ is exactly the product of the two
weights:

$$
2^{i+j}p^{L_1+L_2-i-j}=(2^ip^{L_1-i})(2^jp^{L_2-j}).
$$

The convolution triangle inequality, summed also over the $Z$ exponents,
proves

$$
W_{L_1+L_2}(C_1C_2)\le W_{L_1}(C_1)W_{L_2}(C_2).
$$

In particular $W_{2L}(C_1^2+C_2^2)\le W_L(C_1)^2+W_L(C_2)^2$.
The constant coefficients are included; no new real partial-sum factor is
needed at degree $2L$.

For the primitive square construction put $w_i=W_L(C_i)/g_i$ and
$k=\max(k_1,k_2)$. Let $T$ be a positive common multiple of $g_1,g_2$ and set

$$
S=T^2\sum_{i=1}^2\left(2^{k-k_i}C_i/g_i\right)^2.
$$

Every coefficient of $S$ is integral. Its evaluated polynomial is

$$
R_S=T^2\sum_{i=1}^2\left(2^{k-k_i}z_i\right)^2,
$$

and its norm is at most

$$
W_{2L}(S)\le T^2 2^{2k}(G_1^{-2}+G_2^{-2}).
$$

With exact finite orders, the values inside the two squares are both
$2^k$ times odd 2-adic integers. Each odd square is $1$ modulo $8$, so

$$
v_2(R_S(\alpha))=2v_2(T)+2k+1.
$$

Let $h=\operatorname{content}(R_S)$ and $h_{\rm odd}=h/2^{v_2(h)}$.
After full primitive division its gain is exactly

$$
G_S=\frac{2^{v_2(R_S(\alpha))}h_{\rm odd}}{W_{2L}(S)}.
$$

Since $h$ is divisible by $T^2$, the numerator is at least
$T^2 2^{2k+1}$. This proves

$$
G_S\ge\frac{2}{G_1^{-2}+G_2^{-2}}\ge\min(G_1,G_2)^2.
$$

When the input orders are certified lower bounds only, both summands have
valuation at least $2k$; the same argument gives numerator $1$ in the
harmonic bound, including when one or both evaluated values are zero.
Here $G_S$ may use the certified primitive order obtained from the raw
lower bound after dividing the full content. If this lower bound is
negative, order zero is still valid and only strengthens the inequality.

A positive integer root of $R_S$ would make a sum of two ordinary real
squares vanish. Both $z_i$ must then vanish there. Thus no common positive
integer root of the inputs implies none for the square. The contact
statement follows by squaring the two formal residuals.

For exact input orders the operation loses no efficiency per degree:
$G_S^{1/(2D)}\ge\min_i G_i^{1/D}$. This is not a growth theorem: repeated
squaring also doubles the degree. A supplier of cheap changing input
polynomials remains necessary for a cofinal contradiction.

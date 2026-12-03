---
name: research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information
desc: |
  The offset law of a fair gap word on Z_3, its digit informations J_h and
  their rules: convexity, unit invariance, the bound J_h(A + B) <= J_h(A) J_h(B)/2
  for independent summands, monotonicity for the stationary law, the linear
  ternary entropy inequality and the prefix product bound.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T22:38:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 2: The random offset law and elementary information.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

Let $g_i$ be independent, with $\mathbb P(g_i=e)=2^{-e}$ for integers $e\ge1$.
Write

$$
L_r=\sum_{i=1}^rg_i,\qquad
Y_r=\sum_{i=1}^r3^{i-1}2^{-L_i}.
$$

The series $Y_\infty$ converges in $\mathbb Z_3$. Its law is denoted by $\mu$,
and its density on $G_r=\mathbb Z/3^r\mathbb Z$ relative to uniform measure by
$\rho_r$. Thus $\langle \rho_r\rangle_r=1$, and the family of densities is
projective. The series also converges almost surely as a positive real series:
subadditivity of the square root gives

$$
\mathbb E\sqrt{Y_\infty}
\le\sum_{i\ge1}3^{(i-1)/2}(\mathbb E2^{-g_1/2})^i
=\frac1{2\sqrt2-1-\sqrt3}<11.
\tag{1}
$$

The real and ternary variables below use the same gap sequence.

For a law $\nu$ on $\mathbb Z_3$, let $J_h(\nu)$ be the average chi-square
information in digit $h$ conditional on digits $1,\ldots,h-1$. If
$p=(p_0,p_1,p_2)$ is a conditional digit law, its information is
$\chi^2(p\Vert U_3)=3\sum p_i^2-1$. Zero-mass parents contribute zero. Put

$$
J_h=J_h(\mu),\qquad I_s=J_{s+1},\qquad
E(m)=\sum_{s\ge m}I_s.
$$

**Lemma 2.1 (Ternary information rules).** The functional $J_h$ is convex under
mixtures, is invariant under unit affine maps, and satisfies $0\le J_h\le2$. For
independent $A,B\in\mathbb Z_3$,

$$
J_h(A+B)\le\tfrac12J_h(A)J_h(B).
$$

For the stationary law above, $J_{h+1}\le J_h$.

*Proof.* Convexity is the perspective inequality for chi-square: equivalently,
compare the fine law to the uniform lift of its own coarse marginal and use
joint convexity of chi-square divergence. A unit affine map permutes parents and
permutes the three children within each parent.

For convolution, condition on both lower residues of $A$ and $B$. Their
next-digit laws are independent; the carry in addition is a fixed translation.
On the group of three elements,

$$
\chi^2(p*q\Vert U_3)=\tfrac12\chi^2(p\Vert U_3)\chi^2(q\Vert U_3),
$$

because the two nontrivial Fourier coefficients are complex conjugates. Removing
the separate lower-residue conditioning, retaining only the lower residue of the
sum, uses convexity. Averaging factors the product. This is a finite three-point
identity, not a Fourier decay estimate.

Finally the Markov operator

$$
P\nu=\sum_{e\ge1}2^{-e}(x\mapsto2^{-e}(1+3x))_*\nu
$$

commutes with the uniform digit lift. Data processing for chi-square therefore
gives $J_{h+1}(P\nu)\le J_h(\nu)$. Use $P\mu=\mu$. $\square$

We also need the sharp global linear ternary entropy inequality

$$
\operatorname{H}(p)\le\log3-a_0k(p),\qquad
a_0=\tfrac43\log2,\quad k(p)=\tfrac12\chi^2(p\Vert U_3).
\tag{2}
$$

For completeness, minimize $\sum_i p_i\log(3p_i)-c(3\sum_i p_i^2-1)$, with
$c=(2/3)\log2$, on the simplex. A boundary point is not a minimum, since
transferring mass into a zero coordinate has derivative $-\infty$. The scalar
second derivative is $1/x-6c$. At a local minimum at most one coordinate exceeds
$1/(6c)$; the smaller coordinates agree by the multiplier equation. It remains
to check the uniform vector and $(x,(1-x)/2,(1-x)/2)$ for $x\ge1/3$. Along the
latter curve the derivative is

$$
\log\frac{2x}{1-x}-6\log2(x-1/3).
$$

Its zeros are exactly $1/3,1/2,2/3$, since its derivative has only two zeros.
The two minima, at $1/3$ and $2/3$, have value zero. This proves (2), which is
the linear part of Leen's entropy envelope.

The stationary decomposition is $Y_\infty=Y_r+3^r2^{-L_r}Y'_\infty$, with an
independent suffix. Conditional on $L_r=l$, apply the convolution inequality and
unit invariance, then mix over $l$. For $h>r$ this gives

$$
J_h\le \bar k_{r,h}J_{h-r},\qquad
\bar k_{r,h}=\sum_l\mathbb P(L_r=l)\,
\tfrac12J_h(\operatorname{Law}(Y_r\mid L_r=l)).
\tag{3}
$$

The original probabilities of the totals are retained; no posterior suffix law
is replaced by an independent stationary law.

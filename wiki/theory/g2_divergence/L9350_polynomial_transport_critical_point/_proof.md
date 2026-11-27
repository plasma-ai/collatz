---
name: theory/g2_divergence/L9350_polynomial_transport_critical_point/_proof
title: "Transport of a rational critical point"
desc: "The derivative gives the new critical point and parity of its numerator gives the exact denominator valuation for every output word."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Transport of a rational critical point

***

A length-$s$ output word has

$$
C_s=\frac{q^{o_s}}{2^s},\qquad D_s=\frac{d_s}{2^s},
\qquad d_s\in\mathbb Z.
$$

Differentiating the transported polynomial gives

$$
P_s'(Y)=\frac{A_s}{C_s}
P'\!\left(\frac{Y-D_s}{C_s}\right).
$$

Thus $v_s=C_sv+D_s$ is a critical point. Write
$v=a/(2^r b)$ with $a,b$ odd. Then

$$
v_s=\frac{q^{o_s}a+2^r b d_s}{2^{r+s}b}.
$$

The numerator is odd, so $v_2(v_s)=-r-s$. Distinct output lengths
give distinct critical points. A fixed finite family of nonconstant
polynomials of degree at least two has only finitely many critical
points, so it cannot contain all the $P_s$ at unbounded lengths.

The input affine action can be arbitrary: it does not change this
critical-point calculation. Output words need not be legal on all
ordinary values for the algebraic statement to hold. When applied to
an actual pair, the words are its complete literal histories.

The [ordinary-source quadratic initialization](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/polynomial_coupling.md)
provides $v=-1/2$ from a fixed original and a paid literal prefix.
The same page tests a cubic with that critical point. This theorem
also holds for signed three and native five: oddness of $q$ is its
only multiplier restriction. It rules out a finite family of exact
transports, not unbounded families, inequalities, selected pointwise
coincidences, or their possible future use in a source-specific proof.

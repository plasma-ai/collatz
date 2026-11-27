---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/recurrence_limits
title: "Recurrence does not eliminate all zero entropy"
desc: "Linear complexity floors, exact collision debts and finite-residue tests leave a superlinear zero-entropy remainder."
tags: []
sources: []
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T20:58:32Z
---

# Recurrence does not eliminate all zero entropy

***

These are limits of the recurrence part of the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/_index|whole sketch]],
not counterexamples to ordinary integer separation. The general parity
complexity floor and its escape-time refinement are already treated in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|the escape-time complexity argument]];
the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision ceiling]]
records the same mechanism's limits.

Equal P5 factors c at i<j give

$$0<u_j-u_i=2^{L(c)+1}Q_{ij},\quad Q_{ij}\in\mathbb Z_{>0},\qquad
2^{L(c)+1}<u_j<(u_0+1)3^{N_j}/2^{L_j}.$$

For no-33 words set $g_k=k\log_2 3-(k+1)$ and
$\bar g=(g_2+g_3)/2$. Then $G_j\le\bar g j+(g_3-g_2)/2$.
Among p(l)+1 starts an l-factor repeats, so

$$\bar g\,p(l)>3l+1-\log_2(u_0+1)-(g_3-g_2)/2.$$

This is a linear lower bound, not positive entropy. For a concrete formal
example, interleave the two mechanical binary words with slopes
$\sqrt2-1$ and $\sqrt3-1$, then replace a bit e by (2+e,2).
Rational independence of 1, $\sqrt2$, $\sqrt3$ makes the paired rotation
orbit dense in its torus; its length-4h factors number at least (h+1)^2
and at most a fixed multiple of that number. This no-33 word has zero
entropy and superlinear complexity. No ordinary realization is asserted.

An even more directly relevant family is $m_j=j+1+\epsilon_j$ for binary
$\epsilon$. A length-l depth factor with at least two threes starts among
the first O(l^2) positions; later gaps exceed l. The other factors have at
most one three. Thus p(l)=O(l^2). An internal gap can repeat only at
adjacent accelerated indices with perturbations 1 then 0. Two consecutive
internal gaps cannot both repeat: they would require the middle perturbation
to be both 0 and 1. A repeated factor contains at most two threes, and
near the j-th three has length O(j), against a starting position and
homogeneous growth budget of order j^2. Its collision excess is bounded.
The sparse examples excluded by L4468 are inside this family.

## Tested repairs that do not supply separation

The real affine-tail identity is $u_j=A_j\Theta-T_j$, with
$A_j=3^{N_j}/2^{L_j}$, $\Theta=u_0+T_0$ and
$7/115\le T_j\le1$. No algebraicity of $\Theta$ is known. A matched-factor
approximation therefore supplies no automatic small algebraic form.

Matching h letters into the past supplies an additional $3^{N_p}$ in
the difference. Its full exponent simply shifts the same collision budget:

$$L_f+1+N_p\log_2 3-G_j=L_f+L_p+1-G_{j-h}.$$

It does not add a new surplus. Collision debts need not be divisible by 3:
u_0=2047, factor 22 at positions 0,1 has debt 2. Nor do multiple debts
always share content: u_0=875343788259, factor 3 at positions 0,7,15 has
debts 66226487296 and 332808453157, whose gcd is 1.

For the block 32 the odd-modulus map is $(243u+7)/128$.
It permutes every odd modulus coprime to 3, including divisors of 115.
The exact periods from zero at moduli 5,23,115,91,10465 are
5,23,115,12,1380. CRT combines a finite such history with its dyadic
cylinder. Positive all-two lifts $u=2^{3r+1}-1$ also exist for every
finite r. These tests leave the unbounded ordinary quotient unaccounted
for; they do not refute a method which retains that quotient.

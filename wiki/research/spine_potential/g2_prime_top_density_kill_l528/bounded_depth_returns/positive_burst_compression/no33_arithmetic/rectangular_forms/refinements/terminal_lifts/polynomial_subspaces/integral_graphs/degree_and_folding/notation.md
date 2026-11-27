---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/notation
title: "Terminal degree, parity and the original price"
desc: "Definitions common to the degree and folded residual arguments."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# Terminal degree, parity and the original price

***

Use the adjacent terminal support of L4498. For one fixed infinite binary
word put $C_j=\sum_{a<j}\epsilon_a$ and

$$
 u_h=\binom h2+C_{18n+h}-C_{18n},\qquad
 A(Y)_{ik}=Y^{u_{i-k}},\quad 1\le i\le n,\ c\le k\le2n.
$$

Here $c=c_0+[\epsilon_{18n-c_0}\epsilon_{18n+1-c_0}=10]$,

$$
 c_0=n-\lceil n/2\rceil+1,\quad m=2n+1-c,\quad r=m-n.
$$

The first $n$ columns are pivots and the last $r$ are free. Write

$$
 \Lambda_L=\{R\in\mathbb Z[Y]^m:A R=0,\ \deg R\le L\},\qquad
 \phi(R)=R_{c+n}(0)\pmod2.
$$

The free height $H_f$ is the largest absolute coefficient among the last
$r$ coordinates. Kernel minimal indices over a field are the degrees of
a row-reduced polynomial kernel basis; their sum is denoted $S$ for that
field. Subscripts $\mathbb Q$ and $2$ distinguish the rational and binary
fields. All degrees below concern the full polynomial vector.

L4498's exact residual and reconstruction are retained, as are the full
specialization factor $9^L$, the bound

$$
 \|9^L R(8/9)\|_\infty\le576\,72^L H_f,
 \qquad R_n=9^{n^2+1}2^{16n^2},
$$

and the original pair denominator $3^{328n^2+106n}$. Thus the precise
price-form sufficient condition is

$$
 \phi(R)=1,\qquad
 6+L\log_2(72)+\log_2 H_f<(16+\log_2 9)n^2.\tag{P}
$$

Use (P), not rounded decimal constants, in a proof. Cofinal such inputs for
the same fixed word exclude that word's ordinary binary-ramp source by
L4493/L4498. This is still a restricted class, not arbitrary no-33 or H2.

[[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 proves the full reconstruction estimate]] and [[theory/models_computation/burst_compression/L4662_cofinal_odd_free_input/_index|L4662 states the still-open cofinal supplier]].

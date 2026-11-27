---
name: theory/models_computation/burst_compression/L4663_scalar_degree_surrogate/_refutation
title: "A scalar minimal-index surrogate overpays constant words: refutation"
desc: "A fixed all-zero word disproves the universal scalar estimate."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# A scalar minimal-index surrogate overpays constant words: refutation

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/notation|Use the terminal matrix and minimal-index notation]].

The scalar surrogate asserts

$$
 S_{\mathbb Q}-(r-1)d_{\min}(\mathbb F_2)\le\lfloor5n^2/2\rfloor.\tag{ZE}
$$

This is false even cofinally for the single fixed all-zero binary word.
It cannot supply a universal replacement for L4662.

For that word $u_h=\binom h2$, $c=\lfloor n/2\rfloor+1$. On columns

$$
 c,c+1,\ldots,c+n
$$

there is the exact Gaussian-binomial relation

$$
 v_{c+j}=(-1)^jY^{c(n-j)}{n\brack j}_Y\quad(0\le j\le n),
 \qquad v_k=0\text{ otherwise}.\tag{G}
$$

The finite product identity for Gaussian binomials proves $Av=0$.
In detail, after factoring the common monomial in row $i$, its sum is
a multiple of

$$
 \sum_{j=0}^n(-1)^jY^{\binom j2}{n\brack j}_Y(Y^{1-i})^j
 =\prod_{a=0}^{n-1}(1-Y^{a+1-i})=0.
$$

The specified free constant is $(-1)^n$, all other free coordinates
are zero, and $H_f=1$. The degree is

$$
 D_n=\max_j(c+j)(n-j)=\lfloor(n+c)^2/4\rfloor.
$$

Consequently $d_{\min}(\mathbb F_2)\le D_n$. This is a genuine integral
relation, not a modular prediction.

For selected columns $k_1<\cdots<k_n$, the maximal minor has the
Vandermonde factorization

$$
 \Delta_k=\pm Y^{v(k)}\prod_{a<b}(1-Y^{k_b-k_a}),\qquad
 v(k)=\sum_{i=1}^n\binom i2+
       \sum_{j=1}^n\left(\binom{k_j}2-(j-1)k_j\right).
$$

Its smallest monomial order is $n c(c-1)/2$. At a primitive $d$-th
root, the number of equal-residue column pairs is at least the number for

$$
 c,c+1,\ldots,c+n-1.
$$

This follows by minimizing the sum of $\binom{a_s}2$ over residue-class
occupancies with fixed sum $n$; balanced occupancies minimize it.
Consecutive columns realize that minimum for every $d$ simultaneously.
Thus the common maximal-minor factor is exactly

$$
 g_n=Y^{n c(c-1)/2}\prod_{a=1}^{n-1}(1-Y^a)^{n-a}.\tag{V}
$$

The divisibility is integral and monic, so it persists in characteristic
two; the first consecutive minor equals $\pm g_n$ there too.
The final consecutive minor, on $n+1,\ldots,2n$, has degree

$$
 n(n+1)(4n-1)/6.
$$

Plücker duality therefore gives the sufficient lower bound

$$
 S_{\mathbb Q}\ge\frac n2\{n(n+1)-c(c-1)\}.
$$

In particular, for all $n\ge30$,

$$
 S_{\mathbb Q}-(r-1)d_{\min}(\mathbb F_2)
 \ge \frac3{32}n^3-\frac18n^2-\frac18n
 >\frac52n^2.
$$

The inequalities use $c\le n/2+1$, $r-1=n-c\le n/2$, and the
displayed bound on $D_n$. Thus even restricting to cofinally many
multiples of three cannot rescue (ZE) on this word.

The finite exact witness at $n=24$ is especially small:

$$
 c=13,\quad r=12,\quad D_n=342,\quad S_{\mathbb Q}\ge5328,
 \quad S_{\mathbb Q}-(r-1)d_{\min}\ge1566>1440.
$$

Yet (G) is odd, has free height one, and easily pays (P). At $n=30$
the corresponding figures are $D_n=529$, scalar lower bound $2944$,
and allowance $2250$.

**Consequence.** The lower bound on all minimal indices asks for a
balance that the actual kernel does not possess. Adding the proposed
tropical width coupling cannot establish (ZE), because (G) is an actual
kernel vector with that width. The failure does not refute L4662.
The exact shifted relations (G), with starting columns $c,\ldots,n$,
give an integral full free-constant frame of degree at most $n^2$ for
this word; their free heights are at most $2^n$.

All closed assertions here are author-recorded. The finite checker also verifies the Gaussian relation and its complete input price.

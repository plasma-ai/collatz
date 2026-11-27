---
name: theory/models_computation/burst_compression/L4496_ge_positive_partition_obstruction/_proof
title: "GE motif obstruction to every bounded positive partition: proof"
desc: "Exact arguments with the original prefix costs and all integrality conditions retained."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# GE motif obstruction to every bounded positive partition: proof

***

Let $\delta_j=1$ denote the shortcut parity motif $1101110$ and
$\delta_j=0$ the motif $1110110$. Their maps are respectively
$(243x+287)/128$ and $(243x+251)/128$. Each has two complete bursts,
with depths $(2,3)$ or $(3,2)$ and one even step after each.
For $N$ motifs let the $2N$ depths be $r_j$, and put

$$h_j=3^{r_j}-2^{r_j}\in\{5,19\},\quad
m_b=\sum_{j<b}r_j,\quad D_b=\sum_{j<b}(r_j+1).$$

Require the endpoint after $7N$ steps to be odd, so the final even tail is complete as well. Every prefix of an infinite concatenation satisfies this condition because the next motif starts odd. Thus $m_{2N}=5N$ and $D_{2N}=7N$. The exact complete-burst identity is

$$X+\sum_{j<2N}U_j=2^{7N}x_N,\quad
X=3^{5N}x_0,\quad U_j=h_j2^{D_j}3^{5N-m_{j+1}}.$$

For any nonempty set of burst indices $I$, put $a=\min I$,
$b=1+\max I$. Its positive group satisfies

$$G_I=\sum_{j\in I}U_j=2^{D_a}3^{5N-m_b}C_I,$$

$$C_I=\sum_{j\in I}h_j2^{D_j-D_a}3^{m_b-m_{j+1}}.$$

The first included term is the unique odd term. The last included term
is the unique three-adic unit. Therefore $\gcd(C_I,6)=1$ and
$\operatorname{core}(G_I)=C_I$ exactly, without a contiguity assumption.
Positivity and the first term give

$$C_I\ge h_a3^{m_b-m_{a+1}}
\ge\frac59\,3^{m_b-m_a}.$$

For a partition into $k$ nonempty sets, their spans cover every burst,
so the sum of their $m$-spans is at least $5N$. Consequently
$\prod_I C_I\ge(5/9)^k243^N$.
The exact complete-place product supplied by
[[theory/models_computation/burst_compression/L4461_positive_burst_group_budget/_index|the positive grouped-product identity]]
is

$$\mathcal P=x_*\frac{\prod_I C_I}{128^N}
\ge x_*\left(\frac59\right)^k\left(\frac{243}{128}\right)^N,
\qquad x_*=x_0/3^{v_3(x_0)}.$$

Let $g=\gcd(X,(G_I)_I)$. Since $X$ is odd and the group containing
the last burst is a three-adic unit, $\gcd(g,6)=1$ and $g\mid x_*$.
Dividing all $k+1$ coordinates by the full gcd changes the product by
$g^{-(k+1)}$. Thus for $k\le K$,

$$\mathcal P_{\rm primitive}\ge
\left(\frac{5}{9x_*}\right)^K\left(\frac{243}{128}\right)^N.$$

For one fixed ordinary positive source this tends to infinity. It cannot
be bounded by a negative power of actual coordinate height. This is a
product obstruction, not a substitution of $X$ for the height.
The same lower bound holds at the next complete-burst endpoint: if one additional burst has depth $r\in\{2,3\}$, the span argument replaces $243^N/128^N$ by that quantity times $3^r/2^{r+1}\ge1$. Thus restricting a cofinal sequence to odd numbers of bursts cannot avoid the bound.
If every burst is separate, the product instead is
$x_*(95/128)^N$; the dimension then grows with $N$.

## Scope, controls and the missing ordinary source

Every finite motif word has one parity-admissible residue modulo $128^N$,
but these varying positive representatives do not prove the existence
of an infinite positive ordinary source. An infinite such source would
grow by at least $243/128$ per motif and have depths at most three.
The theorem is conditional on its finite prefixes and does not refute
L528 or a supplier quantified only over an as-yet-excluded actual class.
The sign is used in the lower bound for $C_I$: signed cancellation is
outside the theorem. Multiplier five has different factors and its
cycles do not have these motifs. No signed or quinary cycle is excluded.
Weighted auxiliary coordinates and an independent source exclusion are
also outside this positive-partition obstruction.

---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/original_joins
title: "Original paid joins and alignment"
desc: "Exact carry occupancy, the complete n27 bank and fixed odd-index shifts."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# Original paid joins and alignment

***

A finite joining construction remains sufficient for ordinary descent.
At $x_t=T^t(n)$, choose a binary word $w$ with length $L$, odd count
$A$ and carry $c(w)$. The exact interface is
$$
m=(2^Lx_t-c(w))/3^A\in\mathbb Z,\qquad
0<2^Lx_t-c(w)<3^A n. \tag{J}
$$
The endpoint congruence forces the literal word: its input has the
unique residue $-c(w)3^{-A}\pmod {2^L}$. Therefore
$T^L(m)=T^t(n)$, and the same future transfers both divergence and H2.
A smaller source in the input's own grand orbit suffices; there is
no need to create a different divergent grand orbit.

The missing assertion is occupancy by a word carry of the interval
$(2^Lx_t-3^An,2^Lx_t)$ with the required ternary residue, under the
whole divergent-minimum premise. A smaller Psi core need not satisfy
this original-size inequality. The separate core-first coverage
route and its precision constraint are not imported here.

## Complete finite control

For $n=27$ at odd index $K=16$, $p_{16}=21$, $x_{21}=593$, and
$$
H_{27}(p_{16})=\frac{1243611136}{43046721},\qquad
\min_{m<27}H_m(q_{16})=\frac{4294967296}{43046721}>2H_{27}(p_{16}).
$$
Every member's own positive charge, refund, clock drawdown, erased
gaps and both complete adjacent runs are in the paid_bank.json
fixture. At this cut $C\le1$ for all members; $V=5$ for
$m=7,9,14,15,18,23,25$ and $V=0$ for the others. For example
$Q^+_1=1390190302/14348907$ and $Q^-_1=0$.

Input 27 reaches one at $t_1=70,k_1=41$, so its cycle coefficient is
$2^{-12}$. Each smaller member reaches one with coefficient at least
one. All complete drawdowns are eight, all complete erased-run bounds
are zero or five, and every total positive charge is infinite.
This certifies the whole future using the explicit cycle tails, not
an arbitrarily long cutoff. The input's own height is infinite.

The union of the complete forward orbits of $1,\ldots,26$ is finite,
including their $1,2$ cycles. Membership in this union is equivalent
to having an originally paid ancestor of **any** inverse length.
The first hit by 27 is
$$
T^{59}(27)=23=T(15)=T^0(23).
$$
Thus (J) fails at every input clock through 58, for every inverse
length, despite the observed floor of 27 throughout that prefix.
The complete initial envelope is nine; at clock 21 its depth is one
and complete future envelope is three. Even this shallow complete
envelope does not give immediate all-length payment. The input
converges, so this does not refute payment under the whole minimum.

## Correct alignment for finite joins

If $q_k-p_k$ is eventually constant, the literal tails have identical
parity tapes. Equality of every finite prefix forces equality modulo
$2^H$ for every $H$, hence equality of the ordinary tail values.
This is a sufficient joining criterion.

An arbitrary join can have different prefix odd counts. It then has
$q_k=p_{k-r}+\delta$ eventually. [[theory/g2_divergence/L8794_joined_odd_index_drawdown/_index|The fixed-index drawdown theorem]]
shows that for $r\ne0$, finite input height and unbounded odd gaps
make canonical drawdown infinite. A fixed odd-index shift repairs the
tail alignment, or the direct join transfers the future without
using that guard. Its explicit formal labels $3\to5$ control has
finite height and depth but infinite canonical drawdown; it fails
literal input parity at clock one.

[[theory/g2_divergence/L8793_paired_b_forward_minimum/_index|The complete forward B minimum]]
provides a successful variable-clock paid construction on the paired
input class. It cannot be iterated without an image-closure result.
Additional inverse branches and source-specific odd congruences remain
possible repairs, subject to the same original payment inequality.

---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/limits
title: "Failure scopes and remaining selection inputs"
desc: "Exact carries, expensive compatible prefixes and nonunit image indices delimit the live quotient-lattice route."
tags: []
sources: []
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:03:04Z
---

# Failure scopes and remaining selection inputs

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/_index|whole sketch]] remains open. The failures below
rule out specified implications, not all arithmetic selection mechanisms.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/_index|retained exact checker]] reconstructs
every finite witness named here from its complete prefix and integer vector.

## Evaluated cancellation need not occur coefficient by coefficient

Let $c_m=[X^m]QF$. The implication from TG failure to
$v_3(c_mz^m)\ge v_3(Q(z))$ throughout $M-3n\le m\le M$ is
[[theory/models_computation/burst_compression/L9939_evaluated_cancellation_transfer/_index|false without a height restriction]].
For the Thue--Morse word at $n=4$, an 838-bit vector has
$v_3(P(z))=48$, $v_3(Q(z))=-520$, but $v_3(c_{32}z^{32})=-1165$.
All thirteen terms in the specified block have valuation below $v_3(Q)$.
This vector passes the real-gap test, fails TG, and has negative paid margin.
It does not refute the paid nonzero-image version.

A 161-bit vector at the same word and order has $P(z)=Q(z)=0$ and
positive paid margin, while the first three block valuations are
$-1149,-1149,-1098$. Thus a paid version must also handle the zero fibre.
At three the coefficient valuations
$v_3(a_j)=-j(j-1)-2C_j$ are concave, unlike the two-adic Newton slopes
used for L4471. The finite lower polygon has a long chord; over the infinite
sequence, adding any fixed linear weight still gives infimum minus infinity.
The two-adic rank argument therefore does not establish the proposed
three-adic coefficient transfer. A bounded carry-depth theorem for paid
nonzero pairs is still unknown.

## Factor repair is exact but has a limited domain

Write $R(T)=\sum r_kT^k$, $t=a/b$ with
$a=2^{3M+7}$, $b=3^{2M+5}$. If $Q(z)=R(t)=0$, then
$R=(bT-a)U$ with integral $U$ by Gauss's lemma. Recovering coefficients
backwards gives $\|U\|_\infty\le\|R\|_\infty/(b-a)$.
For a common zero pair the repaired vector remains in the local kernel,
as in L4470. All twenty retained zero-pair witnesses acquire TG after this
division. For example the $n=6$ Thue--Morse witness goes from 263 to
103 coefficient bits. This does not divide a nonzero evaluated pair:
the same rational root is then absent.

## Prefix prediction requires an affordable incompatibility

[[theory/models_computation/burst_compression/L9935_reverse_prefix_decoder/_index|L9935 proves an exact reverse decoder]].
For $l=6n$ and a fixed local vector with $Q(z)\ne0$, put
$R=(P(z)/Q(z)-S_l)/q^{C_l}$. This rational depends only on the local
word and the vector. At most two early prefixes make the resulting
$P(z)/Q(z)$ integral at three; they differ only at the first bit.

Prefix sparsity does not by itself rule out one actual integer source.
On the same infinite Thue--Morse word, retained vectors at $n=2,3,4$
decode their actual length-$12,18,24$ prefixes and all fail TG.
Their coefficient heights are $497,712,838$ bits, respectively, above
the paid range. Thus height-free overlap incompatibility is false.
The first short vector on every one of the 64 local windows at $n=2$
instead rejects every early prefix immediately. This is a finite test,
not a uniform paid prefix theorem.

## Coordinate contents do not yet give a paid family

For a saturated kernel basis let $g_k$ be its $k$th coordinate gcd.
A vector of norm less than a threshold has support only among coordinates
whose contents are below that threshold. For $J(h)=\{k:g_k\le h\}$,
the available subspace has dimension $|J(h)|-\operatorname{rank}A_{J(h)}$.
Let $h_i$ be the first threshold where this dimension reaches $i$.
Then $h_i$ bounds the $i$th infinity successive minimum from below.
Minkowski's second theorem in Euclidean dimension $m=n+1$ yields the
candidate spanning upper bound

$$U=\frac{2^m\det\Lambda}{\operatorname{vol}(B_2^m)
\prod_{i=1}^{m-1}h_i}.$$

For center defects and Thue--Morse at $n=8,12$, this upper bound is
already above the complete coefficient ceiling $2^V/(5\cdot3^E)$.
The checker proves that failure exactly even after enlarging the unit-ball
volume to the cube volume $2^m$. This is failure of that sufficient estimate;
it does not give a large lower bound on the actual last minimum.
Weighted shape information beyond support and content could still improve it.

The integral ladder $\Lambda'+T\Lambda'$ has another explicit cost.
Here $\Lambda'$ uses degree $d-1$ and rows $0,\ldots,n$.
For the center defect at $n=3$, its full index in $\Lambda$ has a
57-bit factor coprime to six. Rational spanning therefore does not allow
discarding the image index or treating it as a pure power of two and three.
This does not refute a recursive construction that pays every such index.

## Prefix truncation has a measured limit

The local criterion of [[theory/models_computation/burst_compression/L9936_local_quotient_supplier_criterion/_index|L9936]]
uses $j=3n$. Replacing this by $j=4n$ fails the sufficient comparison
$\lambda_1(\Gamma_j)/\sqrt{2n+1}>\mathcal B_n$ at center defects
$n=8,10$ and at Thue--Morse $n=10$. The respective logarithmic floors
are approximately $220.285,300.773,327.180$ bits, below the counting
bounds $226.232,355.567,355.567$ bits. These exact Gram comparisons do
not exhibit cheap integral lifts, so they are not counterexamples to TG supply.

All sixty retained cut tests satisfy the area lower bound. All ten
$j=3n$ tests satisfy the shape and counting comparisons, and the full-prefix
floor exceeds the entire paid coefficient range in those ten cases.
All 8192 early-prefix variants at order two for the center and Thue--Morse
local windows satisfy the counting comparison. Their maximal shape
parameters exceed $2^{22}$, excluding an inference of uniformly small
shape from the first few unvaried prefixes.

## What could move the open link

A shortest direction changes at every tested intermediate cut between
$3n$ and $3n+\lfloor n/4\rfloor$ for four word families at $n=4,6,8,10$.
This is the first test of the live arithmetic nonpersistence mechanism.
Generic flags such as $\mathbb Ze_1+3^a\mathbb Ze_2$ keep their shortest
line while their indices change arbitrarily; volume and cyclic index alone
cannot prove the mechanism. The missing input is a bound on persistence
for the actual Toeplitz kernel and finite evaluation coefficients, or a
direct cofinal bound $\chi\le3^{4n^2}$. Neither is proved or refuted here.

The generic real-value lower bound and projection content alone remain
subject to the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/selection_limits|existing denominator-budget obstruction]].
The local quotient criterion instead uses an arithmetic congruence index
and a real Jacobian bound together. It preserves all original prefix costs
and does not turn the real value into the two-adic source.

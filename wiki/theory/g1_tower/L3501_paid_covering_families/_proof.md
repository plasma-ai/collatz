---
name: theory/g1_tower/L3501_paid_covering_families/_proof
title: Paid covering families and primitive odd-content combinations — proof
desc: |
  A direct case split removes combination loss; literal odd-content combinations preserve degree with an exact paid gain bound.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Paid covering families and primitive odd-content combinations — proof

By the [[theory/g1_tower/L3498_graded_source_ceiling/_index|graded integer ceiling]],
if $G_i>1$ and an integer $N\le B$ is compatible with the same value,
then $z_i(N)=0$. This proves the direct family assertion. A row nonzero
at $N\bmod3$ is nonzero at $N$, giving the three-residue test without
combining any polynomials. Thus the sufficient threshold is one per
residue. No orders, degrees or source horizons need to be aligned for
this direct case split.

For the combination choose a positive integer $Q$ clearing every
coefficient denominator of

$$
V=\sum_i c_i2^{K-k_i}C_i/g_i.
$$

Its evaluated polynomial is $H$, so $QV$ has image $QH$ and content
$Qh$. Its norm is at most

$$
Q\,2^K\sum_i |c_i|/G_i.
$$

Since each aligned polynomial vanishes to order at least $K$ at $\alpha$,
$H/h$ has order at least $k'=\max(0,K-v_2(h))$. Writing
$h=2^{v_2(h)}h_{\rm odd}$ shows $2^{k'}h\ge2^K h_{\rm odd}$,
including the case $v_2(h)>K$. The ratio gives the stated gain. All
source equations are linear, so summing the literal lifts preserves
common contact. Both rational clearing and all primitive content have
been included in this calculation.

For the last assertion consider the aligned evaluation vectors
$(2^{K-k_i}z_i(0),2^{K-k_i}z_i(1),2^{K-k_i}z_i(2))$ over $\mathbb F_3$.
Their span has no identically zero coordinate. Each coordinate-zero
hyperplane is proper. Three such subspaces cannot cover the span: each
has at most one third of its elements, and their shared zero makes the
union strictly smaller than the whole space. Choose a vector with all
coordinates nonzero and represent its coefficients by $-1,0,1$.
Its content is not divisible by three, so primitive division preserves
nonvanishing at every residue. The combination bound gives
$G_{\rm out}\ge1/\sum_{i:c_i\ne0}1/G_i\ge\min_iG_i/3$.

From a larger family, choose one nonzero row for each residue first.
Failure of this modulo-three test does not establish a common positive
integer root. The integer gcd criterion in the first assertion can be
strictly stronger. No assertion here supplies inexpensive input rows
along an arbitrary H1 word. At a cyclic integer bank every nonvanishing
input has gain at most one, and the same restriction holds for the
combined output; multiplier five obeys this ceiling as well.

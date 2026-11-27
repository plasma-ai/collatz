---
name: theory/models_computation/burst_compression/L12732_gaussian_edge_tail_escape/_proof
title: "A paid Gaussian row escapes a vanishing principal character \u2014 argument"
desc: "Both edge words have zero-cutoff tail-certified rows; the left edge uses the next tail order even when its principal character image is zero."
tags: []
sources: []
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:12:46Z
---

# A paid Gaussian row escapes a vanishing principal character — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the common profile conventions]].

L12106 gives the zero-word Gaussian rows and their exact windows:
on k=j+m the order is n^2-jm>=o_k and the degree is
n^2+m(n-j)-m^2<=s_k. The coefficient l1 sum is binom(n,m)<=2^n.
On the left edge only matrix entry (1,2n) is modified. Choosing
j=n-1 omits column 2n, so all kernel equations persist. On the right
only (n,0) is modified; choosing j=n omits column zero.

At tail equation n+1, the difference of successive summand orders is

    m-n-epsilon_(M+n-j-m)<=-1,  0<=m<n.

The last supported coordinate is therefore uniquely lowest, with
coefficient (-1)^n. Evaluation at 8/9 gives exact zero cancellation
excess. L12727 certifies nonzero original tail, and L9981 gives the
stated full profile price.

For n>=2 both edge words have epsilon_(7n)=0, so chi=J_(2n).
The left row omits this coordinate and its last support is 2n-1;
the first tail order is e_*+1. The right row has last coordinate
(-1)^n and tail order e_*. Moreover L12106 gives
product_(h=2)^(n-1)(1-Y^h) dividing R_(2n) on the left. Its degree
is binom(n,2)-1, so every such last coordinate vanishes when t is
smaller. This proves the full-lattice character vanishing assertion.
For n=2 that cutoff interval is empty; the displayed row still works.

These are useful exact exceptions to forcing the principal character,
not arbitrary-word or ordinary-source coverage. At each edge the
fully charged native-five controls remain negative. The same reasoning
suggests restricting a lattice to rows whose individual tail summands
start at least j orders above e_*, then using the coefficient at that
new level. It leaves the useful section's full cost to be bounded.

---
name: theory/g1_tower/L3203_adjacent_paired_monotonicity/_refutation
desc: The complete paired minima at normal orders 88 and 90 decrease on an explicit burst word with tending pd depth.
tags: []
sources: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:12:32Z
---

# theory/g1_tower/L3203_adjacent_paired_monotonicity/_refutation

***

Use the word

$$
\prod_{i\ge0}1^{d_i}0(10)^{b_i},\qquad
d_i=16+i,\quad
b_i=\left\lfloor\frac{3(d_i+1)-\lceil\sqrt{d_i}\rceil-2}{4}\right\rfloor.
$$

For a formal word let the depth at an odd position be the remaining
length of its odd run, and let the depth at an even position be zero.
Put $B_t=3\,\mathrm{depth}(t)-2t$; present domination means
$B_t=\max_{s\ge t}B_s$.
Its complete gap is $G_i=1+2b_i$ and its clearance is
$Q_i=3(d_i+1)-2G_i$, in
$[\lceil\sqrt{d_i}\rceil,\lceil\sqrt{d_i}\rceil+3]$.
Deep-anchor scores $3d_i-2c_i$ strictly decrease. At each deep exit
the next deep score dominates every depth-one anchor in the gap,
whose relative scores are at most one; the next deep relative score
is $Q_i\ge4$. Later deep scores are smaller.
Within a deep run the score falls by five each step, so its minimum
pd depth is $\lceil Q_i/5\rceil$, tending to infinity. No late shallow
or even point is pd. This verifies formal H1 directly.

The retained exact calculation at $N=88$ and $N=90$ finds two rows of
degree44 and45 respectively. Hence both cuts are normal, and their
two-row spans are the complete kernels by L3200. It constructs the
rational coefficient norm, computes the complete source class, and
finds a shortest admissible pair and the shortest independent replacement.
Exact rational comparison gives

$$G_{\rm pair}(45)<G_{\rm pair}(44).$$

The precise integer witnesses, charts and contents are in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence/_index|the local finite evidence]], with the burst input
orders88,90. The exhaustive transverse bound and weighted-median
minimization prove that the chosen pairs attain the complete minima;
these are not merely sampled module rows. The source horizons are
126 and128. The two selected values have exact valuations129,126 at
the first cut and129,128 at the second. Every selected root is negative.
Only the certified horizons enter the paired-gain comparison.

By L3202, a nonexpansive bijective admissible chart would instead give
$G_{\rm pair}(45)\ge G_{\rm pair}(44)$. Thus no such chart repairs this
one-step premise. An estimate on selected blocks remains possible.
The word is not asserted to be one positive integer orbit.

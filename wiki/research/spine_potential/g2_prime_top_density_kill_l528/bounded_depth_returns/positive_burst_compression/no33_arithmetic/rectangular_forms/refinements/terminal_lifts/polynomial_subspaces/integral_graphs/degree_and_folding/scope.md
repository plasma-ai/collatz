---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/scope
title: "Whole-target scope and positive block exclusions"
desc: "The remaining coverage gaps and exact block-language costs."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# Whole-target scope and positive block exclusions

***

For a parity block, direct composition gives

$$
 x\longmapsto (a x+\kappa)/b.
$$

The complete block prices are:

| family | blocks | $a,b$ | offsets $\kappa$ | depth ceiling | elementary precision-minus-height bits per block |
|---|---|---|---|---|---|
| GE | 1101110, 1110110 | 243,128 | 287,251 | 3 | $7-5\log_2 3<0$ |
| two-short-block | 110,101 | 9,8 | 5,7 | 3 | $3-2\log_2 3<0$ |
| two-long-block | 11110111000,11110110100 | 2187,2048 | 2363,2491 | 4 | $11-7\log_2 3<0$ |

If one positive integer realizes any of these infinite concatenations,
the block-boundary values grow by at least $a/b>1$ per block. The
bounded block lengths give divergence also between boundaries. Maximum
odd-run lengths, including block junctions, give the listed depth
ceilings. [[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|L1012 supplies cofinal shallow pd times]]. L528 would
exclude all three families. This implication uses no Z-number bridge.

For the same original integer, exact iteration gives

$$
 b^Nx_N=a^Nx_0+\sum_{j=0}^{N-1}a^{N-1-j}b^j\kappa_j,
 \qquad
 x_0=-\sum_{j\ge0}\frac{\kappa_jb^j}{a^{j+1}}\quad\text{in }\mathbb Z_2.
$$

Thus the extra tasks are to exclude a positive ordinary value of the
appropriate two-digit series, with its actual parity realization. The
full original denominator is $a^N$; the dyadic precision is $N\log_2 b$.
The negative margins in the table are the explicit price shortfall, not
impossibility results for stronger certificates. These are additional
open mathematical obligations. Neither the binary-ramp construction nor its
restricted periodic exclusion proves them.

The exact affine controls include:

- (3x-1): $1\to1$, the (5,7,10) cycle with word 110, and the
  17-starting cycle with word 11110111000. Their offsets are respectively
  (-1,-5,-2363); indeed $(8-9)5=-5$ and
  $(2048-2187)17=-2363$. The fixed point has no complete even-tail
  induction; the other two have bounded periodic schedules, outside
  binary ramps. In particular, the new block languages themselves
  contain native reflected cycles, so their future exclusion needs an
  actual positive-sign or positive-integer step.
- (5x+1): (1,3,8,4,2) and (13,33,83,208,104,52,26) give affine data
  ((25,32,7)), ((125,128,39)). The graph specialization becomes
  $200^L$, and the existing complete leading margin
  $524-330\log_2 5$ is negative.

The lifting and short-section bounds, and the polynomial algebra alone,
exclude none of these cycles.
The binary-ramp consumer uses the growing schedule to obtain the
quadratic guard, and multiplier three to pay the original denominator.
The ordinary-integer step remains $B_rw-A_r\in\mathbb Z$, with its
real size below the power of two dividing it. Formal sources, rational
sources, and varying positive realizers do not provide this conclusion.

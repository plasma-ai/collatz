---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic
title: Odd content in complementary returns
desc: |
  Explicit cancellation separates raw and primitive periodic certificates,
  excludes an unbounded-excursion H2 class, and isolates the remaining
  original-seed coverage obligation.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-12-09T06:46:49Z
---

# Odd content in complementary returns

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/evidence/_index|evidence/]]: Deterministic integer checks of complementary cancellation, deep endpoints, signed graph rank, preperiod content and mechanical P5 bounds.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/preperiod_content|preperiod_content]]: Matching terminal depth symbols account for all preperiod powers of three, while a primitive period can still have exponential odd content.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/raw_height_limits|raw_height_limits]]: Formal P5 tapes can have arbitrarily small positive factor entropy and bounded surplus for every raw periodic continuation.

***

The [whole-L528 argument](../_index.md) seeks nonzero integer forms
at one fixed positive seed whose dyadic precision exceeds their
primitive logarithmic height by an unbounded amount. Raw periodic
height alone does not supply this. The results here give an explicit
way for full odd content to repair that failure on specified classes.
All proofs and checks are author-recorded; no independent tier is
claimed.

## The constructive gain

[[theory/g2_divergence/L1020_complementary_return_certificates/_index|L1020 constructs an explicit odd divisor for complementary pairs of equal-multiplier returns]].
For return types w_0,w_1 of common length L and odd count O, put
P=3^O, Q=2^L. An arbitrary k-symbol half word u followed by its
complement has odd divisor `(P^k-Q^k)/(P-Q)`. Its order-dependent
deposit remains in the reduced constant coefficient; the conclusion
does not replace ordered returns by counts.

At actual time t, the complete form pulled back to the original seed
has surplus greater than

```text
(2kL-8L-3t)/5-4.
```

In particular k>=4t+16 pays the entire preceding orbit and yields
surplus greater than t+4/5. Nonvanishing follows from divergence,
or from positive coefficients in the P5 specialization.

[[theory/g2_divergence/L1021_raw_primitive_surplus_separation/_index|L1021 places bounded raw surplus and unbounded primitive surplus on each of the same formal tapes]].
Its hierarchical depth-{2,3} words have arbitrary binary half words,
not just long repetitions of a short depth pattern. Every raw
periodic continuation, at any parity cut, has surplus below a fixed
constant, while the explicitly reduced complementary forms have
surplus tending to infinity. Generic choices have positive factor
entropy. Thus the failure of a raw supplier does not retire the
primitive family.

The [preperiod content calculation](preperiod_content.md) separately
identifies the power of three attributable to moving an already
periodic cut. A primitive-period example shows that the remaining
periodic content can be exponentially large. The
[low-entropy construction](raw_height_limits.md) gives bounded raw
surplus even at arbitrarily small positive factor entropy.

## A class with unrestricted deep excursions

For D>=4 set r=ceil(D/2). Define two depth-return words

```text
w_0(D)=3, 2^r, D, 2,
w_1(D)=3, 2^r, 2, D,
```

where 2^r denotes r repetitions of the symbol two. Each odd run is
followed by one even step. Both words have shortcut length
`L=D+8+3r` and odd count `O=D+5+2r`.

Every macro start is pd of depth three on any infinite concatenation
of these words, even with varying D. At a deep run start the elapsed
time u is at least 4+3r, so `3D-2u<=9`. All other run starts have
depth at most three. Within an odd run the quantity 3d-2u decreases
by five each step; at even positions depth is zero. Each later macro
has the same local bound with an additional time displacement, so
the estimate holds over the entire future from any macro start.

Choose D_j tending to infinity. At stage j let t_j be the total
shortcut time already specified. Choose k_j>=4t_j+16 and any binary
half word u_j of length k_j in these two return types, then append
u_j bar(u_j). This defines one formal H2 tape with cofinally many
depth-three pd anchors and unbounded interior depths. At any fixed
ceiling V, a run of depth D>V contains D-V consecutive positions
of depth greater than V. Thus gaps between shallow pd anchors are
unbounded, consistently with
[[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|the implication from bounded shallow-pd gaps to a global depth ceiling]].

All runs have depth at least two, so the odd count grows at least
two-thirds of time up to endpoint constants. The formal multiplier
therefore grows exponentially, and the real even-deposit series
converges. At stage j, L1020 supplies an original-seed surplus
greater than t_j+4/5. Since t_j tends to infinity, no one positive
integer can realize this tape. This proves exclusion of the whole
specified class without a global depth ceiling. It does not assert
bounded raw surplus for this deep class; that separate property is
proved for L1021's bounded-depth hierarchy.

## The exact remaining gap

It is open whether all hypothetical positive integer H2 tapes admit
cofinally useful primitive certificates from this or a larger return
family. The unrestricted supplier in L1014 is equivalent to seed
exclusion. The complementary-family supplier is sufficient, and
neither necessity nor strict weakening is established. It is not an
independently confirmed keystone.

Formal H2 does not force the particular complementary prefixes.
For independent fair bits in the 23/32 macro alphabet, the event
that the first 2k bits are u bar(u) has probability 2^(-k). Its
summable tail implies almost surely only finitely many such events,
although these words remain formal H2 with exponential growth.
Thus a universal pattern assertion would be a false repair.

A next construction can keep several equal-multiplier return types
and seek an affine relation among their deposits that cancels on
actual complementary or paired segments. Its first test must retain
the signed coefficient and preceding-time cost, and then determine
which information the integer hypothesis adds to occurrence. The
[joint boundary supplier](../joint_transitions.md) is a separate
live alternative. Neither is supplied by increasing finite ranges.

## A different special-case exclusion

[[theory/g2_divergence/L1022_mechanical_p5_seed_bound/_index|L1022 excludes every mechanical P5 word with a uniform seed bound]].
Its proof uses a nonzero difference between two actual integer
anchors with equal parity factors. Its constant 11/40 does not meet
the logarithmic glide threshold needed to empty every joint band.
It supplies neither the positive-entropy nor the general H2 input.

The [exact evidence](evidence/_index.md) retains finite calibrations
of these formulas, including terminal endpoint depths and the
3x-1 and 5x+1 controls. The controls' precise missing hypotheses
are stated in L1020 and L1022; no finite experiment supplies the
open coverage theorem.

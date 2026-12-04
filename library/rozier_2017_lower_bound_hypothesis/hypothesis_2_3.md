---
name: rozier_2017_lower_bound_hypothesis/hypothesis_2_3
title: "Hypothesis 2.3: the Lower Bound Hypothesis, with Hypothesis 2.2"
desc: |
  There is a constant C ≥ 0 such that every positive integer n with q odd
  terms among n, T(n), …, T^{(j−1)}(n) satisfies
  n ≥ j^{-C} 2^{(1−H(q/j))j} (j, n not both 1); equivalently
  min I_0(j, q) ≥ j^{-C} 2^{(1−H(r))j} for j ≥ 2. A conjecture, with
  C ≥ 0.9809 forced by the integers below 10^9.
tags: []
sources: []
created: 2026-09-09T18:03:29Z
updated: 2026-12-04T02:04:50Z
---

# Hypothesis 2.3: the Lower Bound Hypothesis, with Hypothesis 2.2

[[rozier_2017_lower_bound_hypothesis/_index|Source digest]]

***

## Statement

Setting (pages 7–10). T(n) = (3n + 1)/2 for odd n, n/2 for even n; for
j ≥ 1 and 0 ≤ q ≤ j, I(j, q) is the set of positive integers n whose
parity vector V_j(n) = (n, T(n), …, T^{(j−1)}(n)) mod 2 has exactly q
ones, and I_0(j, q) = I(j, q) ∩ {1, 2, …, 2^j}, so that I(j, q) is the
union of the congruence classes mod 2^j of the elements of I_0(j, q)
(Terras's Theorem 2.1) and #I_0(j, q) = binomial(j, q). H is the binary
entropy function H(x) = −x log₂ x − (1 − x) log₂(1 − x), and r = q/j is
the ones-ratio, extended here to all finite sequences of iterations
whatever the last term.

**Hypothesis 2.2**, quoted as posed (pages 9–10): "For each j ≥ 1 and
0 ≤ q ≤ j, let I_0(j, q) be the set of integers n with 1 ≤ n ≤ 2^j such
that the vector (n, T(n), T(T(n)), …, T^{(j−1)}(n)) contains exactly q
odd terms. Then there is a real constant C ≥ 0 such that, for all j ≥ 2
and all 0 ≤ q ≤ j, the set I_0(j, q) is bounded from below by

    j^{-C} · 2^{(1−H(r))j}                                            (7)

where r = q/j is called the 'ones-ratio' and H is the binary entropy
function H(x) = −x log₂(x) − (1 − x) log₂(1 − x)."

**Hypothesis 2.3 (Lower Bound Hypothesis – LBH)**, quoted as posed (page
10): "There is a real constant C ≥ 0 such that for all positive integers
j and n not both equal to 1, we have

    n ≥ j^{-C} · 2^{(1−H(q/j))j},                                     (9)

where q is the number of odd integers in the vector
(n, T(n), …, T^{(j−1)}(n))."

The paper states that the two hypotheses are equivalent with the same
constant C and refers to both as LBH (page 10). Sharpness remarks (page
10): the bound is sharp with C near 0 at r = 0 and r = 1 (I_0(j, 0) =
{2^j}, I_0(j, j) = {2^j − 1}) and with C = 0 at r = 1/2, since
1 ∈ I_0(2q, q); LBH holds for every C ≥ 0 when r ≤ 1/2 by Lemma 2.4 and
H(x) ≥ 2x. The numerics of Section 2.3 (pages 13–14) show LBH with C = 0
for n ≤ 10^9 in all cases where j ≠ q, except the integers of Table 1,
and force C ≥ 0.980916600… (display (19)) if LBH holds; the omitted case
j = q (n ≡ −1 mod 2^j, j > 1) has c(2^j − 1) ≥ −log(1 − 2^{-j})/log j
(display (20)), a lower bound whose highest value, log(4/3)/log 2 =
0.415…, is reached at j = 2; Section 6.2 (page 22) finds no value of c
that improves (19) and supports "the idea that LBH may hold with C near
1".

## Proof and use

**Read status: claims checked; a hypothesis, nothing to verify.** Both
formulations and the remarks were read on the page images of pages 9–10.
The heuristic behind them (displays (5)–(6), page 9: the elements of
I_0(j, q) roughly uniform on [0, 2^j], so min I_0(j, q) ≈ 2^j /
binomial(j, q)) and the Stirling approximation (8) are the paper's
motivation, not a proof. Section 3 (Lemma 3.1) shows LBH implies the
3x+1 conjecture and Section 4 (Theorem 4.1) derives stopping-time and
excursion bounds from it.

In the corpus,
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_ceiling_reformulation/_index|L527's deficit_ceiling_reformulation route]]
restates LBH as the conjectured floor j^{-C} 2^{(1−H(q/j))j} on the least
integer realizing a length-j prefix with q ones, notes that it implies
its target Q and hence L527, and fences its proved zone (Theorem 2.6) as
disjoint from the divergence window; the route's "never cite it as
progress" applies to the hypothesis as such.
[[../wiki/research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law/_index|L564's minima_growth_law route]]
poses the 3-adic mirror of the same shape and cites this hypothesis as
the published form of a minima law;
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/_index|sustainable_class_residue_floor]]
places LBH strictly above its proved sandwich; and
[[../wiki/theory/spine_potential/L609_lifetime_occupancy_density/_index|L609]]
names it as conjectural in its frontier survey;
[[../wiki/theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
names it as the conjectural statement that would carry its occupation exponent
further; and
[[../wiki/theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984's
explicit form follows from any weak form of LBH at ones-ratios near one]], which
[[../wiki/research/g2_divergence/growth_ceiling_l984/counting_methods|the page
on counting methods for the growth ceiling]] derives, with nothing imported. That page also computes
a start with one even term among its first 643921, of 643878 bits, which
forces C ≥ 1.15 if LBH holds, above the bound (19) that the integers
below 10^9 force. Cautions: the exponent
uses the ones-ratio of the first j iterates of n itself, not of a
trajectory tail; the j = q case (n ≡ −1 mod 2^j) is included in
Hypothesis 2.3 but excluded from Section 2.3's C = 0 verification and
from Table 1, and treated separately by display (20); and no value of C
is asserted, only the lower bound (19).

---
name: klein_2023_jth_smallest_modulus_covering_system
title: "Klein, Koukoulopoulos and Lemieux (2023): On the j-th smallest modulus of a covering system with distinct moduli"
desc: |
  Every minimal covering system with distinct moduli has j-th smallest
  modulus at most exp(C j^2/log(j+1)), deduced from a bound on the least
  modulus of a covering of multiplicity s (the most classes sharing one
  modulus); explicit minimal covers reach 3*2^(j-3). A possible technique
  source for the non-lift congruence-cover route of L568.
tags: []
sources: []
license:
  klein_2023_jth_smallest_modulus_covering_system.pdf: reserved
  klein_2023_jth_smallest_modulus_covering_system_author_2023_06_26.pdf: unstated
created: 2026-09-05T09:58:25Z
updated: 2026-10-08T14:42:02Z
---

# Klein, Koukoulopoulos and Lemieux (2023): On the j-th smallest modulus of a covering system with distinct moduli

[[_index|..]]

[[klein_2023_jth_smallest_modulus_covering_system/claim_2_1|claim_2_1]]: Uses the exact Crittenden--Vanden Eynden interval theorem to turn every tail
of a minimal cover into a bounded-multiplicity cover.

[[klein_2023_jth_smallest_modulus_covering_system/definitions|definitions]]: Fixes the indexed-family convention and the arithmetic notation used in the
bounded-multiplicity argument.

[[klein_2023_jth_smallest_modulus_covering_system/distortion_intersection_bound|distortion_intersection_bound]]: States the precise Balister--Bollobas--Morris--Sahasrabudhe--Tiba measure
bound used in the moment expansion.

[[klein_2023_jth_smallest_modulus_covering_system/distortion_setup|distortion_setup]]: Defines the prime-by-prime sieve measures and proves that every update
preserves total fiber mass.

[[klein_2023_jth_smallest_modulus_covering_system/lemma_3_1|lemma_3_1]]: States the precise first-or-second-moment criterion imported from the
Balister--Bollobas--Morris--Sahasrabudhe--Tiba density paper.

[[klein_2023_jth_smallest_modulus_covering_system/lemma_3_2|lemma_3_2]]: Expands each new modulus into its old-prime and new-prime parts and applies
the union bound with the exact compatibility condition.

[[klein_2023_jth_smallest_modulus_covering_system/lemma_3_3|lemma_3_3]]: Extends the distortion moment estimates to multiplicity s and derives the
sixth power of the prime logarithm.

[[klein_2023_jth_smallest_modulus_covering_system/lemma_3_4|lemma_3_4]]: States the precise smooth-number reciprocal estimate used to control the
small-prime stages.

[[klein_2023_jth_smallest_modulus_covering_system/theorem_1|theorem_1]]: Bounds the j-th smallest modulus by applying the bounded-multiplicity theorem
to the shifted tail.

[[klein_2023_jth_smallest_modulus_covering_system/theorem_2|theorem_2]]: Constructs a minimal j-class cover and verifies coverage, ordering, and a
private witness for every class.

[[klein_2023_jth_smallest_modulus_covering_system/theorem_3|theorem_3]]: Bounds the smallest modulus by combining first- and second-moment estimates
across a smooth-number cutoff.

***

Jonah Klein, Dimitris Koukoulopoulos and Simon Lemieux, *On the $j$-th
smallest modulus of a covering system with distinct moduli*, International
Journal of Number Theory **20** (2024), no. 2, 471--479,
[DOI 10.1142/S1793042124500234](https://doi.org/10.1142/S1793042124500234).

## Source versions

The copy read for this card
is the eight-page [arXiv:2212.01299v2](https://arxiv.org/abs/2212.01299v2),
revised 23 August 2023 and internally dated 25 August. The arXiv record calls it
the final version to appear. For this version, the arXiv record names
arXiv's non-exclusive distribution license (arXiv:2212.01299), every other right
reserved. The author-hosted 26 June 2023 manuscript prints no copyright or
license line on any of its eight pages, and no download address is recorded for
it, so no host page was checked; the term is unstated.

For the author-hosted 26 June 2023 manuscript, also read,
a full visual and extracted-text comparison of all eight pages found the same
numbered statements, formulas, and mathematical proofs; the later arXiv file
changes the date and presentation. Result labels and page links below refer to
arXiv v2. The author publication list identifies the 2024 journal citation and
DOI. The publisher-typeset journal PDF was not acquired, so no byte or
pagination equivalence with that edition is claimed.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Complete proof chain

- [[klein_2023_jth_smallest_modulus_covering_system/definitions|Definitions]]
  fixes the indexed-family multiplicity convention.
- [[klein_2023_jth_smallest_modulus_covering_system/theorem_2|Theorem 2]]
  constructs a minimal $j$-class covering system and gives a private witness
  for every class.
- [[klein_2023_jth_smallest_modulus_covering_system/claim_2_1|Claim 2.1]]
  uses the exact external Crittenden--Vanden Eynden theorem to show that each
  shifted tail covers and has multiplicity $2^{j-1}$.
- [[klein_2023_jth_smallest_modulus_covering_system/distortion_setup|The distortion setup]]
  defines the prime-stage probability measures and proves fiber-mass
  preservation.
- [[klein_2023_jth_smallest_modulus_covering_system/lemma_3_2|Lemma 3.2]]
  gives the pointwise union bound with the exact Chinese-remainder
  compatibility condition.
- [[klein_2023_jth_smallest_modulus_covering_system/lemma_3_3|Lemma 3.3]]
  derives the multiplicity-$s$ first and second moments.
- [[klein_2023_jth_smallest_modulus_covering_system/theorem_3|Theorem 3]]
  combines those moments with a smooth-number cutoff to bound the least
  modulus at multiplicity $s$.
- [[klein_2023_jth_smallest_modulus_covering_system/theorem_1|Theorem 1]]
  applies Theorem 3 to the shifted tail and obtains
  $q_j\le\exp(Cj^2/\log(j+1))$.

The exact external inputs are the
[[klein_2023_jth_smallest_modulus_covering_system/lemma_3_1|distortion noncoverage criterion]],
the
[[klein_2023_jth_smallest_modulus_covering_system/distortion_intersection_bound|distortion measure bound]],
and the
[[klein_2023_jth_smallest_modulus_covering_system/lemma_3_4|smooth-number reciprocal tail]],
together with Crittenden--Vanden Eynden, the Chinese remainder theorem,
Mertens' estimate, and Chebyshev's prime-counting upper bound. Their precise
interfaces are stated, but their external proofs are not duplicated.

## Source corrections and scope

The reconstruction makes the following source-level details explicit.

- The last index range in Claim 2.1 begins at $1$, not the printed $0$, and
  the shifted collection is retained as an indexed family so its multiplicity
  is exactly $2^{\ell-1}$ even if residues coincide.
- The moments are defined through $j=J$; the printed $J-1$ conflicts with the
  immediately following sum through $J$.
- In Lemma 3.2, the regrouped union-bound factor remains $Q_{j-1}/Q$, and
  compatibility is modulo $g=\gcd(Q_{j-1},d_i)$, not modulo $d_i$. The
  source's next count and stated conclusion already use these corrected
  relations.
- Theorem 2's private witnesses address the overlap between $A_0,A_1$ and the
  last dyadic classes. Theorem 3 includes the finite range hidden by its
  $s\to\infty$ calculation. Its displayed asymptotic for $u$ is corrected by
  the harmless factor $1/3$ from $\log(Cs^3)\sim3\log s$.

These are compilation repairs, not author-issued errata. They do not change
any theorem statement. The source gives no explicit value for its absolute
constants. In particular, the case $j=1$ does not improve the explicit
minimum-modulus bound of the earlier density paper.

The introduction also attributes the earlier bounds $10^{16}$ to Hough,
$616000$ to Balister--Bollobás--Morris--Sahasrabudhe--Tiba, and $118$ to
Cummings--Filaseta--Trifonov under the additional square-free hypothesis. It
notes an independent result of Cummings--Filaseta--Trifonov giving an
unspecified constant for each fixed $j$. Those external proofs are not part of
this source unit, and the historical numbers are not presented here as a
current-status review.

## Bears on

**Bears on.** A possible technique source, not a consumed result. The
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|non-lift congruence-cover route]]
of [[../wiki/theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]
licenses anchors by residue classes modulo a certified divisor $m$ of the
period and poses a rung-uniform cover theorem with bounded design size. Its
recorded designs use one modulus, so nothing here is needed for them.
[[klein_2023_jth_smallest_modulus_covering_system/theorem_3|Theorem 3]]
would price a design that mixes moduli: a covering of $\mathbb Z$ of
multiplicity $s$, the largest number of its classes sharing one modulus, has
a modulus at most $\exp(c\log^2(s+1)/\log\log(s+2))$, and the
[[klein_2023_jth_smallest_modulus_covering_system/lemma_3_1|distortion noncoverage criterion]]
behind it can certify that a family of classes misses some integer. The
constants are not explicit, and the paper says nothing about Collatz anchors,
rungs or windows.

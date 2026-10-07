---
name: stewart_2013_divisors_lucas_lehmer
title: "Stewart (2013): On divisors of Lucas and Lehmer numbers"
desc: |
  Stewart (2013), held 2010 preprint: Theorem 1 bounds greatest prime factors
  of homogeneous cyclotomic values, with an effective parameter-dependent threshold.
tags: []
sources: []
license: reserved
created: 2026-07-25T02:26:23Z
updated: 2026-10-07T22:28:32Z
---

# Stewart (2013): On divisors of Lucas and Lehmer numbers

[[_index|..]]

[[stewart_2013_divisors_lucas_lehmer/evidence/_index|evidence/]]: Retained source-comparison records and inputs for the Stewart holding.

[[stewart_2013_divisors_lucas_lehmer/stewart_2013_divisors_lucas_lehmer.pdf|stewart_2013_divisors_lucas_lehmer.pdf]]: ...

[[stewart_2013_divisors_lucas_lehmer/theorem_1|theorem_1]]: Stewart's Theorem 1: an effective greatest-prime-factor bound for homogeneous
cyclotomic values, with its parameter hypotheses and threshold dependencies.

***

## Source

[[stewart_2013_divisors_lucas_lehmer/stewart_2013_divisors_lucas_lehmer.pdf|stewart_2013_divisors_lucas_lehmer.pdf]] is the canonical source.

The file is arXiv's PDF of v1 (`https://arxiv.org/pdf/1008.1274v1`); the copy's
retrieval date was not recorded. Held as
[stewart_2013_divisors_lucas_lehmer.pdf](stewart_2013_divisors_lucas_lehmer.pdf):
259,247 bytes. The arXiv record names arXiv's non-exclusive distribution license
(arXiv:1008.1274), every other right reserved.

The held document is C. L. Stewart, *On divisors of Lucas and Lehmer numbers*,
with the printed version stamp **arXiv:1008.1274v1 [math.NT], 6 Aug 2010**.
It has 18 PDF pages. Its title, author, and version stamp were inspected on the
first page image. The journal citation below is the existing bibliographic
cross-reference; the inspected text is this preprint, and no concordance to
journal page numbers has been established.

In this version, **Theorem 1 is display (7), manuscript p. 3 (PDF page 3,
zero-based index 2)**. Display (8) is the following consequence for integer
bases on manuscript p. 4 (PDF page 4, index 3), rather than the cyclotomic
bound itself. This corrects the prior attribution of Theorem 1 to display (8).
Necessary parameter and notation definitions are on manuscript pp. 1–3
(PDF pages 1–3, indices 0–2). Page-image inspection is confined to these
statement and definition regions and the display-label distinction on p. 4.
The proof heading and page number alone were inspected on manuscript p. 15
(PDF page 15, index 14), locating the start of §5; no proof text was read.

## Digest and reading status

Bibliographic cross-reference retained from the source card: Acta Math. 211
(2013), 291–314. The extraction uses the held 2010 preprint identified above.

[[stewart_2013_divisors_lucas_lehmer/theorem_1|Theorem 1 gives the canonical cyclotomic greatest-prime-factor statement, complete parameter hypotheses, and effective-threshold dependencies]].
Its hypotheses on the integer parameters do not impose the coprimality
conditions used in the earlier Lucas/Lehmer sequence definitions. The bound
is on the greatest prime factor of a homogeneous cyclotomic value; an effective
threshold is asserted in terms of the number of distinct prime factors of
alpha beta and the discriminant of Q(alpha/beta). No numerical threshold has
been extracted, and no order estimate follows merely from recording this bound.

Read status: claims checked — display (2) (Zsigmondy / Birkhoff–Vandiver as restated by Stewart: for integers a > b > 0 and n > 2, P(a^n - b^n) >= n + 1) read against the held copy at L75, which consumes it as one citable carrier of its primitive-divisor backbone and checks the (2, 1, 6) exception (P(63) = 7 = 6 + 1) against it; author-recorded; proofs not verified. This existing display (2) record is preserved without a new extraction or additional verification credit.

Read status for **Theorem 1 / display (7): claims checked**, author-recorded.
The statement, hypotheses, strict inequalities, constant 104, and threshold's
dependence/effectivity were read clause by clause on manuscript p. 3. Necessary
Lucas/Lehmer and greatest-prime-factor definitions on p. 1, the cyclotomic
product and integrality statement on p. 2, and omega on p. 3 were also read
against page images. The canonical page distinguishes the supplied sign and
logarithm conventions from the printed definitions. Display (8) on p. 4 was
inspected to distinguish its integer-base consequence from Theorem 1, not to
create another extracted result. No proof or cited reference was checked.

## Corpus uses and remaining limits

The
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic conductor order import lead cites the large-factor statement and explains the remaining order-bound gap]].
Its Stewart paragraph is the inspected consumer use. Recording Theorem 1's
hypotheses does not check them for the lead's proposed parameters or audit its
argument about orders. The source-to-consumer specialization and threshold
obligations remain separate from this source reading.

[[../wiki/theory/g0_cycles/L80_primitive_part_effectivity/_index|L80]]
cites Lemma 1 (manuscript p. 5, proved there as Lemma 6 of the paper's
reference [38]) as provenance for its intrinsic-prime clause, not as an
input: its proof is self-contained. Lemma 1 is located on the page image
of p. 5 but not claims checked here; it sits under § 2's standing
assumptions ((α + β)^2 and αβ non-zero integers, α/β not a root of unity),
and the print's "P(n/(3n))" is read by L80 as P(n/(3, n)).

The existing digest also records a proposed threshold use at
[[../wiki/research/g0_cycles/primitive_part_effectivity_l80/doors/coprime_base_points/_index|L80's coprime-base-points door]],
which names extracting the theorem's thresholds as one route through it;
Stewart-grade as the label for a missing rank input at
[[../wiki/research/g0_cycles/area1_shell_l372/doors/level_uniform_certificates/_index|L372's level-uniform certificates door]],
which does not cite the theorem itself; a restatement at L526's
mixed_exponent_prime_frontier route; and a comparison with
Bugeaud–Corvaja–Zannier gcd bounds on the wild-places side of the wall.
These other hooks retain their status as existing corpus references; their
parameter checks, thresholds and proposed rank/order implications have not
been examined here. The source proof and those application bridges remain
outside the recorded reading coverage.

## Retained source-statement review

Separately, the
[[stewart_2013_divisors_lucas_lehmer/evidence/verify/theorem_1/_index|retained examination reports a scoped source-statement PASS]]
for Theorem 1/display (7), necessary explicit definitions and the designated
source-facing consumer prefix. Supplied grouping, sign, absolute-value,
logarithm and threshold-enlargement conventions were assessed as labeled
additions; their mathematical equivalence was not established. Proofs,
numerical thresholds, order/application arguments and claim tiers remain
outside that decision. The linked record fixes the exact reviewed snapshots
and all reading, metadata and application limits; the author records above
remain attributed historical statements.

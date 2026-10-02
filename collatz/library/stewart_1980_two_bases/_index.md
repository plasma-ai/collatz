---
name: library/stewart_1980_two_bases
title: "Stewart (1980): digits of an integer in two bases"
desc: |
  Stewart (1980): for n > 25 the digits of n differing from fixed digits in
  two multiplicatively independent bases number more than
  log log n / (log log log n + C) - 1, C effective in the bases;
  Senge–Straus's bounded-digit-sum finiteness follows.
tags: []
sources: []
license: reserved
created: 2026-09-09T14:08:18Z
updated: 2026-09-09T19:02:04Z
---

# Stewart (1980): digits of an integer in two bases

[[library/_index|..]]

[[library/stewart_1980_two_bases/stewart_1980_two_bases.pdf|stewart_1980_two_bases.pdf]]: ...

[[library/stewart_1980_two_bases/theorem_1|theorem_1]]: If log a / log b is irrational then the number of digits of n differing
from fixed digits alpha, beta in bases a and b exceeds
log log n / (log log log n + C) - 1 for n > 25, with C effective in a, b.

***

## Source and access

Cameron L. Stewart, *On the representation of an integer in two different
bases*, Journal für die reine und angewandte Mathematik **319** (1980),
63–72. DOI:
[10.1515/crll.1980.319.63](https://doi.org/10.1515/crll.1980.319.63). The
[EuDML record](https://eudml.org/doc/152278) links a Göttingen (GDZ)
digitization that its resolver does not serve, and the publisher page is
subscription access. Inspected copy: the open author-institution scan
served by the
[University of Waterloo](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/j-reine-ange-math-1980.pdf)
(10 page images, no text layer; OEIS A004090 links the same file). Public
access is not a redistribution license. Held as
[stewart_1980_two_bases.pdf](stewart_1980_two_bases.pdf): 567,539 bytes,
SHA-256
`d536f1760a9064e3f42e90367c5114b61fd967413ca1ba68c0c68670482f1df7`. Page 1
prints "Copyright by Walter de Gruyter & Co." with the journal's fee code;
no license is stated. Distinct from the held
[[library/stewart_1975_greatest_prime_factor/_index|Stewart (1975)]] and
[[library/stewart_2013_divisors_lucas_lehmer/_index|Stewart (2013)]] cards.

## Digest and reading status

The introduction (printed page 63) recalls the Senge–Straus theorem (its
reference [4]; the print spells the name "Strauss" and dates the proof to
1970, while the corpus cites Senge–Straus 1973): the integers whose digit
sums in bases a and b both lie below a fixed bound form a finite set if
and only if log a / log b is irrational, by an ineffective
Thue–Siegel–Roth argument. For integers a, b, n > 1 and
digits 0 <= alpha < a, 0 <= beta < b, L_{alpha,a}(n) counts the digits
of the canonical base-a expansion of n that differ from alpha, and
L_{alpha,a,beta,b}(n) = L_{alpha,a}(n) + L_{beta,b}(n); the paper remarks
that this count is below C_1 log n for all n and above C_2 log n on
average.
[[library/stewart_1980_two_bases/theorem_1|Theorem 1]] (printed page 64):
if log a / log b is irrational then
L_{alpha,a,beta,b}(n) > log log n / (log log log n + C) - 1 for n > 25,
with C > 0 effectively computable in terms of a and b only. The same page
notes that Senge–Straus follows at alpha = beta = 0, since each digit sum
is at least the number of nonzero digits, and that for log a / log b
rational the count L_{0,a,0,b}(n) equals 2 infinitely often. Theorem 2
(same page) is the analog for the digits of a linear recurrence with a
dominant root; the corpus does not consume it. Theorem 1 is the reference
two-base digit-rigidity theorem, effective but doubly logarithmic in the
value scale.

The corpus holds a transcription and its comparison on
[[research/g2_divergence/coset_minimum_reduction_l419/leads/stewart_two_base_engine/_index|L419's
stewart_two_base_engine lead]], which states Theorem 1 with its digit
counts L_{alpha,a,beta,b}(n), records the alignment, localization and
scale obligations that block a direct import, and runs a finite-scale
crossover; the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/stewart_two_base_engine/_index|L568
copy]] refers to it.
[[research/spine_potential/g1_tower_kill_l527/leads/valuation_axis_ceiling/_index|valuation_axis_ceiling]]
lists the theorem as two-base digit rigidity that does not fire on its
two-integer shape, and
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
states explicitly that it is not consumed there.
[[research/spine_potential/g1_tower_kill_l527/routes/sparse_bank_stratification/_index|sparse_bank_stratification]]
restates the theorem in its digit-sum form and prices its doubly
logarithmic rate as calibration, not a kill;
[[research/g2_divergence/ks_mass_closing_composite_l565/routes/carry_flatness_instrument/_index|carry_flatness_instrument]]
names it as a doubly logarithmic tool against a linear 2-adic demand; and
[[research/g1_tower/shared_break_ledger_l428/routes/coset_minimum_duality/_index|coset_minimum_duality]]
lists it in its literature sweep as one of two published coset-minimum
floors. The frontier map's conductor-anchored paragraph records the doubly
logarithmic strength as below the polylogarithmic target. No claim
consumes the theorem.

**Read status: claims checked.** The definitions and remarks of page 63
and Theorem 1 with its Senge–Straus corollary on page 64 were read
clause by clause on the page images of the Waterloo scan; the L419 lead's
transcription agrees with the print in every clause. The proof (Section
3, printed pages 66–69, from the two lemmas of Section 2 on page 65:
Baker's method with Loxton–van der Poorten), the value of C, and Theorem
2 with its proof in Section 4 (pages 69–72) were not read; nothing here
verifies a proof.

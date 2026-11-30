---
name: wu_wang_2014_irrationality_measure_log3
title: "Wu–Wang (2014): On the irrationality measure of log 3"
desc: |
  Wu–Wang (2014): an effective linear independence measure for 1, log 2 and
  log 3 with exponent 4.1163051, giving mu(log 3) <= 5.1163051, against
  Rhin's 8.616... (1987) and Salikhov's 5.125... (2007).
tags: []
sources: []
license: reserved
created: 2026-10-27T04:03:35Z
updated: 2026-11-30T02:57:01Z
---

# Wu–Wang (2014): On the irrationality measure of log 3

[[_index|..]]

***

## Source

Qiang Wu and Lihong Wang, *On the irrationality measure of log 3*,
J. Number Theory 142 (2014), 264-273,
[doi:10.1016/j.jnt.2014.03.007](https://doi.org/10.1016/j.jnt.2014.03.007).
The copy read is the publisher's PDF, from the article's page at the DOI
above. It has 10 PDF pages carrying the printed pages 264-273. The first
printed page carries "© 2014 Elsevier Inc. All rights reserved."

No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

## Digest and reading status

The introduction (pp. 264-265) defines an irrationality measure of an
irrational α as a μ > 0 such that for any ε > 0 there is q_0(ε) > 0 with
|α - p/q| ≥ q^(-μ-ε) for all integers p and q with q ≥ q_0; it is
effective when q_0(ε) is effectively computable, and μ(α) is the least
such μ. Page 265 defines a linear independence measure ν of real numbers
α_0, ..., α_n linearly independent over Q: for any ε > 0 there is
H_0(ε) > 0 with |pα_0 + q_1α_1 + ... + q_nα_n| ≥ H^(-ν-ε) for all integers
p, q_1, ..., q_n with H = max(|q_1|, ..., |q_n|) ≥ H_0(ε); ν(α_0, ..., α_n)
is the least such ν, and μ(α) = ν(1, α) + 1. Theorem 1 (p. 266) states
that for any ε > 0 there is a positive integer H_0(ε), effectively
computable, such that
|p + q_1 log 2 + q_2 log 3| ≥ H^(-4.1163051-ε) for all integers p, q_1,
q_2 with H = max(|q_1|, |q_2|) ≥ H_0(ε). Corollary 1 (p. 266) is
μ(log 3) ≤ 5.1163051. The abstract compares this with μ(log 3) ≤ 8.616...
by G. Rhin in 1987 and μ(log 3) ≤ 5.125... by V. H. Salikhov in 2007. The
paper's keywords name the integer transfinite diameter, semi-infinite
linear programming and the LLL algorithm, and the abstract calls the
method "arithmetical". The threshold H_0(ε) is effective but not stated.
A later paper,
[[bondareva_luchin_salikhov_2018_symmetrized_polynomials_ln3/_index|Bondareva,
Luchin and Salikhov (2018)]], states the slightly smaller exponent 4.116201
by adding a quadratic symmetrized polynomial to Wu and Wang's construction.

**Read status: claims checked.** Theorem 1 and Corollary 1 (p. 266), and
the definitions they use, of an irrationality measure (pp. 264-265) and of
a linear independence measure (p. 265), were read clause by clause on the
page images; no proof was checked. A search of the transcription finds
H_0(ε) only in statements of its existence, with no value printed.
Salikhov's 2007 bound is known here only as the abstract and the
introduction (p. 265) report it.

## Bears on

**Bears on.** A bench entry, not a consumed result.
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger]] reads Theorem 1 as a joint measure for 1, log 2 and log 3,
deduces from it in one line, with p = 0, that log2(3) has irrationality
exponent at most 5.1163051, and puts the exponent 4.1163051 on its
sharpening bench as the smallest, among the sources it read, whose
threshold its source calls effectively computable. The same
ledger lists the paper among the non-sources of
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
since H_0(ε) is not printed and L328 needs every constant in print. No
claim consumes the paper.
[[../wiki/theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505's one-sided bound]]
starts from the two integrals of Salikhov that the introduction
reproduces, and derives its own constants; it does not use Theorem 1.

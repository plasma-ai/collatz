---
name: mazur_2026_natural_density_log_time/proposition_3_2
title: "Proposition 3.2: Rhin phase gap"
desc: |
  There is c in (0, 1] with ||q log_2 3||_(R/Z) >= c q^(-133/10) for every
  integer q >= 1, i.e. the phase estimate (14) with kappa = 143/10, deduced
  from Rhin's 1987 Proposition (exponent 13.3) in the case (0, -p, q); the
  Lean development reconstructs a weaker large-height form instead of
  assuming it. Claims checked; printed proof read, not verified.
tags: []
sources: []
created: 2026-09-09T23:13:06Z
updated: 2026-11-27T00:34:15Z
---

# Proposition 3.2: Rhin phase gap

[[mazur_2026_natural_density_log_time/_index|Source digest]]

***

## Statement

For t ∈ R let ‖t‖_{R/Z} = inf_{k ∈ Z} |t − k| (Section 3.1, page 6). The
transport proof consumes a phase estimate of the shape

    ‖q log_2 3‖_{R/Z} ≥ c q^{1−κ}    (q ∈ N_{>0}),    (14)

with a constant c in 0 < c ≤ 1 and an exponent κ > 2.

**Proposition 3.2** (Rhin phase gap; page 6). Some constant c with
0 < c ≤ 1 satisfies

    ‖q log_2 3‖_{R/Z} ≥ c q^{-133/10}    for every q ∈ N_{>0}.    (15)

That is, the phase estimate (14) holds with κ = 143/10 = 14.3.

## Proof and use

**Read status: claims checked; printed proof read, not verified.** The
statement, the definition of ‖·‖_{R/Z}, display (14) and the printed proof
were read clause by clause on the page image of page 6. The proof invokes
Rhin's Proposition (the paper's [13, p. 160, (7)]), which bounds the form
Λ = u_0 + u_1 log 2 + u_2 log 3 below by H^{-13.3} for integers u_0, u_1, u_2
with H = max(|u_1|, |u_2|) ≥ 2, and uses it only in the special case
(u_0, u_1, u_2) = (0, −p, q): for q ≥ 1 take an integer p nearest to
q log_2 3; the form q log 3 − p log 2 cannot vanish, as no positive power of
2 is a positive power of 3; because 3/2 < log_2 3 < 2, this p has
2 ≤ H = max(|p|, q) = max(p, q) ≤ 2q; so
‖q log_2 3‖_{R/Z} = |q log 3 − p log 2|/log 2 ≥ (2^{-13.3}/log 2) q^{-13.3},
and the smaller of this constant and 1 serves as the c of (15). The paper
says the source is used "only through a legitimate weakening of its
constant-one three-term statement". The proof is the paper's; Rhin's
Proposition itself is not checked here.

Corpus grounding. The printed input is the Proposition carded on
[[rhin_1987_pade_effective_measures/proposition|Rhin's page 160, display (7)]],
read there against the pages, and consumed as published by
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], whose
Case B is the same special case (0, −p, q) with H = p ≥ 2 and which derives the
explicit two-sided measure 1/(360 q^{14.3}) on the distance from log_2 3 to
p/q for all integers p and all q ≥ 1 (its card records its own standing).
Read at a nearest integer p, L328's bound gives
‖q log_2 3‖_{R/Z} > (1/360) q^{-13.3}, so the corpus's explicit constant
would instantiate the paper's existential c as 1/360; the paper does not
make this comparison and consumes nothing from the corpus. The paper notes
(page 6) that the same 13.3 proposition was used to bound hypothetical cycles
by Simons and de Weger, whose work the corpus records as
[[simons_de_weger_2010_mcycles_bounds/_index|the m-cycles card]] in
its v1.44 edition (the paper's reference [14] is the 2005 Acta Arithmetica
version), and that its role here is different: it controls the discrepancy
of the irrational rotation by log_2 3 when natural and reciprocal source
weights are compared.

Formal counterpart and cautions. The Lean development does not install Rhin's
proposition as an axiom (pages 6 and 24–25): Appendix E reconstructs a weaker
eventual large-height statement from Rhin's Padé construction
(`literalRhinLargeHeightBound` in
`Erdos1135/NumberTheory/Rhin/LiteralLargeHeight.lean`), absorbs the finite
frequency range symbolically by nonvanishing, and exports the existential
witness `existsPhaseGapRhin : ∃ c : ℝ, PhaseGap c (143 / 10 : ℝ)` in
`Erdos1135/ND/RhinPhaseGap.lean`, where `PhaseGap c kappa` bundles
`0 < c`, `c ≤ 1`, `2 < kappa` and
`c * Real.rpow (q : ℝ) (1 - kappa) ≤ nearestIntegerNorm ((q : ℝ) *
logTwoThree)` for every natural q > 0, where `logTwoThree` is `Real.log 3 /
Real.log 2` and `nearestIntegerNorm x` is `|x - (round x : ℝ)|`. The paper
states that this formal
milestone claims no explicit phase constant, no printed crossover, not Rhin's
full constant-one all-height theorem, and not the sharper exponent 7.616
(page 25), and that Rhin's 7.616 line is not used because its effective
threshold is not printed in a form the proof consumes (page 17). See the
[[mazur_2026_natural_density_log_time/formalization|formalization page]].

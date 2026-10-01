---
name: library/mazur_2026_natural_density_log_time/proposition_3_2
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
updated: 2026-09-09T23:13:06Z
---

# Proposition 3.2: Rhin phase gap

[[library/mazur_2026_natural_density_log_time/_index|Source digest]]

***

## Statement

For t ∈ R let ‖t‖_{R/Z} = inf_{k ∈ Z} |t − k| (Section 3.1, page 6). The
phase estimate consumed by the transport proof has the form

    ‖q log_2 3‖_{R/Z} ≥ c q^{1−κ}    (q ∈ N_{>0}),    (14)

where 0 < c ≤ 1 and κ > 2.

**Proposition 3.2** (Rhin phase gap; page 6). There is a c ∈ (0, 1] for which

    ‖q log_2 3‖_{R/Z} ≥ c q^{-133/10}    (q ∈ N_{>0}).    (15)

Equivalently, (14) holds with κ = 143/10 = 14.3.

## Proof and use

**Read status: claims checked; printed proof read, not verified.** The
statement, the definition of ‖·‖_{R/Z}, display (14) and the printed proof
were read clause by clause on the page image of page 6. The proof invokes
Rhin's Proposition (the paper's [13, p. 160, (7)]): for integers u_0, u_1,
u_2 with H = max(|u_1|, |u_2|) ≥ 2, the form Λ = u_0 + u_1 log 2 + u_2 log 3
satisfies |Λ| ≥ H^{-13.3}. It uses only the special case
(u_0, u_1, u_2) = (0, −p, q): given q ≥ 1, choose a nearest integer p to
q log_2 3; the form q log 3 − p log 2 is nonzero, since no positive power of
2 equals a positive power of 3; since 3/2 < log_2 3 < 2, the nearest-integer
choice gives 2 ≤ H = max(|p|, q) = max(p, q) ≤ 2q; hence
‖q log_2 3‖_{R/Z} = |q log 3 − p log 2|/log 2 ≥ (2^{-13.3}/log 2) q^{-13.3},
and capping this constant by 1 proves the claim. The paper says the source is
used only through a legitimate weakening of its constant-one three-term
statement. The proof is the paper's; Rhin's Proposition itself is not checked
here.

Corpus grounding. The printed input is the Proposition carded on
[[library/rhin_1987_pade_effective_measures/proposition|Rhin's page 160, display (7)]],
read there against the held pages, and consumed as published by
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], whose Case B
is the same special case (0, −p, q) with H = p ≥ 2 and which derives the
explicit two-sided measure 1/(360 q^{14.3}) on the distance from log_2 3 to
p/q for all integers p and all q ≥ 1 (its card records its own standing).
Read at a nearest integer p, L328's bound gives
‖q log_2 3‖_{R/Z} > (1/360) q^{-13.3}, so the corpus's explicit constant
would instantiate the paper's existential c as 1/360; the paper does not
make this comparison and consumes nothing from the corpus. The paper notes
(page 6) that the same 13.3 proposition was used to bound hypothetical cycles
by Simons and de Weger, whose work the corpus holds as
[[library/simons_de_weger_2010_mcycles_bounds/_index|the m-cycles card]] in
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
`c * q^(1 - kappa) ≤ nearestIntegerNorm (q * logTwoThree)` for every natural
q > 0, with `logTwoThree = Real.log 3 / Real.log 2` and
`nearestIntegerNorm x = |x - round x|`. The paper states that this formal
milestone claims no explicit phase constant, no printed crossover, not Rhin's
full constant-one all-height theorem, and not the sharper exponent 7.616
(page 25), and that Rhin's 7.616 line is not used because its effective
threshold is not printed in a form the proof consumes (page 17). See the
[[library/mazur_2026_natural_density_log_time/formalization|formalization page]].

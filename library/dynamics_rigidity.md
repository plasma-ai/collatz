---
name: dynamics_rigidity
desc: |
  Measure rigidity and self-similar measures: Rudolph's x2-x3 measure-rigidity
  dichotomy, the Bourgain-Lindenstrauss-Michel-Venkatesh effective x2-x3
  results (explicit density rates and entropy dichotomies), and Varju's survey
  of recent progress on Bernoulli convolutions and the entropy/Fourier-decay
  methods behind it, and two unrefereed 2026 release preprints on
  self-similar measures on the line, held with their transfer gap stated.
tags: []
sources: []
created: 2026-07-25T02:24:57Z
updated: 2026-10-07T06:27:32Z
---

# dynamics_rigidity

***

Compare the measure hypotheses below with
[[matthews_watts_1984_generalized_syracuse/_index|generalized Syracuse
frequency results]] and [[matthews_1992_borel_measures/_index|Borel
measure constructions]]. To use an entropy or rigidity theorem, construct the
measure, establish its required invariances and entropy, and explain how the
conclusion constrains the arithmetic orbit of interest. These are constructive
research obligations; a Haar-null integer subset by itself rules out only the
bare transfer of an almost-everywhere assertion.

## Source catalog

Sources in this subject are cataloged individually:

- [[bourgain_lindenstrauss_michel_venkatesh_2009_effective_xaxb/_index|bourgain_lindenstrauss_michel_venkatesh_2009_effective_xaxb]]
- [[varju_2016_bernoulli_convolutions/_index|varju_2016_bernoulli_convolutions]]
- [[openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|openai_2026_entropy_rate_dimension_formula_self_similar_measures]]
- [[openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions/_index|openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions]]
- [[rudolph_1990_x2_x3_invariant_measures/_index|rudolph_1990_x2_x3_invariant_measures]]

## Self-similar measures on the line (2026 release preprints)

Two unrefereed release preprints (claims checked at most; the entropy-rate
formula's Theorem 1.1 and Corollaries 6.3 and 6.4 formally verified by a Lean
build, the other proofs not verified) extend the Bernoulli-convolution toolkit that
[[varju_2016_bernoulli_convolutions/_index|Varjú's 2016 survey]] records.
[[openai_2026_entropy_rate_dimension_formula_self_similar_measures/_index|The
entropy-rate dimension formula]] claims dim_H μ = min{1, h_RW/χ} for every
finite self-similar measure on the real line, with signed unequal
contraction ratios and exact overlaps allowed and no separation hypothesis,
and min{1, s_*} for the attractor without exact overlaps.
[[openai_2026_arithmetic_classification_non_pisot_bernoulli_convolutions/_index|The
arithmetic classification]] claims a singular-versus-absolutely-continuous
criterion for every unbiased Bernoulli convolution by one-sided
approximation from finite sets of height-one algebraic units, and
singularity at the reciprocals of every quartic Salem number in (1, 2) and
of the non-Pisot real root of one explicit degree-31 polynomial.

The transfer gap is the same for both. The results are archimedean: they
concern real measures and the Hausdorff dimension or Lebesgue type of a
real measure, and neither carries an effective scale bound or a decay rate
(the dimension paper says the scale-band endpoints in its proof have no
asserted effective bound; the classification paper's Salem parameters are
singular although their Fourier transforms tend to zero). The corpus's
self-similar objects are 2-adic or 3-adic laws, and its open doors need
2-adic or 3-adic Fourier decay with power savings and explicit per-step
constants. The hooks on the two cards are prospective; no corpus claim or
research page consumes either paper.

## Higher-rank comparison

[[einsiedler_katok_lindenstrauss_2006_littlewood/_index|Einsiedler–Katok–Lindenstrauss]]
provides a precise comparison between measure rigidity and exceptional-set
size. Its diagonal-action and entropy hypotheses must be supplied by an actual
model; small Hausdorff dimension does not exclude a specified arithmetic point.
See [[reading_routes|the discrepancy and rigidity route]].

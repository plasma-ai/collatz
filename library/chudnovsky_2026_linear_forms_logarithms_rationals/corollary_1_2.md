---
name: chudnovsky_2026_linear_forms_logarithms_rationals/corollary_1_2
title: "Corollary 1.2: homogeneous linear forms in logarithms of rationals"
desc: |
  The case h_0 = 0 of Theorem 1.1: for positive rationals a_1, ..., a_n
  without a power relation and every eps > 0, |h_1 log a_1 + ... + h_n log a_n|
  >= C max_i |h_i|^(-n-eps) for every nonzero h, C stated not effective; the
  exponent is not claimed optimal. At n = 2 it bounds the form that L328
  and the cycle ladder bound by Rhin's measure. Unrefereed arXiv v1; claims
  checked; the author's Lean proof is not built here.
tags: []
sources: []
created: 2026-11-25T05:14:34Z
updated: 2026-11-25T14:39:13Z
---

# Corollary 1.2: homogeneous linear forms in logarithms of rationals

[[chudnovsky_2026_linear_forms_logarithms_rationals/_index|Source digest]]

***

## Statement

**Corollary 1.2** (page 2). Let `n >= 1` and let `a_1, ..., a_n` be positive
rational numbers without a power relation, in the sense of
[[chudnovsky_2026_linear_forms_logarithms_rationals/theorem_1_1|Theorem
1.1]]. For every `eps > 0` there is `C > 0` such that for all `h` in `Z^n`
other than zero,

    C max_i |h_i|^(-n-eps) <= |h_1 log a_1 + ... + h_n log a_n|.

It is the case `h_0 = 0` of Theorem 1.1, since `H(0, h) = max_i |h_i|` for
`h` other than zero (page 22). Logarithms are real and natural.

## Effectivity and range

The constant is that of Theorem 1.1 at `h_0 = 0`, which the paper states is
not effective (page 2). The bound is stated for every nonzero `h`. The exponent
`n` is not claimed optimal here: for forms without a constant term,
Minkowski's argument shows only that the exponent cannot be smaller than
`n - 1` (Section 1.2, page 2). For `n = 2` the paper credits the case to
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|Corollary
11.5 of the author's October 2026 paper]], which gives the same exponent
`2 + eps` with no value for its constant; the present proof obtains it again
rather than citing it (Section 9.1, page 23).

## Proof and read status

**Read status: claims checked; proof not checked.** The statement and its
derivation from Theorem 1.1 were read clause by clause on the page image of
page 2, and the derivation was restated in the proof of Theorems 1.3 and 1.1
(Section 8.5, page 22), read in the text layer. The proof of Theorem 1.1 is
not checked.

**Formalization, as the author reports it.** The corollary is
`QuadraticPi.CLogCorollaries.linear_forms_in_logarithms`; the proposition is
`NLogTarget.Measure n`, and `measure_of_measureC` derives it from
`MeasureC n` (page 2). The paper reports the same axiom audit and build as
for Theorem 1.1, recorded on the
[[chudnovsky_2026_linear_forms_logarithms_rationals/_index|source digest]]
with the toolchain pin and the advisory range. The Lean statement of
`NLogTarget.Measure n` is not printed in the paper and was not read here. The
corpus has not built or audited the proof, so it is not formalized evidence
here.

## Corpus use

No corpus page consumes the corollary. For `n = 2` and `(a_1, a_2) = (2, 3)`
it bounds `|h_1 log 2 + h_2 log 3|` below by `C max(|h_1|, |h_2|)^(-2-eps)`,
the homogeneous form to which
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328 applies
Rhin's Proposition with u_0 = 0 in its Case B]] and to which
[[../wiki/problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|Simons
and de Weger's Lemma 12 applies it for the ceilings of the cycle ladder]].
Rhin's bound there is `H^(-13.3)` with every constant in print; this one has
the exponent `2 + eps` and a constant that is not effective, so neither L328
nor any rung of the ladder changes.

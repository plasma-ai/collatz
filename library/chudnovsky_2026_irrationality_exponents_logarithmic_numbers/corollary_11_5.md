---
name: chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5
title: "Corollary 11.5: a homogeneous two-logarithm measure with exponent 2 + eps"
desc: |
  For multiplicatively independent positive rationals a, b and every
  eps > 0 there is c > 0 with |p log a + q log b| >= c max(1, |p|, |q|)^(-2-eps)
  for every nonzero integer pair; no constant term. The constant is given no
  value. For (2, 3) it is the form Rhin's measure bounds with exponent 13.3.
  Unrefereed arXiv v1; claims checked, proof not verified; the author's
  Lean endpoint is not built here.
tags: []
sources: []
created: 2026-11-25T05:14:34Z
updated: 2026-11-25T05:14:34Z
---

# Corollary 11.5: a homogeneous two-logarithm measure with exponent 2 + eps

[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/_index|Source digest]]

***

## Statement

**Corollary 11.5** (page 46). Let `a, b` be positive rationals that are
multiplicatively independent, in the sense of
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/theorem_11_1|Theorem
11.1]]. For every `eps > 0` there is `c_{a,b,eps} > 0` such that

    |p log a + q log b| >= c_{a,b,eps} max(1, |p|, |q|)^(-2-eps)

for every integer pair `(p, q)` other than `(0, 0)`.

The bound holds for every nonzero pair, pairs with a zero coordinate
included, with no exceptional set. The form is homogeneous: the paper says
the corollary asserts no exponent for a form with a third, independently
varying integer constant term (page 46). Logarithms are real and natural.

## Effectivity and range

The constant is given no value or computable bound. The proof (page 46)
derives from Theorem 11.1, for `xi = log a / log b`, a constant `c_0 > 0` with
`|xi - r/s| >= c_0 s^(-3-eps)` for all integers `r` and `s >= 1`: infinitely
many exceptions would give exponent at least `3 + eps`, and over the finitely
many others `s^(3+eps) |xi - r/s|` has a positive minimum. It then takes
`c_{a,b,eps} = |log b| min(c_0, 1)`. Since Theorem 11.1 bounds neither the
number nor the size of those exceptions, the minimum, and with it the
constant, is not computed. The paper's appendix says only that the constant
depends on the two bases and the exponent slack (entry 23, page 98). The
exponent `2 + eps` is not claimed to be optimal.

## Proof and read status

**Read status: claims checked.** The statement, its proof and the paragraph
after it were read clause by clause on the page image of page 46. The proof
is the reduction just described, from
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/theorem_11_1|Theorem
11.1]], whose own proof is not checked here; the reduction was read but not
independently verified.

**Formalization, as the author reports it.** Appendix A lists the corollary
as entry 23, a direct checked endpoint,
`QuadraticPi.rationalTwoLog_linearForm_lowerBound`, uniform over every nonzero
integer pair with coefficient height `max(1, |p|, |q|)` (page 98). The Lean
statement is not printed in the paper and was not read here. The toolchain
pin, the advisory range and the reported build are on the
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/_index|source
digest]]. The corpus has not built or audited the endpoint, so it is not
formalized evidence here.

## Corpus use

No corpus page consumes the corollary. For `(a, b) = (2, 3)` it bounds the
form that Rhin's 1987 Proposition bounds with `u_0 = 0`, by
`H^(-13.3)` for `H = max(|u_1|, |u_2|) >= 2`, every constant in print.
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328 applies
that Proposition with u_0 = 0 in its Case B]], and
[[../wiki/problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|Simons
and de Weger's Lemma 12 applies it with u_0 = 0 to (K + L) log 2 - K log 3]]
for the ceilings of the cycle ladder. The corollary's exponent `2 + eps`
replaces 13.3 only with a constant that is not given, so neither L328 nor any
rung of the ladder changes. The form in `n` logarithms, with exponent
`n + eps`, is
[[chudnovsky_2026_linear_forms_logarithms_rationals/corollary_1_2|Corollary
1.2 of the author's November 2026 paper]], which credits its two-logarithm
case to this corollary and calls its constant not effective.

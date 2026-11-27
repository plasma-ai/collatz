---
name: chudnovsky_2026_linear_forms_logarithms_rationals
title: "Chudnovsky (2026): an ineffective measure for linear forms in logarithms of rationals"
desc: |
  Chudnovsky's arXiv preprint (v1, November 2026, unrefereed): for positive
  rationals a_1, ..., a_n with no multiplicative relation and every eps > 0,
  |h_0 + h_1 log a_1 + ... + h_n log a_n| >= C H^(-n-eps), the exponent n
  best possible and C stated not effective. At n = 2 it bounds the forms in
  1, log 2, log 3 that Rhin's measure bounds, but with no usable constant, so
  L328 and the cycle ladder do not change. Claims checked; the author's Lean
  proof is not built here.
tags: []
sources: []
license: reserved
created: 2026-11-25T05:14:34Z
updated: 2026-11-25T14:39:13Z
---

# Chudnovsky (2026): an ineffective measure for linear forms in logarithms of rationals

[[_index|..]]

[[chudnovsky_2026_linear_forms_logarithms_rationals/corollary_1_2|corollary_1_2]]: The case h_0 = 0 of Theorem 1.1: for positive rationals a_1, ..., a_n
without a power relation and every eps > 0, |h_1 log a_1 + ... + h_n log a_n|
>= C max_i |h_i|^(-n-eps) for every nonzero h, C stated not effective; the
exponent is not claimed optimal. At n = 2 it bounds the form that L328
and the cycle ladder bound by Rhin's measure. Unrefereed arXiv v1; claims
checked; the author's Lean proof is not built here.

[[chudnovsky_2026_linear_forms_logarithms_rationals/theorem_1_1|theorem_1_1]]: For n >= 1, positive rationals a_1, ..., a_n without a power relation and
every eps > 0 there is C > 0 with C H^(-n-eps) <= |h_0 + sum h_i log a_i|
for every nonzero integer vector, H = max(1, |h_0|, ..., |h_n|). The
exponent is best possible; C is stated not effective. Unrefereed arXiv v1;
claims checked, proof not checked; the author's Lean proof is not built
here.

***

## Source and access

Gregory V. Chudnovsky, *Linear forms in logarithms of rational numbers: an
ineffective measure with the best possible exponent*,
[arXiv:2611.30820v1](https://arxiv.org/abs/2611.30820v1), submitted
23 November 2026, 28 pages, MSC 11J86 (secondary 11J82, 68V20), with the
comment "28 pages. Lean 4 sources in the ancillary files"; available as a
[PDF](https://arxiv.org/pdf/2611.30820v1). The arXiv record, read 2026-11-25,
lists v1 as the only version. The paper is dated November 22, 2026 (page 1).
The copy read is the v1 PDF; its PDF and printed page numbers agree, and
every locator below refers to it. The paper is an unrefereed preprint.

The arXiv record links the
[non-exclusive distribution license](https://arxiv.org/licenses/nonexclusive-distrib/1.0/),
read 2026-11-25. Its term is `reserved`. No file of this source is held: no
license on record permits its redistribution, and the card cites the edition
it names above. The Lean project in the record's ancillary files is not held
either; of it, only `REPRODUCTION.txt` and `lean/lean-toolchain` were read.
`REPRODUCTION.txt` states that the 300 Lean files the paper adds are under the
Apache License 2.0 and that the files taken from OpenAI's proof sources carry
their own notice; the license files themselves were not read.

The paper states that its method is the interpolation-determinant method of
[[openai_2026_irrationality_exponent_of_pi_is_2/_index|OpenAI's preprint on
the irrationality exponent of pi]], carried to logarithms of rationals by Liu,
Jiang and Zhang (arXiv:2610.10192, not carded here) and by
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/_index|the
author's October 2026 paper]]; that the case `n = 1` of its theorem first
appeared in Liu, Jiang and Zhang's preprint; that the case `n = 2` of its
corollary is in the October paper; and that the investigation, proof
development, formalization and exposition were carried out with Claude
(Anthropic) (page 1).

## Digest and reading status

**Results extracted.**

- [[chudnovsky_2026_linear_forms_logarithms_rationals/theorem_1_1|Theorem 1.1]]
  (page 1): for `n >= 1`, positive rationals `a_1, ..., a_n` without a power
  relation and every `eps > 0`, there is `C > 0` with
  `C H^(-n-eps) <= |h_0 + h_1 log a_1 + ... + h_n log a_n|` for every nonzero
  integer vector, `H = max(1, |h_0|, ..., |h_n|)`.
- [[chudnovsky_2026_linear_forms_logarithms_rationals/corollary_1_2|Corollary 1.2]]
  (page 2): the case `h_0 = 0`, with `max_i |h_i|` as the height.

The proof is an induction on `n` from the case `n = 1`, the exponent-two
theorem for `log a`: Theorem 1.3 (page 2) passes from `n - 1` to `n`
logarithms given an interpolation statement, which Theorem 1.4 (page 2)
states for every number of torus coordinates. Neither is extracted.

**Read status: claims checked** for Theorem 1.1 and Corollary 1.2, read
clause by clause on the page images of pages 1 and 2, with the definitions of
`H` and of a power relation (page 1) and the context of Section 1.2 (page 2).
Section 9 (pages 22-23) and Appendix A (pages 23-28) were read in full, the
Lean statement of Appendix A.1 also on the page image of page 23; Section 2
(pages 3-7) and Section 8 (pages 20-22) were read in the text layer for the
structure of the argument. Sections 3 to 7 were not read beyond the opening
of Section 3, and no part of the proof is checked.

**Effectivity.** The paper states that `C` is not effective (abstract, page 1;
page 2; Section 9.3, page 23). For each `n >= 2` the proof argues that there
cannot be a certain number `m` of approximations in general position whose
denominators grow as fast as its thresholds require, `m` depending on `eps`,
and gives no bound for the denominators themselves; the induction also uses
the constants of the case `n - 1` (Lemma 2.5, page 5), and its base, the case
`n = 1`, is taken from the earlier papers. The exponent `n` of Theorem 1.1
cannot be lowered, by Minkowski's theorem on linear forms (Section 1.2,
page 2); the paper treats that optimality as context and does not formalize
it (Section 9.2, page 23). For the forms without a constant term, Minkowski's
argument gives only `n - 1` (page 2), so the exponent of Corollary 1.2 is not
claimed optimal.

**Formalization, as the author reports it.** The Lean 4 development
(version 4.34.1, with Mathlib) sits on the Lean supplement of the October
paper, whose 1604 files it keeps unchanged, and adds 300 files (pages 23 and
27-28). Theorem 1.1 is
`QuadraticPi.CLogMainTheorem.linear_forms_in_logarithms_with_constant`, with
`measureC_all` as the induction, and Corollary 1.2 is
`QuadraticPi.CLogCorollaries.linear_forms_in_logarithms` (pages 2 and 24).
The paper reports that `#print axioms` lists only `propext`,
`Classical.choice` and `Quot.sound` for the sixteen audited statements, that
its 68 `CLog` files contain no `sorry`, `admit`, added axiom or
`native_decide`, and that both results are proved with no hypotheses beyond
their statements (page 24). It reports a build of 22 November 2026 from a
clean copy of the sources, 5976 jobs without errors, with Mathlib taken from
its prebuilt cache rather than rebuilt (page 28). The proposition `MeasureC n`
printed in Appendix A.1 (page 23) was read against Theorem 1.1: positive
rational `a_i` with no power relation, every `eps > 0`, some `C > 0`, and every
`(h_0, h)` other than zero with `C * heightC h_0 h ^ (-n - eps)` at most the
absolute value of the form, `heightC` being `max(1, |h_0|, |h_1|, ..., |h_n|)`;
it states the theorem as printed. That is a reading of the paper's printout,
not of the Lean files. The project's `lean/lean-toolchain` pins
`leanprover/lean4:v4.34.1`, the supplement's own pin. The Lean kernel advisory
of 2 August 2026 (<https://openwall.com/lists/oss-security/2026/08/02/1>)
states the affected range as all Lean 4 versions up to and including v4.31.0,
and nightlies through 2026-07-27, fixed in nightly-2026-07-29; v4.34.1 lies
outside that range. Not formalized, by the paper's account (Section 9.2): the
optimality of the exponent, the comparison with Baker's theory, the extension
to rationals with power relations and the equivalent simultaneous-approximation
form. The corpus has not built, replayed or audited the development, and no
corpus Lean module uses it, so it is not formalized evidence here.

## Bears on

**Bears on.** With `n = 2` and `(a_1, a_2) = (2, 3)`, Theorem 1.1 gives, for
every `eps > 0`, a constant `C > 0` that is not effective with
`|h_0 + h_1 log 2 + h_2 log 3| >= C max(1, |h_0|, |h_1|, |h_2|)^(-2-eps)` for
every nonzero integer vector. That is the form of Rhin's 1987 Proposition,
which bounds it by `H^(-13.3)` with `H = max(|u_1|, |u_2|) >= 2` and every
constant in print; here the exponent is the best possible and the constant is
unknown.
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the
depth law that applies Rhin's Proposition with u_0 = 0 to get
|log2(3) - p/q| > 1/(360 q^14.3) for all p and q >= 1 and the u = 1 kill at
X_f >= 2^295]], uses only the homogeneous case, where Corollary 1.2 gives the
same exponent `2 + eps`, the case the paper credits to
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|Corollary
11.5 of the October paper]]. No explicit exponent, constant and threshold
follow from a constant that is not effective, so L328's statement, derivation,
Lean declaration and tier and the 2^295 threshold are unchanged, and
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|the
L328 source ledger's sharpening bench, which reopens only with a computed
threshold]], gains no candidate.

For [[../wiki/problems/collatz/no_nontrivial_cycles/_index|the cycle
problem]], the same holds for the exclusion ladder: its ceilings on K come
from Rhin's measure applied with `u_0 = 0` in
[[../wiki/problems/collatz/no_nontrivial_cycles/claims/2005_01_01_simons_de_weger|Simons
and de Weger's Lemma 12]], which
[[../wiki/problems/collatz/no_nontrivial_cycles/claims/2022_01_02_hercher|Hercher's
m <= 91]] consumes. This paper bounds that form with exponent `2 + eps` but no
effective constant, so it yields no numerical ceiling and moves no rung.
Whether its exponent would change how the ceilings grow with m, once a
constant were known, is not derived here.

The general bank-pair case of
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/two_completion_bank_pinch/_index|the
two-completion bank pinch lead]] leaves a form in `log 2`, `log 3` and
`log(m'/m)` and asks for an explicit three-logarithm bound. Theorem 1.1 with
`n = 3` bounds such a form whenever 2, 3 and `m'/m` have no power relation,
but with a constant that is not effective, so it does not meet that request.
No corpus page consumes this paper.

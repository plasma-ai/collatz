---
name: chudnovsky_2026_linear_forms_logarithms_rationals/theorem_1_1
title: "Theorem 1.1: linear forms in logarithms of rationals, exponent n + eps"
desc: |
  For n >= 1, positive rationals a_1, ..., a_n without a power relation and
  every eps > 0 there is C > 0 with C H^(-n-eps) <= |h_0 + sum h_i log a_i|
  for every nonzero integer vector, H = max(1, |h_0|, ..., |h_n|). The
  exponent is best possible; C is stated not effective. Unrefereed arXiv v1;
  claims checked, proof not checked; the author's Lean proof is not built
  here.
tags: []
sources: []
created: 2026-11-25T05:14:34Z
updated: 2026-11-25T15:23:08Z
---

# Theorem 1.1: linear forms in logarithms of rationals, exponent n + eps

[[chudnovsky_2026_linear_forms_logarithms_rationals/_index|Source digest]]

***

## Statement

For `(h_0, h)` in `Z x Z^n` put `H(h_0, h) = max(1, |h_0|, |h_1|, ..., |h_n|)`.
Real numbers `a_1, ..., a_n` have no power relation if
`a_1^(h_1) ... a_n^(h_n) = 1` with `h` in `Z^n` implies `h = 0` (page 1).
Logarithms are real and natural.

**Theorem 1.1** (page 1). Let `n >= 1` and let `a_1, ..., a_n` be positive
rational numbers without a power relation. For every `eps > 0` there is
`C > 0` such that for all `(h_0, h)` in `Z x Z^n` other than zero,

    C H(h_0, h)^(-n-eps) <= |h_0 + h_1 log a_1 + ... + h_n log a_n|.

The constant depends on `n`, the `a_i` and `eps`, and on nothing else; the
bound is stated for every nonzero integer vector, with no exceptional set and
no lower limit on the height. The height includes the constant term `h_0`.
For `n = 1` the statement is the assertion that the irrationality exponent of
`log a` is 2 for every positive rational `a` other than 1, which the paper
takes from Liu, Jiang and Zhang and from the author's October 2026 paper
(page 2).

## Effectivity and range

The paper states that `C` is not effective: the proof derives a contradiction
from the existence of sufficiently many exceptional vectors (page 2). For
`n >= 2` it argues that there cannot be `m = nt` approximations, `t` and so `m`
depending on `eps`, whose slope vectors are in general position and whose
denominators grow as fast as its thresholds require, and it gives no bound
for the denominators themselves; the step from `n - 1` to `n` also uses the
constants of the case `n - 1` (Lemma 2.5, page 5), and the base `n = 1` is
taken from the earlier papers (Section 9.3, page 23).

The exponent `n` cannot be replaced by a smaller one: by Minkowski's theorem
on linear forms, for any reals `lambda_1, ..., lambda_n` and every `Q >= 1`
some nonzero integer vector has `|h_i| <= Q` for `i >= 1` and
`|h_0 + h . lambda| <= Q^(-n)` (Section 1.2, page 2). The paper treats this
optimality as context and does not formalize it (Section 9.2, page 23).

## Proof and read status

**Read status: claims checked; proof not checked.** The statement and the
definitions of `H` and of a power relation were read clause by clause on the
page image of page 1, and the effectivity remarks on the page images of
pages 2 and 23. The proof is an induction on `n`: Theorem 1.3 (page 2)
passes from `n - 1` to `n` logarithms given the interpolation statement of
Definition 3.6, which Theorem 1.4 (page 2) states and the paper argues by a
curve inequality, itself by induction on the number of torus coordinates from
the
two-torus inequality of the October paper. The step reduces the theorem to
bounding the denominators of good approximation pairs (Section 2, pages 3-7) and
excludes a supply of such pairs by comparing an arithmetic lower bound with
an analytic upper bound for one interpolation determinant on
`G_m^(n) x G_a^(m)` (Sections 6-8). In Lemma 8.1 (page 20) the parameters
exist exactly when the exponent `nu` of the approximation pairs exceeds
`n + 1`, one more than the theorem's exponent, and the paper names this as
the source of the exponent (page 21). Sections 2 and 8 were read in the text
layer for this structure; Sections 3 to 7 were not read beyond the opening of
Section 3, and no step is verified here.

**Formalization, as the author reports it.** The theorem is
`QuadraticPi.CLogMainTheorem.linear_forms_in_logarithms_with_constant`, and
`measureC_all` proves the proposition `MeasureC n` for every `n >= 1` by
induction (pages 2 and 23-24). The paper reports axiom reports listing only
`propext`, `Classical.choice` and `Quot.sound` and no hypotheses beyond the
statement (page 24). Its printed `MeasureC n` (page 23) was read against the
statement above and states it as printed; the Lean files were not read. The
toolchain pin, `leanprover/lean4:v4.34.1`, lies outside the range that the
Lean kernel advisory of 2 August 2026 states as affected (up to and including
v4.31.0, and nightlies through 2026-07-27); the
[[chudnovsky_2026_linear_forms_logarithms_rationals/_index|source digest]]
records the reported build. The corpus has not built or audited the proof, so
it is not formalized evidence here.

## Corpus use

No corpus page consumes the theorem. With `n = 2` and `(a_1, a_2) = (2, 3)` it
bounds the form `u_0 + u_1 log 2 + u_2 log 3` of Rhin's 1987 Proposition,
which
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328 turns into
its explicit measure of log2(3)]], with the exponent `2 + eps` in place of
13.3 but a constant that is not effective, so L328 and its kill threshold do
not change. With `n = 3` it bounds forms in `log 2`, `log 3` and a third
rational logarithm, the kind of form
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/two_completion_bank_pinch/_index|the
two-completion bank pinch lead]] needs bounded explicitly, again without an
effective constant.

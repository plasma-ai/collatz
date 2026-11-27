---
name: chudnovsky_2026_irrationality_exponents_logarithmic_numbers/theorem_11_1
title: "Theorem 11.1: ratios of rational logarithms have exponent at most 3"
desc: |
  For multiplicatively independent positive rationals a, b,
  2 <= mu(log a / log b) <= 3; in particular mu(log 2 / log 3) <= 3, so
  mu(log2(3)) <= 3. The proof is by contradiction, with no threshold or
  constant given. Unrefereed arXiv v1; claims checked, proof not checked; the
  author's Lean endpoint is not built here.
tags: []
sources: []
created: 2026-11-25T05:14:34Z
updated: 2026-11-25T14:39:13Z
---

# Theorem 11.1: ratios of rational logarithms have exponent at most 3

[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/_index|Source digest]]

***

## Statement

For an irrational real `x`, the paper's irrationality exponent `mu(x)` is the
supremum of the `nu > 0` for which `0 < |x - p/q| < q^(-nu)` holds for
infinitely many reduced fractions `p/q` with `q >= 2` (display (3.1),
page 11); a fixed multiplicative constant in that inequality does not change
the supremum. Positive rationals `a, b` are multiplicatively independent when
`a^u b^v = 1` with integers `u, v` forces `u = v = 0`; then `a` and `b` differ
from 1 and `log a / log b` is irrational (page 36). Logarithms are real and
natural.

**Theorem 11.1** (page 36). Let `a, b > 0` be rational and multiplicatively
independent. Then `2 <= mu(log a / log b) <= 3`. In particular
`mu(log 2 / log 3) <= 3`.

Equivalently, for every `nu > 3` only finitely many reduced fractions `p/q`
satisfy `0 < |log a / log b - p/q| < q^(-nu)`. The lower bound 2 is
Dirichlet's (Lemma 3.1, page 11). The hypothesis is symmetric in `a` and `b`,
so `(a, b) = (3, 2)` gives `mu(log2(3)) <= 3` directly.

## Effectivity and range

The theorem bounds an exponent and nothing more: the paper gives no threshold
beyond which the approximation inequality holds and no constant, and its
argument supplies none. The proof assumes, for a fixed `nu > 3`, infinitely
many approximations `p_i/q_i` with `|xi - p_i/q_i| <= q_i^(-nu)`, fixes the
dimension, the weights and finitely many of those approximations, and only
then lets the polynomial degree `H` tend to infinity, where the bounds
contradict (pages 36 and 44-45). The argument concludes that such
approximations are finitely many without bounding their denominators.
The proof of
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/corollary_11_5|Corollary
11.5]] (page 46) turns the theorem into a bound for every denominator: for
every `eps > 0` there is `c_0 > 0` with `|xi - r/s| >= c_0 s^(-3-eps)` for all
integers `r` and `s >= 1`, where `c_0` is fixed by the finitely many
exceptions and given no value. The bound 3 is not claimed to be sharp: the
paper says its upper bound for `log 2 / log 3` is not an equality assertion
(page 5).

## Proof and read status

**Read status: claims checked; proof not checked.** The statement and the
paragraph that follows it were read clause by clause on the page image of
page 36, and the definition (3.1) and Lemma 3.1 in the text layer of page 11.
The proof fills Section 11, pages 36-46: a two-torus interpolation lemma
(Lemma 11.2) at the centers `(Y, Z, X) = (3^j, 2^j, 0)` for
`(a, b) = (2, 3)`, and `(b^j, a^j, 0)` in general; an arithmetic lower bound
for one nonzero minor; an analytic upper bound by translation to an entire
family in two variables; and the parameter balance of Section 11.4, where
`nu > 3` enters as the condition that `2/3 < b_0 < 1 - 1/nu` be solvable
(page 44). Only the opening (page 36) and Section 11.4 (pages 44-45) were
read, for structure; no step is verified here.

**Formalization, as the author reports it.** Appendix A lists the theorem as
entry 19, a direct checked endpoint,
`QuadraticPi.rationalLogRatio_irrationalityExponent_bounds`, stated for all
multiplicatively independent positive rationals and supplying irrationality
and both bounds (page 97); the paper states that its interpolation and
determinant estimates are proved, with no interpolation premise remaining
(page 36). The Lean statement is not printed in the paper and was not read
here. The supplement pins `leanprover/lean4:v4.34.1`, outside the range that
the Lean kernel advisory of 2 August 2026 states as affected (up to and
including v4.31.0, and nightlies through 2026-07-27); the
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/_index|source
digest]] records the build the paper reports. The corpus has not built or
audited the endpoint, so it is not formalized evidence here.

## Corpus use

No corpus page consumes the theorem.
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328 consumes
an effective measure for log2(3) with its exponent, constant and threshold in
print]]; this theorem has a smaller exponent and none of the three numbers, so
L328 and its kill threshold do not change.
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|The
L328 source ledger asks whether the pi paper's interpolation-determinant
construction yields any exponent for log2(3)]]; this theorem claims one, the
bound 3, from a two-torus version of that construction, without a computed
constant.

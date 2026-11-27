---
name: openai_2026_irrationality_exponent_of_pi_is_2/theorem_1_1
title: "Theorem 1.1: the irrationality exponent of pi is 2"
desc: |
  For every real nu > 2 there is an integer Q(nu) with |pi - p/q| >= q^(-nu)
  for all integers p and all q >= Q(nu), fractions reduced or not; so
  mu(pi) = 2. The threshold is stated to be ineffective, no c/q^2 bound is
  claimed, and nothing is said about log 2 and log 3. Release preprint;
  claims checked, and formally verified by a Lean build of the release's
  proof with its statement audited.
tags: []
sources: []
created: 2026-10-07T00:43:40Z
updated: 2026-11-25T08:37:39Z
---

# Theorem 1.1: the irrationality exponent of pi is 2

[[openai_2026_irrationality_exponent_of_pi_is_2/_index|Source digest]]

***

## Conventions and statement

For an irrational real `x`, the irrationality exponent `mu(x)` is the
supremum of the real `nu > 0` for which `0 < |x - p/q| < q^(-nu)` holds for
infinitely many coprime integers `p, q` with `q >= 2`; pigeonhole gives
`mu(x) >= 2`. Logarithms are natural, and pi is the positive circle
constant.

The theorem: `mu(pi) = 2`. In the paper's precise form, for every real
`nu > 2` there is an integer `Q(nu)` such that `|pi - p/q| >= q^(-nu)` for
all integers `p` and all integers `q >= Q(nu)`.

The inequality is asserted for every integer numerator and denominator,
whether or not `p/q` is reduced. The threshold `Q(nu)` may depend on `nu`,
and the paper states that the argument does not give it effectively. The
lower bound `mu(pi) >= 2` is the pigeonhole bound; the paper derives the
irrationality it needs from its own upper bound rather than assuming it
(page 19).

Not claimed: a uniform bound `|pi - p/q| >= c/q^2`, equivalently bounded
continued-fraction partial quotients; any value or computable bound for
`Q(nu)`; any statement about a number other than pi, in particular about
`log 2`, `log 3` or `log2(3)`.

## Proof and role

**Read status: claims checked; the paper's proof not checked.** Theorem 1.1
was read clause by clause on the page image of the held copy, Section 1, page
1 (the canonical conversion beside the PDF prints it at lines 15-18); its
proof is Section 4, "Choice of parameters and proof of Theorem 1.1", pages
17-19, read on the page images and not checked.

**Formal verification.** The theorem is formally verified. This corpus's
verification built `OAI.PiExponent.main` from the release's Lean development
at revision adc7f1241 with toolchain `leanprover/lean4:v4.34.1` on 2026-10-08
and checked its axioms, which are exactly `propext`, `Classical.choice` and
`Quot.sound`; the release's comparator challenge
`lean/ComparatorChallenges/PiExponent.lean` pins the declaration, and its
fingerprint was found identical to the challenge. An audit of the Lean
statement clause by clause against this page found both parts exact: for every
real `nu > 2` an integer threshold `Q >= 2` with `|pi - p/q| >= q^(-nu)` for
all integers `p` and all `q >= Q`, `p/q` read as real division so that
unreduced fractions count, and `mu(pi) = 2` with the exponent defined as above
over reduced fractions with denominator at least 2. Raising the threshold to
`Q >= 2` costs nothing, and the supremum's value 2 forces the defining set to
be nonempty and bounded.

The paper's argument, in outline. Suppose some `nu > 2` admits
approximations `|pi - p_i/q_i| <= q_i^(-nu)` with unbounded denominators.
Lemma 4.1 (page 17) fixes rational parameters from `nu`; a dimension `m` is
then fixed, then interpolation weights, then `m` approximations with
`q_1, ..., q_m` successively large, so that the separated-weight
interpolation theorem (Theorem 2.1, pages 4-5) applies at the `K` centers
`c_{ji} = 2 i j p_i/q_i`, approximations to the periods `2 pi i j` of the
exponential function. For every large, sufficiently divisible degree `H`
there is then a nonzero full-row minor of the interpolation matrix. Clearing
denominators makes it a nonzero Gaussian-integer determinant, which gives an
arithmetic lower bound; translating each row to the exact periods and
expanding in the transverse variables gives an analytic upper bound in
which rows testing the same entire function cancel at repeated Taylor
degrees, while rows of large transverse index pay powers of the
approximation errors (Lemmas 3.1-3.3 and Proposition 3.4, Section 3,
pages 12-17). With the parameters of Section 4 the upper bound falls below
the lower bound for large `H`, a contradiction; so for each `nu > 2` only
finitely many `q` admit such a `p`. The paper relates the design to
Laurent's interpolation determinants and Roth's many-variable method, with
Philippon's zero estimates and Demailly's curve positivity behind the
interpolation theorem; none of these dependencies is checked here.

Role in this corpus. No claim consumes the theorem. The depth law
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328 consumes an effective measure for log2(3) with explicit exponent, constant and threshold]],
and
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|its source ledger records this theorem as a non-source: the threshold is ineffective and the paper says nothing about log 2 and log 3]],
with the question whether the interpolation-determinant construction
yields any exponent for `log2(3)`, which
[[chudnovsky_2026_irrationality_exponents_logarithmic_numbers/theorem_11_1|Chudnovsky's
two-torus Theorem 11.1 (unrefereed; claims checked)]] claims to answer
with `mu(log2(3)) <= 3`, no constant computed. The corollaries on the
Flint-Hills series are on the
[[openai_2026_irrationality_exponent_of_pi_is_2/_index|source digest]] and
have no corpus consumer.

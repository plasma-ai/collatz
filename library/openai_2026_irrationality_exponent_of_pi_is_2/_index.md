---
name: openai_2026_irrationality_exponent_of_pi_is_2
title: "OpenAI (2026): The irrationality exponent of π is 2"
desc: |
  OpenAI release preprint (2026, unrefereed): the irrationality exponent of
  pi is 2 -- for every nu > 2 there is Q(nu) with |pi - p/q| >= q^(-nu) for
  all integers p and all q >= Q(nu) -- by an interpolation determinant on
  log curves; the Flint-Hills series converges as a corollary. The paper
  calls its threshold ineffective and says nothing about log 2 and log 3, so
  it is a non-source for the depth law's measure of log2(3). Claims checked;
  Theorem 1.1 formally verified, not the corollaries.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-08T13:38:09Z
---

# OpenAI (2026): The irrationality exponent of π is 2

[[_index|..]]

[[openai_2026_irrationality_exponent_of_pi_is_2/openai_2026_irrationality_exponent_of_pi_is_2.pdf|openai_2026_irrationality_exponent_of_pi_is_2.pdf]]: ...

[[openai_2026_irrationality_exponent_of_pi_is_2/theorem_1_1|theorem_1_1]]: For every real nu > 2 there is an integer Q(nu) with |pi - p/q| >= q^(-nu)
for all integers p and all q >= Q(nu), fractions reduced or not; so
mu(pi) = 2. The threshold is stated to be ineffective, no c/q^2 bound is
claimed, and nothing is said about log 2 and log 3. Release preprint;
claims checked, and formally verified by a Lean build of the release's
proof with its statement audited.

***

OpenAI, *The irrationality exponent of π is 2*, OpenAI Math Release preprint,
September 24, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026`; the held
PDF, `paper.pdf` in the release, is retained as
[openai_2026_irrationality_exponent_of_pi_is_2.pdf](openai_2026_irrationality_exponent_of_pi_is_2.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_irrationality_exponent_of_pi_is_2/` sidecar. The term was read
in the release's root LICENSE file (Apache License 2.0) on 2026-10-06; the PDF
prints no license notice; the PDF and the TeX bundle were copied from
the release at that revision.

```bibtex
@misc{OAI:The-irrationality-exponent-of-pi-is-2-September-24-2026,
  author = {{OpenAI}},
  title = {{The irrationality exponent of $\pi$ is $2$}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf}{OAI:The-irrationality-exponent-of-pi-is-2-September-24-2026}},
  year = {2026}
}
```

**Read status: claims checked** for Theorem 1.1, Corollary 1.2, Theorem 2.1
and Corollary 5.2, read clause by clause on the page images of the held copy
(pages 1, 4-5 and 20) and against the canonical conversion. Proposition 3.4,
Lemma 4.1 and the proof of Theorem 1.1 (pages 16-19) were read on the page
images, and the rest of the text in the canonical conversion only, to trace
the architecture. The paper's proofs are not checked here: neither the curve
inequality and jet generation of Section 2, nor the determinant estimates of
Section 3, nor the parameter choice of Section 4 has been checked; Theorem
1.1 is formally verified instead, as recorded below.

## Contents

**Main result.**
[[openai_2026_irrationality_exponent_of_pi_is_2/theorem_1_1|Theorem 1.1]]
(Section 1, page 1): the irrationality exponent of pi is 2. In the paper's
precise form, for every real `nu > 2` there is an integer `Q(nu)` such that
`|pi - p/q| >= q^(-nu)` for all integers `p` and all integers `q >= Q(nu)`;
the fraction need not be reduced. The paper says that the threshold `Q(nu)`
may depend on `nu` and that the argument does not give it effectively, and
it separates an exponent of 2 from a uniform lower bound `c/q^2` (bounded
continued-fraction partial quotients), which it does not claim. The exponent
is the supremum of the `nu > 0` with `0 < |x - p/q| < q^(-nu)` for
infinitely many coprime `p, q` with `q >= 2`; the lower bound 2 is the
pigeonhole bound (pages 1 and 19). Corollary 1.2 (page 1): the Flint-Hills
series `sum_{n >= 1} 1/(n^3 sin^2 n)` converges, angles in radians, through
Meiburg's sufficient condition `mu(pi) < 5/2`, for which the paper supplies
its own dyadic spacing argument (Lemma 5.1, page 19). Corollary 5.2
(page 20): for fixed real `a, b > 0`, `sum_{n >= 1} 1/(n^a |sin n|^b)`
converges if and only if `a > max{1, b}`.

**Method, as the paper lays it out** (Section 1.2, pages 2-4; Sections 2-4,
pages 4-19). Theorem 2.1 (pages 4-5), separated-weight interpolation on
logarithmic curves: fix integers `m, K >= 1` and positive rationals
`w_0, v_0, theta` with `theta < 1`, `K theta^m < 1` and
`K (w_0/v_0) theta^m < 1`; for weights `w_1, ..., w_m` above successive
thresholds depending only on these data and the earlier weights, not on
the interpolation points, the map sending a polynomial in
`Y, X_1, ..., X_m` of `W`-degree at most `H`, `W = (w_0, ..., w_m)`, to its
jets of `V`-weight below `H`, `V = (v_0, w_1/theta, ..., w_m/theta)`, at
`K` centres `(1, c_{j1}, ..., c_{jm})` along `Y = 1 + t`,
`X_i = c_{ji} + u_i + log(1 + t)` is surjective for all sufficiently large,
sufficiently divisible `H`, provided the centres' `X_i`-coordinates are
pairwise distinct for each `i`. Supposing some fixed `nu > 2` admits
approximations `|pi - p_i/q_i| <= q_i^(-nu)` with unbounded `q_i`, the centres
`c_{ji} = 2 i j p_i/q_i` approximate the periods `2 pi i j` of the
exponential function. A nonzero full-row minor of the
interpolation matrix is bounded below by clearing denominators to a
Gaussian-integer determinant and bounded above by translating its rows to
the exact periods, where rows testing the same entire function cancel at
repeated Taylor degrees and the remaining rows pay powers of the
approximation errors (Lemmas 3.1-3.3 and Proposition 3.4, Section 3,
pages 12-17). Section 4 (pages 17-19) fixes the dimension `m`, then the
weights, then the approximations, and only then lets `H` tend to infinity;
the two bounds contradict. The paper relates the design to Laurent's
interpolation determinants, Roth's many-variable method, Philippon's zero
estimates and Demailly's curve positivity, and states that no prior
irrationality bound for pi is assumed (page 4). The quantitative record
(Mahler's 42 and 30, Mignotte's 21 and 20, then Hata, Salikhov and
Zeilberger-Zudilin, the last below 7.11) is cited as context, not input
(page 2).

**What it does not claim, and what it is here.** The result is about pi
alone. The paper names no other number, no logarithm of a rational and no
linear form in `log 2` and `log 3`; its threshold `Q(nu)` is not effective;
it gives no `c/q^2` bound; and the Flint-Hills consequence uses a fixed
exponent between 2 and 5/2. The depth law of the G1 tower consumes an
effective measure `|log2(3) - p/q| > 1/(kappa q^mu)` with every constant in
print; this paper supplies no such triple `(mu, kappa, q0)` and nothing
about `log 2` and `log 3`. Whether its construction, whose centres
approximate the points where `e^z = 1`, yields any exponent for `log2(3)`,
even an ineffective one, is not addressed in the paper and is recorded as
an open question on the ledger linked below. The manuscript is an
unrefereed release preprint. The release's Lean documentation for it
describes a formalization of the exponent-two statement, with the
Flint-Hills consequence outside its scope; that development is not held
here, the build recorded below covers Theorem 1.1 only, and the read status
above does not rest on it. The
held PDF numbers its results by section (Theorem 1.1, Corollary 1.2,
Theorem 2.1, Proposition 3.4, Lemma 4.1, Corollary 5.2); the canonical
conversion beside it numbers them in one sequence (Theorem 1, Corollary 2,
Theorem 3, Proposition 9, Lemma 10, Corollary 12). The card and the result
page follow the PDF.

**Formal verification.** Theorem 1.1 is formally verified. This corpus's
verification built `OAI.PiExponent.main` from the release's Lean development
at revision adc7f1241 with toolchain `leanprover/lean4:v4.34.1` on 2026-10-08
and checked its axioms, which are exactly `propext`, `Classical.choice` and
`Quot.sound`; the release's comparator challenge
`lean/ComparatorChallenges/PiExponent.lean` pins the declaration, and its
fingerprint was found identical to the challenge. An audit of the Lean
statement clause by clause against the theorem page found that it states both
parts of Theorem 1.1 exactly: the threshold form for every `nu > 2`, fractions
reduced or not, and `mu(pi) = 2` under the paper's definition of the exponent.
Not certified: Corollary 1.2, Lemma 5.1 and Corollary 5.2, which the Lean
development does not state.

- [[openai_2026_irrationality_exponent_of_pi_is_2/theorem_1_1|Theorem 1.1: the irrationality exponent of pi is 2]].

## Bears on

**Bears on.**
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|The L328 source ledger, where this paper is recorded as a non-source for the effective measure the depth law needs and the open log2(3) question is filed]]
is the one real edge: the depth law
[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328, which turns Rhin's 1987 Proposition into the explicit measure 1/(360 q^14.3) and prices its u = 1 kill at X_f >= 2^295]]
is not sharpened by it, and no corpus claim consumes Theorem 1.1.
[[../wiki/research/g1_tower/rhin87_effective_measure_l328/leads/holonomy_icm_installment/_index|The holonomy watch lead, which gauges new effective methods by their printed bounds on mu(pi)]]
notes the claimed exponent 2 beside the holonomy program's effective 15.086
as a figure of a different kind. The paper is shelved on
[[diophantine_rational_approximation|the rational-approximation shelf]].

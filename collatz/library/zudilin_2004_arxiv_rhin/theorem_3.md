---
name: library/zudilin_2004_arxiv_rhin/theorem_3
title: "Theorem 3 (after Rhin): mu(gamma) < 8.616 on Q log 2 + Q log 3"
desc: |
  Theorem 3 (v1 page 13; v2 page 14): the irrationality exponent of (v2:
  any nonzero) gamma in Q log 2 + Q log 3 satisfies mu(gamma) < 8.616,
  attributed to Rhin's construction with the polynomial H_n(z) whose six
  exponents 0.704324, 0.552418, 0.447582, 0.109072, 0.038934, 0.054368 are
  the data L328's source ledger cross-checks.
tags: []
sources: []
created: 2026-09-09T20:43:25Z
updated: 2026-09-09T20:43:25Z
---

# Theorem 3 (after Rhin): mu(gamma) < 8.616 on Q log 2 + Q log 3

[[library/zudilin_2004_arxiv_rhin/_index|Source digest]]

## Statement

Page 1 of both versions: the irrationality exponent of a real irrational
gamma is mu(gamma) = inf{c in R : the inequality |gamma - a/b| <= |b|^{-c}
has only finitely many solutions in a, b in Z}.

Section 3.4, "Measure for log 3" (v1 page 13; v2 page 13): "To derive a
nice irrationality measure for log 3, Rhin constructs in [Rh2] (v2: [16])
simultaneous approximations to (v2: the logarithms of) a_1 = 2/3,
a_2 = 4/3 and use the following (very complicated) choice of the
polynomial (23):

    H_n(z) = 2^14 . 3^(2n+7) . (z - 1)^[0.704324 n] (z - 2/3)^[0.552418 n]
             (z - 4/3)^[0.447582 n] x (5z - 4)^[0.109072 n]
             (17z^2 - 34z + 16)^[0.038934 n] (19z^2 - 36z + 16)^[0.054368 n]

(a 'justification' of the choice is done in [Wu] (v2: [20])). By these
means he proves", where [x] denotes the floor of x and (23) is the
representation of a polynomial H_n(z) in Z[z] of degree <= 2n imposed in
section 3.3, whose integrals (24) give the simultaneous approximations
I(n; a_j) . D_n = -B_n log a_j + A_{nj} in Z log a_j + Z.

THEOREM 3 (v1 page 13). The irrationality exponent of gamma in
Q log 2 + Q log 3 satisfies the inequality mu(gamma) < 8.616.

THEOREM 3 (v2 page 14). The irrationality exponent of any nonzero gamma
in Q log 2 + Q log 3 satisfies the inequality mu(gamma) < 8.616.

## Proof and use

**Read status: claims checked; proof not read.** The display and the
theorem were read on the page images of v1 page 13 and v2 pages 13-14 of
the held arXiv copies (SHA-256 `10649942...` and `48f58b01...`,
identified on the source digest); the two versions print the same
polynomial, and v2 adds "any nonzero". The essay gives no proof and
attributes the construction and the theorem to Rhin's
[[library/rhin_1987_pade_effective_measures/_index|1987 Séminaire paper]]
([Rh2] = [16]) with the justification in
[[library/wu_2003_linear_independence_logs/_index|Wu (2003)]]
([Wu] = [20]); the primary statement the corpus consumes from Rhin is the
effective inequality (7) on the
[[library/rhin_1987_pade_effective_measures/proposition|Rhin card's
Proposition page]], with its asymptotic companion (8) at exponent 7.616.
Theorem 3 bounds an irrationality exponent, a statement that admits
finitely many exceptional approximations by definition; its number 8.616
exceeds that 7.616 by one, an arithmetic remark of this card, not a
printed equivalence.

[[theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger]] consumes only the printed data: the six exponents, which
it matches digit for digit against Proposition III-1.1 of
[[library/wu_2000_linear_independence_thesis/_index|Wu's thesis]] (the
ledger lists 0.552418 before 0.704324; the print attaches 0.704324 to
(z - 1) and 0.552418 to (z - 2/3)), and the rescaling
17x^2 - 102x + 144 = 9(17z^2 - 34z + 16) under x = 3z, which holds; the
companion 19x^2 - 108x + 144 = 9(19z^2 - 36z + 16) also holds. The
inequality mu(gamma) < 8.616 is consumed nowhere.

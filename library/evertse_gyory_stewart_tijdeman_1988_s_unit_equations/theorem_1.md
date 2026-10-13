---
name: evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_1
title: "Theorem 1: at most two solutions outside finitely many classes"
desc: |
  For S a finite set of places of K containing the infinite ones, there is a
  finite set of triples in (K*)^3 such that every triple not S-equivalent to
  one of them gives α_1 x + α_2 y = α_3 at most two solutions in S-units
  (page 462); ineffective, through Evertse's 1984 theorem; "two" is sharp for
  s > 1.
tags: []
sources: []
created: 2026-09-09T17:57:39Z
updated: 2026-10-07T08:24:44Z
---

# Theorem 1: at most two solutions outside finitely many classes

[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/_index|Source digest]]

***

## Statement

Setting (§0, page 461): K is an algebraic number field of degree d, M_K its
set of places, S a finite subset of M_K containing all infinite places, U_S
the group of S-units (|α|_v = 1 for every valuation from a place outside S);
the equation is (1) α_1 x + α_2 y = α_3 in x, y ∈ U_S with
α_1, α_2, α_3 ∈ K* = K \ {0}. Two triples (α_1, α_2, α_3) and
(β_1, β_2, β_3) in (K*)³, and their equations, are S-equivalent when there
are a permutation σ of (1, 2, 3), a λ ∈ K* and S-units ε_1, ε_2, ε_3 with
(2) β_i = λ ε_i α_{σ(i)} for i = 1, 2, 3; the number of solutions is the same
for S-equivalent triples.

Theorem 1 (page 462). Let S be a finite subset of M_K containing all
infinite places. Then there exists a finite set 𝒜 of triples in (K*)³ with
the following property: for each triple (α_1, α_2, α_3) ∈ (K*)³ which is not
S-equivalent to any of the triples from 𝒜, the number of solutions of (1) is
at most two.

Page 462 adds that for s = |S| > 1 the upper bound "two" cannot be
improved, since infinitely many S-equivalence classes have two solutions,
and that the proof "is based on the Main Theorem on S-Unit Equations
(Lemma 1) which is proved by the p-adic analogue of the
Thue-Siegel-Roth-Schmidt method and is therefore ineffective.
Consequently, its proof does not enable one to describe triples
(α_1, α_2, α_3) for which (1) has no more than two solutions." Page 464
notes that the case K = Q was treated in the authors' survey [6], §5, and
that the theorem extends to any subfield K of C with U_S any finitely
generated multiplicative subgroup, or any subgroup of finite rank, of C*.

## Proof and use

**Read status: claims checked; proof read for its structure, not
verified.** The statement was read on the page image of page 462 and the
proof (§1, pages 464–466) on the page images. Lemma 1 (page 465) is Theorem
1 of Evertse 1984, carded on
[[evertse_1984_sums_of_s_units/theorem_1|the Evertse 1984 card]],
stated for projective points X = (X_0 : ... : X_n) with coordinates in U_S,
"precisely ... all (1, 0, S)-admissible points": only finitely many satisfy
X_0 + ... + X_n = 0 with no vanishing proper subsum. After normalizing
α_3 = 1 by S-equivalence, three distinct solutions (x_i, y_i) of (9)
α_1 x + α_2 y = 1 give the vanishing S-unit sum (10)
x_1 y_2 − x_2 y_1 + x_2 y_3 − x_3 y_2 + x_3 y_1 − x_1 y_3 = 0 with (11)
x_1 y_2 ≠ x_2 y_1, x_2 y_3 ≠ x_3 y_2, x_3 y_1 ≠ x_1 y_3; the vanishing
proper subsums are enumerated in cases (a), (b1), (b2), (c1)–(c3); case
(b2) is impossible, Lemma 1 gives finitely many projective points in each
other case, hence finitely many values of x_2/x_1 and y_2/y_1, and page
466 recovers α_1 and α_2 up to S-units from them. The Remark on page 466
replaces "two" by "one" when α_1 = α_2 and the solutions (x, y), (y, x)
are not distinguished.

In the corpus the
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check/_index|est_uniform_count_check
lead]] names this proof pattern — a vanishing S-unit sum built from
hypothetical solutions, an exhaustive proper-subsum census, and Evertse 1984
applied face by face — as a published contact that any novelty language on
L580's assembly must name, and records page 462's ineffectivity sentence as
confirming the counts-not-locates fence; the two-solution bound itself is
carried, under the name Győry–Stewart–Tijdeman–Evertse, on
[[evertse_2004_multiplicative_group_subspaces/_index|the Evertse 2004
card]]. Cautions: the theorem counts and does not locate; the exceptional
set 𝒜 is not described, and the bound "two" holds only outside it.

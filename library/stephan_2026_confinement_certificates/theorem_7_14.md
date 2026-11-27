---
name: stephan_2026_confinement_certificates/theorem_7_14
title: "Theorem 7.14: no orbit stays within 1/5 of the integers"
desc: |
  No ξ ≠ 0 has {ξ(3/2)^n} ∈ [0, 1/5) ∪ [4/5, 1) for every n ≥ 0, so every
  ξ ≠ 0 has ||ξ(3/2)^n|| ≥ 1/5 for infinitely many n; page 16, by a
  kernel-checked block certificate. Both clauses follow from the larger
  limit-point constant 0.238117... of Dubickas (2006), Corollary 1.
tags: []
sources: []
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T05:18:01Z
---

# Theorem 7.14: no orbit stays within 1/5 of the integers

[[stephan_2026_confinement_certificates/_index|Source digest]]

***

## Statement

Setting (p. 16). ‖y‖ is the distance from y to the nearest integer; for
0 < c < 1/2 the set {y : ‖y‖ < c} of fractional parts is the two-cell union
[0, c) ∪ (1 − c, 1).

**Theorem 7.14** (p. 16). No real ξ ≠ 0 has {ξ(3/2)^n} ∈ [0, 1/5) ∪ [4/5, 1)
for every n ≥ 0. Consequently, for every real ξ ≠ 0 there are infinitely many
n with ‖ξ(3/2)^n‖ ≥ 1/5.

The paper places the threshold of this family in [1/5, 1/3]: Dubickas (2010)
exhibits ξ with ‖ξ(3/2)^n‖ < 1/3 for every n, and its own search found no
certificate at c = 21/100 within funnel depth 60 (p. 16).

## Proof and use

**Read status: claims checked; proof not verified.** The theorem and its proof
sketch were read on the page image of p. 16. Proof pointer: Theorem 7.2
applied to a certificate with denominator 15, the set {(0, 3), (12, 15)} and
one funnel level {(0, 2), (13, 15)}; the consequence uses the inclusion of the
set ‖y‖ < 1/5 in the certified union and, for infinitely many n, the shift
trick of Lemma 3.2. Appendix A names `Z32.two_cell_fifth_empty` and
`Z32.not_forall_abs_sub_round_lt_fifth`, both among the statements of the
Palomar record described on
[[stephan_2026_confinement_certificates/_index|the source card]]; nothing was
built here.

Caution: a larger constant is in print. As the
[[dubickas_2006_distance_rational_power_nearest_integer/_index|Dubickas (2006)
card]] records Corollary 1 (statement read on the page images, proof unread),
every ξ ≠ 0 gives {ξ(3/2)^n} a limit point in [0.238117..., 0.761882...], so
infinitely many fractional parts lie in (1/5, 4/5), which gives both clauses
of the theorem. The companion paper cites this theorem for the constant 0.238
(its §7.1 and Remark 5.12), a value the repository copy read here does not
print. The theorem concerns distances to the integers, not Mahler's window
[0, 1/2), and settles no instance of Mahler's question.

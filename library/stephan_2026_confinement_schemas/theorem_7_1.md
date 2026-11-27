---
name: stephan_2026_confinement_schemas/theorem_7_1
title: "Theorem 7.1: the centered window [2/7, 5/7) at base 3/2 is empty"
desc: |
  Z_{3/2}(2/7, 5/7) = ∅, and every ξ ≠ 0 has {ξ(3/2)^n} outside the closed
  window [2/7, 5/7] for infinitely many n, that is ||ξ(3/2)^n|| < 2/7
  infinitely often; page 19, by a rank-stratified block certificate. Implied
  by Dubickas (2006), Corollary 1, whose constant 0.285647... is below 2/7.
tags: []
sources: []
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T05:18:01Z
---

# Theorem 7.1: the centered window [2/7, 5/7) at base 3/2 is empty

[[stephan_2026_confinement_schemas/_index|Source digest]]

***

## Statement

Setting (p. 1). Z_{3/2}(s, s + t) is the set of real ξ > 0 with every
{ξ(3/2)^n}, n ≥ 0, in [s, s + t), and ‖x‖ is the distance from x to the nearest
integer.

**Theorem 7.1** (p. 19). Z_{3/2}(2/7, 5/7) = ∅: no ξ > 0 has all of {ξ(3/2)^n}
in [2/7, 5/7), a window of length 3/7. Moreover, for every real ξ ≠ 0 and every
N there is n ≥ N with {ξ(3/2)^n} outside the closed window [2/7, 5/7];
equivalently, ‖ξ(3/2)^n‖ < 2/7 = 0.285714... for infinitely many n.

The paper compares the window with the single window of length 31/81 that
Dubickas (2019) excludes, and states that the nearest-integer form does not
pass print, since Dubickas (2006), Corollary 1, gives every ξ ≠ 0 a limit point
of ‖ξ(3/2)^n‖ at most (1 + T(2/3))/4 = 0.285647..., with T(z) the product of
1 − z^(2^m) over m ≥ 0 (pp. 4 and 19).

## Proof and use

**Read status: claims checked; proof not verified.** The theorem was read on
the page image of p. 19. Proof pointer: the soundness theorem of the first
paper applied to a certificate of funnel depth 15 with 166 blocks in 32 rank
strata over the denominator 7 · 3^15 (p. 19). Appendix A names
`Z32.ZSet_three_two_two_seven`, `Z32.two_seven_empty`,
`Z32.not_eventually_two_seven` and `Z32.not_forall_two_seven_le_abs_sub_round`,
the four statements of Theorem E in the Palomar record described on
[[stephan_2026_confinement_schemas/_index|the source card]]; nothing was
built here.

Caution: the whole theorem, the window form included, follows from Dubickas's
Corollary 1 as the
[[dubickas_2006_distance_rational_power_nearest_integer/_index|Dubickas (2006)
card]] records it (statement read on the page images, proof unread). A limit
point of ‖ξ(3/2)^n‖ at most 0.285647..., which is below 2/7 = 0.285714...,
puts infinitely many fractional parts outside the closed window [2/7, 5/7],
so no ξ ≠ 0 keeps its orbit in [2/7, 5/7), from n = 0 or eventually. That
corollary in turn excludes the centered closed windows [c, 1 − c] for every
c > 0.285647..., of length up to 0.428706..., longer than 3/7. What the
theorem adds is the kernel-checked certificate. The window is not Mahler's
[0, 1/2), so the theorem settles no instance of Mahler's question;
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|the problem
page]] records it as answering the generalized-window variant.

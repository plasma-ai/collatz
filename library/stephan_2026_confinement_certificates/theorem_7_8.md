---
name: stephan_2026_confinement_certificates/theorem_7_8
title: "Theorem 7.8: two windows at base 3/2 longer than 1/3 are empty"
desc: |
  Z_{3/2}(1/6, 13/24) = ∅ (window length 3/8) and
  Z_{3/2}(961/3600, 2427/3600) = ∅ (length 733/1800), and no ξ ≠ 0 keeps
  {ξ(3/2)^n} in [1/6, 13/24) for all large n; page 14, by kernel-checked
  block certificates. Generalized Z-number windows, not Mahler's [0, 1/2).
tags: []
sources: []
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T05:18:01Z
---

# Theorem 7.8: two windows at base 3/2 longer than 1/3 are empty

[[stephan_2026_confinement_certificates/_index|Source digest]]

***

## Statement

Setting (p. 1). For coprime integers p > q > 1 and an interval [s, s + t),
Z_{p/q}(s, s + t) is the set of real ξ > 0 with s ≤ {ξ(p/q)^n} < s + t for every
integer n ≥ 0.

**Theorem 7.8** (p. 14). Z_{3/2}(1/6, 13/24) = ∅ and
Z_{3/2}(961/3600, 2427/3600) = ∅. Moreover, for every real ξ ≠ 0 and every N it
is not the case that {ξ(3/2)^n} ∈ [1/6, 13/24) for all n ≥ N.

The first window has length 3/8 and the second 733/1800 = 0.40722..., both
above the length 1/p = 1/3 at which the printed single-window results the
paper surveys stop (p. 14). The second is the longest window the author's
search certified at any position at this base, and it found none of length
1467/3600 or more (pp. 14–15). The "moreover" clause extends the first window
to eventual confinement and to negative ξ; the second window is stated for
ξ > 0 from n = 0 only.

## Proof and use

**Read status: claims checked; proof not verified.** The theorem was read on
the page image of p. 14. Proof pointer: the soundness theorem, Theorem 7.2
(p. 11), applied to the two certificates of Table 2 (p. 15), of funnel depths
8 and 13 with 3 and 2 blocks, half-open convention; the eventual form follows
by the shift trick of Lemma 3.2 (p. 6). Appendix A names the declarations
`Z32.ZSet_three_two_sixth_3_8`, `Z32.ZSet_three_two_frontier` and
`Z32.not_eventually_mem_sixth_3_8`, which are among the statements of the
Palomar record that
[[stephan_2026_confinement_certificates/_index|the source card]] describes
with its Lean toolchain; nothing was built here.

In the corpus,
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2
problem]] records the theorem as answering the generalized-window variant.
Cautions: neither window is Mahler's [0, 1/2), so the theorem settles no
instance of Mahler's question; the companion paper's Theorem 7.1 certifies the
longer window [2/7, 5/7) at this base
([[stephan_2026_confinement_schemas/theorem_7_1|its result page]]); and the
paper is unrefereed.

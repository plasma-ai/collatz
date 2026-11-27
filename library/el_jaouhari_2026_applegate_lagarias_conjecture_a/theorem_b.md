---
name: el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_b
title: 'Theorem B: the 3x+1 growth exponent is one'
desc: |
  For every integer a with 3 not dividing a, log pi_a(x)/log x tends to 1, so
  the upper and lower growth exponents are both 1, the Kontorovich–Lagarias
  growth exponent conjecture; a squeeze between Theorem A and the trivial
  bound pi_a(x) <= 2x + 1.
tags: []
sources:
- Naoufal El Jaouhari, A proof of the Applegate–Lagarias Conjecture A and the
  3x+1 growth exponent conjecture, version 1, Theorem B, Conjecture 1.2 and
  Section 7.
created: 2026-11-25T05:12:37Z
updated: 2026-11-25T05:12:37Z
---

# Theorem B: the 3x+1 growth exponent is one

[[el_jaouhari_2026_applegate_lagarias_conjecture_a/_index|Source digest]]

***

## Statement

With π_a(x) as on
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/theorem_a|the Theorem A
page]], the upper and lower growth exponents of a are
η_3^+(a) = lim sup_{x→∞} log π_a(x)/log x and
η_3^−(a) = lim inf_{x→∞} log π_a(x)/log x (page 2, after Definition 2.11
of the Kontorovich–Lagarias survey).

**Theorem B** (page 2). For every a ∈ ℤ with 3 ∤ a,
lim_{x→∞} log π_a(x)/log x = 1; in particular η_3^+(a) = η_3^−(a) = 1.

This is Conjecture 2.1 of
[[kontorovich_lagarias_2009_stochastic_models/_index|the Kontorovich–Lagarias
survey]], read on the page image of its page 17, which attributes the
conjecture to Applegate and Lagarias. Their Conjecture A implies it, as the
proof below shows.

## Proof pointer

Section 7 (page 11): the window [−x, x] holds 2⌊x⌋ + 1 integers, so
π_a(x) ≤ 3x for x ≥ 1, and Theorem A gives π_a(x) ≥ c_a x for x ≥ |a|; for
x ≥ max{|a|, 2} the ratio log π_a(x)/log x lies between
1 + (log c_a)/log x and 1 + (log 3)/log x, and both tend to 1. The theorem
therefore stands or falls with Theorem A, and its rate depends on the
ineffective c_a.

## Proof and read status

**Read status: claims checked; proof not verified here.** The statement was
read on the page image of page 2 and the squeeze in the text layer of page
11. The formal forms `ALConjectureAZ.tendsto_growthRatio` and
`ALConjectureAZ.growthExponentConjecture` are recorded on
[[el_jaouhari_2026_applegate_lagarias_conjecture_a/formalization|the
formalization page]].

## Corpus use

No corpus page consumes the theorem;
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_28_el_jaouhari|the
claim page on the Collatz conjecture]] records it with Theorem A.

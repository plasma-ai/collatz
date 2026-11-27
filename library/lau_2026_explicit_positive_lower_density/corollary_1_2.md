---
name: lau_2026_explicit_positive_lower_density/corollary_1_2
title: 'Corollary 1.2: an explicit density constant for reaching 1 in logarithmic time'
desc: |
  For every N, at least floor(N/D_A) odd n < N, D_A = 2^(2^(2^163)), reach 1
  within floor(10.46 log n) ordinary steps and floor(3.4881 log n) Syracuse
  steps: Mazur's clock with a three-fold tower for the density constant.
tags: []
sources:
- Kenny Lau, Explicit positive lower density for the Collatz Conjecture,
  Hexagon preprint hexagon:2610.00249, version 2, Corollary 1.2 and
  Section 2.1.2.
created: 2026-11-02T19:52:09Z
updated: 2026-11-25T14:39:13Z
---

# Corollary 1.2: an explicit density constant for reaching 1 in logarithmic time

[[lau_2026_explicit_positive_lower_density/_index|Source digest]]

***

## Statement

Use the ordinary map T(n) = n/2 for even n and T(n) = 3n + 1 for odd n (the
corpus's C), the Syracuse map S(n) = (3n + 1)/2^a on odd n with
a = v2(3n + 1), and natural logarithms. Put D_A = 2^(2^(2^163)). For every
N > 0, at least ⌊N/D_A⌋ odd positive integers n < N reach 1 within
⌊10.46 log n⌋ applications of T, and within ⌊3.4881 log n⌋ applications of S
(page 1).

The count is zero for N < D_A, so the statement needs no separate cutoff.
From N = D_A on it gives the odd starts that reach 1 within the clock, and so
all starts that do, lower natural density at least 1/D_A.

## Scope

The clock is that of
[[mazur_2026_positive_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
(523/50 = 10.46), and the change is in the density constant. D_A is a tower
of three 2s topped by 163.
[[lau_2026_explicit_positive_lower_density/appendix_b|Appendix B]] states that
Mazur's recipe gives a constant c_M above 1/D_M, for a tower D_M of seven 2s
topped by 173; its displayed lower bounds also put c_M far below 1/D_A, since
c_M < 1/M_M and (B.2)–(B.3) give log2 M_M > 3^(r_M) with r_M > 2^(2^172),
while log2 D_A = 2^(2^163). Both clock
coefficients sit just above the heuristic values 3/log(4/3) ≈ 10.428 ordinary
and 1/log(4/3) ≈ 3.476 Syracuse steps of Section 2.1.2, and
[[shaik_2026_positive_density_every_rate/theorem_i_1|Shaik's Theorem I.1]]
covers every ordinary clock above 3/log(4/3), though not the endpoint itself.
The corollary asserts neither density one nor the existence of a natural
density, and says nothing about a given start.

## Proof and read status

It is [[lau_2026_explicit_positive_lower_density/theorem_1_3|Theorem 1.3]] at
t = 1, whose odd part is 1, so both clocks count steps to 1 (proof on
pages 23–24, step bounds in Section 8). Claims checked against the print;
proof not verified here.

## Corpus use

[[../wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715,
the corpus's adaptation of Mazur's Theorem 1.1]], states the same clock with
Mazur's constants; this corollary would supply a far larger explicit
constant, a prospective strengthening that no corpus page consumes.

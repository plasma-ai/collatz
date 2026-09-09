---
name: library/khinchin_continued_fractions/theorem_19
title: "Theorem 19: Legendre's criterion"
desc: |
  Theorem 19 (pages 30-31): every irreducible rational fraction a/b with
  |alpha - a/b| < 1/(2 b^2) is a convergent of alpha -- Legendre's
  criterion, proved from Theorem 16.
tags: []
sources: []
created: 2026-09-09T20:42:29Z
updated: 2026-09-09T20:42:29Z
---

# Theorem 19: Legendre's criterion

[[library/khinchin_continued_fractions/_index|Source digest]]

## Statement

THEOREM 18 (page 30). If a number alpha has a convergent of order k > 0,
at least one of the following two inequalities must hold:
|alpha - p_k/q_k| < 1/(2 q_k^2), |alpha - p_{k-1}/q_{k-1}| <
1/(2 q_{k-1}^2).

Khinchin calls the next theorem its converse "in a certain sense":

THEOREM 19 (pages 30-31). Every irreducible rational fraction a/b that
satisfies the inequality

    |alpha - a/b| < 1/(2 b^2)

is a convergent of the number alpha.

## Proof and use

**Read status: claims checked; proof not read.** Read on the page images
of pages 30-31 of the held 1964 Chicago copy (SHA-256 `9fc6553d...`,
identified on the source digest). The printed proof reduces the claim,
"on the basis of Theorem 16", to showing that a/b is a best approximation
of the second kind of alpha; it was not checked here. The number alpha
is the real number of Chapter II, represented by its finite or infinite
continued fraction.

[[theory/g0_cycles/L3_cycle_product_identity/_proof|L3's proof of (iv)]]
cites "Legendre's criterion (classical; e.g. Khinchin, Continued
Fractions, Theorem 19)" in exactly this form, for alpha = log_2 3 and the
reduced form of n/k, and uses only this direction (a small error forces
a convergent). On the research side
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
quotes Borda's restatement "If ||n alpha|| < 1/(2n), then ... we have
q_k | n" for q_k <= n < q_{k+1} with the pointer "Khinchin, Continued
Fractions, p. 30"; that divisibility form is Borda's, and the pointer
lands on the page where Theorem 19 begins.

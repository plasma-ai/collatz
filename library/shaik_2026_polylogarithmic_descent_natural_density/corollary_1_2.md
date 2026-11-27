---
name: shaik_2026_polylogarithmic_descent_natural_density/corollary_1_2
title: 'Corollary 1.2: quantitative descent to (log n)^A for each fixed A above A_FP'
desc: |
  For each fixed A > A_FP and q = kappa_* A - 1/2, all but C_A X/(log X)^q
  integers n <= X have T^k(n) = Col^l(n) < (log n)^A with the centered times
  of Theorem 1.1 and both orbits at most n (log n)^q; Proposition 7.1 states
  the height bound alone forces that order, for the joint conclusion only.
tags: []
sources:
- Idris Ali Shaik, Polylogarithmic Descent for Almost All Collatz Orbits in
  Natural Density, version 4.0.2, Hexagon preprint hexagon:2610.00299,
  Corollary 1.2, Proposition 7.1 and Section 8.
created: 2026-11-25T05:15:13Z
updated: 2026-11-25T14:39:13Z
---

# Corollary 1.2: quantitative descent to (log n)^A for each fixed A above A_FP

[[shaik_2026_polylogarithmic_descent_natural_density/_index|Source digest]]

***

## Statement

Maps, logarithms and the constants κ_*, A_FP and c_* are those of
[[shaik_2026_polylogarithmic_descent_natural_density/theorem_1_1|Theorem 1.1]].
For every fixed A > A_FP put q = κ_* A − 1/2 > 0, which equals
A/(2A_FP) − 1/2. There are constants C_A, K_A, n_A > 0 such that, for every
sufficiently large X, all but at most C_A X/(log X)^q integers 1 ≤ n ≤ X
have n ≥ n_A and nonnegative integers k, ℓ with

    T^k(n) = Col^ℓ(n) < (log n)^A,
    |k − c_* log n| + |ℓ − (3/2)c_* log n| ≤ K_A √(log n log log n),
    max_{0≤j≤k} T^j(n) ≤ n (log n)^q,    max_{0≤i≤ℓ} Col^i(n) ≤ n (log n)^q

(Corollary 1.2, page 2). The constants depend only on A. The count concerns
failure of these conditions together.

Proposition 7.1 (page 19): with E_A the set of integers for which the
complete conclusion fails, with the constants K_A and n_A,
#(E_A ∩ [1, X]) = Θ_A(X/(log X)^q). The lower bound comes from the height
condition: on a shell [2^M, 2^{M+1}), no target value can be reached in the
first ⌊M/2⌋ shortcut steps, and a proportion of order M^{−q} of the parity
words push the orbit above n (log n)^q within those steps. The paper says
this proves sharpness only for the joint conclusion with its height bound,
gives no lower bound for descent failures without it, and does not show that
A_FP is optimal (page 19).

## Scope

The rate is in the counting endpoint X for a target (log n)^A that grows
with n. It is not a rate for a fixed target N_0, the event that
[[mazur_2026_natural_density_log_time/theorem_1_2|Mazur's Theorem 1.2]]
bounds by C_d (log N_0)^{−d}; the paper makes this distinction itself
(page 3). The exceptional count tends to zero relative to X only as a power
of 1/log X, and its constants are not given numerically. Section 8 (page 19)
says the registered Lean statement of this case allows a constant C in the
target C(log n)^A and uses the height n(⌊log_2 n⌋ + 2)^q, so it differs from
the corollary as printed.

## Proof and read status

The proof (page 18) applies Proposition 6.4 with L_M = ⌊A log_2(M log 2)⌋
and R_M = (M log 2)^q, so the exceptional proportion on the shell
[2^M, 2^{M+1}) is O_A(M^{1/2 − κ_* A}) = O_A(M^{−q}), and sums the shells by
Lemma 2.1. Claims checked against the print; the proofs of the corollary and
of Proposition 7.1 were read on the page images, Proposition 6.4 was
followed in the text layer, and none of them is verified here.

## Corpus use

No corpus page consumes this corollary.

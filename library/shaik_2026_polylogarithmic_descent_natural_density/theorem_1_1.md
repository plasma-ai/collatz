---
name: shaik_2026_polylogarithmic_descent_natural_density/theorem_1_1
title: 'Theorem 1.1: polylogarithmic descent in natural density with centered times'
desc: |
  For all U, R : N -> (0, infinity) tending to infinity, natural density one
  of n have k, l with T^k(n) = Col^l(n) < (log n)^A_FP U(n),
  A_FP = 1/(2 kappa_*) ~ 9.9911, k and l within K sqrt(log n log log n) of
  (2/log(4/3)) log n and (3/log(4/3)) log n, and both orbits at most n R(n)
  up to those times. Not an arbitrary threshold.
tags: []
sources:
- Idris Ali Shaik, Polylogarithmic Descent for Almost All Collatz Orbits in
  Natural Density, version 4.0.2, Hexagon preprint hexagon:2610.00299,
  Theorem 1.1, display (1.1) and Section 8.
created: 2026-11-25T05:15:13Z
updated: 2026-11-25T07:24:47Z
---

# Theorem 1.1: polylogarithmic descent in natural density with centered times

[[shaik_2026_polylogarithmic_descent_natural_density/_index|Source digest]]

***

## Statement

Let T be the shortcut map (n/2 for even n, (3n + 1)/2 for odd n; the
corpus's T) and Col the ordinary map (n/2 for even n, 3n + 1 for odd n; the
corpus's C), with log natural and ℕ = {1, 2, ...}. A set S ⊆ ℕ has natural
density one when #(S ∩ [1, X])/X → 1. With H_2 the binary entropy in base
two, put

    p_* = log_3 2,   κ_* = 1 − H_2(p_*),   A_FP = 1/(2κ_*) ≈ 9.9911,
    c_* = 2/log(4/3) ≈ 6.9521    (1.1)

(page 2). Let U, R : ℕ → (0, ∞) be prescribed functions tending to infinity.
There are a set S of natural density one and constants K, n_0 > 0, depending
only on U and R, such that every n ∈ S with n ≥ n_0 has nonnegative integers
k = k(n) and ℓ = ℓ(n) with

    T^k(n) = Col^ℓ(n) < (log n)^{A_FP} U(n),
    |k − c_* log n| + |ℓ − (3/2)c_* log n| ≤ K √(log n log log n),

and

    max_{0≤j≤k} T^j(n) ≤ n R(n),    max_{0≤i≤ℓ} Col^i(n) ≤ n R(n)

(Theorem 1.1, page 2). Neither function is required to be monotone. The
abstract's single function f is the case U = R = f, and f = min{U, R} gives
the independent bounds back. The paper adds that the value constructed lies
below n for large n even when the prescribed target exceeds n, and that a
fixed multiple of (log n)^{A_FP} is not covered (page 2).

## Scope

The target is polylogarithmic, not arbitrary: this theorem reaches a
threshold f only when f(n)/(log n)^{A_FP} → ∞, so a fixed multiple of
(log n)^{A_FP} is not reached by it, and the paper says it does not claim
descent below an arbitrary diverging threshold (page 3). Within that limit
it is a two-sided timed statement: the ordinary time is (3/log(4/3)) log n ≈ 10.428 log n up to
O(√(log n log log n)), the shortcut and ordinary orbits land on one common
value, and both stay below the prescribed relative height n R(n) until then.
Natural density one implies logarithmic density one, so the theorem gives
[[tao_2019_almost_all_orbits/theorem_1_3|Tao's conclusion]] for the
thresholds f with f(n)/(log n)^{A_FP} → ∞, and only for those.
[[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
reaches every threshold tending to infinity in natural density within
C_Coll log N < 436 log N ordinary steps, so it gives this theorem's target
but not its clock, common landing or height bound; neither theorem implies
the other. The witnesses k and ℓ are constructed times, not first times below
the target (page 15), and the statement concerns no single orbit.

## Proof and read status

Proposition 6.4 (pages 15–18) bounds the exceptional proportion on the shell
[2^M, 2^{M+1}) by
C(√((M + 2) log(M + 2)/(L_M + 1)) 2^{−κ_* L_M} + (M + 2)^{−N} + R_M^{−1});
the proof of Theorem 1.1 (page 18) takes L_M = ⌊A_FP log_2(M log 2) +
log_2 w_M⌋ with w_M = min{min_{I_M} U, log(M + 2)}, so the first term is
O(w_M^{−κ_*}) since κ_* A_FP = 1/2, and passes from shells to natural density
by Lemma 2.1. Section 8 (page 19) says this theorem, with the shared value,
both time estimates and both orbit bounds, is formalized in Lean and
registered on Palomar; the corpus has not built or audited that development.
Claims checked against the print; the deduction was read on the page image
and Proposition 6.4 followed in the text layer, and neither is verified here.

## Corpus use

No corpus page consumes this theorem.
[[shaik_2026_positive_density_every_rate/theorem_i_1|Shaik's Theorem I.1]]
has the same ordinary constant 3/log(4/3) as the threshold of its clocks for
reaching 1 on a set of positive lower density; this theorem reaches a
polylogarithmic value at that rate on a set of density one, a comparison and
not a consumed input.

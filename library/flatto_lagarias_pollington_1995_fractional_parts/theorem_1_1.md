---
name: flatto_lagarias_pollington_1995_fractional_parts/theorem_1_1
title: "Theorem 1.1: decoupling and the O(x^γ) count"
desc: |
  Under (C1) 0 < t ≤ 1/q and (C2) {(p − q)s} ≤ q − pt, the generalized
  Z-number set Z_{p/q}(s, s + t) has at most one member in each unit
  interval [m, m + 1), and #{ξ ≤ x} = O(x^γ) with
  γ = min(log_q(p/q), log_q⌈pt + {(p − q)s}⌉), as printed.
tags: []
sources: []
created: 2026-09-09T15:13:08Z
updated: 2026-10-07T09:30:09Z
---

# Theorem 1.1: decoupling and the O(x^γ) count

[[flatto_lagarias_pollington_1995_fractional_parts/_index|Source digest]]

***

## Statement

Suppose that p > q ≥ 2 are relatively prime integers, and that the
interval [s, s + t) ⊂ [0, 1] is such that

    (1.6)    (C1)    0 < t ≤ 1/q,
    (1.7)    (C2)    {(p − q)s} ≤ q − pt.

Then the set Z_{p/q}(s, s + t) contains at most one element in each unit
interval [m, m + 1), for all nonnegative integers m. In addition

    (1.8)    #{ξ : 0 ≤ ξ ≤ x and ξ ∈ Z_{p/q}(s, s + t)} = O(x^γ)

where γ = min(log_q(p/q), log_q(⌈pt + {(p − q)s}⌉)) as x → ∞.

This is page 127, transcribed from the page image. Z_{p/q}(s, s + t) is
the set of positive real ξ with s ≤ {ξ(p/q)^n} < s + t for all n ≥ 0
(display (1.4), page 126); [x] and {x} are the integer and fractional
parts and ⌈x⌉ the least integer n ≥ x. The O-constant is not made
explicit. Page 128 records that (C1) implies (C2) when p ≤ q^2 − q, that
(C2) implies (C1) when p ≥ q^2, that the decoupling holds for every
interval with 0 ≤ t ≤ 1/p, and that γ < 1 unless both p > q^2 and
pt + {(p − q)s} > q − 1. Mahler's case p/q = 3/2, s = 0, t = 1/2 meets
(C1) with equality and (C2) as 0 ≤ 1/2, and gives
γ = min(log_2(3/2), log_2⌈3/2⌉) = log_2(3/2) ≅ .59, Flatto's 1992
exponent (a reading, not a printed clause).

The decoupling the theorem rests on is Proposition 2.1 (page 131): under
(C1) written as 0 < qt ≤ 1 and (C2), ξ ∈ Z_{p/q}(s, s + t) if and only if
(S1) θ := q({ξ} − s) has 0 ≤ f^{(n)}(θ) < qt for all n ≥ 0, where
f = f_{p/q, {(p−q)s}} with f_{β,α}(x) = βx + α (mod 1), and (S2) the
T-expansion (a_n) of g = [ξ] under T = T_{p/q, [(p−q)s]/q}, with
T_{β,α}(n) = ⌈βn + α⌉ and symbol n mod q, and the f-expansion (b_n) of θ,
with symbol [βx + α], satisfy σ(a_n) = b_n for all n, where
σ(i) ≡ −pi − [(p − q)s] (mod q); then T^{(n)}(g) = [ξ(p/q)^n] and
f^{(n)}(θ) = q({ξ(p/q)^n} − s) (display (2.6)). For s = 0 and p/q = 3/2
the integer-part map is T_{3/2, 0}(m) = ⌈3m/2⌉, the map F_{3/2} of page
127.

## Proof and use

**Read status: claims checked; proof not verified.** Section 2 proves
Proposition 2.1 by repeated application of Lemma 2.1 (pages 131–133,
read in the text layer); the proof of Theorem 1.1 (page 134) bounds the
count by the number of symbol sequences of length k that an f-expansion
confined to [0, qt) can take (display (2.19)), after Lemma 2.2 (page 133)
shows that distinct integers below q^k have distinct T-expansions of
length k; that counting argument was read only to its opening on page
134 and is not verified.

The corpus consumes the theorem as an instrument class, not as a lemma.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|The mahler_sparse_decoupling lead]]
identifies the size recursion d_{i+1} = ⌈3d_i/2⌉ of
[[../wiki/theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|the L34 ghost]]
with F_{3/2} and prices the transplant: the theorem needs every-step
confinement (all n ≥ 0 in display (1.4)), while the lead's hypothesis
confines only at sparse times, and that mismatch is the lead's stated
obligation. Cautions: the count is of real ξ whose whole archimedean
orbit stays in a band; it is not a statement about 2-adic digits or
about integer seeds by itself, and the "Mahler" of the corpus's L696 and
L699 (Mahler functions) is unrelated.

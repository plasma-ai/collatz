---
name: stephan_2026_minimal_word_transcendence/theorem_c
title: "Theorem C: superlinear complexity or an irrational constant"
desc: |
  For every x_0 ≥ 1, either the parity word w of x_{n+1} = ⌈3x_n/2⌉ has
  P(w, m) > Cm for some m ≥ 1 for every C, that is
  limsup P(w, m)/m = ∞, or K = lim x_n(2/3)^n is irrational. Page 4 of arXiv
  v2 (Theorem B of v1); the limsup, not the limit, is claimed (Theorem 5.9).
tags: []
sources: []
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T05:18:01Z
---

# Theorem C: superlinear complexity or an irrational constant

[[stephan_2026_minimal_word_transcendence/_index|Source digest]]

***

## Statement

Setting as on [[stephan_2026_minimal_word_transcendence/theorem_b|the Theorem B
page]]; P(w, m) is the number of distinct length-m factors of w (p. 2).

**Theorem C** (p. 4 of v2). Let x_0 ≥ 1. Then either the complexity of w
exceeds every linear bound, that is, for every C there is an m ≥ 1 with
P(w, m) > Cm, equivalently limsup_m P(w, m)/m = ∞; or K is irrational.

In v1 the same statement is Theorem B. Theorem 5.9 (p. 17) is the first horn
under the hypothesis that K is rational, and its note says that the stronger
lim_m P(w, m)/m = ∞ is not claimed.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was read
clause by clause in the text layer of p. 4 of v2, and Theorem 5.9 with its
proof (p. 17) for structure. Proof pointer: if K = δ is rational, a repeated
factor of length k at positions a < c contracts to
‖δ((3/2)^c − (3/2)^a)‖ ≤ (2/3)^k (Proposition 5.3); pigeonhole on the
length-k factors at positions 2, ..., Ck + 2 produces such a repetition with
c ≤ (C + 2)k if P(w, k) ≤ Ck; the kernel Theorem 5.6 bounds c for violators at
a rational scale ϑ with ϑ^(C+2) ≥ 2/3; and the repetition ceiling of Theorem 4.7
bounds k by c + x_0, a contradiction for k large. The kernel rests on the
Corvaja–Zannier Main Theorem and the repaired Nair–Kumar–Rout pair theorem,
both derived in the paper's Lean development from the cited subspace theorem;
nothing was built here.

Use: context only, like Theorem B. The two horns are each open: the first
would improve Dubickas's linear floor for this word, the second is a
conditional irrationality statement for K(3) at x_0 = 1 (Remark 5.10).
Neither touches the condition {K(3/2)^n} < 1/2 that would make K a Z-number,
so the theorem settles no instance of
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's
question]]. The manuscript is unrefereed.

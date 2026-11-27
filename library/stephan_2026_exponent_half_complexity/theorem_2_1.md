---
name: stephan_2026_exponent_half_complexity/theorem_2_1
title: "Theorem 2.1: the interval result for a set of weights"
desc: |
  For fixed forms L over a number field and any set C of normalized weight
  tuples bounded by a common γ with support in a finite S_1, at most
  J = (n + 1)2^(2^n #S_1) exceptional subspaces T(L, c) occur, and one family
  of at most J n^(n #S_1) m(n, R, δ) intervals [Q_h, Q_h^ω_0) serves every
  c ∈ C; page 4.
tags: []
sources: []
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T14:39:13Z
---

# Theorem 2.1: the interval result for a set of weights

[[stephan_2026_exponent_half_complexity/_index|Source digest]]

***

## Statement

Setting (p. 3, after Evertse–Ferretti 2013, §2). K is a number field with
places M_K and normalized absolute values, n ≥ 2, and L is a tuple of linear
forms with coefficients in K, an n-tuple L_1^(v), ..., L_n^(v) of linearly
independent forms for each place v, with at most R distinct forms in all. A
tuple c = (c_iv) of reals is a normalized tuple of weights when c_iv = 0 for
all but finitely many v, Σ_i c_iv = 0 for every v, and Σ_v max_i c_iv ≤ 1.
H_{L,c,Q}(x), the product over v of max_i ‖L_i^(v)(x)‖_v Q^(−c_iv), is
Evertse–Ferretti's twisted height (p. 1); Δ_L is the product over v of
‖det(L_1^(v), ..., L_n^(v))‖_v, H_L the product over v of the largest
‖det‖_v of n of the forms, and T(L, c) the unique proper subspace of Q̄^n
singled out by their (2.21) and Lemma 15.2.

**Theorem 2.1** (p. 4). Let L be as above, 0 < δ ≤ 1, and C a set of
normalized tuples of weights. Let S_1 ⊆ M_K be finite with #S_1 ≤ R^n, and
γ = (γ_v) reals with γ_v ≥ 0, Σ_v γ_v ≤ 1 and γ_v = 0 for v ∉ S_1, such that
every c ∈ C has c_iv ≤ γ_v for all i and v and c_iv = 0 for v ∉ S_1. Put
C_0 = max(H_L^(1/R), n^(1/δ)) and ω_0 = δ^-1 log 3R. Then there are proper
subspaces T_1, ..., T_J of Q̄^n with J ≤ (n + 1)2^(2^n #S_1), and reals
Q_1, ..., Q_M ≥ C_0 with M ≤ J n^(n #S_1) m(n, R, δ), such that for every
c ∈ C the subspace T(L, c) is one of the T_j, and every real Q ≥ C_0 for which
the points x ∈ Q̄^n with H_{L,c,Q}(x) ≤ Δ_L^(1/n) Q^-δ do not all lie in T(L, c)
lies in [Q_h, Q_h^ω_0) for some h. Here m(n, R, δ) is an explicit integer with
m(n, R, δ) ≤ 60n(n + 3)(64000 n^8 4^n (1 + log 64nR) + 2) δ^-2 (1 + log δ^-1).

For C = {c} and #S_1 ≤ R^n this is Evertse and Ferretti's Theorem 2.3 with a
different constant (p. 4). The paper's remarks (p. 4): the weights need not be
close to each other, only share γ and S_1; J depends neither on the forms nor
on C; and the intervals are not effectively computable, their number being
explicit and their location not.

## Proof and use

**Read status: claims checked; proof not verified.** The theorem was read
clause by clause on the page image of p. 4; the proof (§3, pp. 4–5) was read
for its structure. Proof pointer: the semistable case (Proposition 3.1) runs
Evertse–Ferretti's Roth machinery with the weights changing from block to
block of the auxiliary polynomial under the common bound γ; Lemma 3.2 states
that T(L, c) depends only on a finite weight type, which gives J; and the
reduction of their §18 is made with one quotient system for each group of
weights sharing a subspace and index selection. The paper reports a Lean
proof, `FS.exists_intervals_cover_family` in the repository named on
[[stephan_2026_exponent_half_complexity/_index|the source card]]; nothing was
built here.

Use: the single-tuple statement is carded at
[[evertse_ferretti_2013_quantitative_subspace/_index|Evertse–Ferretti
(2013)]]; this uniform version is the engine of the three complexity bounds,
among them
[[stephan_2026_exponent_half_complexity/theorem_c|Theorem C on the steering
word]]. No corpus page consumes it. The manuscript is unrefereed.

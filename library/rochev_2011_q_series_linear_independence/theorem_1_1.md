---
name: rochev_2011_q_series_linear_independence/theorem_1_1
title: "Theorem 1.1: the m-point threshold theorem with its measure"
desc: |
  Theorem 1.1 (Izv. Math. 75 (2011), pages 179-180): for P(y), Q = 1 and
  points alpha_j with (i)-(ii), the numbers 1, f^{(sigma)}(alpha_j q^k)
  are linearly independent over K at any place w with |q|_w > 1 once
  lambda < (2d/3 + alpha)/(2d/3 - gamma) (1.13), with the measure
  exp(-(C_0 + eps)(log H)^{3/2}).
tags: []
sources: []
created: 2026-09-09T15:29:19Z
updated: 2026-10-07T19:40:41Z
---

# Theorem 1.1: the m-point threshold theorem with its measure

[[rochev_2011_q_series_linear_independence/_index|Source digest]]

***

## Statement

Notation of § 1 (pages 177–178): K a number field of degree κ, M its
places, |·|_v normalized by |p|_v = p^{-1} for v | p and |x|_v = |x| on
Q for v | ∞, κ_v = [K_v : Q_v]; H(α) the absolute multiplicative height
and, for a vector η, |η|_v = max |η_i|_v and H(η) = Π_v |η|_v^{κ_v/κ}.
For q ∈ K and w ∈ M with |q|_w > 1,

    λ = κ log H(q) / (κ_w log |q|_w),                              (1.1)

Π_n(z) = Π_{k=1}^{n} P(k, z^k)/Q(k) (1.2) and f(z) = Σ_{n≥0} z^n/Π_n(q)
(1.3), where d = deg_y P ≥ 1 and P(n, q^n) Q(n) ≠ 0 for n ≥ 1. Also

    Z(a, b) = π^{-2} Σ_{n≥0} ⌊an + b⌋^{-2}.                          (1.7)

**Theorem 1.1** (pages 179–180). Take P(x, y) = P(y) ∈ K[y] and
Q(x) = 1, both independent of x, and points α_1, …, α_m ∈ K* subject to

- (i) α_j α_k^{-1} ∉ q^Z for 1 ≤ j, k ≤ m, j ≠ k,
- (ii) α_j ∉ P(0) q^{Z>0} for 1 ≤ j ≤ m.

Take derivative orders s_1, …, s_m ∈ Z_{>0} and put s = Σ_{j=1}^{m} s_j
(1.8). The theorem's constants are

    α = (2s + 1/d)/(6s²)   if P(y) = p y^d, p ∈ K*,
        1/(3s)             otherwise;                              (1.9)

    β = 1/(3(s + 1))                  if P(0) ≠ 0,
        (2s + 3/δ_0)/(6(s + 1/δ_0)²)  if δ_0 := ord_{y=0} P(y) > 0; (1.10)

and γ, which when P(1) ≠ 0 is

    γ = β + 5/32 − 289/(900π²) − Z(4, 1)      for m = 2, s_1 = s_2 = 2,
        β + Z(m + 2, s + 1) + Z(m + 2, s + 2) otherwise,           (1.11)

and when δ_1 := ord_{y=1} P(y) > 0 is

    γ = β + 1/6 − 41/(36π²)          for δ_1 = 1, m = 1, s_1 = 2,
        β + 2 Z(m + 1/δ_1, s + 1)    otherwise.                    (1.12)

Under the threshold condition

    λ < (2d/3 + α)/(2d/3 − γ)                                      (1.13)

on the λ of (1.1), the 1 + ds numbers 1 and f^{(σ)}(α_j q^k) for
1 ≤ j ≤ m, 0 ≤ k < d, 0 ≤ σ < s_j are linearly independent over K;
and quantitatively, for every ε > 0 there is a constant
H_0 = H_0(P, q, λ, m, α_j, s_j, ε) > 0 such that every nonzero vector
η = (η_0, η_{j,k,σ}) ∈ K^{1+ds} satisfies

    |η_0 + Σ_{j=1}^{m} Σ_{k=0}^{d−1} Σ_{σ=0}^{s_j−1}
                       η_{j,k,σ} f^{(σ)}(α_j q^k)|_w
        ≥ |η|_w exp(−(C_0 + ε)(log H)^{3/2}),

with H = max{H(η); H_0} and

    C_0 = d λ^{3/2} (2d/3 + α + (d² − 1)(2d/3 − γ) λ) log |q|_w
          / ((2d/3 + α − (2d/3 − γ) λ) log H(q))^{3/2}.

Read from the page images: the exponent 3/2 in C_0 applies to the whole
denominator product, and (1.11) and (1.12) each add their bracketed
term to β. The text layer flattens the stacked fractions of
(1.9)–(1.12), which is why consumers must read the displays on the page
image; the same displays stand on pages 183–184 of the Russian
original.

Printed context (pages 180–181). For λ = 1 and the stronger condition
α_j ∉ P(0) q^Z the qualitative part is in Amou–Väänänen [1],
Theorem 3; for λ > 1 the author calls the result apparently new.
Remark 1.1: (1.13) can often be weakened a little, for example when
P(y) has roots of unity other than 1 among its roots (§ 3.3); and if
P(y) = R(y^t) for some t ≥ 2 one may apply the theorem to R, q^t and
the points α_j q^r (0 ≤ r < t), since λ(q^t) = λ(q). Remark 1.2:
(1.13) can be weakened when two of the α_j q^k have a root-of-unity
ratio; for 1, E_q(α), E_q(−α) with α ∉ ±q^{Z>0} the condition
λ < 270/163 suffices, where the theorem itself gives λ < 45/28.
Corollary 1.1: for q = ρ/σ ∈ Q with ρ, σ ∈ Z \ {0}, (ρ, σ) = 1,
|ρ| > |σ|, α ∈ Q*, α ∉ −q^{Z>0} and γ = log|σ|/log|ρ|, the number
E_q(α) is irrational when γ < 7/12, and then for every ε > 0 there is
a constant S_0 = S_0(q, α, ε) > 0 such that
|E_q(α) − r/s| ≥ exp(−(C_1 + ε)(log S)^{3/2}) for every r ∈ Z,
s ∈ Z_{>0}, where S = max{s; S_0} and
C_1 = 24√3 (1 − γ)/((7 − 12γ)^{3/2} (log|ρ|)^{1/2}); and E_q(α) is not
a quadratic irrational when γ < 1/6. (At the Archimedean place with
K = Q this γ is 1 − 1/λ, so γ < 7/12 is the condition λ < 12/5 that
the corpus's evidence reproduces; the print states it in γ.)

## Proof and use

**Read status: claims checked; proof not read.** The statement,
Remarks 1.1–1.2 and Corollary 1.1 were read clause by clause on the
page images of pages 179–181 (English translation) and 183–185
(Russian original). The proof runs through §§ 2–6 (difference
operators, Bézivin's auxiliary polynomials with Hankel determinants and
their cyclotomic content, the non-vanishing lemma of § 4, the
approximation lemma of § 5, the proofs in § 6) and was not read.

The corpus applies the theorem at K = Q, w = 2, P(y) = y (so d = 1,
δ_0 = 1, P(0) = 0, P(1) ≠ 0, monomial branch of (1.9), second branch
of (1.10), second leg of (1.11) unless (m; s_1, s_2) = (2; 2, 2)),
m = 2 and s_1 = s_2 = 1, giving α = 5/24, β = 7/54,
γ = 7/54 + Z(4, 3) + Z(4, 4) and the threshold (7/8)/(2/3 − γ) for
λ = log H(q)/log |q|_2, on
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/cyclotomic_hankel_2adic_window/_index|cyclotomic_hankel_2adic_window]];
with Remark 1.1's re-encoding P(y) = y^p and the (m, s) sweep of (1.13)
on
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|hankel_window_period_perimeter]].
At d = 1 and K = Q (so κ = κ_w = 1) the printed C_0 reduces to
(2/3 + α) λ^{1/2} / (E^{3/2} (log H(q))^{1/2}) with
E = 2/3 + α − (2/3 − γ) λ, which is the route's displayed constant; the
(log H)^{3/2} measure is weaker than any polynomial bound, the point
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
prices. Cautions for consumers: hypothesis (ii) reads
α_j ∉ P(0) q^{Z>0} and collapses to α_j ≠ 0 when P(0) = 0; (i) ranges
over all integer exponents including 0, so the points must be
distinct; the theorem needs |q|_w > 1 at the chosen place and states
nothing at places where |q|_w ≤ 1; the constant H_0 is not made
explicit in the statement.

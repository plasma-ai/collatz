---
name: beresnevich_leong_2017_inhomogeneous_shifted/corollary_1
title: "Corollary 1: the shifted nearest-integer reciprocal sum bound"
desc: |
  Corollary 1 (page 3): for irrational alpha with convergents p_k/q_k,
  N in N, K the largest integer with q_K <= N, real gamma and n* the
  index in [0, N] minimizing ||n alpha - gamma||, the sum of
  1/||n alpha - gamma|| over 0 <= n <= N, n != n*, is at most
  8N(log q_K + 1) + 4q_{K+1}(log(N/q_K) + 2).
tags: []
sources: []
created: 2026-09-09T18:11:45Z
updated: 2026-10-07T11:06:59Z
---

# Corollary 1: the shifted nearest-integer reciprocal sum bound

[[beresnevich_leong_2017_inhomogeneous_shifted/_index|Source digest]]

***

## Statement

Setting (pages 1–2): α ∈ R \ Q with continued fraction
[a_0; a_1, a_2, …] and convergents p_k/q_k (q_0 = 1, q_{−1} = 0,
q_{k+1} = a_{k+1} q_k + q_{k−1}); ‖x‖ the distance from x to the
nearest integer; N ∈ N; K = K(N, α) the largest integer satisfying
q_K ≤ N (Theorem 1, page 2).

Corollary 1 (page 3). Let N, α, p_k/q_k and K be the same as in
Theorem 1. Further, let γ ∈ R and n* ∈ [0, N] be an integer such that

    ‖n*α − γ‖ = min_{0≤n≤N} ‖nα − γ‖.

Then

    Σ_{0≤n≤N, n≠n*} 1/‖nα − γ‖
      ≤ 8N(log q_K + 1) + 4q_{K+1}(log(N/q_K) + 2).   (8)

## Proof and use

**Read status: claims checked; proof read, not verified.** The statement
and its proof were read on the page image of page 3 of the arXiv PDF
(identified on the source digest), Theorem 1 and the definitions on the images
and text layer of pages 1–2. The proof applies Theorem 1's bound (5) to α and to
−α (Remark 1: the q_k are the same), adds the two through 1/‖x‖ ≤ 1/{x} + 1/{−x}
(7), which gives 8N(log q_K + 1) + 4q_{K+1}(log(N/q_K) + 1) over n ≠ n′, n″ (9),
and handles the one remaining index by ‖n′α − n″α‖ ≥ ‖q_K α‖ when n′ ≠ n″, so
that the farther of the two has reciprocal at most 4q_{K+1}. Theorem 1 itself
rests on the full three distance theorem (Theorem 3) and was not read.

Use.
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
names the corollary as the shifted-target variant of its cumulative
burst-energy floor — "Corollary 1 (all constants printed, all irrational
α) + Cauchy–Schwarz, one log worse" — citing this file; the
Cauchy–Schwarz step from the reciprocal sum to a lower bound on the sum
of the distances is the route's and is not displayed there. Cautions:
the closest index n* is excluded and its term is unbounded in N and α,
so a sum over all of 0 ≤ n ≤ N needs that term handled apart; the
range is 0 ≤ n ≤ N, N + 1 points; K is the continued-fraction index
with q_K ≤ N < q_{K+1}; and the paper names no base for log, but its
basic estimate (33) on page 8, Σ_{t=1}^T 1/t ≤ 1 + ∫_1^T dt/t =
log T + 1, reads log as the natural logarithm.

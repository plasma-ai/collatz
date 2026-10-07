---
name: ying_zheng_2022_bounded_remainder/theorem_1_2
title: "Theorem 1.2: the one-sided boundedness criterion"
desc: |
  Theorem 1.2 (page 2): for alpha in R^+ \ Q with partial quotients a_n
  and convergents p_n/q_n, and c = h/k in (0, 1) with h, k coprime,
  D_n(alpha, c) = sum_{j <= n} 1_{{j alpha} < c} - cn is bounded above
  (resp. below) iff some even (resp. odd) m >= -1 has k | q_{m+2n} for
  all n >= 0, iff some even (resp. odd) m >= -1 has (a_0, ..., a_m) of
  type-k and k | a_{m+2n} for all n >= 1.
tags: []
sources: []
created: 2026-09-09T18:13:31Z
updated: 2026-10-07T22:28:32Z
---

# Theorem 1.2: the one-sided boundedness criterion

[[ying_zheng_2022_bounded_remainder/_index|Source digest]]

***

## Statement

Setting (pages 1–2): for c ∈ (0, 1) and a sequence ω = (ω_n),
D_n(ω, c) := Σ_{j=1}^{n} 1_{[0,c)}(ω_j) − nc; η(α, 0) = ({nα})_{n≥1};
θ = 0 and c = h/k ∈ (0, 1) ∩ Q with h, k ∈ N coprime;
D_n(α, c) := D_n(η(α, 0), c). For α ∈ R^+ \ Q, α = [a_0; a_1 a_2 a_3 ⋯]
is its continued fraction, (a_n)_{n≥0} its partial quotients, and the
convergents (p_n/q_n)_{n≥−2} are defined by

    p_{−2} = 0, p_{−1} = 1, q_{−2} = 1, q_{−1} = 0;
    p_n = a_n p_{n−1} + p_{n−2} and q_n = a_n q_{n−1} + q_{n−2}, for n ≥ 0.

Theorem 1.2 (page 2), restated in this card's words. Let α > 0 be
irrational, with partial quotients (a_n)_{n≥0} and convergent
denominators (q_n)_{n≥−2} as in the setting above, and let c = h/k with
h, k coprime positive integers. The following three statements are
equivalent, and they stay equivalent when "bounded above" is replaced
by "bounded below" and "even" by "odd" in all three at once:

- (1) the sequence (D_n(α, c)) is bounded above, that is
  sup_n D_n(α, c) < +∞;
- (2) for some even m ≥ −1, k divides q_{m+2n} for every n ≥ 0;
- (3) for some even m ≥ −1, the tuple (a_0, a_1, …, a_m) is of type-k
  and k divides a_{m+2n} for every n ≥ 1.

In the lower reading, (1) is inf_n D_n(α, c) > −∞ and m is odd in (2)
and (3). Type-k tuples are defined in the paper's § 4, which this card
has not read beyond their use in (3).

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
its setting were read on the page images of pages 1–2 of the arXiv PDF
(identified on the source digest). The proof is §§ 2–4 (pages 3–12): the path
description of § 2 (Propositions 2.2–2.3, Corollary 2.4), the convergent
criterion (1) ⟺ (2) in § 3, and the type-k pattern theory giving (3) in § 4; it
was read for structure only, and the definition of type-k tuples (§ 4) was not
read. Note that q_{−1} = 0 is divisible by every k, so m = −1 in (2) asks k |
q_1, q_3, q_5, … (the odd case).

Use.
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
names the criterion as (1) ⟺ (2), "one-sided boundedness of the local
discrepancy iff a CF-divisibility k | q_{m+2n} holds on a
parity-anchored tail", and records that the criterion is an eventual
condition no finite ladder decides at the dyadic windows of log₂ 3:
the certified continued-fraction ladder has odd q_k at both parities, so
no tail starting inside the certified range qualifies, and two-sided
unboundedness of the route's cheap-window counting function is the
expected reading, not a certified one — so no bar design may assume
one-sided-bounded cheap-depth counts. Cautions: the theorem concerns
the one-sided interval [0, c) for {jα} with starting point 0, α > 0,
and c = h/k in lowest terms; the route's symmetric window ‖jα‖ ≤ t is
the union of [0, t) and (1 − t, 1), and the passage from the printed
criterion to that window, and the choice of a dyadic k, are the
route's; unboundedness in both directions needs (2) to fail for even
and for odd m alike.

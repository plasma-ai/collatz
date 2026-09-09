---
name: library/ying_zheng_2022_bounded_remainder/theorem_1_2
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
updated: 2026-09-09T18:16:17Z
---

# Theorem 1.2: the one-sided boundedness criterion

[[library/ying_zheng_2022_bounded_remainder/_index|Source digest]]

## Statement

Setting (pages 1–2): for c ∈ (0, 1) and a sequence ω = (ω_n),
D_n(ω, c) := Σ_{j=1}^{n} 1_{[0,c)}(ω_j) − nc; η(α, 0) = ({nα})_{n≥1};
θ = 0 and c = h/k ∈ (0, 1) ∩ Q with h, k ∈ N coprime;
D_n(α, c) := D_n(η(α, 0), c). For α ∈ R^+ \ Q, α = [a_0; a_1 a_2 a_3 ⋯]
is its continued fraction, (a_n)_{n≥0} its partial quotients, and the
convergents (p_n/q_n)_{n≥−2} are defined by

    p_{−2} = 0, p_{−1} = 1, q_{−2} = 1, q_{−1} = 0;
    p_n = a_n p_{n−1} + p_{n−2} and q_n = a_n q_{n−1} + q_{n−2}, for n ≥ 0.

Theorem 1.2 (page 2). For α ∈ R^+ \ Q, c = h/k, let (a_n), (p_n/q_n) be
the partial quotients and convergents of α respectively. Then the
following statements are equivalent.

- (1) (D_n(α, c)) is bounded from above (resp. below), i.e.
  sup D_n(α, c) < +∞ (resp. inf D_n(α, c) > −∞);
- (2) there exists even (resp. odd) m ≥ −1 such that for n ≥ 0,
  k | q_{m+2n};
- (3) there exists even (resp. odd) m ≥ −1 such that (a_0, a_1, ⋯, a_m)
  is of type-k and k | a_{m+2n} for all n ≥ 1.

(The definitions of tuples of type-k are introduced in § 4.)

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
its setting were read on the page images of pages 1–2 of the arXiv PDF
(SHA-256 `d29223ab…`, identified on the source digest). The proof is
§§ 2–4 (pages 3–12): the path description of § 2 (Propositions 2.2–2.3,
Corollary 2.4), the convergent criterion (1) ⟺ (2) in § 3, and the
type-k pattern theory giving (3) in § 4; it was read for structure only,
and the definition of type-k tuples (§ 4) was not read. Note that
q_{−1} = 0 is divisible by every k, so m = −1 in (2) asks k | q_1, q_3,
q_5, … (the odd case).

Use.
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]
names the criterion as (1) ⟺ (2), "one-sided boundedness of the local
discrepancy iff a CF-divisibility k | q_{m+2n} holds on a
parity-anchored tail", and records that it fails at the dyadic windows
of log₂ 3, whose certified continued-fraction ladder has odd q_k at both
parities, so that the route's cheap-window counting function is
unbounded in both directions — a wall against bar designs assuming
one-sided-bounded cheap-depth counts. Cautions: the theorem concerns
the one-sided interval [0, c) for {jα} with starting point 0, α > 0,
and c = h/k in lowest terms; the route's symmetric window ‖jα‖ ≤ t is
the union of [0, t) and (1 − t, 1), and the passage from the printed
criterion to that window, and the choice of a dyadic k, are the
route's; unboundedness in both directions needs (2) to fail for even
and for odd m alike.

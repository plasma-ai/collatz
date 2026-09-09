---
name: library/rochev_2011_finite_place_measures/theorem_1
title: "Theorem 1: the one-big-place linear independence measure"
desc: |
  Theorem 1 (pages 2-3): for q in K with |q|_w > 1 and |q|_v <= 1 at
  every other place, P(x, y) and Q(x) under (a) or (b), and points
  alpha_j with (i)-(iii), the numbers 1 and f^{(sigma)}(alpha_j q^k) are
  linearly independent over K, with |A_0 + sum A f^{(sigma)}(alpha_j q^k)|_w
  >= |A|_w exp(-C_0 m^{2/3} (log H)^{4/3}) for H = max{H(A), H_0}; the
  proof's product-formula display carries (H_w(L) H(A))^{-1}.
tags: []
sources: []
created: 2026-09-09T18:09:37Z
updated: 2026-09-09T18:09:37Z
---

# Theorem 1: the one-big-place linear independence measure

[[library/rochev_2011_finite_place_measures/_index|Source digest]]

## Statement

Setting (pages 1–2). K is a number field of degree κ, M_K its places,
|p|_v = p^{−1} for finite v | p and |x|_v = |x| for x ∈ Q, v | ∞;
κ_v = [K_v : Q_v]; H(α⃗) = Π_{v ∈ M_K} |α⃗|_v^{κ_v/κ} with
|α⃗|_v = max_i |α_i|_v, and H(α) = H((1, α)). Suppose q ∈ K and
w ∈ M_K satisfy |q|_w > 1 and |q|_v ≤ 1 for all v ∈ M_K \ {w}. Suppose
P(x, y) ∈ K[x, y] and Q(x) ∈ K[x] satisfy d := deg_y P(x, y) ≥ 1 and
P(n, q^n) Q(n) ≠ 0 for all n ∈ Z_{>0}; put
Π_n(z) = Π_{k=1}^{n} P(k, z^k)/Q(k) (n ∈ Z_{≥0}) (1.1) and

    f(z) = Σ_{n≥0} z^n / Π_n(q),   z ∈ C_w,

C_w the completion of the algebraic closure of K_w; f is entire. Write
P(x, y) = Σ_{ν=0}^{d} p_ν(x) y^ν.

Theorem 1 (pages 2–3). Assume that the polynomials P(x, y), Q(x)
satisfy (at least) one of the following two conditions:

- (a) p_d(x) does not depend on x, or
- (b) p_0(x) and Q(x) do not depend on x.

Let m ∈ Z_{>0}, d_0 ∈ Z_{≥d}. Suppose numbers α_j ∈ K* and
s_{j,k} ∈ Z_{>0} (1 ≤ j ≤ m, 0 ≤ k < d_0) satisfy the following three
conditions:

- (i) α_i α_j^{−1} ∉ q^Z for i ≠ j,
- (ii) s_{j,k} ≤ deg p_d(x) for 1 ≤ j ≤ m and d ≤ k < d_0, and
- (iii) if deg p_0(x) = deg Q(x), then α_j ∉ (a/b) q^{Z_{>0}} for all
  j, where a and b are the leading coefficients of p_0(x) and Q(x),
  respectively.

Then the numbers 1, f^{(σ)}(α_j q^k) (1 ≤ j ≤ m, 0 ≤ k < d_0,
0 ≤ σ < s_{j,k}) are linearly independent over K. Moreover, there exist
(effective) positive constants C_0 = C_0(P, Q, q) and
H_0 = H_0(P, Q, q, m, d_0, α_j, s_{j,k}) such that for any vector
A⃗ = (A_0, A_{j,k,σ}) ∈ K^{1+Σ_{j,k} s_{j,k}} \ {0⃗},

    |A_0 + Σ_{j=1}^{m} Σ_{k=0}^{d_0−1} Σ_{σ=0}^{s_{j,k}−1}
        A_{j,k,σ} f^{(σ)}(α_j q^k)|_w
      ≥ |A⃗|_w exp(−C_0 m^{2/3} (log H)^{4/3}),

where H = max{H(A⃗), H_0}.

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
its setting were read on the page images of pages 2–3 of the arXiv PDF
(SHA-256 `32ec29e0…`, identified on the source digest). The proof
(§§ 2–4, pages 4–11) rests on Lemmas 1–3 quoted without proof from the
Izvestiya paper and on Proposition 1 (pages 7–8); it was read for
structure only. The step the corpus cites is the product-formula
display opening § 4 (page 10), read on the page image: for a linear
form L_{l,n} with L_{l,n}(A⃗) ≠ 0, with H_w(A) = Π_{v≠w} |A|_v^{κ_v/κ}
and H(A) the full height (page 7),

    |L_{l,n}(A⃗)|_w^{κ_w/κ} = Π_{v ∈ M_K \ {w}} |L_{l,n}(A⃗)|_v^{−κ_v/κ}
      ≥ Π_{v ∈ M_K \ {w}} (|L_{l,n}|_v |A⃗|_v)^{−κ_v/κ}
      = |A⃗|_w^{κ_w/κ} (H_w(L_{l,n}) H(A⃗))^{−1},

therefore |L_{l,n}(A⃗)|_w ≥ |A⃗|_w (H_w(L_{l,n}) H)^{−κ/κ_w}
≥ |A⃗|_w H^{−κ/κ_w} |q|_w^{O(l² log l)}. The display holds for every
place w, Archimedean or finite; the note draws no finite-place
conclusion from it beyond the theorem's measure.

Use.
[[research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
cites this display as "Rochev's own printed finite-place endgame"
carrying "the (H_w(L)·H(A))^{−1} factor verbatim", one of three grounds
for its verdict that finite-place exponents carry the unit surcharge
δ(p) = 1; the factor is printed as quoted, the verdict is the route's,
and the note's measure exp(−C_0 m^{2/3}(log H)^{4/3}) supplies no
exponent to compare with.
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
reads the hypothesis |q|_v ≤ 1 for all v ≠ w as a wall: at K = Q,
w = 2, q = 3^c/2^{c+h}, it is 3^c < 2^{c+h}, the lead's
"h/c > log₂3 − 1", the negation of its DIV* condition. Cautions: the
theorem needs one of (a), (b) on P and Q and all of (i)–(iii) on the
points; the measure is in the absolute height H of the coefficient
vector, not in max |A_{j,k,σ}|; and the constants are effective but not
computed in the note.

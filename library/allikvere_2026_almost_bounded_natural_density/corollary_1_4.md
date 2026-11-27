---
name: allikvere_2026_almost_bounded_natural_density/corollary_1_4
title: 'Corollary 1.4: one clock for every threshold'
desc: |
  Version 2: for every f tending to infinity, almost all N in natural density
  have m <= (3/ln(4/3) + 1/ln 2) ln N + O((ln N)^0.8), below 12 ln N for
  large N, with Col^m(N) < f(N), and almost all odd N have k <= K(N) with
  Syr^k(N) < f(N); the clocks do not depend on f. As statements it implies
  Mazur's Theorem 1.1.
tags: []
sources:
- Jaan Allikvere, Almost all Collatz orbits attain almost bounded values in
  natural density, Zenodo preprint, version 2 (July 22, 2026), Corollary 1.4,
  Lemma 8.2 and Remark 8.3.
created: 2026-11-25T08:35:25Z
updated: 2026-11-25T09:17:38Z
---

# Corollary 1.4: one clock for every threshold

[[allikvere_2026_almost_bounded_natural_density/_index|Source digest]]

***

## Statement

Col, Col_min and the Syracuse map Syr are as on the
[[allikvere_2026_almost_bounded_natural_density/theorem_1_2|Theorem 1.2]]
and [[allikvere_2026_almost_bounded_natural_density/theorem_1_3|Theorem
1.3]] pages, with the clock K(N) = ln N/ln(4/3) + C_K (ln(N + 2))^{0.8} of
Theorem 1.3. Let f : ℕ + 1 → ℝ satisfy lim_{N→∞} f(N) = +∞. Then for
almost all N in the sense of natural density there is an m with

    m ≤ (3/ln(4/3) + 1/ln 2) ln N + O((ln N)^{0.8})  and  Col^m(N) < f(N),

the bound on m being below 12 ln N for large N; and for almost all odd N
there is a k ≤ K(N) with Syr^k(N) < f(N). The clocks do not depend on f
(Corollary 1.4, page 2 of version 2). The leading constant
3/ln(4/3) + 1/ln 2 is about 11.87 (page 26), and that of the Syracuse
clock, 1/ln(4/3), about 3.48. The density-one sets may depend on f, and
each hit is strict.

## Scope

The corollary implies
[[allikvere_2026_almost_bounded_natural_density/theorem_1_2|Theorem 1.2]], since
Col_min(N) ≤ Col^m(N). [[mazur_2026_natural_density_log_time/theorem_1_1|Mazur's
Theorem 1.1]] has the clocks C_Syr log N Syracuse steps in part (i) and C_Coll
log N ordinary steps in part (ii), with C_Syr = 501501/(5000 log 2) < 145 and
C_Coll = 1509503/(5000 log 2) < 436. Both clocks here fall below them for all
large N, and finitely many N do not change a density, so as statements the
corollary implies both parts: part (ii) directly, and part (i), which asks f to
tend to infinity only along the odd integers, once f is redefined at the even
integers, which the Syracuse clause never reads. Mazur's theorem, with its
longer clocks, does not give this corollary.

[[shaik_2026_polylogarithmic_descent_natural_density/theorem_1_1|Shaik's
Theorem 1.1]] reaches only the thresholds f with
f(n)/(log n)^{A_FP} → ∞, A_FP ≈ 9.9911, but within ordinary time
(3/log(4/3)) log n + O(√(log n log log n)), two-sided and shorter than the
ordinary clock here, at a value shared with the shortcut orbit and under a
height bound n R(n); this corollary reaches every threshold tending to
infinity. Neither implies the other.
[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/corollary_1_2|Al-Jammas,
Kolpakov and Luo's Corollary 1.2]] and
[[nashida_2026_fixed_barrier_power_saving/corollary_1_2|Nashida's Corollary
1.2]] (ii) state the untimed conclusion, which this corollary implies.

Remark 8.3 (page 26) says that the Syracuse leading term 1/ln(4/3) matches
the drift rate and is expected to be optimal for fixed targets on any
density-one set, which the paper does not prove. For the ordinary map,
N ≤ 2^m Col^m(N), so any m with Col^m(N) ≤ N_0 has m ≥ log_2(N/N_0), and
the ordinary clock is optimal up to the factor (3/ln(4/3) + 1/ln 2) ln 2,
about 8.23. Descent below a threshold tending to infinity is not arrival
at 1.

## Proof and read status

The proof (page 26) obtains the Syracuse clause from Theorem 1.3 with
N_0 = max(2, ⌈f̃(x)⌉ − 1), where f̃(x) is the infimum of f over the odd
N ≥ x^{1/α}, so that N_0 → ∞ and N_0 < f(N) for those N. For the ordinary
clause it writes N = 2^a M with M odd, applies the Syracuse clause on each
class to f_a(M) = f(2^a M), and uses Lemma 8.2: for odd M and k ≥ 0, with
s_k the sum of ν_2(3 Syr^{i−1}(M) + 1) over 1 ≤ i ≤ k,
Col^{k+s_k}(M) = Syr^k(M) and s_k ≤ 2k + log_2 M. Then m = a + k + s_k
satisfies m ≤ 3k + log_2 N with k ≤ K(M) ≤ K(N). Read on the page image and
not verified here; the corollary rests on Theorem 1.3, whose proof is not
verified. Claims checked against the print.

## Corpus use

No corpus page consumes this corollary.

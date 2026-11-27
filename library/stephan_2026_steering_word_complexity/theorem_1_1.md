---
name: stephan_2026_steering_word_complexity/theorem_1_1
title: "Theorem 1.1: the steering word has superlinear subword complexity"
desc: |
  The subword complexity p_T(k) of the steering word T = (2m_{n+1} − 3m_n)
  of the nearest-integer orbit of (3/2)^n is superlinear: for every C there
  is K with p_T(k) > Ck for k ≥ K; page 2, argued as Theorem 5.7 (page 10)
  from the Evertse–Schlickewei subspace theorem, ineffectively, with a
  reported Lean 4 formalization.
tags: []
sources: []
created: 2026-09-09T18:05:16Z
updated: 2026-11-25T14:39:13Z
---

# Theorem 1.1: the steering word has superlinear subword complexity

[[stephan_2026_steering_word_complexity/_index|Source digest]]

***

## Statement

Setting (pages 1–3). With m_n = round((3/2)^n) and ε_n = (3/2)^n − m_n ∈
[−1/2, 1/2), the steering letter t_n = 2m_{n+1} − 3m_n ∈
{−2, −1, 0, 1, 2} is the integer added to 3m_n so that half the sum is
the next rounded value m_{n+1}; the sequence T = (t_n)_{n≥0} of these
letters is the steering word, the symbolic itinerary of the orbit of 1
under x ↦ (3/2)x read through the nearest-integer coding m_n; p_T(k)
counts the distinct factors of T of length k (page 1).

**Theorem 1.1 (Main theorem)** (page 2). T has superlinear subword
complexity: for every C some K has p_T(k) > Ck for all k ≥ K, which is
the same as p_T(k)/k → ∞.

**Theorem 5.7 (Main theorem)** (page 10) restates it in the limit form
alone, p_T(k)/k → ∞. In v3 the restatement is Theorem 5.8, and in v4 it is
Theorem 4.7 (page 12); v4 keeps Theorem 1.1 on page 2 unchanged. Unconditional
companions: Theorem 2.9 (T is not eventually periodic) and Theorem 2.10
(p_T(k) ≥ (41/24)k − 3, "strictly above the universal Morse–Hedlund
floor k + 1", page 2); Theorem 5.2 is the conditional form resting on
Corvaja–Zannier alone.

## Proof and use

**Read status: claims checked; proof not verified.** Theorem 1.1 was read
on the page image of page 2 and Theorem 5.7 with Remark 5.9 on the page
image of page 10. The proof is the three-stage argument of the paper:
the repetition identity (Theorem 2.3) and contraction (Lemma 2.7) reduce
superlinearity by pigeonhole to the kernel (K), finiteness of
V(θ) = {(a, c) : 2 ≤ a < c, ‖(3/2)^c − (3/2)^a‖ ≤ θ^c} for every rational
θ ∈ (0, 1) (Theorem 3.2); (K) is argued by the gap dichotomy (Theorem
5.6) from the Corvaja–Zannier slices (Theorems 4.3–4.5) and the corrected
S-unit pair theorem (Theorem 5.3 via Lemma 5.5). Remark 5.9: the only
external input is the Evertse–Schlickewei S-arithmetic subspace theorem,
and every dependency is ineffective. Appendix A records the Lean name
`TH.complexity_superlinear` (proved from the standard axioms plus that
one cited theorem); the repository was not inspected. v4 shortens Stage 2
(Section 4): the kernel is Theorem 4.5, argued by one application of the
p-adic subspace theorem in three variables, with the planes of constant gap
left to Lemma 4.2, its two-variable case (Ridout's theorem), and Remark 4.8
keeps the single external input and the ineffectivity. The registry check of
v4's formal proof, with the Lean toolchain it pins, is described on
[[stephan_2026_steering_word_complexity/_index|the source card]]; it is
reported there and not counted.

In the corpus,
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/novelty_pass_mn_family/_index|L527's novelty_pass_mn_family lead]]
cites the theorem as the one above-κ complexity result in print, a proof
for a boundary word via the subspace theorem and not an exclusion, and
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|the band_return_seed_floors route]]
contrasts it with the p_w(K) = O(K² log K) bound it states for the rigid
members of its own block-band family, whose remainder dynamics is an
isometry where the steering word's expands. Cautions: the theorem is
about the five-letter word T, not the parity word b = (m_n mod 2), for
which the paper claims no unconditional linear bound (Proposition 2.12
and page 6); the bound is ineffective; and the manuscript is unrefereed.
A quantitative companion,
[[stephan_2026_exponent_half_complexity/theorem_c|p_T(k) > Ck(log k)^η for
infinitely many k and every η < 1/2]], is stated only along infinitely many
k, so neither statement implies the other.

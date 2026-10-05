---
name: rozier_2017_lower_bound_hypothesis/theorem_2_6
title: "Theorem 2.6: the entropy floor on distinct-term windows"
desc: |
  For 1 ≤ q < j with r = q/j ≤ log₃ 2 = 0.630… and n ∈ I(j, q) whose
  terms n, T(n), …, T^{(j)}(n) are all distinct, n ≥ j^{-1/6} 2^{(1−ρr)j}
  (ρ = log₂ 3); if also r ≤ r_H = 0.609089767…, then
  n ≥ j^{-1/6} 2^{(1−H(r))j}, the LBH shape; pages 11–12.
tags: []
sources: []
created: 2026-09-09T18:03:29Z
updated: 2026-10-05T06:03:24Z
---

# Theorem 2.6: the entropy floor on distinct-term windows

[[rozier_2017_lower_bound_hypothesis/_index|Source digest]]

***

## Statement

Setting (pages 8–10). T(n) = (3n + 1)/2 for odd n, n/2 for even n;
I(j, q) is the set of positive integers with exactly q odd terms among
n, T(n), …, T^{(j−1)}(n); H is the binary entropy function; the paper
introduces the theorem as stating "the validity of the inequality (9)
[LBH] for a large part of the sequences with a ones-ratio between 1/2
and r_H = 0.609…" (page 11).

**Theorem 2.6** (pages 11–12). Let 1 ≤ q < j such that
r = q/j ≤ ρ^{-1} = 0.630…, where ρ = log₂ 3, and let n ∈ I(j, q) for
which the terms n, T(n), …, T^{(j)}(n) are all distinct. Then

    n ≥ j^{-1/6} · 2^{(1−ρr)j}.                                       (12)

Assume further that r ≤ r_H = 0.609089767…, where r_H is the unique
non-zero real number such that

    H(r_H) log 2 = r_H log 3.                                         (13)

Then there holds the lower bound

    n ≥ j^{-1/6} · 2^{(1−H(r))j}.                                     (14)

Footnote 1 (page 11): r_H "already appears in various papers of Lagarias
and coauthors" as the ones-ratio upper limit for finite sequences leading
to 1 in stochastic models. Page 13: "The condition that all terms of the
sequence are distinct in Theorem 2.6 is mandatory to ensure that no cycle
appears. Otherwise, the inequality (12) would be easily falsified, by
considering n = 4 ∈ I(6, 2) or n = 27 ∈ I(74, 43) for instance."

## Proof and use

**Read status: claims checked; proof not verified.** The statement was
read on the page images of pages 11–12 and the proof (pages 12–13) in
the text layer. The proof starts from Lemma 2.5: 1/n ≤ T^{(j)}(n)/n gives
log n ≥ j log 2 − q log 3 − Σ_k log(1 + 1/(3m_k)) (display (15)); with
log(1 + x) ≤ x (16) and the m_k distinct odd numbers greater than 1,
Σ 1/m_k ≤ Σ_{k=1}^{q} 1/(2k + 1) (17), which is at most (1/2) log j (18)
for q ≥ 3 using r ≤ ρ^{-1} (q = 1, 2 checked directly), whence (12); the
strict concavity of H gives H(x) ≥ ρx exactly for x ≤ r_H, whence (14).
Not checked here.

In the corpus,
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/_index|L527's sustainable_class_residue_floor lead]]
cites the theorem as the published entropy floor for ones-ratios
r ≤ r_H ≈ 0.609 on distinct-term windows;
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_ceiling_reformulation/_index|the deficit_ceiling_reformulation route]]
prices its proved zone as disjoint from the divergence window r ≥ log₃ 2
(note that (12) reaches r ≤ ρ^{-1} = log₃ 2 itself, with an exponent
(1 − ρr)j that vanishes at that edge, while the LBH form (14) stops at
r_H);
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|face_freeze_anchor_form]]
reads the proof's harmonic bound ∏(1 + 1/(3m_k)) ≤ j^{1/6} over distinct
odd terms as the published sibling of its distinct-values telescope; and
[[../wiki/research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law/_index|L564's minima_growth_law route]]
names the same harmonic control as the proved fragment whose drift term
has no 3-adic analog. Cautions: the hypothesis that the j + 1 terms
n, …, T^{(j)}(n) are distinct excludes every window through a cycle;
q < j is required; the polynomial factor is the theorem's j^{-1/6}, not
LBH's j^{-C}; and n ranges over all of I(j, q), not only I_0(j, q).

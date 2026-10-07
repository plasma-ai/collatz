---
name: rozier_2017_lower_bound_hypothesis/lemma_2_4
title: "Lemma 2.4: min I_0(j, q) = 2^{j−2q} for 2q ≤ j"
desc: |
  For all 0 ≤ 2q ≤ j, the least integer n ≤ 2^j with exactly q odd terms
  among n, T(n), …, T^{(j−1)}(n) is 2^{j−2q}; page 11. Hence LBH holds with
  any C ≥ 0 when the ones-ratio is at most 1/2.
tags: []
sources: []
created: 2026-09-09T18:03:29Z
updated: 2026-10-07T07:36:37Z
---

# Lemma 2.4: min I_0(j, q) = 2^{j−2q} for 2q ≤ j

[[rozier_2017_lower_bound_hypothesis/_index|Source digest]]

***

## Statement

Setting (pages 7 and 9). T(n) = (3n + 1)/2 for odd n, n/2 for even n;
I_0(j, q) is the set of integers 1 ≤ n ≤ 2^j whose vector
(n, T(n), …, T^{(j−1)}(n)) contains exactly q odd terms.

**Lemma 2.4** (page 11). For all 0 ≤ 2q ≤ j, min I_0(j, q) = 2^{j−2q}.

Consequences stated with it (pages 10–11): together with H(x) ≥ 2x for
x ≤ 1/2 (display (10)), LBH is true for any C ≥ 0 in all cases where
r = q/j ≤ 1/2; and by the strict concavity of H the LBH bound is not
sharp for ones-ratios strictly between 0 and 1/2.

## Proof and use

**Read status: claims checked; proof read, not independently
verified.** Statement and proof were read on the page image of page 11.
The proof is three lines: for n ∈ I_0(j, q), 1 ≤ T^{(j)}(n) ≤ 2^{2q−j} n
since T(m) ≤ 2m for any odd m, so min I_0(j, q) ≥ 2^{j−2q}, and
2^{j−2q} ∈ I_0(j, q). (The arXiv v4 proof says "any integer m".)

In the corpus,
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/published_frontier_baseline/_index|L528's published_frontier_baseline lead]]
lists the lemma as part of the published floor grammar on unrestricted
parity classes;
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/_index|L527's sustainable_class_residue_floor lead]]
cites it as the exact minimum at r ≤ 1/2; and the evidence of
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/lopez_stoll_criticality_import/_index|the lopez_stoll_criticality_import route]]
replicates it exhaustively through j = 14 (its leg F). Cautions: the
equality is for the finite set I_0(j, q) of integers up to 2^j, and only
for 2q ≤ j; above r = 1/2 the paper offers Theorem 2.6 and Lemma 6.1.

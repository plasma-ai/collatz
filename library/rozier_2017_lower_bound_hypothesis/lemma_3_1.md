---
name: rozier_2017_lower_bound_hypothesis/lemma_3_1
title: "Lemma 3.1: LBH implies the 3x+1 conjecture"
desc: |
  The Lower Bound Hypothesis implies that the trajectory of any positive
  integer leads to the trivial cycle; page 14, proved on page 15 from
  Lemma 2.5 through the ones-ratio floor r ≥ log 2/log(3 + 1/3) = 0.575…
  on a trajectory never reaching 1.
tags: []
sources: []
created: 2026-09-09T18:03:29Z
updated: 2026-10-07T19:40:59Z
---

# Lemma 3.1: LBH implies the 3x+1 conjecture

[[rozier_2017_lower_bound_hypothesis/_index|Source digest]]

***

## Statement

Setting. LBH is Hypothesis 2.3 (page 10): a constant C ≥ 0 with
n ≥ j^{-C} 2^{(1−H(q/j))j} for all positive integers j and n not both 1,
q the number of odd terms among n, T(n), …, T^{(j−1)}(n). The preamble
(page 14) notes that LBH bounds every n ∈ I(j, q) with j ≠ 2q below by a
quasi-exponential function of j and "implies that the ones-ratio of any
given trajectory always converges to 1/2 as the number of iterations
tends to ∞".

**Lemma 3.1** (page 14), quoted: "LBH implies that the trajectory of any
positive integer leads to the trivial cycle (3x + 1 problem)."

## Proof and use

**Read status: claims checked; proof not verified.** The statement was
read on the page image of page 14 and the proof (page 15) in the text
layer. The proof supposes a positive integer whose trajectory never
contains 1, takes n to be the smallest term of that trajectory (so
3 ≤ n ≤ T^{(j)}(n) for every j), applies Lemma 2.5 to get
n ≤ T^{(j)}(n) ≤ 2^{-j}(3 + 3^{-1})^q n, hence (3 + 1/3)^q ≥ 2^j and
r ≥ r_0 = log 2/log(3 + 1/3) = 0.575…, so H(r) ≤ H(r_0) = 0.983… and the
right-hand side of (9) is unbounded in j, a contradiction. Not checked
here.

In the corpus,
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/sustainable_class_residue_floor/_index|L527's sustainable_class_residue_floor lead]]
records "LBH ⟹ full Collatz via Rozier's Lemma 3.1" and reads the proof's
selection of the trajectory minimum as consuming the tail lawfully; the
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/deficit_ceiling_reformulation/_index|deficit_ceiling_reformulation route]]
relies on the same implication when it says LBH implies its target and
hence L527. Cautions: the lemma covers both horns (no divergent
trajectory and no non-trivial cycle) at once, since it excludes every
trajectory missing 1; and it uses LBH at the trajectory minimum with
arbitrarily large j, so a version of LBH restricted to bounded j would
not suffice as printed (the I_0 form, Hypothesis 2.2, is equivalent to
Hypothesis 2.3 with the same C, page 10).

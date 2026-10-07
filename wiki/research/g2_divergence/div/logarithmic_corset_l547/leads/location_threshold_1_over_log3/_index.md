---
name: research/g2_divergence/div/logarithmic_corset_l547/leads/location_threshold_1_over_log3
desc: |
  Lead: the high-dwell mass location threshold improves from
  L547's c > 2/3 to c > 1/log2 3 = 0.63093 by composing L348(d)'s
  endpoint-residue run count with L343(a)'s dwell cap -- held rows,
  no new ingredient. The enemy's mass rides runs of dwell below
  c log2 j for every c > 1/log2 3.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-29T13:50:00Z
updated: 2026-10-07T20:46:09Z
---

# research/g2_divergence/div/logarithmic_corset_l547/leads/location_threshold_1_over_log3

[[research/g2_divergence/div/logarithmic_corset_l547/leads/_index|..]]

***

**Status: open.** Where it points: on every positive T-orbit with pairwise
distinct values, the run mass carried by runs of dwell >= c log2 j is finite
for every c > 1/log2 3 = 0.63092... -- sharpening the location constant of
[[theory/g2_divergence/div/L547_logarithmic_corset/_index|L547]](d)'s enemy form
(c > 2/3, i.e. 0.66666...): an infinite-run-mass enemy's mass rides runs of
dwell below c log2 j for every c above the smaller threshold.

**What it rests on.** A composition of two held rows, with no new
ingredient: the layer cake sum_{d >= N} d = N R_j(N) + sum_{L > N} R_j(L)
with [[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348]](d)'s
endpoint-residue count (at dyadic blocks,
N_j(L) <= L(floor(2^{j+1}/3^{L-1}) + 1)) and
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)'s dwell cap
d <= 2L*(j) - 1 = O(j) gives block-j tail mass O(N^2 3^{-N}) + O(j^2 2^{-j});
at N = ceil(c log2 j) the first term is O((log2 j)^2 j^{-c log2 3}), summable
exactly when c log2 3 > 1. The threshold is the constant 1/log2 3 of
L348(d)'s suppression ratio 3 (the same constant as in its dyadic threshold
L3(j) ~ 0.6309 j); attribution is to the
composition, not to any new count. A factor-two sharpening of the count
itself (N_j(L) <= L(floor((2^j - 1)/3^{L-1}) + 1), same exponent) is
recorded with its machine check on the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/forced_window_reduction/_index|forced_window_reduction
route]]'s evidence (the D8 legs of `evidence/util/verify_indep.py` there).

**What would upgrade it.** Minting as a claim (a strengthening row citing
L348(d) + L343(a)) when a consumer stands a derivation on the sharper
constant; the proof is the composition above, and the count's evidence leg
is the one named above.

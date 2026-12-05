---
name: collatz_stochastic_models
desc: |
  Averaging and density structure of 3x+1 orbits: Terras's stopping time
  distribution (the founding density theorem), Korec's n^theta density
  estimate, Chamberland's averaging-structure paper on weighted orbit averages
  and the functional equations they satisfy, and the Kontorovich-Lagarias
  stochastic models paper (3x+1 versus 5x+1 as the canonical negative
  control).
tags: []
sources: []
created: 2026-07-23T19:53:05Z
updated: 2026-12-05T07:02:13Z
---

# collatz_stochastic_models

***

Read Terras and [[everett_1977_iteration/_index|Everett]] for finite
descent, then Korec and [[tao_2019_almost_all_orbits/_index|Tao]] for
different almost-all bounds. Compare
[[lagarias_weiss_1992_stochastic_models/_index|Lagarias–Weiss]] with
Kontorovich–Lagarias: model predictions require a separate deterministic
transfer. [[applegate_lagarias_2003_total_stopping_time/_index|Long
stopping-time trajectories]] and
[[lagarias_soundararajan_2006_benford/_index|Benford behavior]] offer
more focused test cases; retain the latter's ensemble size versus horizon
condition. [[rozier_terracol_2026_paradoxical_behavior/_index|Paradoxical
segments]] isolate the additive remainder between multiplicative contraction
and actual descent. The bridge question is which conditioned estimates survive
for arithmetic starts selected by their own trajectory.

## Source catalog

Sources in this subject are cataloged individually:

- [[chamberland_2015_averaging_structure/_index|chamberland_2015_averaging_structure]]
- [[kontorovich_lagarias_2009_stochastic_models/_index|kontorovich_lagarias_2009_stochastic_models]]
- [[terras_1976_stopping_time_problem/_index|terras_1976_stopping_time_problem]]
- [[korec_1994_density_estimate/_index|korec_1994_density_estimate]]
- [[heppner_1978_bemerkung_hasse_syracuse_algorithmus/_index|Heppner (1978): for Hasse's maps with m < d^(d/(d−1)), all n ≤ x outside a set of O(x^(1−δ₂)) drop below n·x^(−δ₁) in [log x / log d] steps (Satz 1, page 318), the theorem Garcia–Tal import as their Proposition 1; the constants are fixed by the proof and no value is printed]] (claims checked; proof not verified; publisher's PDF read).
- [[rozier_2017_lower_bound_hypothesis/_index|Rozier (2017): the Lower Bound Hypothesis n ≥ j^{-C} 2^{(1−H(q/j))j} for integers with q odd terms among their first j iterates, its proved fragments Lemma 2.4, Theorem 2.6 and Lemma 6.1, and Lemma 3.1 (LBH implies Collatz)]] (claims checked; proofs not verified).

## Foundations

The [[probability|probability guide]] connects mixing, tree methods,
large deviations, and perturbations to explicit questions about which estimates
can be transported to deterministic orbit families.

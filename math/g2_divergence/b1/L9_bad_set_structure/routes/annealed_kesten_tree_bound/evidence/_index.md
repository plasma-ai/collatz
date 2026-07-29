---
name: g2_divergence/b1/L9_bad_set_structure/routes/annealed_kesten_tree_bound/evidence
desc: |
  Machine evidence for the dead annealed route: the exact Kesten
  matrix normalization, exact rational killed-population sums at
  two decades of scale, the twin-blindness and non-summability
  obstruction checks, and the exhaustive within-window vs full
  membership census at the calibration roots.
tags: []
sources: []
created: 2026-07-26T09:23:52Z
updated: 2026-07-28T10:09:56Z
---

# g2_divergence/b1/L9_bad_set_structure/routes/annealed_kesten_tree_bound/evidence

[[g2_divergence/b1/L9_bad_set_structure/routes/annealed_kesten_tree_bound/_index|..]]

[[g2_divergence/b1/L9_bad_set_structure/routes/annealed_kesten_tree_bound/evidence/main.py|main.py]]:
Obstruction-confirming probe (green = the annealed route stays dead): exact
rational verification of the lower Kesten normalization kappa = 1, exact
truncated Green sums (800 generations) for the annealed multiplicative
surrogate, exhaustive classification of every start n <= 200000 in the actual
plus/minus predecessor trees, and killed/within-window reverse-BFS membership
comparisons. Deterministic, seconds; writes output/results.json.

***

main.py is deterministic, standard library, seconds to a minute;
exit 0 = the model computation reproduces and the obstruction
checks hold (an obstruction-confirming probe: green means the
route stays dead). Writes output/results.json.

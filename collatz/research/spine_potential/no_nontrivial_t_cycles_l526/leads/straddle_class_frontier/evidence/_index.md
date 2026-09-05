---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/evidence
desc: |
  Aggregator evidence for the straddle lead: census/ (the exhaustive
  r = 2 one-shift-cover census with the T/H window classes) and
  seam_count/ (the r+1 monomial law and the uniform-magnitude
  letter-validity census). main.py runs both; exit 0 = green. Exact
  integer arithmetic, deterministic.
tags: []
sources: []
created: 2026-07-29T19:48:53Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/evidence/census/_index|census/]]: The exhaustive r = 2 unit-defect census under the one-shift cover
at j = 5, 6, 7: all 4 binom(q,2) configurations classified by the
T/H window (in_window / all_small / all_large / straddle), every
fired certificate re-checked exactly, residuals per class printed.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/evidence/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/evidence/seam_count/_index|seam_count/]]: The r + 1 monomial law (r moved seams give exactly r + 1 collapse
monomials, verified at levels 5 and 7 for r = 1..4) and the
uniform-magnitude letter-validity census (the mu >= 2 uniform
strata are letter-invalid at the tested points; mixed strata
retain letter-valid content).

***

The straddle lead's two evidence legs under one aggregator: the window
census and the seam-count law, each a self-contained subdirectory with
its own driver. main.py runs both deterministically in exact integer
arithmetic; exit 0 is green.

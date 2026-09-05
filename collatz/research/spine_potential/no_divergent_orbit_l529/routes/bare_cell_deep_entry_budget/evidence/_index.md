---
name: research/spine_potential/no_divergent_orbit_l529/routes/bare_cell_deep_entry_budget/evidence
desc: |
  Exact-integer probe of the excursion decomposition: the literal
  arbitrary-cut identity is refuted (starter 3, cut 1), the
  boundary-corrected core (N = O - O^{t>=2}, e >= O+N-2, drop
  identity) passes with zero failures, and the +2 boundary constant
  is sharp with the +1 mutation refuted.
tags: []
sources: []
created: 2026-07-29T18:00:07Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_divergent_orbit_l529/routes/bare_cell_deep_entry_budget/evidence

[[research/spine_potential/no_divergent_orbit_l529/routes/bare_cell_deep_entry_budget/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/routes/bare_cell_deep_entry_budget/evidence/main.py|main.py]]: ...

[[research/spine_potential/no_divergent_orbit_l529/routes/bare_cell_deep_entry_budget/evidence/probe.py|probe.py]]: ...

***

`main.py` drives `probe.py` at bounded range (starters to 20,000, 128
C-steps per prefix) and exits 0 iff the corrected core holds with zero
failures while the literal every-cut identity reproduces its recorded
counterexample. The full-range run (starters to 100,000: 12,800,000
prefixes, 4,315,786 odd steps; 9,502,025 boundary-aligned cuts, zero
failures) is quoted in the parent entry.

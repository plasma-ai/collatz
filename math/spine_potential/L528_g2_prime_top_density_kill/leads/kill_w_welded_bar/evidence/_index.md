---
name: spine_potential/L528_g2_prime_top_density_kill/leads/kill_w_welded_bar/evidence
desc: |
  Independent reconstruction of the filed 302-bit realizer (303 word
  steps, nine designed anchors, reaches 1 after 2,532 shortcut steps),
  exact 1/6 checks on all occupied blocks of four orbits, complete
  block capacities through j = 16, and the firing duplicate control.
tags: []
sources: []
created: 2026-07-29T22:15:27Z
updated: 2026-07-29T22:23:12Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/kill_w_welded_bar/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/kill_w_welded_bar/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/kill_w_welded_bar/evidence/FORMULATION|FORMULATION]]: The S1 formulation frozen before execution; currency probe vs KILL-W boundary.

[[spine_potential/L528_g2_prime_top_density_kill/leads/kill_w_welded_bar/evidence/output.json|output.json]]: Per-block fundings, capacities, and control outcomes.

[[spine_potential/L528_g2_prime_top_density_kill/leads/kill_w_welded_bar/evidence/probe.py|probe.py]]: Reconstructs the geometric-tower realizer from its design,
verifies its entire word, computes β_j on every occupied block of
the four orbits (seeds 27, 703, 26623 + the realizer) via exact
sixth-power comparisons, enumerates distinct-block capacities
through j = 16, and runs the duplicate-values control (block j = 8
duplicated breaks the cap).

***

probe.py rebuilds the geometric-tower realizer from its design and
certifies the welded bar's block arithmetic by exact sixth-power
comparisons; FORMULATION freezes the probe's terms against the KILL-W
boundary. Committed outputs carry zero evidentiary weight; re-run
`python3 probe.py` and require exit 0.

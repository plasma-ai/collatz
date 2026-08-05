---
name: spine_potential/L528_g2_prime_top_density_kill/leads/refill_supply_census/evidence
desc: |
  The 10,000-hop deterministic CRT schedule, its 50,171-bit genuine
  least realizer with all hop identities and parity decisions verified,
  the linear refill totals (4, 42, 426, 4424 at h = 10, 100, 1000,
  10000), and the record-only telescoping control (factor 2,212 gap).
tags: []
sources: []
created: 2026-07-29T22:15:27Z
updated: 2026-07-29T22:23:12Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/refill_supply_census/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/refill_supply_census/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/refill_supply_census/evidence/FORMULATION|FORMULATION]]: The S2 formulation frozen before execution; finite-prefix scope stated.

[[spine_potential/L528_g2_prime_top_density_kill/leads/refill_supply_census/evidence/output.json|output.json]]: Refill totals per horizon, tameness verification, and control
outcomes.

[[spine_potential/L528_g2_prime_top_density_kill/leads/refill_supply_census/evidence/probe.py|probe.py]]: Builds the deterministic CRT hop schedule (seed 119802315326834),
computes its least realizer (50,171 bits), verifies every parity
decision and hop identity on the genuine orbit, tallies total and
record-only refill, and runs the telescoping control.

***

probe.py builds the deterministic CRT hop schedule, verifies its
50,171-bit least realizer hop by hop on the genuine orbit, and
tallies the refill totals against the record-only telescoping
control; FORMULATION freezes the finite-prefix scope. Committed
outputs carry zero evidentiary weight; re-run `python3 probe.py` and
require exit 0.

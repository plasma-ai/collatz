---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/evidence
desc: |
  Exact stdlib-only drivers for the band-deficit transfer and the
  pd-shadow dichotomy: pd_shadow_driver.py (THEOREMs A-E on block
  words, T-orbits, the bounded-run family and the sparse witness;
  five mutation controls), band_deficit_driver.py (the transfer's
  battery: 510 codes, 3,586 block-prefixes, 67,319 checks, 3/3
  controls) and sparse_subcritical_driver.py (THEOREM S on the
  362-block sub-critical witness; three controls). All
  exit-determining; finite prefix checks only, no L528 conclusion.
tags: []
sources: []
created: 2026-07-31T21:33:32Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/evidence/band_deficit_driver.py|band_deficit_driver.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/evidence/band_deficit_report.json|band_deficit_report.json]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/evidence/pd_shadow_driver.py|pd_shadow_driver.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/evidence/pd_shadow_report.json|pd_shadow_report.json]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/evidence/sparse_subcritical_driver.py|sparse_subcritical_driver.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/evidence/sparse_subcritical_report.json|sparse_subcritical_report.json]]: ...

***

Run from the worktree root, with any Python 3.13 interpreter (no third-party
dependencies):

    python <path>/pd_shadow_driver.py <out>/pd_shadow_report.json
    python <path>/band_deficit_driver.py <out>/band_deficit_report.json
    python <path>/sparse_subcritical_driver.py <out>/sparse_subcritical_report.json

Committed reports carry zero evidentiary weight; all three drivers are
deterministic and their reports are byte-reproducible across runs and
environments.

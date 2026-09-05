---
name: research/spine_potential/no_divergent_orbit_l529/leads/mersenne_shadow_d2/evidence
desc: |
  Exhaustive exact check of the Mersenne-shadow dictionary at
  modulus 2^(3r+1) and the self-liquidating exit law over all
  positive odd integers below the bound, with both neighbouring
  modulus constants refuted.
tags: []
sources: []
created: 2026-07-29T18:00:07Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/mersenne_shadow_d2/evidence

[[research/spine_potential/no_divergent_orbit_l529/leads/mersenne_shadow_d2/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/mersenne_shadow_d2/evidence/main.py|main.py]]: ...

[[research/spine_potential/no_divergent_orbit_l529/leads/mersenne_shadow_d2/evidence/probe.py|probe.py]]: ...

***

`main.py` drives `probe.py` over all positive odd `x < 2^20` and exits 0 on
zero dictionary/exit-law failures with the `c=0` and `c=2` constants
refuted. The full run (all 8,388,608 positive odd `x < 2^24`, zero
failures, max observed run 7, neighbours killed at x=3 and x=11) is quoted
in the parent entry.

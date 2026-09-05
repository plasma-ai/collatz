---
name: research/spine_potential/no_divergent_orbit_l529/leads/maxplus_bellman_form/evidence
desc: |
  Exact truncated Bellman recursion on an initial segment: every
  computed value equals the independently walked stopped-orbit
  maximum, the max-head mutation fails, and the 5n+1 calibration
  registers unbounded growth as blow-up of truncated minima.
tags: []
sources: []
created: 2026-07-29T18:00:07Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/maxplus_bellman_form/evidence

[[research/spine_potential/no_divergent_orbit_l529/leads/maxplus_bellman_form/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/maxplus_bellman_form/evidence/main.py|main.py]]: ...

[[research/spine_potential/no_divergent_orbit_l529/leads/maxplus_bellman_form/evidence/probe.py|probe.py]]: ...

***

`main.py` drives `probe.py` on the truncation `[1, 20000]` (5n+1 seed 7,
thresholds to 10^5) and exits 0 iff every truncated Bellman value equals
the stopped-orbit maximum with the mutation control firing. The full run
(100,000 equations, mutation fails at n=4, 5n+1 stopped maxima 183 to
110,435,483 across thresholds 10^2..10^8) is quoted in the parent entry.

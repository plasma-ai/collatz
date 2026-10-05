---
name: research/spine_potential/no_divergent_orbit_l529/leads/one_gate_three_cell/evidence
desc: |
  Exact check of the joint-family indexing identity at power-of-three
  conductors: windowed least representatives of the 2-power flow
  restricted to the stride-3 progression reproduce the held kernel
  identity termwise, the sign flip is the half-period exponent
  shift, and the carry duality holds on every tabulated minimum.
tags: []
sources: []
created: 2026-07-29T18:00:07Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/one_gate_three_cell/evidence

[[research/spine_potential/no_divergent_orbit_l529/leads/one_gate_three_cell/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/one_gate_three_cell/evidence/main.py|main.py]]: ...

[[research/spine_potential/no_divergent_orbit_l529/leads/one_gate_three_cell/evidence/probe.py|probe.py]]: ...

***

`main.py` drives `probe.py` at conductors `3^n`, `2 <= n <= 7`, windows to
length 32, and exits 0 on zero joint-family/sign-shift/carry-duality/
window-minimum failures with both mutations firing. The full run
(`2 <= n <= 9`: 6,560 canonical entries, 418,000 windows, zero failures,
every full-period minimum 4) is quoted in the parent entry.

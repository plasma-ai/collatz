---
name: research/spine_potential/g1_tower_kill_l527/leads/h1_appearance_floor/evidence
desc: |
  Two stdlib drivers for the floor and the cap kill: main.py measures
  E_w and H* at the appearance horizon on schedule-family members and
  the de-Bruijn-coded class, checking F'''s floor and the C1/C2
  complexity verdicts; w53_cap_kill.py executes the full W_{5/3}
  battery -- H1 mechanism, DIV* certificate, factor census, the
  linear-complexity bound, and the exact kill at denominators
  1, log K, sqrt K, 5, K. No float decides a verdict; mutation
  controls fire in both legs.
tags: []
sources: []
created: 2026-07-31T07:12:25Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/h1_appearance_floor/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/h1_appearance_floor/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/h1_appearance_floor/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/h1_appearance_floor/evidence/w53_cap_kill.py|w53_cap_kill.py]]: ...

***

Both drivers are stdlib-only and decide every verdict by an exact
integer or `Fraction` comparison; floats appear only in display
columns. `main.py` verifies the F″ floor and the C1/C2 complexity
dichotomy on schedule-family members and the de-Bruijn-coded class;
`w53_cap_kill.py` executes the H1 and DIV\* mechanisms on `W_{5/3}` by
brute force, takes the factor census on per-`K` sufficient prefixes
with a longer-cut stability check, and delivers the
denominator-by-denominator kill, with armed mutation controls in each
leg.

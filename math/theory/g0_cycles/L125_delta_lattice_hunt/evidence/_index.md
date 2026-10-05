---
name: theory/g0_cycles/L125_delta_lattice_hunt/evidence
desc: |
  Machine evidence for L125's rung arithmetic: D(k) =
  min_n |2^n - 3^k| verified against brute-force minimization for
  k = 1..16, and the three named rungs' minimizing exponents and
  exact bit-lengths (1539/1530, 24727/24712, 301994/301971)
  verified by big-integer computation.
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L125_delta_lattice_hunt/evidence

[[theory/g0_cycles/L125_delta_lattice_hunt/_index|..]]

[[theory/g0_cycles/L125_delta_lattice_hunt/evidence/main.py|main.py]]: ...

***

`main.py` (deterministic, exact big integers, exit 0 = green,
seconds) checks the band minimization against the brute minimum
for k = 1..16 (C1) and the named rungs' n* and |2^n* - 3^k|
bit-lengths (C2).

---
name: g2_divergence/c2/L132_rd_entailment_elimination/evidence
desc: |
  Machine evidence for L132: forced parity on the shunt-ray spine
  and the true tree (both signs), the free-word negative control,
  schedule-independence on level-9 R1 fragments, and the ceiling
  slot combinatorics. Exact arithmetic; ~0.05 s quick, ~0.1 s full.
tags: []
sources: []
created: 2026-07-23T21:32:13Z
updated: 2026-07-23T21:32:13Z
---

# g2_divergence/c2/L132_rd_entailment_elimination/evidence

[[g2_divergence/c2/L132_rd_entailment_elimination/_index|..]]

[[g2_divergence/c2/L132_rd_entailment_elimination/evidence/main.py|main.py]]:
Exact-integer checks: the forced run-length parity function on shunt-ray
spines and independently in the true tree (both signs, dead cone included),
the free-word negative control violating (ix)_par, schedule independence on
generic level-9 R1 fragments under three deterministic adversary schedules,
and the ceiling combinatorics (floor(B/2) + 1)^d with its exact factor-2 gain
for d <= 5, B <= 24. ~0.1 s.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.05 s, full ~0.1 s) checks, in order: the forced-parity
law on shunt-ray spine elements with the dead cone vacuous (both
signs); the true tree's matching parity function on odd v to the
bound, dead cone empty (both signs); the free-word negative control
(O everywhere admits both parities -- the availability law is
load-bearing); breadth-first level-9 R1 fragments under three
adversary lift schedules, forced parity on every node (both signs);
and the exact slot combinatorics of the ceiling for d <= 5, B <= 24.

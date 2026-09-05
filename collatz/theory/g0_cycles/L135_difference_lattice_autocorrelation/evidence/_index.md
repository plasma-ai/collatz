---
name: theory/g0_cycles/L135_difference_lattice_autocorrelation/evidence
desc: |
  Machine evidence for L135: exhaustive and fixed-pair isometry
  checks, cycle autocorrelation on the trivial and cousin cycles,
  run-start separation and bookkeeping with the -17 sharpness
  witness, segment sign-uniformity, the certified two-sided c_3
  enclosure, the algebraic-conjugacy door witnesses, and mutation
  falsifiability. Exact arithmetic; ~0.1 s.
tags: []
sources: []
created: 2026-07-23T16:36:16Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L135_difference_lattice_autocorrelation/evidence

[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|..]]

[[theory/g0_cycles/L135_difference_lattice_autocorrelation/evidence/main.py|main.py]]: ...

***

`main.py` is deterministic and exact (integers and Fractions only);
`--quick` narrows the exhaustive isometry and run-condition ranges
from 2^9 to 2^7. Both modes finish in well under a second.

---
name: g0_cycles/L135_difference_lattice_autocorrelation/evidence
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
updated: 2026-07-23T16:36:16Z
---

# g0_cycles/L135_difference_lattice_autocorrelation/evidence

[[g0_cycles/L135_difference_lattice_autocorrelation/_index|..]]

[[g0_cycles/L135_difference_lattice_autocorrelation/evidence/main.py|main.py]]: Deterministic
exact verifier (int/Fraction only, exit 0 = green, ~0.1 s): the A(i) prefix
isometry exhaustively on all odd pairs up to 2^9 and on 300 fixed-seed pairs
below 2^48, A(ii) autocorrelation on the trivial and three cousin cycles, the
run condition, Part B congruences, width floor, and bookkeeping with the -17
sharpness witness, sign-uniform segment runs, the certified 7.25 < c_3 < 7.26
enclosure, the algebraic-conjugacy door witnesses, and mutation falsifiability.

***

`main.py` is deterministic and exact (integers and Fractions only);
`--quick` narrows the exhaustive isometry and run-condition ranges
from 2^9 to 2^7. Both modes finish in well under a second.

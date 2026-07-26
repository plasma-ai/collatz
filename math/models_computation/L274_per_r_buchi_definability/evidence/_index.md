---
name: models_computation/L274_per_r_buchi_definability/evidence
desc: |
  Machine evidence for L274: encoding-vs-simulation sweep (12390
  pairs, r <= 4, E <= 20), R-a/R-b, TWIN-DISJ, register-equality
  and positivity-convention mutations, CYC-A at m <= 7, diagonal
  cells; full mode builds the R-a-licensed two-track deciders from
  scratch (minimized 5/13/46/158 and 5/13/45/156) and proves the
  8/8 prepend language equalities uncapped. ~0.2 s quick, ~30 s
  full; exact integers.
tags: []
sources: []
created: 2026-07-23T18:19:05Z
updated: 2026-07-25T00:56:51Z
---

# models_computation/L274_per_r_buchi_definability/evidence

[[models_computation/L274_per_r_buchi_definability/_index|..]]

[[models_computation/L274_per_r_buchi_definability/evidence/main.py|main.py]]:
Exact-integer verification of the Phi_r^c encoding against fresh
backward realization on all 12390 (word, sign) pairs at r <= 4, the two
load-bearing mutation controls, twin disjointness, the cycle-witness
classification, and (full mode) from-scratch two-track deciders with the
eight prepend-instance language equalities.

***

The evidence estate of L274: the encoding-vs-simulation sweep, the
companion lemmas and mutation controls in quick mode, and the
from-scratch two-track decider builds in full mode, under main.py.

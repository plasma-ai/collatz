---
name: models_computation/L109_all_degrees_annotation_kill/evidence
desc: |
  Machine evidence for L109: 103 exact Fredholm infeasibility
  certificates (3 rigs x 11 moduli x degrees to 4) with every
  engine fact asserted per witness, the closed form vs an
  independent bit-lifting bijection on all two-ones words to
  length 40, a prose-bound grid instance, verbatim-uniformity
  probes on five rigs beyond the statement's three, the fixed-q
  affine positive control, and four mutation legs. Exact
  integer/Fraction arithmetic; quick ~0.2 s, full ~0.9 s.
tags: []
sources: []
created: 2026-07-23T17:42:57Z
updated: 2026-07-23T17:42:57Z
---

# models_computation/L109_all_degrees_annotation_kill/evidence

[[models_computation/L109_all_degrees_annotation_kill/_index|..]]

[[models_computation/L109_all_degrees_annotation_kill/evidence/main.py|main.py]]: Exact
Fredholm infeasibility certificates over the co-cell two-ones grids
(the full 103-job grid, 3 rigs x 11 moduli x degrees to 4; quick a
22-job subset), each witness re-asserted from the engine facts and
verified by an integer vector with y^T A = 0, y^T s != 0; plus the
closed form vs an independent bit-lifting bijection on all two-ones
words to length 40, a prose-bound grid instance, uniformity probes
on five rigs beyond the statement's three, the fixed-q affine
positive control, and four mutation legs. Quick ~0.2 s, full ~0.9 s.

***

One entry point. main.py certifies every grid instance with a
verified integer Fredholm vector, re-derives the engine facts per
witness, probes the verbatim clause beyond the statement's rigs,
and runs the mutation legs, in quick and full modes, exact
arithmetic throughout.

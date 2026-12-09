---
name: theory/models_computation/L109_all_degrees_annotation_kill/evidence
desc: |
  Machine evidence for L109: 103 exact Fredholm infeasibility certificates (3
  rigs x 11 moduli x degrees 1-3, plus degree 4 on Terras at 4 moduli) with
  every engine fact asserted per witness; closed form vs independent
  bit-lifting bijection on all two-ones words to length 40; prose-bound grid
  instance; verbatim-uniformity probes on 5 extra rigs; fixed-q affine
  positive control; and 4 mutation legs. Exact integer/Fraction arithmetic;
  quick ~0.2 s, full ~0.9 s.
tags: []
sources: []
created: 2026-07-23T17:42:57Z
updated: 2026-12-09T05:59:14Z
---

# theory/models_computation/L109_all_degrees_annotation_kill/evidence

[[theory/models_computation/L109_all_degrees_annotation_kill/_index|..]]

[[theory/models_computation/L109_all_degrees_annotation_kill/evidence/main.py|main.py]]: ...

***

One entry point. main.py certifies every grid instance with a
verified integer Fredholm vector, re-derives the engine facts per
witness, probes the verbatim clause beyond the statement's rigs,
and runs the mutation legs, in quick and full modes, exact
arithmetic throughout.

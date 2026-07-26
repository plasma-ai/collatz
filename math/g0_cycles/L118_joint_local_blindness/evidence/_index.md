---
name: g0_cycles/L118_joint_local_blindness/evidence
desc: |
  Machine evidence for L118: exhaustive class-to-word bijection and
  joint-system == cylinder equivalence on full residue windows, the
  one-bit refinement boundary with the x = 5 witness, tower
  realization at three consecutive scales plus a ~2^40-fold scale
  with ratio convergence, m-dependent drift-spread unboundedness,
  and sign-uniformity (cousin cycles, negative-start realizer).
tags: []
sources: []
created: 2026-07-23T16:54:10Z
updated: 2026-07-23T16:54:10Z
---

# g0_cycles/L118_joint_local_blindness/evidence

[[g0_cycles/L118_joint_local_blindness/_index|..]]

[[g0_cycles/L118_joint_local_blindness/evidence/main.py|main.py]]: entry point;
exit 0 = green. Runtime < 1 s (`--quick` trims the exhaustive pattern family;
the default run is the full check -- 24 checks, all exact arithmetic).

***

`main.py` re-verifies the load-bearing content in exact arithmetic:
the class-to-word bijection and the joint-system == cylinder
equivalence exhaustively on full residue windows, the one-bit
refinement boundary (all-equality variant = one class mod 2^{n+1};
x = 5 witness), the delta-geometric tower realized at three
consecutive scales and a ~2^40-fold scale with ascending minima and
ratio convergence, drift-spread unboundedness at fixed m = 2 and
m = 3, and sign-uniformity. Runtime under a second; `--quick` trims
the exhaustive pattern family.

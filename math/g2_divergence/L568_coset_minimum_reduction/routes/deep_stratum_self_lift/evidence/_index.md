---
name: g2_divergence/L568_coset_minimum_reduction/routes/deep_stratum_self_lift/evidence
desc: |
  One exact exhaustive driver over the 2^8, 2^19, and joint
  spine-prefix state spaces, pinning fiber structure, the self-lift
  threshold, and the sharpness counts; an independent
  histogram/transition verifier re-runs from util/.
tags: []
sources: []
created: 2026-07-31T13:10:00Z
updated: 2026-07-31T13:10:00Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/deep_stratum_self_lift/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/deep_stratum_self_lift/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/deep_stratum_self_lift/evidence/main.py|main.py]]: Entry point, stdlib-only exact integers: exhausts the local
reading-map fibers at (8,5) and (19,12) (every fiber cyclically
consecutive, maximum lengths 20 and 74, worst deep-depth multiplicity
exactly 1), the full 2^19-state joint spine prefix over (5,3), (8,5),
(19,12) (maximum joint fiber exactly 7, depth-3 multiplicity exactly
1), the sharpness controls exactly below threshold (3 / 1,039 /
36,788 double fibers), the 7,153-fiber depth-2 ambiguity census at
(19,12), and the window-observable identity on every (19,12) state.

***

`main.py` runs argument-free from this folder and exits 0 only on the
exact recorded figures.  `util/verify.py` is the independent verifier:
given `main.py --output <file>`, it recomputes every serialized local
and joint field with an independent histogram/transition
implementation and fails on any mismatch.

---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/deep_stratum_self_lift/evidence
desc: |
  One exact exhaustive driver over the 2^8, 2^19, and joint
  spine-prefix state spaces, pinning fiber structure, the self-lift
  threshold, and the sharpness counts; an independent
  histogram/transition verifier re-runs from util/.
tags: []
sources: []
created: 2026-07-31T13:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/deep_stratum_self_lift/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/routes/deep_stratum_self_lift/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/deep_stratum_self_lift/evidence/main.py|main.py]]: ...

***

`main.py` runs argument-free from this folder and exits 0 only on the
exact recorded figures.  `util/verify.py` is the independent verifier:
given `main.py --output <file>`, it recomputes every serialized local
and joint field with an independent histogram/transition
implementation and fails on any mismatch.

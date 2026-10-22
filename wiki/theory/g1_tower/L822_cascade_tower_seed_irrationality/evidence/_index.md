---
name: theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence
desc: |
  Exact finite controls for the cascade word, run-end seed telescope,
  three-run offsets and rational height-margin arithmetic. These
  checks do not prove the infinite approximation or irrationality.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T17:44:40Z
---

# theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence

[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_index|..]]

[[theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/verify/_index|verify/]]: Independent whole-conclusion review and separate PASS grade of the literal cascade seed's irrationality, preserving the complete exposure ruling.

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/main.py
```

The stdlib arithmetic and shared Checker rebuild nine literal blocks,
40,302 letters and 55 one-runs. At precision 16384 bits, every run-end
telescope is compared with a direct sum over odd positions. Compressed
integer geometry is checked through 128 blocks, including the exact
last-three-run offset and the stated conservative margin on blocks
16 through 128. Constant and offset mutations are rejected.

Expected runtime is a few seconds. The default is the full finite
check; `--quick` uses the same domain. Failure exits nonzero, including
under `python -O`. No external file, cached result or floating-point
logarithm is used.

The infinite O(i^2) estimates, source theorem, rational tail-height
bound, and irrationality are proved in the
[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_proof|mathematical
argument]], not by this finite sample.

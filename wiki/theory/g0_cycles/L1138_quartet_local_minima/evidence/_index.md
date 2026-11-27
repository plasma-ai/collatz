---
name: theory/g0_cycles/L1138_quartet_local_minima/evidence
desc: >-
  Complete exact reconstruction of two rejecting quartet minima, every
  stated transport and exchange, their escape paths and eight affine controls.
tags: []
sources: []
created: 2026-10-24T21:38:00Z
updated: 2026-10-24T21:44:37Z
---

# theory/g0_cycles/L1138_quartet_local_minima/evidence

[[theory/g0_cycles/L1138_quartet_local_minima/_index|..]]

[[theory/g0_cycles/L1138_quartet_local_minima/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1138_quartet_local_minima/evidence/main.py
```

The default and `--quick` have identical full coverage, normally taking
tens of seconds and well below 2 GiB. The only data input is the
canonical word asset under L1057, read by a path relative to this file.
The five swaps, quartet witnesses and exact comparison intervals are
literal inputs in `main.py`. Python's integers and rational fractions
decide every comparison. The shared `Checker` propagates failures,
including under `python -O`. No files are written.

The program reconstructs all rotated numerators directly and checks the
literal recurrence. It enumerates 1,220 one-phase changes and all
5,764,800 nonidentity normalized displacement vectors in $[-24,24]^4$.
For the two-phase trap it completes every retained pair with all
46,971 phase pairs, producing 281,826 raw completions and 279,380
distinct nonidentity neighbors. It checks the exact extrema, displayed
paths, the restricted 36-bridge minimum, and the lack of a direct
certificate from the least first neighbor.

The controls cover eight actual integer cycles with both forcing signs
and both multipliers, using 5000 normalized quartets. The precise
[[theory/g0_cycles/L1138_quartet_local_minima/_proof|coverage argument]]
explains why these enumerations settle the stated finite domains.

The entry point does not replay the all-weight P/U absence theorem,
prove its imported logarithm estimates, compute an optimal path barrier,
or decide an arbitrary-word certificate supplier. Those limitations are
part of the claim's standing and its conditional consequences.

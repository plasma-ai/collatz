---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/arithmetic_profile
desc: "Exact first descents and rational logarithm bounds for the multiplier-gap profile and its remaining carry condition."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T01:18:53Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/arithmetic_profile

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/arithmetic_profile/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python -O` from the repository root.
All starts and constants are embedded. The check uses integer trajectories,
rational intervals from the positive logarithm series, and the repository
checker. It reads and writes no files and needs no external package.
Expected runtime is a few seconds.

The checks replay first descents of 47 and 2^K-5 for
K=6,8,16,32,64,128,256,512, certify the conditional-profile hypotheses
or the cubic base payment, and exhibit the unproved carry comparison's
failure at 47. Elementary constants for the infinite canonical-chain
argument are checked separately; finite output does not replace that
argument. The unit and run-end lifts of a nondecreasing landing formula
are tested on exact first descents and even-carry families. The enormous
cubic counterexample has its own evidence with its claim.

---
name: research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence
desc: Portable exact finite carry graphs, opposed arithmetic progressions, entry degeneracies and fixed-separation CRT checks.
tags: []
sources: []
created: 2026-10-27T18:33:15Z
updated: 2026-10-27T18:34:48Z
---

# research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence

[[research/spine_potential/g1_tower_kill_l527/separated_potentials/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence/main.py|main.py]]: ...

***

Run from the repository root:

`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence/main.py`

The full run takes roughly tens of seconds on an ordinary workstation and
uses one process. `--quick` retains the smallest graph and all algebraic
family and degeneracy tests. `--outdir` selects disposable JSON output;
the default is the ignored `output/` directory.

The driver rebuilds the exact inputs; no cached PASS output is consumed.
It certifies finite graph upper potentials, legal banks and tolls, fixed
valuation profiles, uniform closing-edge inequalities, the primitive
single-entry four-tuples, and the exhaustive six-tuple classification in
two fixed exponent boxes. Intermediate banks are optimized exactly inside
each box because the toll product is concave in that bank. The true
unrestricted entry suprema and infinite progression statements are handled
by the written proofs, not these finite searches. Assertions remain live
under `python -O` through the shared Checker.

No asymptotic cycle bound, actual H1 orbit, or independent tier follows.

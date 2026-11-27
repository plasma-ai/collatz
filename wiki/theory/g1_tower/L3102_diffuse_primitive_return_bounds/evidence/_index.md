---
name: theory/g1_tower/L3102_diffuse_primitive_return_bounds/evidence
desc: |
  Finite equal-clock scans and exact primitive formulas on linear and
  aperiodic depth ramps, including full prefix cost and periodic-bank rotations.
tags: []
sources: []
created: 2026-10-26T06:14:50Z
updated: 2026-10-26T06:14:50Z
---

# theory/g1_tower/L3102_diffuse_primitive_return_bounds/evidence

[[theory/g1_tower/L3102_diffuse_primitive_return_bounds/_index|..]]

[[theory/g1_tower/L3102_diffuse_primitive_return_bounds/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3102_diffuse_primitive_return_bounds/evidence/main.py
```

The entry point uses integers, exact fractions, the shared `Checker`, and
the word helpers retained with L3100. Checks remain active under
`python -O`. It normally takes a few seconds and writes no output files.

The equal-clock search on the linear ramp tests starts below 100, macro
lengths one through 80, and half lengths two through six. Its 846 eligible
windows have 90 constant-pair hits, all at half length two. The primitive
tests check 1479 linear-ramp cuts and 1640 further cuts with constant
increment two or increments one plus binary digit-sum parity. They compare
the general period formula against the stated content and primitive slope.

The bank comparison checks 5361 cyclic cuts over three controls and 48
stages of the prescribed balanced deep/shallow grammar. It checks full
original-x-seed forms, first mismatches, and raw heights. The final 5680
checks compare the all-ones and deep-period primitive forms on 64 anchors
of each of the linear and aperiodic ramps, including every initial-run cut.
First-mismatch checks use finite integer realizers through the differing
bit. No realization of an infinite word is assumed.

The code computes exact contents and integer precision. Logarithms in its
printed profiles are illustrative; the [written proof](../_proof.md)
establishes the infinite bounds. This evidence does not examine arbitrary
periods or claim a global optimum over signed relations.

---
name: theory/g1_tower/L1459_primitive_grouped_budget/evidence
desc: |
  Exact author evidence for L1458-L1461: weighted slopes, primitive budgets,
  actual interleaved chains, congruence lattices and fixed-integer CRT controls.
tags: []
sources: []
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1459_primitive_grouped_budget/evidence

[[theory/g1_tower/L1459_primitive_grouped_budget/_index|..]]

[[theory/g1_tower/L1459_primitive_grouped_budget/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L1459_primitive_grouped_budget/evidence/main.py
```

The same command with `python -O` retains every check. `--outdir` writes
optional recomputed diagnostics; normal invocation writes no files. Inputs
are explicit in the retained Python sources, with no private paths, external
solver, source download or success cache. The shared `Checker` records every
exact test and exits nonzero on failure. All decisions use integers or
Fractions. Floating logarithms only describe diagnostic slope sizes.

The code supplies author evidence, not independent verification. The infinite
claims rest on the linked proofs:

- [[theory/g1_tower/L1458_dominant_carry_slopes/_proof|L1458's dominance
  estimate]] is tested on a linear ramp, a staircase increasing every three
  steps, and an irregular bounded-increment tape. Supports start at 0,4,12,24;
  bounded coefficients use exhaustive enumeration when their bound is at
  most 1 and otherwise 300 draws from fixed seed 1907. Necessary-root
  boundary examples use exact rational banks.
- [[theory/g1_tower/L1459_primitive_grouped_budget/_proof|L1459's raw covering
  inequality]] is checked on all set partitions of 348 actual finite chains
  of one through five resets, totaling 10776 partitions. Depths 1 through 4
  are exhaustive for one and two resets; longer tapes use twelve samples
  with depths 1 through 9 from seed 2401, each with three integer lifts.
  A separate seed-1459 sample checks primitive normalization on every
  partition of eight chains of each length one through five. The merge
  reversal family is constructed at depths 1,4,8,16,32. The fixed bank-1
  witness is retained explicitly rather than rediscovered by a search.
- [[theory/g1_tower/L1460_interleaved_grouping_counterexamples/_proof|L1460's
  CRT family]] is constructed at depths 1,2,4,8,16. Both budget and height
  are compared exactly against all three restart splits.
- [[theory/g1_tower/L1461_odd_carry_root_lattice/_proof|L1461's evaluation
  ideal and norm bounds]] are checked on 1428 two-group partitions of sixty
  actual chains, and 1500 general lattices with modulus below 5000 and bank
  at most 100, using seed 2403. The fixed bank-1 chain and its next reset
  verify the moduli 1957 and 7, their CRT intersection and the shortest
  nonzero-value vector. The first minimum comparison is independently
  enumerated below the displayed finite norm. Pair-factor elimination is
  checked for depths 1 through 80 and differences 1 through 10; one fixed
  bank realizes six depth-4 resets retaining factor 113 at even endpoints.

Every finite chain used as an integer counterexample is also checked by direct
shortcut iteration, including every intermediate division and odd bank. The
3x+1, 3x-1 and 5x+1 cyclic controls are preserved, with the last chart's
congruence filter. No finite chain is labeled an infinite H1 orbit.

The ancillary even/odd series identity for the period-two depth increments
is checked modulo `2^400` at initial depths 3,4,7. Its exact decomposition
and the limited source-window conclusion are explained in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping|research
argument]]. These computations establish no irrationality theorem.

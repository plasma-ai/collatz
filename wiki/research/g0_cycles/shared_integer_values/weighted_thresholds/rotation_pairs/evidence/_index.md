---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence
desc: Complete finite remainder and exact witnesses for rotation-pair exclusions and their restricted repair.
tags: []
sources: []
created: '2026-10-29T22:30:00Z'
updated: 2026-12-22T21:09:56Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/evidence/main.py
```

The default full check uses exact integers and fractions. It checks the
one-site remainder K=2,...,127 and tail comparisons, all two-site cells
K=3,...,2047 and their seven residual cells, and all 5317719 positive
compositions in those cells. The proof supplies the infinite logarithm
tail; the program does not verify Rhin's theorem.

The exact input `assets/witness.json` contains the three-site counterword
and the seven native control tuples. All rotations, all seven minimum
pairs, the longer-pair repair, and the smaller-entry counterexample are
recomputed. Four near-double words calibrate unbounded descent counts.

The diagnostic `util/samples.py` deterministically generates 1500
three-descent and 113 three-copy words. Its success proves only those
finite instances. [[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|L10345]]
uses a separate exhaustive reduction. The domain comparison reads
the existing L1057 word and L2183 packing assets by repository path.
No private path, hash, saved success result or external data is needed.

Expect seconds to tens of seconds. `output/results.json` is disposable
and ignored. Each failed mathematical obligation returns a nonzero exit
even under optimized Python. The common Checker aggregates the legs;
none confers independent verification.

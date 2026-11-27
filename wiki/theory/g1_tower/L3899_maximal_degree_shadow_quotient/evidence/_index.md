---
name: theory/g1_tower/L3899_maximal_degree_shadow_quotient/evidence
desc: Exact endpoint-image, dual-metric, complete-shadow and sign/multiplier checks for the maximal-degree quotient.
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:39:50Z
---

# theory/g1_tower/L3899_maximal_degree_shadow_quotient/evidence

[[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_index|..]]

[[theory/g1_tower/L3899_maximal_degree_shadow_quotient/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3899_maximal_degree_shadow_quotient/evidence/main.py
```

The driver uses exact integer and rational arithmetic and the retained
two-dimensional reduction helpers. Its obligations remain active under
`python -O`. Expected runtime is a few seconds. Output descriptions go
to ignored `output/comparisons.jsonl`; saved output is not verification.

The default run compares 2,040 weighted L1 shadow minima with exhaustive
denominator enumeration at precisions 1 through 8, including S>M. It
checks 265 endpoint images and metrics against the complete coefficient
map at small orders across both signs and multipliers 3 and 5, and 398
nonproportional shadow pairs against the determinant height inequality.
The larger tests cover 13 formal-source cuts and 16 actual/control cuts,
including critical orders 28, 60, 119, 150 and 181. All 29 finite endpoint
rate tests pass with their stated precision payment. This is finite
coverage, not a cofinal estimate or an H1 test for the actual seeds.

A further 384 tests check the pigeonhole bound, rational-shadow
stabilization and consecutive-precision implication used in the cofinal
rate proof. These use the integers/rationals 28 and 1/3 and factorial-gap
binary prefixes with the auxiliary weight S=N+1. They test the lattice
lemma, not realizability of those auxiliary weights as orbit sources.
The actual-bank fixtures also check the theorem's sufficient condition
for the shortest direction to be the bank root.

The all-order comparison rests on the mathematical proof. No test here
asserts that a formal word is realized by one positive integer, or that
the source-shadow height has any asymptotic lower rate.

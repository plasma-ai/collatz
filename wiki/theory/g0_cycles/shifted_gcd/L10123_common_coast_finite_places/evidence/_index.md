---
name: theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/evidence
title: "Evidence"
desc: "Exact seven-adic lifts and a compressed closed word passing four finite places and the real valuation floors."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:49:34Z
---

# Evidence

[[theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/evidence/main.py`
from the repository root. Both modes run every check, in a few seconds.
Only standard-library exact integer and Fraction arithmetic and the repository
Checker are needed. No files are written.

The retained `assets/controls.json` supplies the compressed counts, four
selected primes and exact expected valuation rows, plus the first ten
seven-adic lifts. The checker reconstructs every lift, materializes the
full closing integers only for the first four, and verifies the uniform
real-bound constants. For the compressed word it independently checks the
residue conditions, rational logarithm bounds and complete modular affine
compositions, without expanding its exponentially large integers.

The written proof supplies the unbounded constructions. Nonordinary closure
of the finite-place family uses L10122 with its stated qualification; the
entry point does not numerically test the published logarithm theorem.
This is author evidence, not an independent review.

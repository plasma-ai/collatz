---
name: theory/g0_cycles/L1095_one_two_block_calibration
title: "Block-height calibration excludes m=1 and m=2"
desc: "Reconstruction of the known one- and two-block exclusions from positive integer block equations, Rhin, and an exact finite remainder."
tags: []
sources: []
id: L1095
statement: "For the shortcut 3x+1 map, every positive integer periodic word with at most two cyclic nonempty odd runs is a repetition of the orbit 1,2. Here m counts alternating nonempty odd and even runs in the actual shortcut word; it is not the number of level-order deviation arcs."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T10:57:39Z
---

# Block-height calibration excludes m=1 and m=2

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1095_one_two_block_calibration/_proof|_proof]]: Proof of the stated claim, with its exact scope and inputs.

[[theory/g0_cycles/L1095_one_two_block_calibration/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks; finite coverage is stated explicitly.

***

## Statement

For the shortcut 3x+1 map, every positive integer periodic word with at most two cyclic nonempty odd runs is a repetition of the orbit 1,2. Here m counts alternating nonempty odd and even runs in the actual shortcut word; it is not the number of level-order deviation arcs.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant
is asserted. The argument is in [_proof.md](_proof.md).

The quantitative input is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition, p. 160, giving the all-height exponent 13.3]]. Its recorded
read status is **claims checked; proof not verified**. The source proof and
computation are not reverified here; this qualification is inherited by the
conclusions using it. Specifically, for A>=K and A>=2,

    |A ln 2-K ln 3| >= A^(-13.3).

For positive conductor, writing M=2^A and Lambda=A ln2-K ln3 gives
`Delta/M=1-exp(-Lambda)>=1/(2A^13.3)`. The same bound with
`M=max(2^A,3^K)` holds for either sign. This follows from
`1-exp(-x)>=x/2` for 0<=x<=1 and monotonicity for x>=1.

This reconstructs known base cases with positive integrality explicit; it does not extend the known m-bound.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1095_one_two_block_calibration/evidence/main.py
```

The checker re-executes the blocks checks described in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
These are author checks, not independent verification. Their finite coverage
does not replace any unbounded deduction in the proof.

## Roadmap

The stated claim has no remaining mathematical obligation. The
[[research/g0_cycles/integer_cycle_divisibility/_index|whole-cycle sketch]] still lacks an integer-preserving
reduction for unrestricted words; this claim does not supply that reduction.

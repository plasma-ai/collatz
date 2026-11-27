---
name: theory/g0_cycles/L1102_adaptive_dyadic_residual_ceiling
title: "A valuation ceiling for every dyadic residual pivot"
desc: "Exact two-adic classification of all power-of-two fixed-point residuals at a positive odd integer, and limits of the modular-inverse repair."
tags: []
sources: []
id: "L1102"
statement: "For every positive odd integer n>1, let b=v_2(3n+1), Q_a=(2^a-3)n-1 and e=v_2(Q_b). Then every Q_a is nonzero, e>=b+1, and v_2(Q_a)=min(a,b) for a!=b. Thus max_(a>=1) v_2(Q_a)=e is finite. If the actual odd orbit begins with a maximal constant-valuation block b^L followed by b_prime!=b, then e=bL+min(b,b_prime). In particular no dyadic pivot has Q_a/2^M integral when M>e."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# A valuation ceiling for every dyadic residual pivot

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1102_adaptive_dyadic_residual_ceiling/_proof|_proof]]: Complete author argument with its hypotheses, controls, and remaining scope limits.

[[theory/g0_cycles/L1102_adaptive_dyadic_residual_ceiling/evidence/_index|evidence/]]: Entry point for the relevant shared exact checks, with finite scope explicit.

***

## Statement

For every positive odd integer n>1, let b=v_2(3n+1), Q_a=(2^a-3)n-1 and e=v_2(Q_b). Then every Q_a is nonzero, e>=b+1, and v_2(Q_a)=min(a,b) for a!=b. Thus max_(a>=1) v_2(Q_a)=e is finite. If the actual odd orbit begins with a maximal constant-valuation block b^L followed by b_prime!=b, then e=bL+min(b,b_prime). In particular no dyadic pivot has Q_a/2^M integral when M>e.

## Standing and scope

Author-recorded proof, tier 0. No independent verification or Lean warrant is asserted.
The argument is in [_proof.md](_proof.md).

This is an obstruction to homogeneous division of fixed-point residuals.
It is not an exclusion of cycles. The supporting argument also identifies why
a modular-inverse repair and a global affine coordinate change do not supply
a terminating unit-offset cycle descent.

## Evidence

From the repository root, run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1102_adaptive_dyadic_residual_ceiling/evidence/main.py
```

The entry point re-executes the residuals checks in
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the shared exact-evidence contract]].
Finite checks have the stated scope and do not replace the unbounded deductions.

## Roadmap

The stated claim has no remaining mathematical obligation.
[[research/g0_cycles/integer_cycle_divisibility/_index|The whole-cycle sketch]]
still lacks a uniform operation preserving positive integer closure.

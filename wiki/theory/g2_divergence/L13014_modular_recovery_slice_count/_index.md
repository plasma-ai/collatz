---
name: theory/g2_divergence/L13014_modular_recovery_slice_count
title: "A modular count for one recovery slice"
desc: "The coupled recovery conditions give a sharp single-slice count, without a deterministic scarcity theorem for jointly selected slices."
tags: []
sources: []
id: L13014
statement: |
  Let X,z>0 with X>=4z, d a positive integer and P,Q coprime positive
  integers. Suppose at least one positive integer solution of uP-vQ=d
  satisfies dX/(2z)<=uP<=2dX/z and zuv<=X^(15/16). Then
  PQ>=d^2 X^(17/16)/(8z), and the total number of positive integer solutions
  in the displayed value window is at most1+3dX/(2zPQ), hence at most
  1+12X^(-1/16)/d. In particular there is at most one when X>12^16.
  No count for a union of varying(d,P,Q,z) slices is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T13:50:00Z
updated: 2026-10-30T14:12:40Z
---

# A modular count for one recovery slice

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13014_modular_recovery_slice_count/_proof|_proof]]: Author-recorded proof of L13014, with finite coverage and remaining implications explicit.

[[theory/g2_divergence/L13014_modular_recovery_slice_count/evidence/_index|evidence/]]: Exact reproducible checks for the computational clauses of L13014.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) gives the argument and its scope. No independent verification, formal proof or solution of L528 is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13014_modular_recovery_slice_count/evidence/main.py
```

Default and `--quick` have identical finite coverage:3040 explicit parameter slices and the exact thin-window positive example, with integers and fractions, in a few seconds. The quantified theorem is proved in prose. No statistical uniformity, source acquisition or whole-orbit conclusion is checked.

## Roadmap

The stated result is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/_index|The source-exchange sketch retains the separate whole-H2 acquisition gap]].

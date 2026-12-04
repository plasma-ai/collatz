---
name: theory/g0_cycles/L11497_unit_prefix_boundary_avoidance
title: "Arbitrarily long unit prefixes without terminal anchors"
desc: "For every nonnegative integer H and every bound B, there is an actual positive integer unit shortcut Collatz prefix x_0,...,x_H, with every x_j>B and all H steps even, such that core6(x_j+a) is outside S for every a in P and every 0<=j<=H, with P,S as in L11491."
tags: []
sources: []
id: L11497
statement: "For every nonnegative integer H and every bound B, there is an actual positive integer unit shortcut Collatz prefix x_0,...,x_H, with every x_j>B and all H steps even, such that core6(x_j+a) is outside S for every a in P and every 0<=j<=H, with P,S as in L11491."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# Arbitrarily long unit prefixes without terminal anchors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11497_unit_prefix_boundary_avoidance/_proof|_proof]]: Author-recorded argument, precise premises, and exact computational reduction.

***

This refutes forcing a terminal boundary from a bounded ordinary prefix,
even with an arbitrarily large lower height bound. It says nothing about
complete positive unit cycles.

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is
claimed. The proof records its external premises and finite reductions.
Run the shared exact evidence from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/native_boundary_occupation/evidence/main.py
```

The [evidence contract](../../../research/g0_cycles/native_boundary_occupation/evidence/_index.md)
states coverage and limitations. Passing it does not verify the analytic proof
or its published premises.

## Roadmap

The stated proposition has a complete author-recorded argument in
[_proof.md](_proof.md). The
[[research/g0_cycles/native_boundary_occupation/_index|research sketch explains its role and the remaining output supplier]].

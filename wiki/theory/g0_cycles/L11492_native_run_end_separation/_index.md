---
name: theory/g0_cycles/L11492_native_run_end_separation
title: "Separation of nearby native run-end levels"
desc: "Let x_0,...,x_t be an actual positive unit shortcut Collatz segment, t>=1, with k odd steps. Suppose x_0+a=s*3^g and x_t+b=u*3^h for a,b in P, s,u in S as in L11491, and g,h>=0. If |2k-t-2(h-g)|<=6, then some x_j is at most 304641."
tags: []
sources: []
id: L11492
statement: "Let x_0,...,x_t be an actual positive unit shortcut Collatz segment, t>=1, with k odd steps. Suppose x_0+a=s*3^g and x_t+b=u*3^h for a,b in P, s,u in S as in L11491, and g,h>=0. If |2k-t-2(h-g)|<=6, then some x_j is at most 304641."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# Separation of nearby native run-end levels

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11492_native_run_end_separation/_proof|_proof]]: Author-recorded argument, precise premises, and exact computational reduction.

***

The endpoint sums are odd, so they are run ends. The conclusion concerns
all rows in the actual intervening window. This supplies the arithmetic
obstruction to changing runs in a terminal-output schedule. No cycle
closure or anchor-uniqueness theorem is needed for this statement.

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

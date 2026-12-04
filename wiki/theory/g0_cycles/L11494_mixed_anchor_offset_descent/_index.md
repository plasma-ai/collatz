---
name: theory/g0_cycles/L11494_mixed_anchor_offset_descent
title: "A productive mixed-anchor offset chart return"
desc: "For the shortcut map with odd branch (3x+71)/2, the cycle through 3985 admits a closed two-chart schedule with anchors in P of L11491 and content 5 to the cycle through 29, with one source winding and three output windings, all output rows at most 262<52174. The same clock jump 1/72 at any positive ordinary unit point using this palette requires input at most 2641."
tags: []
sources: []
id: L11494
statement: "For the shortcut map with odd branch (3x+71)/2, the cycle through 3985 admits a closed two-chart schedule with anchors in P of L11491 and content 5 to the cycle through 29, with one source winding and three output windings, all output rows at most 262<52174. The same clock jump 1/72 at any positive ordinary unit point using this palette requires input at most 2641."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# A productive mixed-anchor offset chart return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11494_mixed_anchor_offset_descent/_proof|_proof]]: Author-recorded argument, precise premises, and exact computational reduction.

***

This is a genuine productive construction in the original content class
at offset 71. Its stated unit bound prevents transferring that fixed jump
to a hypothetical nonterminal unit source above the proved basin.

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

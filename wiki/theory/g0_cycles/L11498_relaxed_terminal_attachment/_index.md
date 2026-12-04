---
name: theory/g0_cycles/L11498_relaxed_terminal_attachment
title: "Terminal attachment in two relaxed chart classes"
desc: "Terminal attachment in two relaxed chart classes."
tags: []
sources: []
id: L11498
statement: "Conditional on any nonterminal positive integer unit shortcut Collatz cycle X, there is a strictly smaller closed terminal-output schedule with positive source and output clocks if all positive rational contents are allowed in the fixed palette P of L11491. There is also such a schedule using two boundary maps that are positive smooth-denominator convex means of two consecutive actual source phases and the negative phase -1. Neither conclusion asserts the original numerator-content restriction."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# Terminal attachment in two relaxed chart classes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11498_relaxed_terminal_attachment/_proof|_proof]]: Author-recorded argument, precise premises, and exact computational reduction.

***

These explicit conditional constructions locate the failure of two relaxed
suppliers: terminal recovery in either enlarged class would already prove
positive-cycle exclusion. They do not refute original-unit supply in the
original class.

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

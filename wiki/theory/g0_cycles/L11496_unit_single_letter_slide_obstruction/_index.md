---
name: theory/g0_cycles/L11496_unit_single_letter_slide_obstruction
title: "Single-letter slides cannot preserve a nonterminal unit cycle"
desc: "Let U be the native cyclic parity word of a nonterminal positive integer unit shortcut Collatz cycle. Moving one odd letter through any nonempty consecutive block of even letters, or one even letter through any nonempty consecutive block of odd letters, in either direction and at any cyclic cut, yields a same-type word whose formal fixed point is not an integer."
tags: []
sources: []
id: L11496
statement: "Let U be the native cyclic parity word of a nonterminal positive integer unit shortcut Collatz cycle. Moving one odd letter through any nonempty consecutive block of even letters, or one even letter through any nonempty consecutive block of odd letters, in either direction and at any cyclic cut, yields a same-type word whose formal fixed point is not an integer."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:33:15Z
---

# Single-letter slides cannot preserve a nonterminal unit cycle

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11496_unit_single_letter_slide_obstruction/_proof|_proof]]: Author-recorded argument, precise premises, and exact computational reduction.

***

This excludes two specific local word replacements at every length. It
uses Rhin's published effective logarithm bound and exact finite reductions.
It does not cover packets of moves whose carry changes cancel modulo the
source determinant.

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

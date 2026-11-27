---
name: theory/spine_potential/paid_excursion/L11384_primitive_endpoint_odd_budget
title: "L11384: Endpoint odd-count budget per run"
desc: "An open uniform bound for primitive odd count by run count times logarithmic endpoint height."
tags: []
sources: []
id: L11384
statement: |
  For positive shortcut three there exists a constant C>0 such that
  every admitted primitive word V:y->z has
  K(V)<=C R(V) log2(z+1), where K is the odd count and R counts
  maximal odd runs, including a partial terminal run. Primitive
  has the exact coefficient meaning in L11383. The constant is
  independent of the positive original and of the word.
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# L11384: Endpoint odd-count budget per run

[[theory/spine_potential/paid_excursion/_index|..]]

***

This statement is open. Finite tests establish neither its uniform constants nor an asymptotic conclusion.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/_index|exact evidence]] tests the
native identities, required finite originals, boundary cases and controls.
From the repository root run

    uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py

Finite tests do not verify an ineffective estimate or an infinite quantifier.

## Roadmap

The uniform arithmetic estimate remains the open obligation. The
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/_index|native-interface sketch]] identifies
what this result supplies and the remaining original-source bound.

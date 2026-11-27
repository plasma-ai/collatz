---
name: theory/spine_potential/paid_excursion/L11383_primitive_logarithmic_run_bound
title: "L11383: Logarithmic primitive run bound"
desc: "The open uniform endpoint price for odd-run interfaces in an actual positive primitive word."
tags: []
sources: []
id: L11383
statement: |
  For the positive shortcut-three map, there exist constants a,b>=0
  such that every nonempty admitted primitive word V from a positive
  integer y to z satisfies R(V)<=a log(z+1)+b. Here primitive means
  the final coefficient 3^K/2^L exceeds one and is smaller than every
  proper nonempty prefix coefficient; R counts all maximal odd runs,
  including a partial terminal run. The constants are independent
  of y, z, and the word, and no finite-stopping assumption is made.
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# L11383: Logarithmic primitive run bound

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

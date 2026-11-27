---
name: theory/g0_cycles/L8686_grouped_padding_fold
desc: "L8686: One localized chart folds arbitrary cyclic concatenations of the actual grouped returns 3, 32, 304 and 314."
id: L8686
statement: >-
  For the actual R_B padded maps P_a, put H(X)=(4031X+911)/1536. The four grouped returns 3, 32, 304 and 314 have the literal conjugates displayed in the proof, preserving each group's odd length and exponent sum. Any cyclic concatenation with an odd total number of R_B returns and an actual positive unit integer source of least odd period 2k and minimum at least five gives a nontrivial positive ordinary integer unit target of period at most k.
status: proved
tier: 0
depends_on: ["L8678"]
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:40:29Z
---

# theory/g0_cycles/L8686_grouped_padding_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8686_grouped_padding_fold/_proof|_proof]]: One localized chart folds arbitrary cyclic concatenations of the actual grouped returns 3, 32, 304 and 314.

***

The [proof](_proof.md) gives the full statement's argument.
**Dependency role.** [[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies the closed localized integrality and strict-period consumer]].

**Standing.** Author-recorded, tier 0. No independent review or proof of L526 is asserted.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/_index|exact affine, classification and norm-factor evidence]].
It reconstructs its witnesses from retained inputs and uses explicit failure checks, including under Python optimization.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/shared_integer_values/closed_padding_folds/_index|whole-source and compatible-decoder suppliers]] remain separate open obligations.

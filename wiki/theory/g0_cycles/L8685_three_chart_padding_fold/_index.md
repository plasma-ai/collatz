---
name: theory/g0_cycles/L8685_three_chart_padding_fold
desc: "L8685: Three compatible charts fold every cyclic padding word over zero through four avoiding 04 and 14."
id: L8685
statement: >-
  Let a closed actual R_B half traversal of a positive unit integer cycle have an odd number of returns, source least odd period 2k, all values at least five, and padding word over {0,1,2,3,4} avoiding the cyclic adjacent pairs 04 and 14. The three charts and transition words in the proof give one closed literal nontrivial positive ordinary integer unit cycle of period at most k. There is no condition at the prime 43.
status: proved
tier: 0
depends_on: ["L8678"]
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:40:29Z
---

# theory/g0_cycles/L8685_three_chart_padding_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8685_three_chart_padding_fold/_proof|_proof]]: Three compatible charts fold every cyclic padding word over zero through four avoiding 04 and 14.

***

The [proof](_proof.md) gives the full statement's argument.
**Dependency role.** [[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies the closed localized integrality and strict-period consumer]].

**Standing.** Author-recorded, tier 0. No independent review or proof of L526 is asserted.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/closed_padding_folds/evidence/_index|exact affine, classification and norm-factor evidence]].
It reconstructs its witnesses from retained inputs and uses explicit failure checks, including under Python optimization.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/shared_integer_values/closed_padding_folds/_index|whole-source and compatible-decoder suppliers]] remain separate open obligations.

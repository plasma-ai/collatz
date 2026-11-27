---
name: theory/g0_cycles/L8696_ordered_return_exclusion
desc: "L8696: Every positive anchor of A^p B^j H is nonintegral, for all nonnegative repetition counts."
id: L8696
statement: >-
  Use the canonical return maps P_a and temporal order of Conventions. Set A=(3 repeated 17 times,0), B=(3 repeated 18 times,0), and H=(3 repeated 51 times,6,0,0,0,0,1,7,1,5,0). For every pair of integers p,j>=0, the unique fixed anchor of the word A^p B^j H, when positive, is not an integer. Thus no ordinary positive unit source has this canonical closed return word. The proof consumes Rhin's published 1987 Proposition, display (7), with exponent 133/10 and height at least two.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8696_ordered_return_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8696_ordered_return_exclusion/_proof|_proof]]: Repeated-block cancellation and logarithmic separation exclude the full ordered two-block family.

***

**Conventions.** Padding words, maps, and actual matching are defined on the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|arithmetic closure page]]. A superscript on a word denotes concatenation, not multiplication of its padding entries.

The [proof](_proof.md) establishes a strict source-specific divisibility contradiction. It consumes the [[../library/rhin_1987_pade_effective_measures/proposition|published logarithmic lower bound]]; that source's proof is not reproduced here. No classification of other return words is asserted.


**Standing.** Author-recorded, tier 0; no independent review is claimed.

## How to verify

Read the mathematical argument and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|exact arithmetic replay]]. Finite checks do not prove an open universal supplier.

## Roadmap

The stated result is complete at author standing. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/_index|general actual-source supplier]] and L526 remain open.

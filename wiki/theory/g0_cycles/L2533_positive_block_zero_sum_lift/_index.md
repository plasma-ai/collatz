---
name: theory/g0_cycles/L2533_positive_block_zero_sum_lift
desc: "More than five positive equal-shape blocks do not make a proper zero sum close as an ordinary affine cycle."
tags: []
sources: []
id: L2533
statement: |
  For every positive odd offset b and every primitive positive ordinary
  3x+b cycle whose exponent word is a concatenation of n>5 blocks,
  each with three positive exponents of sum five, there is a nonempty
  proper submultiset of its block occurrences, in some order, whose
  concatenation is itself an ordinary 3x+b cycle.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:34:45Z
---

# theory/g0_cycles/L2533_positive_block_zero_sum_lift

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2533_positive_block_zero_sum_lift/_refutation|_refutation]]: A primitive ordinary offset cycle has seven positive blocks and proper zero sums, but no ordinary proper selection.

***

Each block has multiplier $27/32\equiv1\pmod5$, so its action modulo
five is a translation. There are more than five blocks and genuine
proper zero sums, but those zero sums do not imply ordinary closure.
The missing factor is the full target determinant.

**Standing.** Refuted at author standing, tier 0. The counterexample has
offset $b=4779877033$, not unit offset. It refutes the stated affine
lifting rule and does not refute any positive ordinary $3x+1$ source
selector. No independent verification or Lean warrant is claimed.

**Verification.** Read [_refutation.md](_refutation.md). The
[[research/g0_cycles/higher_support_literal_descent/evidence/_index|retained evidence]]
checks all 117 proper ordered selections and every literal edge.

## Roadmap

The stated implication is refuted. A unit-forcing argument would need
additional arithmetic that supplies full target divisibility; the
[[research/g0_cycles/higher_support_literal_descent/_index|source-conditioned sketch]]
keeps that requirement explicit.

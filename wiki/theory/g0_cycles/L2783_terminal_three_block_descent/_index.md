---
name: theory/g0_cycles/L2783_terminal_three_block_descent
desc: "Two denominator-six dictionaries strictly decrease primitive block count on zero-free terminal-three returns."
tags: []
sources: []
id: L2783
statement: |
  Let U_r=(1,2)^r(1,1,3), r>=1. If one primitive traversal of a positive
  ordinary odd Collatz cycle is a cyclic concatenation of U_r, each of
  H_a(x)=(5x-13)/6 and H_b(x)=(170x+191)/243, with its explicit target
  dictionary in the proof, produces a nontrivial positive literal integer
  cycle of the same presented counts. Its minimum is strictly smaller,
  its primitive odd period is no greater, and its primitive block count
  (the number of exponents greater than one per primitive traversal) is
  strictly smaller than the source's. No maximum decrease is asserted.
status: proved
tier: 0
depends_on: [L2781]
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2783_terminal_three_block_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2783_terminal_three_block_descent/_proof|_proof]]: Exact unbounded return formulas and a strict block decrease forced by positive closure.

***

This is a supplier for a least primitive-block source, or for a separately
chosen rank (primitive odd period, minimum). Its rank cannot be silently
combined with a maximum-only descent. The restriction r>=1 is essential
to the displayed dictionaries.

**Dependency role.**
[[theory/g0_cycles/L2781_denominator_six_literal_transport/_index|L2781 supplies whole-orbit integer closure]]
from the coefficient denominators and exact return identities.

**Standing.** Author-recorded proof, tier 0. Read [_proof.md](_proof.md).
The [[research/g0_cycles/nonaffine_words/evidence/_index|shared exact evidence]]
checks both families, literal controls, the failed prime-11 normalizer,
and the maximum-increase counterexample.

## Roadmap

The stated return language is handled at author standing. The
[[research/g0_cycles/nonaffine_words/mixed_returns|mixed-return analysis]]
retains the obstruction to admitting U_0 and the open ordinary selector.

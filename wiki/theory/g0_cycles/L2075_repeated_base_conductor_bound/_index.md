---
name: theory/g0_cycles/L2075_repeated_base_conductor_bound
desc: "Positive integer slots bound the product of the two conductors for every odd reversal pattern on repetitions of one base."
tags: []
sources: []
id: L2075
statement: |
  Let b be a positive exponent word of length n, total A and ordinary
  numerator C, with P=3^n, Q=2^A>P. Repeat b any positive number of
  times, putting reversals only at the last letter of copies, with an
  odd total number of reversals. Suppose that last letter is at least 2.
  Let q and d be the reduced denominators of the cyclic unsigned and
  signed coordinates. Then qd >= (Q^2-P^2)/C, independently of
  the number and order of the normal copies and reversed copies.
  In particular, for b=(1,L), L>=3, every such word satisfies
  qd >= (4^(L+1)-81)/5 >= 4^(L-1).
status: proved
tier: 0
depends_on: [L2073]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:23:44Z
---

# theory/g0_cycles/L2075_repeated_base_conductor_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2075_repeated_base_conductor_bound/_proof|_proof]]: Proof of L2075: Positive integer slots bound the product of the two conductors for every odd reversal pattern on repetitions of one base.

***

The [proof](_proof.md) supplies the stated result.

**Verification.** Author-recorded, tier 0. No independent review or
formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/evidence/_index|exact evidence]]
regenerates the named examples and checks the finite consequences;
it does not certify the infinite theorem by enumeration.

## Roadmap

The result is uniform in reversal count on the stated repeated bases.
It does not control changing blocks. The
[[theory/g0_cycles/L2078_joint_conductor_product_bound/_index|open general product bound]]
would supply that missing uniform estimate; the
[[research/g0_cycles/global_large_reversal_returns/joint_conductors/failures|unequal-block first test]]
shows what the elementary slot lower bound loses.

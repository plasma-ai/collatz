---
name: theory/g0_cycles/L8673_unrestricted_anchor_return
desc: "L8673: Unrestricted negative-anchor decrease is false; separation fourteen has an exact return from magnitude five to twenty-one."
id: L8673
statement: >-
  For every t>=1, B=2^t-1 and positive odd a with 3a<B,
  every finite unreflected path from -a in the nonzero odd-integer
  graph z->(3z+B)/2^v_2(3z+B), followed by one permitted reflection
  to -d at an exponent at least t+1, satisfies d<a.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8673_unrestricted_anchor_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8673_unrestricted_anchor_return/_refutation|_refutation]]: A fully retained literal path at t=14 gives a permitted reflected return from -5 to -21.

***

The [refutation](_refutation.md) gives $t=14,a=5,d=21$. It refutes
the stated relaxed rank, not the existence claim for unit integer cycles.
The failed anchor lacks the necessary closed-walk ternary valuation.

**Standing.** Author-recorded refutation, tier 0.

## How to verify

The [[research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/_index|exact
evidence]] checks all 164 retained edges, their exponents, and the
reflection threshold directly from the witness input.

## Roadmap

The assertion is false. The
[[theory/g0_cycles/L8674_saturated_anchor_return/_index|valuation-restricted
replacement]] has passing finite tests and remains open.

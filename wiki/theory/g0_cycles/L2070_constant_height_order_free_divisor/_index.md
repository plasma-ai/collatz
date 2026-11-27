---
name: theory/g0_cycles/L2070_constant_height_order_free_divisor
desc: "Refuted: multiplying the two individual normal-run defects does not extend the symmetric divisor to unequal runs."
tags: []
sources: []
id: L2070
statement: |
  Proposed extension, refuted: in the positive-parameter setting of L2068,
  for every positive ordinary integer source following
  C^m1 Q0^n1 C^m2 Q0^n2 with all four counts positive, its conductor
  D=q^(m1+m2) s^(n1+n2)-p^(m1+m2) r^(n1+n2) divides
  J(s-r)(p^m1-q^m1)(p^m2-q^m2).
status: refuted
tier: 0
depends_on: [L2068]
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2070_constant_height_order_free_divisor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2070_constant_height_order_free_divisor/_refutation|_refutation]]: An exact positive integer non-unit cycle retains a numerator cancellation at 19 absent from the proposed divisor.

***

The [refutation](_refutation.md) gives a positive odd integer cycle for
non-unit forcing. Prime 19 distinguishes the true numerator from the
proposed divisor. The source is on one closed ordinary orbit.

[[theory/g0_cycles/L2068_constant_height_grouped_winding_divisor/_index|L2068 specifies the two words and their affine parameters]].
[[theory/g0_cycles/L2069_constant_height_two_run_divisor/_index|The symmetric two-run theorem]]
has an equal-count hypothesis which this proposed extension removes.

**Verification.** Refuted at author tier 0; no independent review is
asserted. The
[[research/g0_cycles/global_large_reversal_returns/winding_order/evidence/_index|exact evidence]]
regenerates the scale, all 471 paired steps, and a direct ordinary return
after 942 steps.

## Roadmap

The generic extension is false. An order-sensitive estimate or a restriction
using unit forcing remains possible. The
[[research/g0_cycles/global_large_reversal_returns/winding_order/_index|research sketch]]
states that open complement. This claim does not refute the constant-height
supplier or the Collatz conjecture.

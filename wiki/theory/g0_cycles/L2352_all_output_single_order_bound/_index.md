---
name: theory/g0_cycles/L2352_all_output_single_order_bound
desc: "The all-output bound Gamma(d) at most ord_d(2)+1 fails at an explicit seed-generated event modulo 127."
tags: []
sources: []
id: L2352
statement: |
  For every odd d>3 prime to three, define S(d) and Gamma(d)
  as in L2351. Then Gamma(d)<=ord_d(2)+1.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T11:57:28Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L2352_all_output_single_order_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2352_all_output_single_order_bound/_refutation|_refutation]]: An explicit crossing seed, complete positive path and noneligible terminal valuation ten at multiplicative order seven.

***

**Refutation.** At $d=127$ the order is seven. The odd seed seven
reaches $Y=299$ with $3Y+127=2^{10}$, so $\Gamma(127)\ge10>8$.
The [complete path](_refutation.md) is an exact finite witness.
Its output one is noneligible for the original $\Lambda$ condition.

**Standing.** Author-recorded refutation, tier 0. This refutes the displayed
universal statement, not the eligible-output supplier or the constant-height
ordinary source target.

**How to verify.** From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/main.py`. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/_index|The evidence contract]] distinguishes the written all-period arguments from finite controls and complete finite seed closures.

## Roadmap

The displayed bound is false. [[theory/g0_cycles/L2351_all_output_doubled_order_bound/_index|The doubled-order repair remains open]]
and retains the same seed family, including its noneligible outputs.

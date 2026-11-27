---
name: theory/g0_cycles/L2340_rational_normalized_unit_ceiling
desc: "A real minimum bound for normalized reversal units fails on a primitive H42 rational return with both coarse guards and every phase above one."
tags: []
sources: []
id: L2340
statement: |
  For every positive closed rational paired pattern in L2338 with H>=21,
  an odd number r>=19 of reversals, D>0, gcd(D,2^H+1)>1,
  gcd(M,2^H-1)>3, primitive original literal word of length 2t, and
  all original rational phases strictly greater than one, the normalized
  units v_i=K_i/Q of L2339 satisfy min_i v_i<1. Actual difference-height
  divisibility and ordinary sum integrality are not assumed.
status: refuted
tier: 0
depends_on: ["L2339"]
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:28:26Z
---

# theory/g0_cycles/L2340_rational_normalized_unit_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2340_rational_normalized_unit_ceiling/_refutation|_refutation]]: An exact compact H42 rational return refutes the broad real ceiling; both actual ordinary planes fail separately.

***

**Dependency roles.** [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|L2339 defines the normalized units and their exact ordinary conductor]].
The [refutation](_refutation.md) gives one compact $H=42$ return on which every $v_i>5$. Both coarse guards hold and the original literal word is primitive. Its complete difference and sum planes are nonintegral, so it is outside the ordinary-source target.

**Standing.** Author-recorded refutation, tier 0. Neither the guarded ordinary exclusion nor [[theory/g0_cycles/L2342_difference_conditioned_unit_ceiling/_index|the repair imposing the actual difference condition]] is refuted. The construction also fails the actual sum-denominator hypothesis of [[theory/g0_cycles/L2341_sum_denominator_height_bound/_index|the sum-height supplier]].

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/_index|The evidence contract]] separates the universal prose arguments from finite checks.
The enormous word is never expanded: exact logarithm bounds, a Euclidean matrix recursion modulo 79, and a 138-letter prefix certify the retained witness.

## Roadmap

The broad rational ceiling is false. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/_index|The remaining arithmetic approaches]] retain actual plane conditions and original-source restrictions.

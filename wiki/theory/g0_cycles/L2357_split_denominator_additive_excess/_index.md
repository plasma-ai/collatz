---
name: theory/g0_cycles/L2357_split_denominator_additive_excess
desc: "All-output valuation excess over binary order is unbounded even when every denominator prime is one modulo four."
tags: []
sources: []
id: L2357
statement: |
  For every integer j>=1 there are arbitrarily large power-of-two
  heights H and d=(2^H-1)/3 with every prime divisor 1 modulo 4,
  ord_d(2)=H, and a reduced odd crossing seed 0<3v<d whose normal
  3x-d itinerary is (1^(m-1),H+j) and ends at -1.
  Consequently Gamma(d)>=ord_d(2)+j for the all-output seed supremum
  of L2351. These outputs are noneligible for Lambda, and the heights
  may be chosen so H+j<2H+2. The construction asserts no closed
  ordinary source. Its sufficiently large denominators fail
  -1 in <4,9> modulo d.
status: proved
tier: 0
depends_on: ["L2355"]
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2357_split_denominator_additive_excess

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2357_split_denominator_additive_excess/_proof|_proof]]: All-output valuation excess over binary order is unbounded even when every denominator prime is one modulo four. Exact argument and scope.

***

**Significance.** A square root of minus one, or the condition that every
prime is one modulo four, cannot support a fixed additive improvement
of the all-output order bound. The stronger joint-clock restriction
survives this family.

**Dependency roles.** The seed construction is derived directly.
[[theory/g0_cycles/L2355_even_repetition_joint_clock/_index|L2355 excludes its forbidden divisor 21845 from the joint-clock class]].
L2351 supplies notation for the all-output supremum only; its open
bound is not a premise.

## Roadmap

The additive-order counterfamily is established. It does not refute
[[theory/g0_cycles/L2351_all_output_doubled_order_bound/_index|the doubled-order supplier]], eligible-output U, or E_min.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/_index|joint-clock-conditioned doubled bound]] remains open.


**Standing.** Author-recorded, tier 0; no independent verification.

**How to verify.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/_index|The evidence contract]] states the exact finite coverage and its limitations.

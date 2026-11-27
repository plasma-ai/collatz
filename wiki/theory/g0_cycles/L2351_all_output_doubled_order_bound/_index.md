---
name: theory/g0_cycles/L2351_all_output_doubled_order_bound
desc: "A proposed all-output valuation bound by twice the actual multiplicative order, including possibly infinite seed unions."
tags: []
sources: []
id: L2351
statement: |
  For every odd integer d>3 prime to three, let S(d) be the union
  of the positive orbits of Y -> oddpart(3Y+d) starting at
  oddpart(d-3v) for all odd seeds v with 0<3v<d.
  Let Gamma(d) be the extended supremum of v2(3Y+d) for every Y in
  S(d), without an eligibility restriction on the odd output.
  Then Gamma(d)<=2*ord_d(2)+1, where ord_d(2) is the multiplicative
  order of two modulo d. This quantifies also over infinite S(d).
status: open
depends_on: []
created: 2026-10-27T12:00:00Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2351_all_output_doubled_order_bound

[[theory/g0_cycles/_index|..]]

***

**Significance.** [[theory/g0_cycles/L2350_two_copy_mean_exchange/_index|The two-copy mean reduction]]
would turn this bound into exclusion of every normal absolute-order
exchange group: its actual denominator divides $2^H-1$, while the
required valuation is at least $2H+2$. It would not address common-reversal
groups or primitive normalized sums.

The seed family is the one defined in
[[theory/g0_cycles/L2017_first_large_event_valuation/_index|L2017's eligible-output necessary-event theorem]].
Here all outputs are included. This bound and the eligible supplier have
different thresholds and domains; no equivalence or strict-strength
classification is claimed.

**Standing.** Open. Complete finite seed unions at nine declared denominators
pass, as recorded in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/seed_bounds|the exact first tests]].
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/evidence/_index|complete retained domain]]
also passes for all 33,332 admissible denominators through 100000.
These finite results provide no conclusion for arbitrary denominators or
infinite seed unions.
[[theory/g0_cycles/L2352_all_output_single_order_bound/_index|The stronger single-order threshold is false]].

**How to verify.** From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/main.py`. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/evidence/_index|The evidence contract]] distinguishes the written all-period arguments from finite controls and complete finite seed closures.

## Roadmap

Bound the high valuations in arbitrary mixed normal seed excursions, or
replace this broad supplier by the same-source coupled cylinder of L2350.
[[theory/g0_cycles/L2355_even_repetition_joint_clock/_index|The joint exponent condition restricts the actual source denominators]], and the corresponding restricted doubled bound remains open.
[[theory/g0_cycles/L2357_split_denominator_additive_excess/_index|Every fixed additive bound fails even on the broader all-primes-one-modulo-four class]].
[[theory/g0_cycles/L2358_three_group_ordinary_lift/_index|Three adjacent groups do not by themselves exclude further high seeds]]; a source-conditioned replacement must retain the full cyclic return.
Increasing a finite denominator cutoff would not establish the claim.

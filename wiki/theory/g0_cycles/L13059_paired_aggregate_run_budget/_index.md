---
name: theory/g0_cycles/L13059_paired_aggregate_run_budget
desc: "An open aggregate expansion budget for ordinary first returns, with an exact cover, conditional cycle consumer, and rational countercontrol."
tags: []
sources: []
id: L13059
statement: |
  Let z_0,...,z_T be a native positive integer block path for the paired
  3x+1 maps F_0(z)=9z/16, F_1(z)=(27z+1)/32,
  F_2(z)=(81z+5)/64. Suppose z_0>=11, z_j>z_0 for 0<j<T,
  and z_T<=z_0, including equality. If r counts all F_2 blocks,
  then 2^r <= (17z_0+5)^2. This uniform assertion is open.
status: open
depends_on: [L328, L12550, L13057, L13058]
created: 2026-10-30T08:58:42Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L13059_paired_aggregate_run_budget

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13059_paired_aggregate_run_budget/_argument|_argument]]: Local integer prices, the open aggregate step, and its complete conditional consumer.

[[theory/g0_cycles/L13059_paired_aggregate_run_budget/evidence/_index|evidence/]]: Exact return intervals, direct native row comparisons, rational countercontrol, and mixed integer reset witnesses.

[[theory/g0_cycles/L13059_paired_aggregate_run_budget/run_calculus|run_calculus]]: Three affine centres give exact run quotients, a positive logarithmic identity, and a centre-jump sum with its full integrality criterion.

***

**Standing.** The displayed aggregate budget is unproved. The
[argument](_argument.md) proves its conditional consumer, local run
identities, an exact first-return interval cover, and the failure of the
rational analogue. Finite ordinary tests support no uniform conclusion.
No independent review, formal verification, or keystone standing is claimed.

[[theory/g0_cycles/L13057_paired_subcritical_height/_index|L13057 supplies the native block coordinates]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the qualified polynomial minimum bound to the conditional consumer]].
[[theory/g0_cycles/L12550_short_ordinary_cycle_exclusion/_index|L12550 supplies its author-recorded primitive period floor]].
[[theory/g0_cycles/L13058_paired_cycle_prefix_count/_index|L13058 supplies a stronger minimum bound over its certified continued-fraction range]].
These dependencies do not prove the aggregate budget.

The ordinary hypothesis means one integer realizes every prefix with
unit forcing. A positive rational zero-return cycle satisfies every
local divisibility and real run-height inequality but violates the
aggregate assertion. Clearing its denominator changes the forcing.

[[research/g0_cycles/paired_input_cylinders/_index|The exact-cylinder approach keeps the whole paired cycle branch as its target]].
If the open bound holds, the consumer excludes that entire branch at
the stated dependency standing, including every period. The present
results do not supply the zero-return case.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L13059_paired_aggregate_run_budget/evidence/main.py
```

The exact checker enumerates all first-return words beginning with an
expansion through 18 blocks at all ordinary heights, compares a smaller cover with direct
word enumeration, and replays rational, heterogeneous ordinary, and
native signed and multiplier-five controls. Runtime is seconds.

## Remaining input

At each reset, the next dyadic divisor is created by adding 35 or 42.
The quotient recurrence retains that cancellation exactly. No bound
on the sum of its regenerated valuations in terms of the original
integer has been proved. A finite-depth cover does not remove this gap.

## Roadmap

- [ ] Prove the stated aggregate expansion budget on ordinary first returns (bounding the sum of regenerated dyadic valuations in terms of the original integer), or construct an ordinary counterexample.
- [ ] Combine a proof with the proved conditional consumer in `_argument.md` to close the paired cycle branch in [[research/g0_cycles/paired_input_cylinders/_index|the exact-cylinder approach]].

---
name: theory/g0_cycles/L2439_cycle_spread_twelve_fifths
desc: "Complete physical context spacing excludes every nontrivial positive integer cycle with maximum at most twelve fifths of its minimum."
tags: []
sources: []
id: L2439
statement: |
  Let m and X be the least and greatest odd states of a nontrivial
  positive ordinary cycle of the accelerated map x -> oddpart(3x+1).
  Then 5X>12m. No coprimality, return alphabet or block-minimality
  hypothesis is required.
status: proved
tier: 0
depends_on: [L2920, L2921]
created: 2026-10-27T10:58:02Z
updated: 2026-11-30T02:56:24Z
---

# theory/g0_cycles/L2439_cycle_spread_twelve_fifths

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_proof|_proof]]: All binary lifts in a narrow logarithmic strip, ordinary endpoint spacing, and explicit finite and infinite consumers.

[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/evidence/_index|evidence/]]: Exact logarithm intervals, complete finite remainders, strip-word counts, ordinary descents and rational or signed controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) counts
every physical exponent context in the specified height strip. Ordinary
integer endpoint spacing contradicts that count after explicit infinite
estimates and finite remainders. No independent review or Lean warrant
is asserted.

**Dependency roles.**
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 supplies
the uniform minimum bound]] for the infinite range.
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920 supplies
its retained continued-fraction certificate]] through denominator
(5/2)2^327680, including successor digits below 2^32. Only that
arithmetic certificate is consumed, independently of L2920's return-class
exclusion. The local evidence does not independently rerun that large
certificate and inherits both premises at their author standing.

The construction supplies a complete restricted language for the
[[research/g0_cycles/integer_return_cells/_index|integer return-cell
argument]], using original physical vertices so that normalized aliases
need not be removed. It excludes the whole height class, rather than
only cycles chosen minimal in a descent rank. Wider cycles remain open.
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (tier 0, importing a published bound on primes) raises the factor 12/5 to 5/2 by another proof]],
which uses neither premise of this claim.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2439_cycle_spread_twelve_fifths/evidence/main.py
```

## Roadmap

The displayed spread bound has no remaining obligation at author standing.
It supplies no upper bound on the spread of an arbitrary cycle and does
not resolve L526.

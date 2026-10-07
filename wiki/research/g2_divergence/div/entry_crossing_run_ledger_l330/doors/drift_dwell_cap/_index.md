---
name: research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/drift_dwell_cap
desc: |
  Dormant door: supply the dwell cap that L330(e)'s conditional
  hover kill consumes via the one-directional drift term (each
  in-block odd step carries a +1/(3x) log2-correction the letter
  word must absorb within its width-1 window). Yields dwell
  <= c 2^j -- capacity order, beta = 1, short of the beta < 18/25
  kill by exactly one exponent. Dormant rather than walled: the
  channel was later closed by the residue-side dwell-cap theorem
  L343, mooting the sharpening.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:30:00Z
updated: 2026-10-07T21:06:47Z
---

# research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/drift_dwell_cap

[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/_index|..]]

***

**Status: dormant.**

**The approach.** L330(e) makes the hover channel's death
conditional on a per-run dwell cap 2^{beta j} with beta < 18/25.
The drift mechanism was the first nontrivial cap candidate: each
in-block odd step multiplies the value by (3/2^v)(1 + 1/(3x)), and
the +1/(3x) corrections are strictly ONE-directional -- a dwell-D
run's D - 1 in-block steps accumulate more than (D-1) 2^{-(j+1)}/3
of log2-drift that its
letter word must absorb inside the corridor's width-1 window
(L329(f)'s coding). Once the accumulated drift exceeds the window,
the run must end.

**Where it stops (the exact gap, recorded loudly in the source).**
The absorbable budget is order 1 and the per-step drift is order
2^{-j}, so the mechanism caps dwell at c 2^j -- CAPACITY order,
beta = 1. The kill needs beta < 18/25 here (and even the source
program's widened criterion still demanded one polylog below
capacity). Drift alone is short by exactly that exponent; no
refinement of the one-directional accounting was found that beats
capacity order.

**Why dormant, not walled.** No theorem forbids a sharper drift
argument -- the stop is quantitative, not structural. But the
motivating consumer is gone: the required cap was proved on the
residue side by the dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]
(dwell_j <= 2 L*(j) - 1 off eventual periodicity -- far below any
2^{beta j}), closing the
hover channel on distinct-values orbits through
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](e)'s
logic with room to spare. Reopening this door is warranted only if
that closure's dependency chain changes, or if a drift-type
argument is wanted for orbits outside the distinct-values ambient.

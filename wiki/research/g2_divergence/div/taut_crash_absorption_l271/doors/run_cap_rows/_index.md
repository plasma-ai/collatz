---
name: research/g2_divergence/div/taut_crash_absorption_l271/doors/run_cap_rows
desc: |
  Door (n1): pair-transition run-cap rows -- consecutive
  (K, D, s) = (1, 2, 0) blocks per octave are capped at 6 by the
  single integer comparison 9^6 > 2 * 8^6, while the surviving LP
  ghost demands w consecutive. Walled for the kill purpose: a
  realization argument shows occupation rows of this type clean the
  ghost's representation but can never produce c = +1 infeasibility.
tags: []
sources: []
status: walled
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T20:53:31Z
---

# research/g2_divergence/div/taut_crash_absorption_l271/doors/run_cap_rows

[[research/g2_divergence/div/taut_crash_absorption_l271/doors/_index|..]]

***

**The approach.** The LP's blind spot is within-stratum run length:
pure occupation coordinates count blocks per cell but not their
order, and the surviving ghost of the
[row form](../../../../../../theory/g2_divergence/div/L271_taut_crash_absorption/row_form.md) is a constant-itinerary spiral sitting
in one cell. A run-cap row prices exactly that: a run of consecutive
(K, D, s) = (1, 2, 0) blocks multiplies the value by (9/8) + O(1/V)
per block (climb 1, crash 2: factor 3^2/2^3 up to the +1
corrections), so staying inside one octave [V 2^s, V 2^{s+1}) caps
the run. The cap is certified by ONE integer comparison:
9^6 = 531441 > 524288 = 2 * 8^6, so at most 6 consecutive such
blocks fit in an octave -- against the w in {16, 64, 256} consecutive
blocks the ghost schedule demands (violation factors w/6 of about
2.7x/10.7x/42.7x).
The row is sign-aware and twin-compliant by arithmetic: at c = -1
the twin value m = 5 is a fixed point of the block map (zero
within-stratum drift; an infinite run is legal), so the sign enters
through the +c correction, and the (5, 7) cycle never violates the
row.

**Why this is walled.** The cap is real and its arithmetic stands,
but the door cannot deliver the kill it was named for, on two
recorded grounds (prose judgment, not a walling theorem):

1. **Representation hygiene, not pricing.** The cap is formulable
   only at bounded slack strata (s in {0, 1, 2}); adding it makes
   the LP re-ghost at (1, 2, 3+) -- the honest climbing spiral
   parked in the aggregate tail stratum, untouched by any
   finite-strata run cap.
2. **The realization argument.** Any row whose basin-avoidance consumption
   factors through "the orbit stays above V on the window" is satisfied by real
   CONVERGENT segments that realize the ghost's windows -- convergent orbits
   pass through arbitrarily long high excursions realizing the same occupation
   data. Rows of this type can therefore never make the c = +1 system
   infeasible; only rows consuming whole-orbit structure (the shape of the
   [[research/g2_divergence/div/taut_crash_absorption_l271/doors/corridor_anchoring/_index|corridor
   anchoring door]]) can kill.

What survives is the cap itself as a piece of certified arithmetic
(re-checked in
[[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271]]'s
`evidence/main.py`) available to any successor pricing run-length
representations.

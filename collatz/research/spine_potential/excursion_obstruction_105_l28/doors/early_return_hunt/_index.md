---
name: research/spine_potential/excursion_obstruction_105_l28/doors/early_return_hunt
desc: |
  Refutation approach to L28: find a lift of 105 mod 128 whose
  orbit returns to t = 1 before block 4, breaking first-return
  uniformity. Walled by the class algebra: the intermediate
  classes are 3 mod 4, so t >= 2 at every lift.
tags: []
sources: []
status: walled
created: 2026-07-23T13:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/excursion_obstruction_105_l28/doors/early_return_hunt

[[research/spine_potential/excursion_obstruction_105_l28/doors/_index|..]]

***

**The approach.** The theorem needs the first return of t = 1 to come
at block 4 for EVERY lift -- if some lift returned earlier, its
first-return window would be shorter, the endpoint cancellation
argument would not apply to it, and the class-uniform kill would
degrade to a density statement.

The wall is proved uniformity, not sampling: the three
intermediate classes 15 mod 32, 7 mod 16, 3 mod 8 are each = 3
(mod 4), and by (D1) (on
[[theory/spine_potential/L27_schema_v1_impossibility/_proof|L27's proof page]])
every integer in a 3 mod 4 class has t >= 2. No lift can return early
because no lift's intermediates ever have t = 1. Honest judgment: the
brick is the (D1) dichotomy plus four residue computations -- a
theorem, not a scan; the lift scan exists to keep the page falsifiable
by machine.

**Machine leg.** `evidence/main.py` (early-return scan) walks 10^5
lifts and finds zero early returns -- a zero-hit search with a mutation
control: the same scanner pointed at the sibling class 41 mod 128
reports the deviating first return (block 5 at n = 41), so a real early
return would be seen.

---
name: research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/single_step_transport
desc: |
  Walled door: bound the run mass by transporting reciprocal weight
  along single steps of the ledger. Walled by an exact
  conservativity identity: 2^v/x = (3 + 1/x)/x' step by step, so
  every single-step-financed channel measure is a two-sided
  constant-factor sub-sum of the reciprocal sum itself -- transport
  ends at "Sigma <= c sub-sum(Sigma)", true and useless. Retriable
  outside: genuinely multi-step mechanisms (chained pinning).
tags: []
sources: []
status: walled
created: 2026-07-23T23:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/single_step_transport

[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/_index|..]]

***

**Status: walled.**

**The approach.** The ledger (b)-(d) prices every ENTRY of a run;
the hope was to finance run mass by moving reciprocal weight along
the single odd step that funds each entry or exit (each channel --
up-entries, descent landings, exits -- carries a measure like
sum 2^{-j} over its events), and to show some channel's measure is
forced small.

**The wall (an exact conservativity identity, recorded as a
theorem in the source lane).** For one Syracuse step
x -> x' = (3x+1)/2^v the exact identity 2^v/x = (3 + 1/x)/x' holds,
so 1/x' = (2^v/(3 + 1/x)) (1/x) with the factor two-sidedly bounded
(between 2^v/4 and 2^v/3 for x >= 1) at each fixed v -- summed over
any subfamily of steps, every single-step-financed channel measure
is a TWO-SIDED constant-factor sub-sum of the orbit's reciprocal
sum Sigma itself.
So the strongest conclusion any such transport can reach is
"Sigma <= c sub-sum(Sigma)" -- satisfied by every divergent series;
the mechanism is exactly conservative and closes nothing. (The
source lane recorded this as a step-transfer conservativity
theorem, a registry-rowless waypoint of the program; it is cited
here as the walling computation, framing-grade -- any load-bearing
future use must first mint it as a claim.)

**The boundary of the wall.** Single-step financing is what is
walled. Multi-step mechanisms -- joint pinning of CONSECUTIVE run
entries, where the composed step is long enough to carry a
contraction -- are outside it; that live direction is carried as
the spray_chain_pinning program door on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
and feeds on this claim's ledger (never-skip ascents plus the
landing parity of
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](d)).

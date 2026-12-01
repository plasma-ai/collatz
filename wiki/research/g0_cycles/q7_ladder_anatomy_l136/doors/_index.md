---
name: research/g0_cycles/q7_ladder_anatomy_l136/doors
desc: |
  Doors on L136: the two escapes that the Part E no-go names, (N1)
  and (N2) -- floor_growth (dormant: works in principle, but
  the F' law makes its cost exponential, verification work 2^(0.66 m)
  per unit of frontier) and word_aware_margin (open: margin lower bounds
  that see the parity word, an input class outside the family F
  and, of the two, the one whose strength can grow with m).
tags: []
sources: []
created: 2026-07-23T17:02:57Z
updated: 2026-11-30T19:38:10Z
---

# research/g0_cycles/q7_ladder_anatomy_l136/doors

[[research/g0_cycles/q7_ladder_anatomy_l136/_index|..]]

[[research/g0_cycles/q7_ladder_anatomy_l136/doors/floor_growth/_index|floor_growth/]]: Door (dormant): escape (N1) -- grow the verification floor X_0
with m. Works in principle, and Part F' gives its exact cost: the
certified Rhin-chain requirement is X_0(m) = delta^(m/176.89)
-scale, and the exact stall runs show the true need is
delta^m-scale, i.e. verification cost 2^(0.66 m) per unit of
frontier. Not walled -- nothing forbids it -- but uneconomic as a
route to "all m": the cost law is the content.

[[research/g0_cycles/q7_ladder_anatomy_l136/doors/word_aware_margin/_index|word_aware_margin/]]: Door (open): escape (N2) -- margin lower bounds that see the
parity WORD, not just (n, K). Part D item 5 is the wall shape:
every linear-forms-in-two-logs statement is a function of K alone,
so it enters the family F and the witness theorem swallows it.
Any true bound Lambda >= f(K, word data) coupling the margin to m
or to run structure is outside F and would re-open per-m transfer.
A lane the no-go does not touch.

***

The Part E witness theorem proves the published per-m input family
cannot exclude any m >= 92 at the published floor (X_0 = 695 * 2^60,
the journal floor L183 attributes; the held arXiv v3 prints
704 * 2^60). Each door records one escape with its status and cost.
Part D's monotone-weakening chain and the witness construction show
that an exclusion must leave the family; they do not show that these
two doors are the only ways out.
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 (tier 0)]]
leaves it by a lower ceiling on K at m = 92, obtained from finite
checks on pairs of consecutive runs, and excludes that one rung on two
published statements.
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0)]]
does the same for every m from 92 to 98.

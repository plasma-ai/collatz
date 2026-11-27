---
name: theory/g0_cycles/L2311_local_norm_gap_avoidance
desc: "Fixed temporal and relative-height windows can avoid strict members and close distinct norm gaps on proper rational cycles."
tags: []
sources: []
id: "L2311"
statement: "For any fixed finite exponent window and finite set F of integer forms in its states, there are primitive positive proper rational literal 3x+1 cycles with minimum tending to infinity, a strict pair outside the window, all F-values zero or of two-prime norm at least one, and every pair of distinct nonzero F-norms separated by at least two. Separately, for every fixed relative-height band L>=0 and fixed bounded multiplier limit, primitive positive proper rational cycles with minimum tending to infinity and a strict distant pair can protect every original canonical and bounded pair-plus-triangle member supported entirely on states below 2^L times the cycle minimum, including their distinct norm gaps. This does not cover mixed support or assert a bound uniform in L."
status: "proved"
tier: 0
depends_on: ["L2307"]
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:25:36Z
---

# theory/g0_cycles/L2311_local_norm_gap_avoidance

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2311_local_norm_gap_avoidance/_proof|_proof]]: Fixed temporal and relative-height windows can avoid strict members and close distinct norm gaps on proper rational cycles.

***

For any fixed finite exponent window and finite set F of integer forms in its states, there are primitive positive proper rational literal 3x+1 cycles with minimum tending to infinity, a strict pair outside the window, all F-values zero or of two-prime norm at least one, and every pair of distinct nonzero F-norms separated by at least two. Separately, for every fixed relative-height band L>=0 and fixed bounded multiplier limit, primitive positive proper rational cycles with minimum tending to infinity and a strict distant pair can protect every original canonical and bounded pair-plus-triangle member supported entirely on states below 2^L times the cycle minimum, including their distinct norm gaps. This does not cover mixed support or assert a bound uniform in L.

**Dependency roles.** [[theory/g0_cycles/L2307_fixed_window_avoidance/_index|L2307 supplies stabilized residue cylinders and proper near-critical completions]].

The [[theory/g0_cycles/L2311_local_norm_gap_avoidance/_proof|full author-recorded argument]] states the exceptions and exact hypotheses. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared exact replay]] checks the declared finite domains and retained counterexamples. Read its command and coverage before running it.

Standing: author-recorded, tier 0. No independent mathematical review or higher tier is claimed. No assertion here proves L526 or a global original-family selector.

## Roadmap

The stated result has no remaining author-proof obligation. Its uniform application is limited by the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/remaining_links|partition, boundary, and norm-gap obligations]].

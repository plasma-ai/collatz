---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/evidence
desc: "Exact cylinder, clock, local-history, closed-kernel and changed-map checks with retained rational countercontrols."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:03:59Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/evidence/main.py
```

Default and `--quick` have the same scope. The driver uses Python integers
and exact fractions, with no external dependency beyond the repository's
checker. It normally takes seconds to a few minutes. All failed mathematical
obligations raise explicitly or reach the checker; optimized Python cannot
remove them. No output or success log is read.

The checked clauses are:

- The exact ternary interval versus the independent direct cylinder on all
  11891 choices stated in [the cone argument](../cone.md), including three
  events, the coarse-interval counterexample, strip bases and the height-67
  witness. Changed-multiplier numerator formulas and the named literal
  $3x-1$, negative $3x+1$, and $5x+1$ cycles are replayed.
- Every admissible odd $b$ for $J\le64,L\le8$, with its forced
  tail length, plus 5270 carry identities and 623 resets. The two exact
  counterexamples to the scalar head ceiling are replayed directly; their
  discovery search is not needed to establish them.
- The crossing witness with low neighbors, 27021 nonzero formal high-clock
  states for $6\le H\le96$, $2\le\eta\le100$, and three CRT
  lifts. Six zero-terminal states are discarded. These formal states test
  algebra, not source realizability. The 4088 odd residues for
  $4\le e\le12$ verify the exact head-period statements.
- Three ordinary lifts of each of eighteen exact high windows, and three
  symbolic height-family members with inverse lengths $0,1,5,20,100$.
  Every literal forward and inverse phase, exact valuation, shadow and
  actual difference denominator is checked. The large height is generated
  by formula, without extending a height census.
- The two-letter defect of the retained height-$31$ difference word,
  384 deterministic fixed-total reference samples, and explicit unbounded
  reference-ratio counterfamilies. The long height-$31$ trajectory is not
  replayed by this driver; it remains with its existing mathematical owner.
- 106 closed positive rational pairs: sixty $3x+1$, one $3x-1$, and
  forty-five $5x+1$. Every phase is replayed with its exact valuation.
  The closed reset, binary unit, recurrence, denominator, positive kernel
  and grid transport are checked. Two additional retained patterns refute
  pointwise contraction and a rational minimum-unit ceiling.

The asset `assets/local_windows.json` retains twelve exact seed-generated
events from the finite height-modulus exploration. Each row specifies a
height, its three-free modulus `N`, and tuples `[Y, ell, s, v]` consisting
of penultimate magnitude, terminal valuation, output and reaching seed.
The code reconstructs the signed path from the seed and checks the endpoint;
it does not trust any cached orbit size or success. Six further windows are
generated from the displayed single-two formulas.

The finite checks support
[[theory/g0_cycles/L2337_single_two_joint_clocks/_index|the joint-clock identities]]
and
[[theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_index|the closed-unit criterion]].
Their universal conclusions use the written proofs. No finite test here
excludes all high events, proves SD or U, or supplies GAP SUM.

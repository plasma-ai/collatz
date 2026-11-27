---
name: theory/g0_cycles/L8705_minimum_return_survival
desc: "L8705: Open all-depth exclusion of ordinary unit return trajectories that retain the incoming constraints and a common minimum."
id: L8705
statement: >-
  There is no infinite sequence of positive odd integers n_i and nonnegative integers a_i such that n_(i+1)=[3^(a_i+4)(n_i+1)+2^(a_i+1)]/2^(a_i+8), all n_i>=n_0, n_0=131 mod486, v2(n_0+1)>=4, and 5<=v3(128n_0-1)<=7.
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:20:48Z
---

# theory/g0_cycles/L8705_minimum_return_survival

[[theory/g0_cycles/_index|..]]

***

This is an open supplier for the actual canonical $R_B$ integer source.
[[theory/g0_cycles/L8703_ordinary_return_arithmetic/_index|The necessary minimum conditions]]
show that any closed ordinary unit return orbit, started at a least
canonical anchor, would contradict this statement. The statement also
excludes qualifying infinite nonperiodic return trajectories, so it is
stronger than exclusion of cycles within this grammar. No implication
from L526 to this stronger statement, and no strictly weaker keystone
classification against L526, is claimed.

## Roadmap

The [[theory/g0_cycles/L8704_finite_return_minima/_index|finite minima]]
establish bounded prefix coverage, including four returns with every
stated initial and minimum restriction. They give no uniform control
at all depths. The missing input is a bound on the least positive
members of the surviving progressions, or another well-founded
restriction on the same forward and backward integer trajectory.

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/integer_returns|research account]]
records exact failures of faster extrapolated growth and fixed-block
decrease, and explains why forcing-independent sparsity does not help.

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/return_cylinders|exact cylinders and physical lift]]
show that every finite all-high-padding prefix has an ordinary realization,
while an infinite such ordinary trajectory would give a divergent physical
Collatz orbit. The full Collatz conjecture implies this claim. Finite
nonemptiness does not preclude a proof that the least surviving starts
tend to infinity; that growth is equivalent to this statement.

The closure-specific supplier
[[theory/g0_cycles/L8709_matched_height_cover_supplier/_index|L8709]]
uses a full-cycle height bound and does not require this stronger
nonperiodic return assertion.
